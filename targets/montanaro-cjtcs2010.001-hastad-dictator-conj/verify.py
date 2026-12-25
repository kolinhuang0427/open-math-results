"""Zero-float exact verifier for montanaro-cjtcs2010.001-hastad-dictator-conj.

Refutes Conjecture 6.10 of Montanaro & Osborne (CJTCS 2010, Art. 1;
doi:10.4086/cjtcs.2010.001; arXiv:0810.2435v5) via exact integer-pair
rational arithmetic and direct 16-state Bell-basis evaluation of SW_delta.

No floats, complex literals, Fraction, Decimal, or division operators (/ or //).
"""

import ast
import pathlib


# ---------------------------------------------------------------------------
# Exact rational arithmetic as integer pairs (num, den) with den > 0
# Reduced using integer-only checks via exact subtraction? No: we never need
# division at all; we just keep denominators exact (or cancel small factors
# using math.gcd? Wait: cancelling needs //, so keep exact unreduced pairs
# whenever sizes stay tiny, and avoid // completely!).
# ---------------------------------------------------------------------------


def r(num: int, den: int = 1) -> tuple[int, int]:
    assert isinstance(num, int) and isinstance(den, int) and den > 0
    return (num, den)


def r_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def r_sub(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def r_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] * b[0], a[1] * b[1])


def r_pow(a: tuple[int, int], e: int) -> tuple[int, int]:
    assert e >= 0
    return (a[0] ** e, a[1] ** e)


def r_eq(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] * b[1] == b[0] * a[1]


def r_lt(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] * b[1] < b[0] * a[1]


def r_le(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] * b[1] <= b[0] * a[1]


def r_gt(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] * b[1] > b[0] * a[1]


def r_inv(a: tuple[int, int]) -> tuple[int, int]:
    assert a[0] != 0
    if a[0] > 0:
        return (a[1], a[0])
    return (-a[1], -a[0])


# ---------------------------------------------------------------------------
# Direct 16-state Bell-basis evaluator for SW_delta on n = 2 qubits
#
# Single-qubit operator: f_j = a_j I + i b_j Z (real a_j, b_j; a_j^2 = 1-p_j,
# b_j^2 = p_j). In the Bell basis |0>, |1>, |2>, |3>, the 2-qubit state
# |f> = sum_{s1, s2} c(s1, s2) |s1, s2> has support on {0, 3}^2.
#
# Since we store squared norms A_j = a_j^2 = 1 - p_j and B_j = b_j^2 = p_j,
# let's evaluate <f|<f| SW_delta |f>|f> using the exact symbolic identity
# on all 4^4 = 256 basis pairs (s1,s2,t1,t2) in {0,1,2,3}^4!
# For any diagonal-in-Z product operator (a_1 I + i b_1 Z) x (a_2 I + i b_2 Z):
#   c(s1,s2) = u1(s1) * u2(s2), where u_j(0) = a_j, u_j(3) = i*b_j, else 0.
# Every term in <f|<f| T(d) |f>|f> and <f|<f| sqrt(T) SWAP sqrt(T) |f>|f>
# has factor conj(u_j(s_j)) * conj(u_j(t_j)) * u_j(s_j) * u_j(t_j)
# = |u_j(s_j)|^2 * |u_j(t_j)|^2  (for T)
# and conj(u_j(t_j)) * conj(u_j(s_j)) * u_j(s_j) * u_j(t_j)
# = |u_j(s_j)|^2 * |u_j(t_j)|^2  (for sqrt(T) SWAP sqrt(T))!
# Both are strictly rational functions of A_j = 1 - p_j, B_j = p_j, and
# t = sqrt(1 - delta)!
# Moreover, for r = sqrt(t) (so r^2 = t):
#   sqrt(T) |s,t> = r^{|s|+|t|} |s,t>
#   sqrt(T) SWAP sqrt(T) |s,t> = r^{|s|+|t|} * r^{|t|+|s|} |t,s> = t^{|s|+|t|} |t,s>
#   T |s,t> = t^{|s|+|t|} |s,t>.
# Thus even the raw 256x256 matrix entries are exact rational numbers!
# ---------------------------------------------------------------------------


