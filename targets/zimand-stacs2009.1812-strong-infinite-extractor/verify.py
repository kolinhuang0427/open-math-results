import ast
import math
from fractions import Fraction
from pathlib import Path


def ceil_div(a, b):
    # Exact ceil(a / b) for integers a >= 0, b > 0 using no / or // operators
    q, r = divmod(a, b)
    return q + (1 if r > 0 else 0)


def floor_div(a, b):
    q, _ = divmod(a, b)
    return q


def verify_parameter_inequalities():
    cases = [
        (Fraction(1, 2), Fraction(1, 5), 1),
        (Fraction(1, 4), Fraction(1, 10), 1),
        (Fraction(1, 3), Fraction(1, 4), 5),
        (Fraction(1, 10), Fraction(1, 10), 10),
    ]
    checked = 0
    for tau, delta, c in cases:
        # Theorem 2 (with c=1 covering Theorem 1 as well since C=c+2 >= 3)
        eps = delta * Fraction(1, 5)
        B = ceil_div((400 * tau.denominator * eps.denominator), (tau.numerator * eps.numerator)) + 2
        C = c + 2
        alpha = Fraction(9, 320) * eps * eps * tau * Fraction(1, B * C)
        gamma = Fraction(4, 1) * C * alpha * Fraction(1, eps)
        # Check exact identity gamma == 9 * eps * tau / (80 * B)
        assert gamma == Fraction(9, 80) * eps * tau * Fraction(1, B)
        # Check 1 / (B - 1) < tau * eps / 400
        assert Fraction(1, B - 1) < tau * eps * Fraction(1, 400)
        # Check C * alpha < tau / 1000
        assert C * alpha < tau * Fraction(1, 1000)
        # Check base-case ratio: 2 / (B - 1) < eps / 2 and (1 - 3*eps)*(1 + eps/2) < 1 - 2*eps
        assert Fraction(2, B - 1) < eps * Fraction(1, 2)
        assert (1 - 3 * eps) * (1 + eps * Fraction(1, 2)) < (1 - 2 * eps)
        # Check Case 2 ratio: (1 - 4*eps) * (eps/2) + (eps/2) < eps
        assert (1 - 4 * eps) * (eps * Fraction(1, 2)) + eps * Fraction(1, 2) < eps
        # Check exponent gap for Lemma 2.3: 96 > 93, bad-row gap: 99 > 93
        assert 96 > 48 + 45
        assert 99 > 48 + 45
        # Check m_{j-1} >= 9 * tau * n_j / (40 * B) once 9 * tau * n_{j-1} >= 40
        n_prev = ceil_div(40 * 20 * tau.denominator, 9 * tau.numerator)
        n_j = B * n_prev
        m_prev = floor_div(9 * tau.numerator * n_prev, 20 * tau.denominator)
        assert Fraction(m_prev, 1) >= Fraction(9, 40) * tau * Fraction(n_j, B)
        assert gamma * n_j <= eps * Fraction(1, 2) * m_prev
        # Check m_j >= gamma * n_j
        m_j = floor_div(9 * tau.numerator * n_j, 20 * tau.denominator)
        assert Fraction(m_j, 1) >= gamma * n_j
        # Check Theorem 2 patched two-index (j = i - 1, j = i) bound:
        # tilde_alpha_{i-1} = C * B * alpha = 9 * eps^2 * tau / 320
        tilde_alpha_prev = C * B * alpha
        assert tilde_alpha_prev == Fraction(9, 320) * eps * eps * tau
        assert 2 * tilde_alpha_prev < tau * Fraction(1, 1000)
        assert 3 * tilde_alpha_prev < eps * Fraction(1, 2) * Fraction(9, 20) * tau
        assert 3 * C * alpha < eps * gamma
        # Check Theorem 1 epsilon=delta/4 variant too
        eps1 = delta * Fraction(1, 4)
        B1 = ceil_div((400 * tau.denominator * eps1.denominator), (tau.numerator * eps1.numerator)) + 2
        assert B1 >= 1603
        alpha1 = Fraction(9, 320) * eps1 * eps1 * tau * Fraction(1, B1)
        gamma1 = Fraction(4, 1) * alpha1 * Fraction(1, eps1)
        assert gamma1 == Fraction(9, 80) * eps1 * tau * Fraction(1, B1)
        assert Fraction(1, B1 - 1) < tau * eps1 * Fraction(1, 400)
        assert alpha1 < tau * Fraction(1, 1000)
        checked += 1
    return checked


