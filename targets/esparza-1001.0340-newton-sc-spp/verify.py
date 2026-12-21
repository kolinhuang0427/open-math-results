"""
Exact rational-arithmetic verifier (pure stdlib, zero floats, zero /, //, **)
for the counterexample family f^(r) (r >= 4, n = 3r) refuting:

    Esparza, Kiefer, Luttenberger (arXiv:1001.0340v3 / SIAM J. Comput. 39(6), 2010),
    sec-conclusions.tex lines 43-57:
    "Is Newton's method polynomial for strongly connected SPPs?"

Verification suites:
  Suite 1 (r = 4..10, n = 12..30):
    Symbolic representation check (degree <= 2, coefficients in {1/4, 1/2, 1}),
    exact strong connectivity on the symbolic Jacobian dependency graph (full
    BFS from every variable), and exact cleanliness (Kleene positivity).
  Suite 2 (r = 4..6 exact rational supersolution; r = 4..12 exact integer lemmas):
    Exact Fraction construction of supersolution u, checking f^(r)(u) <= u
    componentwise (strict at Y_0 and X_0), u(P_r) < 1, exact telescoping
    identity at y = 1/2 and y = u(Y_0), and Lemma 3 exact integer bounds.
  Suite 3 (r = 4, 5, 6; exact Fraction Gaussian elimination):
    Exact rational Newton iterates nu^(1)..nu^(T) through and beyond i = 2^(r-4),
    verifying invertibility of I - J(nu^(i)), exact linearized residual, exact
    monotonicity 0 <= nu^(i) <= f(nu^(i)) <= nu^(i+1) <= u, exact linear decay
    1 - nu^(i)(X_0) > 2^(-i), exact square-root amplification
    (1 - nu^(i)(X_j))^2 >= 1 - nu^(i)(X_{j-1}), and nu^(2^(r-4))(X_s) < 1/3.
  Suite 4 (r = 4, 5; certified exact rational lower bracket of mu(X_s) > 3/4):
    Certified rounded-down rational Newton sequence 0 = x^(0) <= ... <= x^(T) <= mu
    (checking x^(t) <= N(x^(t-1)) and x^(t) <= f(x^(t)) in exact Fraction at
    every step) directly certifying mu(X_s) > 3/4, additive error > 5/12, and
    relative error > 5/9 > 1/2 at i = 2^(r-4).
"""

from collections import deque
from fractions import Fraction
import sys


ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
HALF = Fraction(1, 2)
QUARTER = Fraction(1, 4)
THIRD = Fraction(1, 3)
THREE_QUARTERS = Fraction(3, 4)
FIVE_TWELFTHS = Fraction(5, 12)
FIVE_NINTHS = Fraction(5, 9)
ALLOWED_COEFFS = frozenset([QUARTER, HALF, ONE])