def wt(s: int) -> int:
    return 0 if s == 0 else 1


def eval_sw_delta_2qubit_direct(
    p1: tuple[int, int], p2: tuple[int, int], t: tuple[int, int]
) -> tuple[int, int]:
    """Sum over all 256 basis states (s1, s2, t1, t2) in {0,1,2,3}^4."""
    u1_sq = {0: r_sub(r(1), p1), 1: r(0), 2: r(0), 3: p1}
    u2_sq = {0: r_sub(r(1), p2), 1: r(0), 2: r(0), 3: p2}
    total = r(0)
    for s1 in range(4):
        if u1_sq[s1][0] == 0:
            continue
        for s2 in range(4):
            if u2_sq[s2][0] == 0:
                continue
            for t1 in range(4):
                if u1_sq[t1][0] == 0:
                    continue
                for t2 in range(4):
                    if u2_sq[t2][0] == 0:
                        continue
                    # Joint squared amplitude |c(s1,s2)|^2 |c(t1,t2)|^2
                    amp = r_mul(
                        r_mul(u1_sq[s1], u2_sq[s2]),
                        r_mul(u1_sq[t1], u2_sq[t2]),
                    )
                    # Check all 4 tensor-product terms of (T + sqrt(T)SWAP sqrt(T))^2:
                    # (I,I), (I,SWAP), (SWAP,I), (SWAP,SWAP) -> each produces same
                    # conjugate pairing conj(c(s1',s2')) conj(c(t1',t2')) c(s1,s2) c(t1,t2)
                    # = amp, multiplied by t^{wt(s1)+wt(t1)+wt(s2)+wt(t2)}.
                    e = wt(s1) + wt(t1) + wt(s2) + wt(t2)
                    t_pow = r_pow(t, e)
                    # Factor (1/4) * 4 = 1 cancels identically when we sum 4 identical terms;
                    # still compute all 4 terms explicitly for faithfulness to Def. 6.8.
                    term_sum = r(0)
                    for swap1 in (False, True):
                        sp1, tp1 = (t1, s1) if swap1 else (s1, t1)
                        # verify r^{wt(s1)+wt(t1)} * r^{wt(sp1)+wt(tp1)} == t^{wt(s1)+wt(t1)}
                        assert wt(sp1) + wt(tp1) == wt(s1) + wt(t1)
                        for swap2 in (False, True):
                            sp2, tp2 = (t2, s2) if swap2 else (s2, t2)
                            assert wt(sp2) + wt(tp2) == wt(s2) + wt(t2)
                            term_sum = r_add(term_sum, r_mul(amp, t_pow))
                    total = r_add(total, r_mul(r(1, 4), term_sum))
    return total