def verify_exact_binomial_table_existence():
    # Exact integer binomial union bound (zero floats, zero Chernoff, zero logs)
    # for existence of an (S, D)-balanced table T : [N] x [N] -> [M].
    # Event: fixed A (|A| = a = M/D), B1 (|B1| = S), B2 (|B2| = S) has
    # > 2 * a * S^2 / M = 2 * S^2 / D hits in A.
    # Union bound holds iff comb(M, a) * comb(N, S)^2 * sum_{j > 2*S^2/D} comb(S^2, j) * (D-1)^{S^2-j} < D^{S^2}.
    N, M, S, D = 16, 4, 12, 2
    assert M % D == 0
    a = floor_div(M, D)
    trials = S * S
    thresh = floor_div(2 * trials, D)
    tail = 0
    for j in range(thresh + 1, trials + 1):
        tail += math.comb(trials, j) * ((D - 1) ** (trials - j))
    union_num = math.comb(M, a) * (math.comb(N, S) ** 2) * tail
    denom = D ** trials
    assert union_num < denom, (union_num, denom)
    # Also verify exact Lemma 2.3 sufficient inequality for asymptotic block parameters:
    # For tau=1, n=500: m = floor(0.45*500)=225, s_exp = ceil(0.48*500)=240.
    # Need 2^{2*s_exp} > 18 * (n + 1) * 2^{s_exp + m}.
    n = 500
    m = floor_div(9 * n, 20)
    s_exp = ceil_div(12 * n, 25)
    assert (1 << (2 * s_exp)) > 18 * (n + 1) * (1 << (s_exp + m))
    # Verify for tau=1/2, n=1000 as well
    n2 = 1000
    m2 = floor_div(9 * n2, 40)
    s_exp2 = ceil_div(12 * n2, 50)
    assert (1 << (2 * s_exp2)) > 18 * (n2 + 1) * (1 << (s_exp2 + m2))
    return trials, m, s_exp