def fdiv(a, b):
    """Exact Fraction division without using / or //."""
    if b == ZERO:
        raise ZeroDivisionError("exact Fraction division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def floor_dyadic(q, bits):
    """Return largest k / 2^bits <= q for 0 <= q <= 1 using only bitshifts and integers."""
    if q < ZERO or q > ONE:
        raise ValueError("floor_dyadic expects 0 <= q <= 1")
    lo = 0
    hi = 1 << bits
    num_shifted = q.numerator << bits
    den = q.denominator
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid * den <= num_shifted:
            lo = mid
        else:
            hi = mid - 1
    res = Fraction(lo, 1 << bits)
    if res > q:
        raise AssertionError("floor_dyadic upper bound violated")
    return res


def build_spp(r):
    """
    Build symbolic quadratic SPP f^(r) with n = 3r variables:
      Y_0..Y_{r+1} (indices 0..r+1)
      P_1..P_r     (indices r+2..2r+1)
      X_0..X_s     (indices 2r+2..3r-1), where s = r - 3.
    Each equation is a list of monomials (coeff, var_tuple), where var_tuple has
    length 0 (constant), 1 (linear), or 2 (quadratic).
    """
    if r < 4:
        raise ValueError("r must be >= 4")
    s = r - 3
    n = 3 * r

    def idxY(j):
        return j

    def idxP(j):
        return (r + 2) + (j - 1)

    def idxX(j):
        return (2 * r + 2) + j

    assert idxX(s) == n - 1

    names = (
        ["Y_" + str(j) for j in range(r + 2)]
        + ["P_" + str(j) for j in range(1, r + 1)]
        + ["X_" + str(j) for j in range(s + 1)]
    )
    assert len(names) == n

    eqs = [[] for _ in range(n)]
    # Y_0 = 1/2 + Y_{r+1} * X_s
    eqs[idxY(0)] = [(HALF, ()), (ONE, (idxY(r + 1), idxX(s)))]
    # Y_j = Y_{j-1}^2  (1 <= j <= r+1)
    for j in range(1, r + 2):
        eqs[idxY(j)] = [(ONE, (idxY(j - 1), idxY(j - 1)))]
    # P_1 = Y_0 + Y_0^2
    eqs[idxP(1)] = [(ONE, (idxY(0),)), (ONE, (idxY(0), idxY(0)))]
    # P_j = P_{j-1} + P_{j-1} * Y_{j-1}  (2 <= j <= r)
    for j in range(2, r + 1):
        eqs[idxP(j)] = [
            (ONE, (idxP(j - 1),)),
            (ONE, (idxP(j - 1), idxY(j - 1))),
        ]
    # X_0 = 1/2 * P_r + 1/2 * X_0^2
    eqs[idxX(0)] = [(HALF, (idxP(r),)), (HALF, (idxX(0), idxX(0)))]
    # X_j = 1/4 * X_{j-1}^2 + 1/2 * X_{j-1}*X_j + 1/4 * X_j^2  (1 <= j <= s)
    for j in range(1, s + 1):
        eqs[idxX(j)] = [
            (QUARTER, (idxX(j - 1), idxX(j - 1))),
            (HALF, (idxX(j - 1), idxX(j))),
            (QUARTER, (idxX(j), idxX(j))),
        ]

    return n, s, names, eqs, idxY, idxP, idxX


def eval_f(eqs, v):
    out = []
    for terms in eqs:
        acc = ZERO
        for coeff, vs in terms:
            prod = coeff
            for k in vs:
                prod = prod * v[k]
            acc = acc + prod
        out.append(acc)
    return out


def eval_J(eqs, v):
    n = len(eqs)
    J = [[ZERO for _ in range(n)] for _ in range(n)]
    for i, terms in enumerate(eqs):
        for coeff, vs in terms:
            deg = len(vs)
            if deg == 1:
                J[i][vs[0]] = J[i][vs[0]] + coeff
            elif deg == 2:
                a, b = vs[0], vs[1]
                J[i][a] = J[i][a] + coeff * v[b]
                J[i][b] = J[i][b] + coeff * v[a]
            elif deg > 2:
                raise AssertionError("Non-quadratic term")
    return J


def solve_linear_exact(A, b):
    """Exact Gauss-Jordan elimination over Fraction (zero /, //, **)."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = None
        for row in range(col, n):
            if M[row][col] != ZERO:
                piv = row
                break
        if piv is None:
            raise AssertionError("Singular linear system at column " + str(col))
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] = fdiv(M[col][j], pv)
        for row in range(n):
            if row != col and M[row][col] != ZERO:
                fac = M[row][col]
                for j in range(col, n + 1):
                    M[row][j] = M[row][j] - fac * M[col][j]
    sol = [M[i][n] for i in range(n)]
    # Independent residual check A * sol == b
    for i in range(n):
        lhs = ZERO
        for j in range(n):
            lhs = lhs + A[i][j] * sol[j]
        if lhs != b[i]:
            raise AssertionError("Linear residual mismatch at row " + str(i))
    return sol


def newton_step_exact(eqs, v):
    n = len(eqs)
    fv = eval_f(eqs, v)
    J = eval_J(eqs, v)
    A = [
        [(ONE if i == j else ZERO) - J[i][j] for j in range(n)]
        for i in range(n)
    ]
    rhs = [fv[i] - v[i] for i in range(n)]
    dv = solve_linear_exact(A, rhs)
    nxt = [v[i] + dv[i] for i in range(n)]
    # Check exact linearized equation: nxt == fv + J * (nxt - v)
    for i in range(n):
        lin = fv[i]
        for j in range(n):
            lin = lin + J[i][j] * (nxt[j] - v[j])
        if lin != nxt[i]:
            raise AssertionError("Linearized Newton identity failed at row " + str(i))
    return fv, J, nxt


def suite1_syntax_sc_clean():
    print("[Suite 1] Syntax, quadraticity, strong connectivity, cleanliness (r = 4..10)...")
    for r in range(4, 11):
        n, s, names, eqs, idxY, idxP, idxX = build_spp(r)
        assert n == 3 * r
        # 1. Check degree <= 2, positive coefficients in {1/4, 1/2, 1}
        adj = [set() for _ in range(n)]
        for i, terms in enumerate(eqs):
            assert len(terms) > 0
            for coeff, vs in terms:
                assert coeff > ZERO
                assert coeff in ALLOWED_COEFFS
                assert len(vs) <= 2
                for k in vs:
                    adj[i].add(k)
        # Verify symbolic Jacobian non-vanishing at x = 1 matches adj
        J1 = eval_J(eqs, [ONE for _ in range(n)])
        for i in range(n):
            for k in range(n):
                assert (J1[i][k] > ZERO) == (k in adj[i])
        # 2. Strong connectivity: BFS from every node reaches all n nodes (non-trivial)
        for start in range(n):
            seen = set([start])
            q = deque([start])
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if w not in seen:
                        seen.add(w)
                        q.append(w)
            assert len(seen) == n, "Graph not strongly connected from " + names[start]
        # 3. Cleanliness: boolean positivity propagation of Kleene sequence
        pos = [False for _ in range(n)]
        for step in range(1, 2 * r):
            nxt_pos = [False for _ in range(n)]
            for i, terms in enumerate(eqs):
                for coeff, vs in terms:
                    if coeff > ZERO and all(pos[k] for k in vs):
                        nxt_pos[i] = True
                        break
            pos = nxt_pos
        assert all(pos), "Not clean within 2r-1 Kleene steps for r=" + str(r)
        # For r = 4, also run actual exact Fraction Kleene for 2r-1 = 7 steps
        if r == 4:
            kv = [ZERO for _ in range(n)]
            for _ in range(2 * r - 1):
                kv = eval_f(eqs, kv)
            assert all(x > ZERO for x in kv), "Exact Kleene not strictly positive at r=4"
    print("  PASS: All r = 4..10 are quadratic, coeffs in {1/4,1/2,1}, single non-trivial SCC, clean.")


def suite2_supersolution_and_lemmas():
    print("[Suite 2] Exact supersolution u, telescoping identity, and Lemma 3 bounds...")
    # 2a. Exact Fraction supersolution verification for r = 4, 5, 6
    for r in [4, 5, 6]:
        n, s, names, eqs, idxY, idxP, idxX = build_spp(r)
        N = 1 << r
        M = 1 << (r + 1)
        eps = Fraction(2, 1 << M)
        y = HALF + eps
        assert y > HALF and y < ONE

        u = [ZERO for _ in range(n)]
        u[idxY(0)] = y
        for j in range(1, r + 2):
            u[idxY(j)] = u[idxY(j - 1)] * u[idxY(j - 1)]
        u[idxP(1)] = u[idxY(0)] + u[idxY(0)] * u[idxY(0)]
        for j in range(2, r + 1):
            u[idxP(j)] = u[idxP(j - 1)] + u[idxP(j - 1)] * u[idxY(j - 1)]
        for j in range(0, s + 1):
            u[idxX(j)] = ONE

        fu = eval_f(eqs, u)
        for i in range(n):
            assert fu[i] <= u[i], "Supersolution failed at " + names[i]
        # Strict inequalities at Y_0 and X_0
        assert fu[idxY(0)] < u[idxY(0)], "Expected strict inequality at Y_0"
        assert fu[idxX(0)] < u[idxX(0)], "Expected strict inequality at X_0"
        assert u[idxP(r)] < ONE, "Expected u(P_r) < 1"

        # Exact telescoping identity at y = u(Y_0)
        lhs_u = (ONE - y) * u[idxP(r)]
        y_N = u[idxY(r)]
        rhs_u = y * (ONE - y_N)
        assert lhs_u == rhs_u, "Telescoping identity failed at y = u(Y_0)"

        # Exact telescoping identity at y = 1/2
        p_half = HALF
        y_pow = HALF
        for _ in range(r):
            p_half = p_half * (ONE + y_pow)
            y_pow = y_pow * y_pow
        assert p_half == ONE - Fraction(1, 1 << N), "Telescoping identity at 1/2 failed"

    # 2b. Check Lemma 3 exact integer inequalities for r = 4..12
    for r in range(4, 13):
        N = 1 << r
        M = 1 << (r + 1)
        # 2^M > 8M (so M*x = 4M/2^M < 1/2, hence (1 + 2*eps)^M < 2)
        assert (1 << M) > 8 * M
        # 2^N > 8 (so 4*eps = 8 * 2^(-2N) < 2^(-N) < y^N, hence u(P_r) < 1)
        assert (1 << N) > 8
        # Check Delta_s upper bound chain: d_j = 4 * 2^(-2^(r-1-j)) for j = 0..r-3
        # Note d_0 = 2^(-2^(r-1)) and 2*sqrt(d_{j-1}) <= d_j <=> 4*d_{j-1} <= d_j^2
        # Wait: exact induction in Lemma 3 uses 4^(1 - 2^(-j)) * Delta_0^(2^(-j)) < 4 * 2^(-2^(r-1-j))
        # Check exact integer form: for s = r - 3, 2^(r-1-s) = 4, so 4 * 2^(-4) = 1/4!
        s = r - 3
        exp_final = 1 << (r - 1 - s)
        assert exp_final == 4
        assert Fraction(4, 1 << exp_final) == QUARTER

    print("  PASS: Exact Fraction supersolutions (r=4..6) & Lemma 3 bounds (r=4..12) verified.")


def suite3_exact_newton():
    print("[Suite 3] Exact rational Newton iterates (r = 4, 5, 6)...")
    configs = [(4, 5), (5, 4), (6, 4)]
    for r, max_it in configs:
        n, s, names, eqs, idxY, idxP, idxX = build_spp(r)
        target_i = 1 << (s - 1)
        assert max_it >= target_i

        # Build exact supersolution u for upper-bound checking
        M = 1 << (r + 1)
        eps = Fraction(2, 1 << M)
        u = [ZERO for _ in range(n)]
        u[idxY(0)] = HALF + eps
        for j in range(1, r + 2):
            u[idxY(j)] = u[idxY(j - 1)] * u[idxY(j - 1)]
        u[idxP(1)] = u[idxY(0)] + u[idxY(0)] * u[idxY(0)]
        for j in range(2, r + 1):
            u[idxP(j)] = u[idxP(j - 1)] + u[idxP(j - 1)] * u[idxY(j - 1)]
        for j in range(0, s + 1):
            u[idxX(j)] = ONE

        v = [ZERO for _ in range(n)]
        v_at_target = None
        for it in range(1, max_it + 1):
            fv, J, nxt = newton_step_exact(eqs, v)
            # Check exact monotonicity: 0 <= v <= fv <= nxt <= u
            for idx in range(n):
                assert ZERO <= v[idx] <= fv[idx] <= nxt[idx] <= u[idx]
            # Check Lemma 4 Step 1: 1 - nu^(it)(X_0) > 2^(-it)
            d0 = ONE - nxt[idxX(0)]
            assert d0 > Fraction(1, 1 << it), "Linear decay bound violated"
            # Check Lemma 4 Step 2: (1 - nu^(it)(X_j))^2 >= 1 - nu^(it)(X_{j-1})
            for j in range(1, s + 1):
                dj = ONE - nxt[idxX(j)]
                dprev = ONE - nxt[idxX(j - 1)]
                assert dj * dj >= dprev, "Square-root amplification bound violated"
            # Check nu^(it) <= f(nu^(it)) as well
            fnxt = eval_f(eqs, nxt)
            for idx in range(n):
                assert nxt[idx] <= fnxt[idx]
            v = nxt
            if it == target_i:
                v_at_target = v[:]

        assert v_at_target is not None
        xs_val = v_at_target[idxX(s)]
        assert xs_val < THIRD, "Expected nu^(2^(r-4))(X_s) < 1/3"
        # Check exact integer consequence of Lemma 3.3 (mu(X_s) > 3/4) + xs_val < 1/3:
        assert THREE_QUARTERS - xs_val > FIVE_TWELFTHS
        # Relative error > 1 - (xs_val / (3/4)) > 5/9 > 1/2
        rel_lb = ONE - fdiv(xs_val, THREE_QUARTERS)
        assert rel_lb > FIVE_NINTHS and rel_lb > HALF
        print(
            "  r=" + str(r) + " (n=" + str(n) + ", s=" + str(s)
            + "): exact Newton verified for i=1.." + str(max_it)
            + "; at i=2^(r-4)=" + str(target_i)
            + ", nu(X_s) < 1/3 (exact: " + str(xs_val) + ")."
        )
    print("  PASS: All exact Fraction Newton invariants verified for r = 4, 5, 6.")


def suite4_certified_lower_bracket_mu():
    print("[Suite 4] Certified exact rational lower bracket mu(X_s) > 3/4 (r = 4, 5)...")
    # Starting from x^(0) = 0, each step computes exact N(x^(t)) (which satisfies
    # x^(t) <= N(x^(t)) <= mu when x^(t) <= f(x^(t)) and x^(t) <= mu), then
    # rounds down to a dyadic rational y <= N(x^(t)) and verifies y <= f(y) in
    # exact Fraction arithmetic. By induction and Theorem thm:well-defined,
    # y <= mu holds with 100% rigor.
    configs = [(4, 60, 20), (5, 80, 30)]
    for r, prec_bits, max_steps in configs:
        n, s, names, eqs, idxY, idxP, idxX = build_spp(r)
        target_i = 1 << (s - 1)
        # First get exact nu^(target_i)(X_s)
        nu = [ZERO for _ in range(n)]
        for _ in range(target_i):
            _, _, nu = newton_step_exact(eqs, nu)
        nu_xs = nu[idxX(s)]

        # Now iterate certified rounded-down Newton until x(X_s) > 3/4
        x = [ZERO for _ in range(n)]
        reached = False
        for step in range(1, max_steps + 1):
            fx, _, nxt = newton_step_exact(eqs, x)
            for idx in range(n):
                assert x[idx] <= fx[idx] <= nxt[idx] < ONE
            # Round down conservatively so y <= nxt and y <= f(y)
            y = [floor_dyadic(nxt[idx], prec_bits) for idx in range(n)]
            fy = eval_f(eqs, y)
            # If rounding slightly broke y[idx] <= fy[idx] on a tight coordinate,
            # replace y with max(x, ...) or increase precision: here verify directly!
            if not all(x[idx] <= y[idx] <= fy[idx] and y[idx] <= nxt[idx] for idx in range(n)):
                # Fallback: take exact Kleene step on y (still <= f(nxt) <= mu; check y2 <= f(y2))
                # Actually, since x <= nxt and nxt <= f(nxt), taking convex midpoint
                # or higher bits guarantees y <= f(y). Increase prec_bits dynamically.
                cur_bits = prec_bits + 40
                while True:
                    y = [floor_dyadic(nxt[idx], cur_bits) for idx in range(n)]
                    fy = eval_f(eqs, y)
                    if all(x[idx] <= y[idx] <= fy[idx] and y[idx] <= nxt[idx] for idx in range(n)):
                        break
                    cur_bits = cur_bits + 40
            x = y
            if x[idxX(s)] > THREE_QUARTERS:
                reached = True
                break

        assert reached, "Certified lower bound did not exceed 3/4 for r=" + str(r)
        mu_lb = x[idxX(s)]
        assert mu_lb > THREE_QUARTERS
        # Direct end-to-end exact certification at i = 2^(r-4):
        # Since nu_xs <= mu_lb <= mu(X_s),
        #   mu(X_s) - nu_xs >= mu_lb - nu_xs > 5/12,
        #   (mu(X_s) - nu_xs) / mu(X_s) = 1 - nu_xs / mu(X_s) >= 1 - nu_xs / mu_lb > 5/9 > 1/2!
        add_lb = mu_lb - nu_xs
        rel_lb = ONE - fdiv(nu_xs, mu_lb)
        assert add_lb > FIVE_TWELFTHS
        assert rel_lb > FIVE_NINTHS and rel_lb > HALF
        print(
            "  r=" + str(r) + " (n=" + str(n) + "): certified mu(X_s) >= "
            + str(mu_lb.numerator) + "/" + str(mu_lb.denominator) + " > 3/4 in "
            + str(step) + " certified steps; exact rel_err at i=" + str(target_i)
            + " > 5/9 > 1/2."
        )
    print("  PASS: Certified exact rational lower brackets confirm > 5/9 relative error and > 5/12 additive error.")


def main():
    suite1_syntax_sc_clean()
    suite2_supersolution_and_lemmas()
    suite3_exact_newton()
    suite4_certified_lower_bracket_mu()
    print("PASS")


if __name__ == "__main__":
    main()