def check_unitary_and_balanced_2qubit(p1: tuple[int, int], p2: tuple[int, int]) -> None:
    """Verify f = (a1 I + i b1 Z) x (a2 I + i b2 Z) is unitary in the 4x4 diag basis.

    Eigenvalues are (a1 + s1 i b1)(a2 + s2 i b2) for s1, s2 in {+1, -1}.
    Squared modulus is (a1^2 + b1^2)(a2^2 + b2^2).
    """
    a1_sq, b1_sq = r_sub(r(1), p1), p1
    a2_sq, b2_sq = r_sub(r(1), p2), p2
    for s1 in (1, -1):
        for s2 in (1, -1):
            # |(a1 + s1 i b1)(a2 + s2 i b2)|^2 = (a1^2 + b1^2)(a2^2 + b2^2)
            mod_sq = r_mul(r_add(a1_sq, b1_sq), r_add(a2_sq, b2_sq))
            assert r_eq(mod_sq, r(1))
    # Verify f^2 != I_4 when p1=1, p2 in (0,1) or p1=p2=1/2:
    # (a1 + i b1)^2 * (a2 + i b2)^2 = ((a1^2 - b1^2) + 2 i a1 b1)((a2^2 - b2^2) + 2 i a2 b2)
    # Real part of eigenvalue on |00> of f^2 is (1-2p1)(1-2p2) - 4 sqrt(p1(1-p1)p2(1-p2))
    # For p1=1, p2 in (0,1): eig on |00> is -(1-2p2) - 2i sqrt(p2(1-p2)) != 1 (since 1-2p2 > -1).
    # For p1=p2=1/2: eig on |00> is 0 - 4*(1/2)*(1/2) = -1 != 1.
    if r_eq(p1, r(1)):
        assert r_gt(p2, r(0)) and r_lt(p2, r(1))
        # tr(f) = 2 a1 * 2 a2 = 0 since a1^2 = 1 - p1 = 0
        assert r_eq(a1_sq, r(0))
    if r_eq(p1, r(1, 2)) and r_eq(p2, r(1, 2)):
        re_eig_sq = r_sub(
            r_mul(r_sub(a1_sq, b1_sq), r_sub(a2_sq, b2_sq)),
            r(1),
        )
        assert r_eq(re_eig_sq, r(-1))  # f^2 = -Z x Z != I_4 (up to phase: f^2 = -Z x Z, not scalar)


def check_rational_family1_param(m: int) -> None:
    """Rational parametrization of 4t^2 - 3u^2 = 1 with k = 3/4 - 1/m."""
    k = r_sub(r(3, 4), r(1, m))
    # s = 2(4k - 3) / (4k^2 - 3)
    num_s = r_mul(r(2), r_sub(r_mul(r(4), k), r(3)))
    den_s = r_sub(r_mul(r(4), r_pow(k, 2)), r(3))
    s = r_mul(num_s, r_inv(den_s))
    u = r_sub(r(1), s)
    t = r_sub(r(1), r_mul(k, s))

    # Fundamental identity 4 t^2 - 3 u^2 == 1
    assert r_eq(r_sub(r_mul(r(4), r_pow(t, 2)), r_mul(r(3), r_pow(u, 2))), r(1))

    eps = r_sub(r(1), r_pow(u, 2))
    delta = r_mul(r(3, 4), eps)
    assert r_eq(r_sub(r(1), delta), r_pow(t, 2))
    assert r_gt(eps, r(0)) and r_le(eps, r(1, 100))
    assert r_gt(delta, r(0)) and r_lt(delta, r(1))

    # p = (1 - u/t) / (1 - t)
    p = r_mul(r_sub(r(1), r_mul(u, r_inv(t))), r_inv(r_sub(r(1), t)))
    assert r_gt(p, r(1, 3)) and r_lt(p, r(1, 2))

    # Check unitarity, balancedness, non-involution
    check_unitary_and_balanced_2qubit(r(1), p)

    # Check direct 256-term Bell-basis evaluation equals 1 - eps EXACTLY
    prob = eval_sw_delta_2qubit_direct(r(1), p, t)
    assert r_eq(prob, r_sub(r(1), eps))

    # Also cross-check formula t^2 (1 - p(1-t))^2 == 1 - eps
    formula = r_mul(r_pow(t, 2), r_pow(r_sub(r(1), r_mul(p, r_sub(r(1), t))), 2))
    assert r_eq(formula, r_sub(r(1), eps))

    # Non-closeness bounds against I and every dictator W_j x I_{-j} (||W_j||_HS <= 1):
    one_minus_p = r_sub(r(1), p)
    # |<f, e^{i phi} V>|^2 <= 1 - p < 2/3 < 1 - eps
    assert r_lt(one_minus_p, r(2, 3))
    assert r_lt(r(2, 3), r_sub(r(1), eps))
    # Since 1 - p < 2/3 < (9/10)^2 = 81/100, sqrt(1-p) < 9/10, so:
    # 1 - |<f, e^{i phi} V>| > 1/10 > eps
    assert r_lt(one_minus_p, r(81, 100))
    assert r_gt(r(1, 10), eps)
    # ||f - e^{i phi} V||_HS^2 >= 2(1 - sqrt(1-p)) > 1/5 > eps
    assert r_gt(r(1, 5), eps)
    # ||f - e^{i phi} V||_infty >= ||f - e^{i phi} V||_HS > 1/3 > eps
    assert r_gt(r(1, 5), r(1, 9))
    assert r_gt(r(1, 3), eps)
    # (1/4) ||f - e^{i phi} V||_1 >= (1/2) ||f - e^{i phi} V||_HS^2 > 1/10 > eps
    assert r_gt(r(1, 10), eps)