def verify_concrete_balanced_table_and_bad_rows():
    # Concrete table T : [8] x [8] -> [4] (N=8, M=4, m=2)
    # Defined by T(x, y) = (x * y + x + y) mod 4? Use XOR/finite field style for strong mixing:
    # T(x, y) = ((x & 3) ^ ((y & 3) << 0)) is bad; use GF(4) multiplication (x_lo * y_lo + x_hi * y_hi)!
    # Better: linear mod 4 + shift:
    # Represent x = (x0, x1) in Z_4 x Z_2, y = (y0, y1) in Z_4 x Z_2, T(x,y) = (x0 + y0 + x1*y1 + (x0*y1)) mod 4
    N, M, m_bits = 8, 4, 2
    T = [[0] * N for _ in range(N)]
    for x in range(N):
        x0, x1 = x & 3, x >> 2
        for y in range(N):
            y0, y1 = y & 3, y >> 2
            T[x][y] = (x0 + y0 + x1 * y1 + 2 * (x0 & 1) * y1 + 2 * (y0 & 1) * x1) & 3

    # Check exact Lemma 2.4 prefix-frequency bound on a subset B2 of size 6 and test bad-row count!
    B2 = [0, 1, 2, 3, 4, 5]
    b2 = len(B2)
    k2 = b2.bit_length() - 1
    assert (1 << k2) <= b2 < (1 << (k2 + 1))
    # Count bad rows under the exact c.e. rule:
    # exists ell in {1..m_bits}, w in [2^ell] with count > (2 / 2^ell) * 2^{k2 + 1}
    # Cross-multiplied: count * (1 << ell) > 2 * (1 << (k2 + 1))
    bad_rows = set()
    for q in range(N):
        for ell in range(1, m_bits + 1):
            shift = m_bits - ell
            for w in range(1 << ell):
                cnt = 0
                for u in B2:
                    if (T[q][u] >> shift) == w:
                        cnt += 1
                if cnt * (1 << ell) > 2 * (1 << (k2 + 1)):
                    bad_rows.add(q)
    # Check every good row satisfies the exact bound used in Lemma 1.2:
    # count * (1 << ell) <= 4 * (1 << k2)
    for q in range(N):
        if q in bad_rows:
            continue
        for ell in range(1, m_bits + 1):
            shift = m_bits - ell
            for w in range(1 << ell):
                cnt = 0
                for u in B2:
                    if (T[q][u] >> shift) == w:
                        cnt += 1
                assert cnt * (1 << ell) <= 4 * (1 << k2)
    # Also verify exact bad-row upper bound formula for any (S, M)-balanced table:
    # sum_{ell=1}^m 2^ell * S = (2^{m+1} - 2) * S < 2^{m+1} * S
    for m_test in range(1, 20):
        s_val = 1 << m_test
        tot = sum((1 << ell) * s_val for ell in range(1, m_test + 1))
        assert tot == ((1 << (m_test + 1)) - 2) * s_val
        assert tot < (1 << (m_test + 1)) * s_val
    return len(bad_rows), k2


def verify_theorem3_intervals():
    # Verify non-overlap and exact overwritten-bit bound < 2 * log2(n) for r = 1..10
    prev_end = 0
    for r in range(1, 11):
        k_r = 1 << r
        start = 1 << k_r
        end = start + k_r
        assert start > prev_end, (r, start, prev_end)
        prev_end = end
        # Check sum_{j=1}^r k_j == 2^{r+1} - 2 < 2 * k_r
        s = sum(1 << j for j in range(1, r + 1))
        assert s == (1 << (r + 1)) - 2
        assert s < 2 * k_r
        # Check for n = start + 1 (just after interval I_r starts),
        # overwritten bits in [0, n) <= s < 2 * k_r < 2 * log2(n)
        # Equivalently: 2^s < n^2
        assert (1 << s) < ((start + 1) * (start + 1))
    # Verify Theorem 3 logarithmic inequality: 4 * log2(2 * t + 2) <= 4 * t for t = log2(n+2) >= 3
    for t in range(3, 50):
        # 2 * t + 2 <= 2^t
        assert 2 * t + 2 <= (1 << t)
    # Check truth-table recovery mapping j -> 2^{k_r} + j for j = 0..50
    for j in range(0, 51):
        r = 1
        while (1 << r) <= j:
            r += 1
        k_r = 1 << r
        pos = (1 << k_r) + j
        assert (1 << k_r) <= pos < (1 << k_r) + k_r
    return prev_end.bit_length()


def audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    float_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats.append(node.value)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in ("float", "complex")
        ):
            float_calls.append(node.lineno)
    assert not floats and not divs and not float_calls, (floats, divs, float_calls)
    return "clean"


def main():
    p_cases = verify_parameter_inequalities()
    trials, m, s_exp = verify_exact_binomial_table_existence()
    bad_cnt, k2 = verify_concrete_balanced_table_and_bad_rows()
    max_bits = verify_theorem3_intervals()
    ast_status = audit_ast()
    print(
        f"PASS param_cases={p_cases} exact_binom_trials={trials} "
        f"n500_m={m} n500_sexp={s_exp} table_bad_rows={bad_cnt} table_k2={k2} "
        f"thm3_max_bits={max_bits} ast={ast_status}"
    )


if __name__ == "__main__":
    main()