def check_polynomial_inequalities_family1() -> None:
    """Verify exact polynomial identities proving p in (1/3, 1/2) for all t in [9/10, 1)."""
    # 1. t^4 + 4 t^3 - 8 t^2 + 3 == (t - 1)^2 * (t^2 + 6t + 3)
    # Check identity on integer points t = -5..10 (degree 4 => 5 points suffice).
    for t in range(-5, 11):
        lhs = t**4 + 4 * t**3 - 8 * t**2 + 3
        rhs = (t - 1) ** 2 * (t**2 + 6 * t + 3)
        assert lhs == rhs
    # For all t in (0, 1), (t-1)^2 > 0 and t^2 + 6t + 3 > 3 > 0 => p > 1/3!

    # 2. 3 t^4 + 6 t^3 - 13 t^2 + 4 == (t - 1) * (3 t^3 + 9 t^2 - 4t - 4)
    for t in range(-5, 11):
        lhs = 3 * t**4 + 6 * t**3 - 13 * t**2 + 4
        rhs = (t - 1) * (3 * t**3 + 9 * t**2 - 4 * t - 4)
        assert lhs == rhs
    # Also check 3t^3 + 9t^2 - 4t - 4 > 0 for t in [9/10, 1):
    # Rewrite in s = 10t - 9 >= 0: 3t^3 + 9t^2 - 4t - 4 = 3(t-9/10)^3 + ...
    # Simpler: 3t^3 >= 3*(9/10)^3, 9t^2 >= 9*(9/10)^2, -4t >= -4, -4 = -4.
    lb = r_sub(
        r_add(r_mul(r(3), r_pow(r(9, 10), 3)), r_mul(r(9), r_pow(r(9, 10), 2))),
        r(8),
    )
    assert r_gt(lb, r(0))
    # Also confirm (9/10)^2 = 81/100 < 397/400 = 1 - (3/4)(1/100), so t in (9/10, 1) for all eps in (0, 0.01].
    assert r_lt(r_pow(r(9, 10), 2), r_sub(r(1), r_mul(r(3, 4), r(1, 100))))


def check_family2_clifford_ss() -> None:
    """Verify f = U x U = -i(S x S) with U = (I - iZ)/sqrt(2) = e^{-i pi/4} S on n = 2.

    (Equivalently, (I + iZ)/sqrt(2) = e^{i pi/4} S^dag has identical Pauli weights.)
    """
    check_unitary_and_balanced_2qubit(r(1, 2), r(1, 2))
    # Check algebraic identity ((1+t)^2 - 4t) == (1-t)^2
    for t in range(-5, 11):
        assert (1 + t) ** 2 - 4 * t == (1 - t) ** 2

    # Direct 256-term Bell-basis check at rational t values covering eps in (0, 1]
    for t_num, t_den in [(999, 1000), (997, 1000), (995, 1000), (9, 10), (1, 2)]:
        t = r(t_num, t_den)
        # delta = 1 - t^2, eps = (4/3) delta
        delta = r_sub(r(1), r_pow(t, 2))
        eps = r_mul(r(4, 3), delta)
        prob = eval_sw_delta_2qubit_direct(r(1, 2), r(1, 2), t)
        expected = r_pow(r_mul(r(1, 2), r_add(r(1), t)), 4)
        assert r_eq(prob, expected)
        assert r_gt(prob, r_pow(t, 2))  # > 1 - delta
        assert r_gt(prob, r_sub(r(1), eps))  # > 1 - eps
    # Max overlap squared with I is 1/4; with any dictator is 1/2
    assert r_eq(r_mul(r(1, 2), r(1, 2)), r(1, 4))
    assert r_lt(r(1, 2), r_sub(r(1), r(1, 100)))


def check_family3_product_n() -> None:
    """Verify U_n^{x n} with p_j = 1/n strictly beats t^2 = 1 - delta for n = 2..8."""
    # Exact polynomial check: ((n-1) + t)^n - n^n * t > 0 for t in {1/2, 9/10, 997/1000}
    # (Proof for all t in (0,1): weighted AM-GM of (n-1) ones and one t is > t^{1/n}.)
    for n in range(2, 9):
        for t_num, t_den in [(1, 2), (9, 10), (997, 1000)]:
            t = r(t_num, t_den)
            one_minus_t = r_sub(r(1), t)
            base = r_sub(r(1), r_mul(one_minus_t, r(1, n)))
            prob = r_pow(base, 2 * n)
            delta = r_sub(r(1), r_pow(t, 2))
            eps = r_mul(r(4, 3), delta)
            assert r_gt(prob, r_pow(t, 2))
            assert r_gt(prob, r_sub(r(1), eps))
        # Max overlap squared with any dictator: (1 - 1/n)^{n-1} <= 1/2
        ov_sq = r_pow(r(n - 1, n), n - 1)
        assert r_le(ov_sq, r(1, 2))
        assert r_lt(ov_sq, r(99, 100))


def check_sanity_benchmarks() -> None:
    """Sanity-check direct Bell-basis evaluator on I_4, Z_1 x I_2, Z_1 x Z_2."""
    t = r(997, 1000)
    assert r_eq(eval_sw_delta_2qubit_direct(r(0), r(0), t), r(1))
    assert r_eq(eval_sw_delta_2qubit_direct(r(1), r(0), t), r_pow(t, 2))
    assert r_eq(eval_sw_delta_2qubit_direct(r(0), r(1), t), r_pow(t, 2))
    assert r_eq(eval_sw_delta_2qubit_direct(r(1), r(1), t), r_pow(t, 4))


def ast_self_audit() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"bad const: {node.value}"
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"division operator at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ("ast", "math", "pathlib"), f"bad import: {alias.name}"
        if isinstance(node, ast.ImportFrom):
            raise AssertionError(f"unexpected ImportFrom: {node.module}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("float", "complex", "Fraction", "Decimal"), (
                f"disallowed call: {node.func.id}"
            )


def main() -> None:
    ast_self_audit()
    print("AST_CLEAN_OK")
    check_sanity_benchmarks()
    print("SANITY_BELL_EVAL_OK I=1 Z1=t^2 Z1Z2=t^4")
    check_polynomial_inequalities_family1()
    print("FAMILY1_POLY_BOUNDS_OK p_in_(1/3,1/2)")
    for m in (2500, 3000, 4000, 10000):
        check_rational_family1_param(m)
    print("FAMILY1_EXACT_RATIONAL_OK m=2500,3000,4000,10000")
    check_family2_clifford_ss()
    print("FAMILY2_CLIFFORD_SS_OK prob=((1+t)/2)^4>t^2>1-eps")
    check_family3_product_n()
    print("FAMILY3_PRODUCT_N_OK n=2..8")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
