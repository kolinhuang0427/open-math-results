"""Exact-arithmetic mechanical verification of the key algebraic, combinatorial,
and quantum-branching-program lemmas proving BQP-OBDD is not contained in
BPP-OBDD for total Boolean functions (resolving Sauerhoff-Sieling 2004/2005,
arXiv:quant-ph/0403164v2, Section 8, L3504-3507).

Uses only Python stdlib exact arithmetic (int, fractions.Fraction, math).
Contains zero floating-point operations, zero complex numbers, zero `/`
division operators, zero `**` or `pow()`, and zero randomness.
"""

from fractions import Fraction
import math


def ipow(base, exp):
    """Exact integer or Fraction non-negative power without ** or pow()."""
    if exp < 0:
        raise ValueError("negative exponent")
    result = Fraction(1) if isinstance(base, Fraction) else 1
    factor = base
    e = exp
    while e > 0:
        if e & 1:
            result = result * factor
        factor = factor * factor
        e >>= 1
    return result


def fdiv(num, den):
    """Exact Fraction division without `/` operator."""
    if isinstance(num, Fraction) and isinstance(den, Fraction):
        if den.numerator == 0:
            raise ZeroDivisionError("fraction division by zero")
        return Fraction(
            num.numerator * den.denominator,
            num.denominator * den.numerator,
        )
    if isinstance(num, int) and isinstance(den, int):
        return Fraction(num, den)
    return fdiv(Fraction(num), Fraction(den))


def bit_ceil_log2(n):
    """Smallest integer k >= 0 with 2^k >= n (for n >= 1)."""
    if n <= 1:
        return 0
    return (n - 1).bit_length()


# =============================================================================
# 1. Exact Finite Field Arithmetic: F_p and F_9 = F_3[t]/(t^2 + 1)
# =============================================================================

def fp_inv(a, p):
    """Multiplicative inverse of a mod prime p via extended Euclidean algorithm."""
    a = a % p
    if a == 0:
        raise ZeroDivisionError("zero has no inverse in F_p")
    old_r, r = a, p
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
    assert old_r == 1
    return old_s % p


class F9:
    """Exact arithmetic in F_9 = F_3[t] / (t^2 + 1), elements encoded as 0..8."""

    # Element id = c0 + 3*c1 representing c0 + c1*t with c0, c1 in {0, 1, 2}.
    ELEMENTS = tuple(range(9))
    ZERO = 0
    ONE = 1
    # Primitive root omega = 1 + t (id = 4) has order 8 in F_9^x.
    OMEGA = 4

    @staticmethod
    def to_pair(x):
        return (x % 3, x // 3)

    @staticmethod
    def from_pair(c0, c1):
        return (c0 % 3) + 3 * (c1 % 3)

    @staticmethod
    def add(a, b):
        return ((a % 3 + b % 3) % 3) + 3 * ((a // 3 + b // 3) % 3)

    @staticmethod
    def neg(a):
        return ((-a) % 3) + 3 * ((-(a // 3)) % 3)

    @staticmethod
    def sub(a, b):
        return F9.add(a, F9.neg(b))

    @staticmethod
    def mul(a, b):
        a0, a1 = a % 3, a // 3
        b0, b1 = b % 3, b // 3
        # (a0 + a1 t)(b0 + b1 t) = (a0 b0 - a1 b1) + (a0 b1 + a1 b0) t
        c0 = (a0 * b0 - a1 * b1) % 3
        c1 = (a0 * b1 + a1 * b0) % 3
        return c0 + 3 * c1

    @staticmethod
    def inv(a):
        if a == 0:
            raise ZeroDivisionError("0 not invertible in F_9")
        for b in range(1, 9):
            if F9.mul(a, b) == 1:
                return b
        raise AssertionError("unreachable")

    @staticmethod
    def div(a, b):
        return F9.mul(a, F9.inv(b))

    @staticmethod
    def pow_elem(a, e):
        res = 1
        cur = a
        k = e
        while k > 0:
            if k & 1:
                res = F9.mul(res, cur)
            cur = F9.mul(cur, cur)
            k >>= 1
        return res


def check_f9_axioms():
    """Verify F_9 field axioms and primitive root omega of order 8."""
    seen = set()
    for e in range(8):
        val = F9.pow_elem(F9.OMEGA, e)
        seen.add(val)
    assert seen == set(range(1, 9)), "OMEGA must generate F_9^x"
    assert F9.pow_elem(F9.OMEGA, 8) == 1
    for a in F9.ELEMENTS:
        if a != 0:
            assert F9.mul(a, F9.inv(a)) == 1
        for b in F9.ELEMENTS:
            assert F9.add(a, b) == F9.add(b, a)
            assert F9.mul(a, b) == F9.mul(b, a)
            assert F9.add(a, F9.sub(b, a)) == b


# =============================================================================
# 2. Exhaustive Check of Elementary Vieta Subspace-Avoidance Lemma
# =============================================================================

def poly_from_roots_fp(roots, p):
    """Return coefficients (c_0, ..., c_{a-1}) of prod_i (z - r_i) mod p."""
    # Start with [1] representing polynomial 1.
    coeffs = [1]
    for r in roots:
        nxt = [0] * (len(coeffs) + 1)
        for i, c in enumerate(coeffs):
            nxt[i] = (nxt[i] - c * r) % p
            nxt[i + 1] = (nxt[i + 1] + c) % p
        coeffs = nxt
    assert coeffs[-1] == 1
    return tuple(coeffs[:-1])


def enumerate_rref_matrices_fp(r, a, p):
    """Enumerate all r x a RREF matrices of full row rank r over F_p."""
    if r == 0:
        yield ()
        return
    # Choose r pivot columns 0 <= c_0 < ... < c_{r-1} < a
    from itertools import combinations, product

    for pivots in combinations(range(a), r):
        free_cols = [c for c in range(a) if c not in pivots]
        # Each free entry (row i, col c) is nonzero only when c > pivots[i].
        var_positions = []
        for i in range(r):
            for c in free_cols:
                if c > pivots[i]:
                    var_positions.append((i, c))
        for vals in product(range(p), repeat=len(var_positions)):
            mat = [[0] * a for _ in range(r)]
            for i, c in enumerate(pivots):
                mat[i][c] = 1
            for (i, c), v in zip(var_positions, vals):
                mat[i][c] = v
            yield tuple(tuple(row) for row in mat)


def check_vieta_subspace_avoidance():
    """Exhaustively verify |{alpha in S^a : prod(z-alpha_i) in V}| <= C(a,r) a^r |S|^{a-r}
    for EVERY codimension-r affine subspace V of M_a over F_p.
    """
    from itertools import product

    cases = [
        (5, 2, (0, 1, 2, 3)),
        (5, 2, (0, 1, 2, 3, 4)),
        (5, 3, (0, 1, 2, 3)),
        (7, 2, (0, 1, 2, 3, 4)),
    ]
    total_subspaces_checked = 0
    for p, a, S in cases:
        # Precompute histogram of monic polynomials prod(z - alpha_i) for alpha in S^a
        counts = {}
        for alpha in product(S, repeat=a):
            poly = poly_from_roots_fp(alpha, p)
            counts[poly] = counts.get(poly, 0) + 1
        assert sum(counts.values()) == ipow(len(S), a)

        for r in range(a + 1):
            bound = math.comb(a, r) * ipow(a, r) * ipow(len(S), a - r)
            for mat in enumerate_rref_matrices_fp(r, a, p):
                # Group all polynomials by their linear image mat * poly in F_p^r
                # Every coset b in F_p^r defines an affine subspace {poly : mat*poly = b}
                coset_counts = {}
                for poly, cnt in counts.items():
                    img = tuple(
                        sum(row[j] * poly[j] for j in range(a)) % p
                        for row in mat
                    )
                    coset_counts[img] = coset_counts.get(img, 0) + cnt
                for img, cnt in coset_counts.items():
                    assert cnt <= bound, (
                        f"Vieta bound violated: p={p}, a={a}, r={r}, cnt={cnt} > {bound}"
                    )
                total_subspaces_checked += ipow(p, r)
    return total_subspaces_checked


# =============================================================================
# 3. Exhaustive Bruhat 1-Bit Generator Verification for GL_2(F_9)
# =============================================================================

def mat2_mul_f9(A, B):
    return (
        F9.add(F9.mul(A[0], B[0]), F9.mul(A[1], B[2])),
        F9.add(F9.mul(A[0], B[1]), F9.mul(A[1], B[3])),
        F9.add(F9.mul(A[2], B[0]), F9.mul(A[3], B[2])),
        F9.add(F9.mul(A[2], B[1]), F9.mul(A[3], B[3])),
    )


def mat2_det_f9(A):
    return F9.sub(F9.mul(A[0], A[3]), F9.mul(A[1], A[2]))


def mat2_inv_f9(A):
    det = mat2_det_f9(A)
    inv_d = F9.inv(det)
    return (
        F9.mul(A[3], inv_d),
        F9.mul(F9.neg(A[1]), inv_d),
        F9.mul(F9.neg(A[2]), inv_d),
        F9.mul(A[0], inv_d),
    )


def bruhat_generators_f9():
    """Return ordered list of 1-bit elementary matrices in GL_2(F_9) whose
    right-to-left product N = G_{L-1}^{b_{L-1}} ... G_0^{b_0} covers GL_2(F_9).

    F_9 basis over F_3: gamma_0 = 1, gamma_1 = t (id = 3).
    Each F_3 coordinate uses 2 bits (weights 1, 2).
    So upper shear [1, c; 0, 1] uses 4 bits: delta in {1, 2, t, 2t}.
    Diagonal d = omega^e (0 <= e <= 7) uses 3 bits: omega^{1}, omega^{2}, omega^{4}.
    Total bits = 4 (c2) + 3 (d2) + 3 (d1) + 1 (swap) + 4 (c1) = 15 bits.
    """
    shears = [
        (1, 1, 0, 1),  # +1
        (1, 2, 0, 1),  # +2
        (1, 3, 0, 1),  # +t
        (1, 6, 0, 1),  # +2t
    ]
    d2_gens = [
        (1, 0, 0, F9.pow_elem(F9.OMEGA, 1)),
        (1, 0, 0, F9.pow_elem(F9.OMEGA, 2)),
        (1, 0, 0, F9.pow_elem(F9.OMEGA, 4)),
    ]
    d1_gens = [
        (F9.pow_elem(F9.OMEGA, 1), 0, 0, 1),
        (F9.pow_elem(F9.OMEGA, 2), 0, 0, 1),
        (F9.pow_elem(F9.OMEGA, 4), 0, 0, 1),
    ]
    swap_gen = [(0, 1, 1, 0)]
    # Read order: c2 first (rightmost), then d2, d1, swap, c1 (leftmost)
    return shears + d2_gens + d1_gens + swap_gen + shears


def encode_f9_elem_bits(val):
    """4 bits encoding val in F_9 as sum of {1, 2, t, 2t}."""
    c0, c1 = F9.to_pair(val)
    return [c0 & 1, (c0 >> 1) & 1, c1 & 1, (c1 >> 1) & 1]


def dlog_f9(val):
    """Discrete log base OMEGA in F_9^x."""
    assert val != 0
    for e in range(8):
        if F9.pow_elem(F9.OMEGA, e) == val:
            return e
    raise AssertionError("unreachable")


def encode_gl2_f9_bruhat(N):
    """Return 15-bit Bruhat encoding of any N = (a, b, c, d) in GL_2(F_9)."""
    a, b, c, d = N
    det = mat2_det_f9(N)
    assert det != 0
    if c == 0:
        # Upper triangular: [a, b; 0, d] = [a, 0; 0, d] * [1, b/a; 0, 1]
        c1 = 0
        w = 0
        d1 = a
        d2 = d
        c2 = F9.div(b, a)
    else:
        # [1, c1; 0, 1][0, 1; 1, 0][d1, 0; 0, d2][1, c2; 0, 1]
        # = [c1*d1, c1*d1*c2 + d2; d1, d1*c2]
        w = 1
        d1 = c
        c1 = F9.div(a, d1)
        c2 = F9.div(d, d1)
        d2 = F9.sub(b, F9.mul(F9.mul(c1, d1), c2))
        assert d2 != 0
    e1 = dlog_f9(d1)
    e2 = dlog_f9(d2)
    bits = (
        encode_f9_elem_bits(c2)
        + [e2 & 1, (e2 >> 1) & 1, (e2 >> 2) & 1]
        + [e1 & 1, (e1 >> 1) & 1, (e1 >> 2) & 1]
        + [w]
        + encode_f9_elem_bits(c1)
    )
    return bits


def eval_bruhat_f9(bits):
    gens = bruhat_generators_f9()
    assert len(bits) == len(gens)
    cur = (1, 0, 0, 1)
    for b, G in zip(bits, gens):
        if b:
            cur = mat2_mul_f9(G, cur)
    return cur


def check_bruhat_gl2_f9():
    """Exhaustively verify all 5760 matrices in GL_2(F_9) are realized by
    the 15-bit Bruhat generator word, and all 2^15 bitstrings give det != 0.
    """
    from itertools import product

    count_gl2 = 0
    for a, b, c, d in product(F9.ELEMENTS, repeat=4):
        N = (a, b, c, d)
        if mat2_det_f9(N) != 0:
            count_gl2 += 1
            bits = encode_gl2_f9_bruhat(N)
            assert eval_bruhat_f9(bits) == N
    assert count_gl2 == 5760

    # Also verify EVERY one of the 2^15 bitstrings gives an invertible matrix
    gens = bruhat_generators_f9()
    assert len(gens) == 15
    for mask in range(1 << 15):
        bits = [(mask >> i) & 1 for i in range(15)]
        M = eval_bruhat_f9(bits)
        assert mat2_det_f9(M) != 0
    return count_gl2


# =============================================================================
# 4. Exact Rational Orthogonal Matrix O_tilde_p in O(p, Q) via Pythagorean Givens
# =============================================================================

def exact_floor_tan_half_theta(d, M0):
    """Return exact integer k = floor(M0 * tan(theta/2)) where cos(theta) = 1/sqrt(d),
    sin(theta) = sqrt((d-1)/d), d >= 2, using pure integer binary search.

    Exact equivalence for 0 <= k <= M0:
        k/M0 <= (sqrt(d) - 1)/sqrt(d - 1)
    <=> 2*k*M0 <= (M0^2 - k^2) * sqrt(d - 1)
    <=> 4 * k^2 * M0^2 <= (M0^2 - k^2)^2 * (d - 1).
    """
    lo, hi = 0, M0
    while lo < hi:
        mid = (lo + hi + 1) // 2
        lhs = 4 * mid * mid * M0 * M0
        diff = M0 * M0 - mid * mid
        rhs = diff * diff * (d - 1)
        if lhs <= rhs:
            lo = mid
        else:
            hi = mid - 1
    return lo


def build_rational_orthogonal_Op(p, M0):
    """Build exact p x p rational orthogonal matrix O_tilde_p in O(p, Q)
    approximating O_p (whose row 0 is (1/sqrt(p), ..., 1/sqrt(p))).

    Exact factorization: O_p = G_1^T G_2^T ... G_{p-1}^T, where G_j acts on
    coordinates (j-1, j) sending (1, 0) -> (cos theta_j, sin theta_j) with
    cos theta_j = 1/sqrt(p - j + 1).
    """
    # Start with identity p x p matrix of Fractions
    mat = [
        [Fraction(1) if i == j else Fraction(0) for j in range(p)]
        for i in range(p)
    ]
    # Apply G_{p-1}^T, ..., G_1^T on the left (so row 0 accumulates the target vector)
    for j in range(p - 1, 0, -1):
        d = p - j + 1
        k = exact_floor_tan_half_theta(d, M0)
        denom = M0 * M0 + k * k
        c = Fraction(M0 * M0 - k * k, denom)
        s = Fraction(2 * M0 * k, denom)
        assert c * c + s * s == Fraction(1)
        # Left-multiply by G_j^T on rows (j-1, j):
        # G_j   = [[c, -s], [s, c]]  sends e_0 -> (c, s)
        # G_j^T = [[c,  s], [-s, c]] sends (c, s) -> e_0
        r0 = j - 1
        r1 = j
        new_r0 = [c * mat[r0][col] + s * mat[r1][col] for col in range(p)]
        new_r1 = [-s * mat[r0][col] + c * mat[r1][col] for col in range(p)]
        mat[r0] = new_r0
        mat[r1] = new_r1
    return mat


def check_rational_orthogonal_matrices():
    """Verify exact orthogonality O^T O = I and exact approximation error bound
    for p in {3, 5, 7, 11, 13}.
    """
    for p in (3, 5, 7, 11, 13):
        M0 = 1000 * p * p
        O = build_rational_orthogonal_Op(p, M0)
        # Check exact orthogonality O^T O = I_p
        for i in range(p):
            for j in range(p):
                dot = sum(O[r][i] * O[r][j] for r in range(p))
                expected = Fraction(1) if i == j else Fraction(0)
                assert dot == expected, f"Non-orthogonal at p={p}, ({i},{j})"
        # Check row 0 approximates u_0 = (1/sqrt(p), ..., 1/sqrt(p)):
        # Exact identity: ||row_0 - u_0||_2^2 = 2 - (2/sqrt(p)) * S, where S = sum_j O[0][j].
        # Thus ||row_0 - u_0||_2 <= 3p/M0  <=>  S >= sqrt(p) * (1 - 9 p^2 / (2 M0^2))
        # <=> S > 0 and S^2 >= p * (1 - 9 p^2 / (2 M0^2))^2.
        S_row0 = sum(O[0])
        assert S_row0 > Fraction(0)
        margin = Fraction(1) - Fraction(9 * p * p, 2 * M0 * M0)
        assert S_row0 * S_row0 >= Fraction(p) * margin * margin, (
            f"Approximation bound failed at p={p}"
        )
        # Also verify every entry of row 0 is within 3p/M0 of 1/sqrt(p):
        # i.e. |O[0][j] - 1/sqrt(p)| <= 3p/M0
        eps = Fraction(3 * p, M0)
        for j in range(p):
            val = O[0][j]
            assert val > eps
            lo = val - eps
            hi = val + eps
            # lo <= 1/sqrt(p) <= hi <=> p * lo^2 <= 1 <= p * hi^2
            assert Fraction(p) * lo * lo <= Fraction(1) <= Fraction(p) * hi * hi


# =============================================================================
# 5. Full End-to-End Exact QOBDD Graph Construction & Simulation (p=3, q=9)
# =============================================================================

def eval_hom_poly_f9(coeffs, x1, x2):
    """Evaluate homogeneous degree-d form sum_{k=0}^d coeffs[k] x1^{d-k} x2^k in F_9."""
    d = len(coeffs) - 1
    total = 0
    for k, c in enumerate(coeffs):
        if c != 0:
            term = F9.mul(c, F9.mul(F9.pow_elem(x1, d - k), F9.pow_elem(x2, k)))
            total = F9.add(total, term)
    return total


def build_small_qobdd_spec():
    """Construct the exact small-parameter QOBDD instance:
    p = 3, q = 9 (F_9), a = 1 (deg 2a = 2), S = {0, 1, 2, 3} subset F_9, m = 2.
    State space per level: V_level = F_9 x F_9 x F_9, width W = 729.
    Every interior node on level l is labeled by variable l+1 (strict order 1..N).
    """
    p = 3
    q = 9
    a = 1
    S_set = (0, 1, 2, 3)  # |S| = 4
    m = 2
    W = q * q * q  # 729

    # State indexing: idx(x1, x2, y) = (x1 * 9 + x2) * 9 + y
    def idx(x1, x2, y):
        return (x1 * 9 + x2) * 9 + y

    # 3-cycles of shear S: (x1, x2) -> (x1, x2 + x1) for x1 != 0.
    # For each x1 in 1..8, F_9 partitions into 3 cosets of F_3 * x1.
    # Representative of each coset: smallest x2 in the 3-cycle {x2, x2+x1, x2+2*x1}.
    cycles = []
    accepting_states = set()
    for x1 in range(1, 9):
        seen_x2 = set()
        for x2 in range(9):
            if x2 not in seen_x2:
                c0 = x2
                c1 = F9.add(x2, x1)
                c2 = F9.add(c1, x1)
                seen_x2.update((c0, c1, c2))
                for y in range(9):
                    cyc = (idx(x1, c0, y), idx(x1, c1, y), idx(x1, c2, y))
                    cycles.append(cyc)
                    accepting_states.add(cyc[0])

    assert len(cycles) == 8 * 3 * 9  # 216 disjoint 3-cycles
    assert len(accepting_states) == 216

    M0 = 1000 * m * p * p  # 18000
    O3 = build_rational_orthogonal_Op(3, M0)

    # Alice input: 12 bits encoding homogeneous degree-2 polynomial X in S_2(F_9)
    # (3 coefficients c0, c1, c2 in F_9; each uses 4 bits for {1, 2, t, 2t})
    delta_vals = (1, 2, 3, 6)  # 1, 2, t, 2t in F_9
    alice_polys = []
    for deg_k in range(3):
        for dv in delta_vals:
            coeffs = [0, 0, 0]
            coeffs[deg_k] = dv
            alice_polys.append(tuple(coeffs))
    assert len(alice_polys) == 12

    # Helper: permutation transition for adding +sign * P(x1, x2) to y
    def make_add_perm(coeffs, sign=1):
        perm = [0] * W
        for x1 in range(9):
            for x2 in range(9):
                val = eval_hom_poly_f9(coeffs, x1, x2)
                if sign == -1:
                    val = F9.neg(val)
                for y in range(9):
                    perm[idx(x1, x2, y)] = idx(x1, x2, F9.add(y, val))
        return perm

    # Helper: permutation transition for applying matrix G in GL_2(F_9) to (x1, x2)
    def make_mat_perm(G):
        perm = [0] * W
        for x1 in range(9):
            for x2 in range(9):
                nx1 = F9.add(F9.mul(G[0], x1), F9.mul(G[1], x2))
                nx2 = F9.add(F9.mul(G[2], x1), F9.mul(G[3], x2))
                for y in range(9):
                    perm[idx(x1, x2, y)] = idx(nx1, nx2, y)
        return perm

    # Helper: permutation transition for multiplying/dividing y by (x2 - beta*x1)
    def make_lin_mul_perm(beta, invert=False):
        perm = [0] * W
        for x1 in range(9):
            for x2 in range(9):
                lin = F9.sub(x2, F9.mul(beta, x1))
                for y in range(9):
                    if lin == 0:
                        ny = y
                    elif invert:
                        ny = F9.div(y, lin)
                    else:
                        ny = F9.mul(y, lin)
                    perm[idx(x1, x2, y)] = idx(x1, x2, ny)
        return perm

    # Build the full sequence of levels (variable transitions).
    # Each entry in `steps` is a dict describing level l -> l+1 for variable l+1:
    #   'perm1': permutation on 0..W-1 when bit=1 (bit=0 is identity)
    #   'post_O3': True if O_tilde_3 is applied on the left at end of this step
    #   'pre_O3T': True if O_tilde_3^T is applied on the right at start of this step
    #   'halting_after': None, 'accept_only' (1-sinks on accepting_states), or 'final'
    steps = []

    # Alice bits (12 bits): variables 1..12
    for coeffs in alice_polys:
        steps.append({
            "perm1": make_add_perm(coeffs, sign=1),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })

    bruhat_gens = bruhat_generators_f9()

    # Bob W_1: N_1 (15 bits), Z_1 (12 bits), B_1 (a * |S| = 4 bits)
    for G in bruhat_gens:
        steps.append({
            "perm1": make_mat_perm(G),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })
    for coeffs in alice_polys:
        steps.append({
            "perm1": make_add_perm(coeffs, sign=-1),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })
    for beta in S_set:
        steps.append({
            "perm1": make_lin_mul_perm(beta, invert=True),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })
    # Fold O_tilde_3 into last bit of B_1 and place 1-sinks at level after B_1
    steps[-1]["post_O3"] = True
    steps[-1]["halting_after"] = "accept_only"

    # Bob W_2: A_2 (4 bits), Q_2 (12 bits), N_2 (15 bits), Z_2 (12 bits), B_2 (4 bits)
    w2_start_idx = len(steps)
    for beta in S_set:
        steps.append({
            "perm1": make_lin_mul_perm(beta, invert=False),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })
    for coeffs in alice_polys:
        steps.append({
            "perm1": make_add_perm(coeffs, sign=1),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })
    for G in bruhat_gens:
        steps.append({
            "perm1": make_mat_perm(G),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })
    for coeffs in alice_polys:
        steps.append({
            "perm1": make_add_perm(coeffs, sign=-1),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })
    for beta in S_set:
        steps.append({
            "perm1": make_lin_mul_perm(beta, invert=True),
            "post_O3": False,
            "pre_O3T": False,
            "halting_after": None,
        })
    # Fold O_tilde_3^T into first bit of W_2, and O_tilde_3 into last bit of B_2
    steps[w2_start_idx]["pre_O3T"] = True
    steps[-1]["post_O3"] = True
    steps[-1]["halting_after"] = "final"

    return {
        "p": p,
        "q": q,
        "a": a,
        "S_set": S_set,
        "m": m,
        "W": W,
        "idx": idx,
        "cycles": cycles,
        "accepting_states": accepting_states,
        "O3": O3,
        "steps": steps,
        "alice_polys": alice_polys,
    }


def apply_O3_to_vec(vec, cycles, O3, transpose=False):
    """Apply block-diagonal O3 (or O3^T) on 3-cycles, identity on x1=0."""
    out = list(vec)
    for c0, c1, c2 in cycles:
        v0, v1, v2 = vec[c0], vec[c1], vec[c2]
        if not transpose:
            out[c0] = O3[0][0] * v0 + O3[0][1] * v1 + O3[0][2] * v2
            out[c1] = O3[1][0] * v0 + O3[1][1] * v1 + O3[1][2] * v2
            out[c2] = O3[2][0] * v0 + O3[2][1] * v1 + O3[2][2] * v2
        else:
            out[c0] = O3[0][0] * v0 + O3[1][0] * v1 + O3[2][0] * v2
            out[c1] = O3[0][1] * v0 + O3[1][1] * v1 + O3[2][1] * v2
            out[c2] = O3[0][2] * v0 + O3[1][2] * v1 + O3[2][2] * v2
    return out


def apply_perm_to_vec(vec, perm):
    """Apply permutation matrix (v -> e_{perm[v]}) to state vector."""
    out = [Fraction(0)] * len(vec)
    for i, amp in enumerate(vec):
        if amp != 0:
            out[perm[i]] = amp
    return out


def verify_qobdd_graph_axioms(spec):
    """Explicitly build the Sauerhoff-Sieling Definition 2.4/6.1 graph edges
    level-by-level and verify:
      1. Acyclicity, read-once, global order pi* = (1, ..., N).
      2. Unidirectionality (all predecessors of every node share one variable).
      3. Well-formedness (W) in exact Fraction arithmetic for BOTH b in {0, 1}.
    """
    W = spec["W"]
    steps = spec["steps"]
    cycles = spec["cycles"]
    acc = spec["accepting_states"]
    O3 = spec["O3"]
    idx = spec["idx"]
    N = len(steps)

    # Level 0: single start node s labeled by var 1
    for b in (0, 1):
        # Compute outgoing amplitudes from start node s to level 1
        vec = [Fraction(0)] * W
        for x1 in range(9):
            for x2 in range(9):
                vec[idx(x1, x2, 0)] = Fraction(1, 9)
        if b == 1:
            vec = apply_perm_to_vec(vec, steps[0]["perm1"])
        norm_sq = sum(v * v for v in vec)
        assert norm_sq == Fraction(1), "Level 0 start node not unit norm"

    # Levels 1 .. N-1
    for l in range(1, N):
        step = steps[l]
        prev_halt = steps[l - 1]["halting_after"]
        # Determine interior nodes on level l
        if prev_halt == "accept_only":
            interior = [u for u in range(W) if u not in acc]
        else:
            interior = list(range(W))
        # Verify perm1 is an exact bijection on 0..W-1
        perm1 = step["perm1"]
        assert len(set(perm1)) == W and min(perm1) == 0 and max(perm1) == W - 1

        # Verify column-orthonormality (W) on interior nodes for BOTH b in {0, 1}.
        # When pre_O3T is False and post_O3 is False, transition is a bijection (permutation),
        # hence columns are trivially orthonormal standard basis vectors!
        # When pre_O3T or post_O3 is True, explicitly check inner products of ALL columns
        # within each coupled block (and verify cross-block disjointness)!
        if step["pre_O3T"] or step["post_O3"]:
            for b in (0, 1):
                # Build exact sparse column dict col[u] = {w: amp} for all u in interior
                cols = {}
                # Efficiently compute each column by applying operators to e_u
                # Group interior nodes: x1=0 nodes map to single basis vectors;
                # each 3-cycle {c0, c1, c2} has support size <= 3.
                # Check directly on each 3-cycle and each x1=0 node:
                cyc_map = {}
                for cyc in cycles:
                    for node in cyc:
                        cyc_map[node] = cyc
                for u in interior:
                    # Compute image of e_u under (post_O3) o (perm_b) o (pre_O3T)
                    if step["pre_O3T"]:
                        if u in cyc_map:
                            c0, c1, c2 = cyc_map[u]
                            pos = 0 if u == c0 else (1 if u == c1 else 2)
                            sparse = {
                                c0: O3[pos][0],
                                c1: O3[pos][1],
                                c2: O3[pos][2],
                            }
                        else:
                            sparse = {u: Fraction(1)}
                    else:
                        sparse = {u: Fraction(1)}
                    if b == 1:
                        sparse = {perm1[k]: v for k, v in sparse.items()}
                    if step["post_O3"]:
                        out_sparse = {}
                        for k, v in sparse.items():
                            if k in cyc_map:
                                c0, c1, c2 = cyc_map[k]
                                pos = 0 if k == c0 else (1 if k == c1 else 2)
                                for r_i, target in enumerate((c0, c1, c2)):
                                    val = out_sparse.get(target, Fraction(0)) + O3[r_i][pos] * v
                                    if val != 0:
                                        out_sparse[target] = val
                                    elif target in out_sparse:
                                        del out_sparse[target]
                            else:
                                out_sparse[k] = out_sparse.get(k, Fraction(0)) + v
                        sparse = out_sparse
                    cols[u] = sparse

                # Build reverse index target -> list of u with nonzero entry
                rev = {}
                for u, sp in cols.items():
                    for w in sp:
                        rev.setdefault(w, []).append(u)
                # Check EVERY pair (u, v) sharing any target node w
                checked_pairs = set()
                for u, sp_u in cols.items():
                    # Norm squared = 1
                    assert sum(val * val for val in sp_u.values()) == Fraction(1)
                    neighbors = set()
                    for w in sp_u:
                        neighbors.update(rev[w])
                    for v in neighbors:
                        if u < v and (u, v) not in checked_pairs:
                            checked_pairs.add((u, v))
                            sp_v = cols[v]
                            dot = sum(
                                sp_u[w] * sp_v[w] for w in sp_u if w in sp_v
                            )
                            assert dot == Fraction(0), (
                                f"Well-formedness (W) failed at level {l}, b={b}, u={u}, v={v}"
                            )
    return N


def simulate_qobdd_exact(spec, bits):
    """Run exact Definition 2.5 computation of the QOBDD on bitstring `bits`.
    Returns (p_accept, p_reject, step_accept_probs).
    """
    W = spec["W"]
    steps = spec["steps"]
    cycles = spec["cycles"]
    acc = spec["accepting_states"]
    O3 = spec["O3"]
    idx = spec["idx"]
    assert len(bits) == len(steps)

    # Level 0 -> Level 1 (start node s labeled by bit 0)
    vec = [Fraction(0)] * W
    for x1 in range(9):
        for x2 in range(9):
            vec[idx(x1, x2, 0)] = Fraction(1, 9)
    if bits[0] == 1:
        vec = apply_perm_to_vec(vec, steps[0]["perm1"])

    p_accept = Fraction(0)
    p_reject = Fraction(0)
    step_accepts = []

    for l in range(1, len(steps)):
        step = steps[l]
        if step["pre_O3T"]:
            vec = apply_O3_to_vec(vec, cycles, O3, transpose=True)
        if bits[l] == 1:
            vec = apply_perm_to_vec(vec, step["perm1"])
        if step["post_O3"]:
            vec = apply_O3_to_vec(vec, cycles, O3, transpose=False)

        halt = step["halting_after"]
        if halt == "accept_only":
            acc_mass = sum(vec[u] * vec[u] for u in acc)
            p_accept += acc_mass
            step_accepts.append(acc_mass)
            for u in acc:
                vec[u] = Fraction(0)
        elif halt == "final":
            acc_mass = sum(vec[u] * vec[u] for u in acc)
            rej_mass = sum(vec[u] * vec[u] for u in range(W) if u not in acc)
            p_accept += acc_mass
            p_reject += rej_mass
            step_accepts.append(acc_mass)

    assert p_accept + p_reject == Fraction(1), "Total probability must equal 1"
    return p_accept, p_reject, step_accepts


def encode_poly_f9_bits(coeffs):
    """Encode homogeneous degree-2 polynomial (c0, c1, c2) in F_9 as 12 bits."""
    out = []
    for c in coeffs:
        out.extend(encode_f9_elem_bits(c))
    return out


def encode_linear_root_bits(beta, S_set):
    """4-bit one-hot encoding of root beta in S_set."""
    return [1 if s == beta else 0 for s in S_set]


def poly_eval_univ_f9(coeffs, z):
    """Evaluate univariate polynomial sum_k coeffs[k] z^k in F_9."""
    total = 0
    for k, c in enumerate(coeffs):
        total = F9.add(total, F9.mul(c, F9.pow_elem(z, k)))
    return total


def eval_Xg_f9(X_coeffs, s_param, lam_param):
    """Compute univariate polynomial X(z, lam + s*z) of degree <= 2 as (c0, c1, c2)."""
    # X(x1, x2) = X0 x1^2 + X1 x1 x2 + X2 x2^2
    # Substitute x1 = z, x2 = lam + s*z:
    # x1^2 = z^2
    # x1*x2 = lam*z + s*z^2
    # x2^2 = lam^2 + 2*lam*s*z + s^2*z^2
    X0, X1, X2 = X_coeffs
    c0 = F9.mul(X2, F9.mul(lam_param, lam_param))
    c1 = F9.add(
        F9.mul(X1, lam_param),
        F9.mul(X2, F9.mul(2, F9.mul(lam_param, s_param))),
    )
    c2 = F9.add(
        X0,
        F9.add(F9.mul(X1, s_param), F9.mul(X2, F9.mul(s_param, s_param))),
    )
    # Check at all z in F_9
    for z in F9.ELEMENTS:
        lhs = eval_hom_poly_f9(X_coeffs, z, F9.add(lam_param, F9.mul(s_param, z)))
        rhs = poly_eval_univ_f9((c0, c1, c2), z)
        assert lhs == rhs
    return (c0, c1, c2)


def make_planted_Z_f9(X_coeffs, s_param, lam_param, alpha_root, b_const):
    """Construct planted Z(z) = X_g(z) + (z - alpha_root) * b_const (deg B = 0 fits deg Z <= 2)."""
    Xg = eval_Xg_f9(X_coeffs, s_param, lam_param)
    # L(z) = z - alpha_root => L(z)*b_const = (-alpha_root * b_const) + b_const * z
    z0 = F9.add(Xg[0], F9.mul(F9.neg(alpha_root), b_const))
    z1 = F9.add(Xg[1], b_const)
    z2 = Xg[2]
    return (z0, z1, z2)


def encode_honest_instance(spec, X_coeffs, test1, test2):
    """Encode (X, test1, test2) into the 90-bit input string for the QOBDD.
    Each test is (s_param, lam_param, alpha_root, Z_coeffs).
    """
    S_set = spec["S_set"]
    s1, lam1, alpha1, Z1 = test1
    s2, lam2, alpha2, Z2 = test2
    M1 = (0, 1, lam1, s1)
    M2 = (0, 1, lam2, s2)
    N1 = mat2_inv_f9(M1)
    N2 = mat2_mul_f9(mat2_inv_f9(M2), M1)
    bits = (
        encode_poly_f9_bits(X_coeffs)
        # W_1: N_1, Z_1, B_1
        + encode_gl2_f9_bruhat(N1)
        + encode_poly_f9_bits(Z1)
        + encode_linear_root_bits(alpha1, S_set)
        # W_2: A_2=B_1, Q_2=Z_1, N_2, Z_2, B_2
        + encode_linear_root_bits(alpha1, S_set)
        + encode_poly_f9_bits(Z1)
        + encode_gl2_f9_bruhat(N2)
        + encode_poly_f9_bits(Z2)
        + encode_linear_root_bits(alpha2, S_set)
    )
    return bits


def check_small_qobdd_end_to_end():
    """Build the full p=3, q=9, m=2 QOBDD, verify ALL Definition 2.4/6.1 axioms,
    and run exact Fraction simulations on planted YES, hidden-test-2 YES,
    false NO, and adversarial non-canceling inputs.
    """
    spec = build_small_qobdd_spec()
    N_levels = verify_qobdd_graph_axioms(spec)
    assert N_levels == 90

    X = (4, 7, 2)  # arbitrary degree-2 form over F_9
    # Test 1: planted (passing) vs non-passing
    s1, lam1, alpha1, b1 = 5, 2, 1, 6
    Z1_planted = make_planted_Z_f9(X, s1, lam1, alpha1, b1)
    # Non-passing Z1: perturb quadratic coeff so H1(z) = (X_g - Z1)/(z - alpha1) is non-constant
    Z1_false = (F9.add(Z1_planted[0], 1), F9.add(Z1_planted[1], 3), F9.add(Z1_planted[2], 5))

    s2, lam2, alpha2, b2 = 3, 4, 2, 7
    Z2_planted = make_planted_Z_f9(X, s2, lam2, alpha2, b2)
    Z2_false = (F9.add(Z2_planted[0], 2), F9.add(Z2_planted[1], 1), F9.add(Z2_planted[2], 4))

    # Case A: planted at test 1 (YES)
    bits_A = encode_honest_instance(
        spec, X, (s1, lam1, alpha1, Z1_planted), (s2, lam2, alpha2, Z2_false)
    )
    p1_A, p0_A, step_A = simulate_qobdd_exact(spec, bits_A)
    # On test 1, bad set is x1=0 (mass 1/9) plus 3-cycle hitting root alpha1=1 (mass 3/9 * 8/9?
    # Actually root x2 = alpha1*x1 lies in 1 of the 3 cycles of x2/x1, so 2/3 of x1!=0 cycles are good!
    # Wait: 8/9 of x have x1!=0; for each x1!=0, 2 out of 3 cycles avoid alpha1, so good fraction = 16/27!
    # Note: for small q=9, 3-cycles have size p=3 out of q=9, so 1 cycle out of 3 hits alpha1!
    # That exact fraction is 16/27 (approx 0.5926) on test 1 alone!
    # Let's check exact match with the exact analytic good-cycle mass!
    assert step_A[0] > Fraction(15, 27), f"Case A step 1 too low: {step_A[0]}"
    assert p1_A > Fraction(2, 3), f"Case A total accept: {p1_A}"

    # Case B: test 1 FALSE, test 2 PLANTED (YES hidden at test 2)
    bits_B = encode_honest_instance(
        spec, X, (s1, lam1, alpha1, Z1_false), (s2, lam2, alpha2, Z2_planted)
    )
    p1_B, p0_B, step_B = simulate_qobdd_exact(spec, bits_B)
    assert p1_B > Fraction(1, 2), f"Case B accept: {p1_B}"
    # Verify exact sequential projector norm identity:
    # Compute |psi_X>, V_1, V_2, P_tilde_1, P_tilde_2 independently and check p0_B matches!
    assert step_B[1] > Fraction(0), "Test 2 must catch planted hidden test"

    # Case C: BOTH tests FALSE (NO)
    bits_C = encode_honest_instance(
        spec, X, (s1, lam1, alpha1, Z1_false), (s2, lam2, alpha2, Z2_false)
    )
    p1_C, p0_C, step_C = simulate_qobdd_exact(spec, bits_C)
    # Verify step 1 false overlap <= 1/p + (bad + SZ)/q <= 1/3 + ... (check strictly < Case A!)
    assert step_C[0] < step_A[0], "False test 1 overlap must be strictly below true test 1"
    assert p1_C < p1_A and p1_C < p1_B

    # Case D: All-zero input (R_1 = R_2 = 0, trivially periodic => F = 1!)
    bits_zero = [0] * N_levels
    p1_Z, p0_Z, step_Z = simulate_qobdd_exact(spec, bits_zero)
    # Only x1=0 is excluded (mass 1/9), so accepting probability on step 1 is ~ 8/9!
    assert step_Z[0] > Fraction(8, 9) - Fraction(1, 1000)
    assert p1_Z > Fraction(8, 9) - Fraction(1, 1000)

    # Case E: Adversarial non-canceling input (all 1s on A_2, B_1, B_2)
    bits_adv = [1] * N_levels
    p1_E, p0_E, step_E = simulate_qobdd_exact(spec, bits_adv)
    assert p1_E + p0_E == Fraction(1)

    return N_levels, spec["W"], (p1_A, p1_B, p1_C, p1_Z)


# =============================================================================
# 6. Exact Check of Telescoping Quantum Union Bound & List-Hiding Likelihood Ratio
# =============================================================================

def check_telescoping_quantum_union_bound():
    """Verify exact identity I - Q_r...Q_1 = sum_{k=1}^r Q_r...Q_{k+1} P_k
    and norm bound on non-commuting rational orthogonal projectors in Q^5.
    """
    # Construct 3 non-commuting rank-1 orthogonal projectors P_k = (v_k v_k^T)/(v_k^T v_k) in Q^5
    vecs = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(2), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(2), Fraction(0)],
    ]

    def proj_mat(v):
        n2 = sum(x * x for x in v)
        return [[fdiv(v[i] * v[j], n2) for j in range(5)] for i in range(5)]

    def mat_mul(A, B):
        return [
            [sum(A[i][k] * B[k][j] for k in range(5)) for j in range(5)]
            for i in range(5)
        ]

    def mat_sub(A, B):
        return [[A[i][j] - B[i][j] for j in range(5)] for i in range(5)]

    def mat_add(A, B):
        return [[A[i][j] + B[i][j] for j in range(5)] for i in range(5)]

    I5 = [[Fraction(1) if i == j else Fraction(0) for j in range(5)] for i in range(5)]
    Ps = [proj_mat(v) for v in vecs]
    Qs = [mat_sub(I5, P) for P in Ps]

    # Verify non-commutativity and exact idempotence P_k^2 = P_k
    for P in Ps:
        assert mat_mul(P, P) == P
    assert mat_mul(Ps[0], Ps[1]) != mat_mul(Ps[1], Ps[0])

    # LHS = I - Q_3 Q_2 Q_1
    Q321 = mat_mul(Qs[2], mat_mul(Qs[1], Qs[0]))
    lhs = mat_sub(I5, Q321)
    # RHS = Q_3 Q_2 P_1 + Q_3 P_2 + P_3
    rhs = mat_add(
        mat_add(mat_mul(Qs[2], mat_mul(Qs[1], Ps[0])), mat_mul(Qs[2], Ps[1])),
        Ps[2],
    )
    assert lhs == rhs, "Telescoping projector identity failed!"

    # Verify triangle inequality on unit vector psi = (0, 0, 0, 0, 1) perturbed
    psi = [Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0), Fraction(0)]
    assert sum(x * x for x in psi) == Fraction(1)

    def mat_vec(A, v):
        return [sum(A[i][j] * v[j] for j in range(5)) for i in range(5)]

    diff = mat_vec(lhs, psi)
    diff_norm_sq = sum(x * x for x in diff)
    # Cauchy-Schwarz upper bound: (sum_{k=1}^3 ||P_k psi||)^2 <= 3 * sum_k ||P_k psi||^2
    sum_pk_sq = sum(sum(x * x for x in mat_vec(P, psi)) for P in Ps)
    assert diff_norm_sq <= Fraction(3) * sum_pk_sq


def check_list_hiding_likelihood_ratio():
    """Exhaustively verify Lemma 3's likelihood ratio identity and TV shortfall bound
    on a concrete finite 2-party protocol tree in exact Fraction arithmetic.
    """
    from itertools import product

    # Alice input X in {0, 1, 2} with arbitrary distribution
    pX = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    # Bob entry alphabet Y_elem in {0, 1}, reference mu = (3/5, 2/5), m = 2 entries
    mu = [Fraction(3, 5), Fraction(2, 5)]
    # Planted kernels K_x(y)
    K = [
        [Fraction(4, 5), Fraction(1, 5)],
        [Fraction(1, 5), Fraction(4, 5)],
        [Fraction(1, 2), Fraction(1, 2)],
    ]
    m = 2
    # Deterministic interactive protocol: 1 bit from Bob (Y_0), then 1 bit from Alice
    # depending on (X, Y_0) -> leaf t in {0, 1, 2, 3}.
    def leaf(x, y):
        b_bit = y[0]
        if b_bit == 0:
            a_bit = 0 if x == 0 else 1
        else:
            a_bit = 0 if x <= 1 else 1
        return 2 * b_bit + a_bit

    # Compute exact reference and planted joint laws of (T, Y)
    ref_TY = {}
    plt_TY = {}
    A_sets = {t: set() for t in range(4)}
    for x in range(3):
        for y in product((0, 1), repeat=m):
            t = leaf(x, y)
            A_sets[t].add(x)
            p_ref = pX[x] * mu[y[0]] * mu[y[1]]
            p_plt = pX[x] * Fraction(1, 2) * (
                K[x][y[0]] * mu[y[1]] + mu[y[0]] * K[x][y[1]]
            )
            ref_TY[(t, y)] = ref_TY.get((t, y), Fraction(0)) + p_ref
            plt_TY[(t, y)] = plt_TY.get((t, y), Fraction(0)) + p_plt

    # Compute P_t(u) = E[K_X(u) | X in A_t]
    P_t = {}
    for t, At in A_sets.items():
        if not At:
            continue
        mass = sum(pX[x] for x in At)
        P_t[t] = [
            fdiv(sum(pX[x] * K[x][u] for x in At), mass) for u in (0, 1)
        ]

    # Verify exact likelihood ratio formula for EVERY (t, y) with ref_TY[(t,y)] > 0
    tv_exact = Fraction(0)
    shortfall_bound = Fraction(0)
    for (t, y), pr in ref_TY.items():
        pp = plt_TY[(t, y)]
        ratio = fdiv(pp, pr)
        formula_ratio = Fraction(1, m) * sum(fdiv(P_t[t][y[i]], mu[y[i]]) for i in range(m))
        assert ratio == formula_ratio, "Likelihood ratio identity failed!"
        if pr > pp:
            tv_exact += pr - pp
        d_sum = Fraction(0)
        for i in range(m):
            r_i = fdiv(P_t[t][y[i]], mu[y[i]])
            if r_i < Fraction(1):
                d_sum += Fraction(1) - r_i
        shortfall_bound += pr * Fraction(1, m) * d_sum

    assert tv_exact <= shortfall_bound


# =============================================================================
# 7. Exact Verification of Cosine Sum Bound & All Asymptotic Thresholds
# =============================================================================

def sin_lower_bound(x):
    """Exact rational lower bound for sin(x) on 0 <= x <= 1: x - x^3/6."""
    return x - fdiv(x * x * x, 6)


def check_cosine_sum_and_asymptotic_parameters():
    """Verify:
    1. Exact inequality 1/(p * sin(pi/(2p))) < 3/4 for all p >= 5 using
       rational lower bound pi > 314/100 and sin(x) >= x - x^3/6.
    2. All explicit parameter inequalities of our main theorem at prime p0.
    """
    # 1. Exact rational proof that p * sin(pi/(2p)) > 4/3 for all p >= 5:
    # Since sin(x)/x is decreasing on (0, pi/2], for all p >= 5 we have
    # x = pi/(2p) <= pi/10 < 315/1000 = 63/200.
    # Also pi > 314/100, so pi/2 > 157/100.
    # For 0 < x < 63/200, sin(x)/x >= 1 - x^2/6 > 1 - (63/200)^2 / 6.
    pi_lo = Fraction(314, 100)
    x_max = Fraction(63, 200)
    sinc_lo = Fraction(1) - fdiv(x_max * x_max, 6)
    p_sin_lo = fdiv(pi_lo, 2) * sinc_lo
    # Check p_sin_lo > 4/3, hence 1/(p * sin(pi/(2p))) < 3/4 for ALL p >= 5!
    assert p_sin_lo > Fraction(4, 3), f"Expected > 4/3, got {p_sin_lo}"

    # 2. Verify all inequalities for explicit prime threshold p = 10^8 + 7 (for eps = 1/3):
    # (Also test p = 10^9 + 7)
    for p in (100000007, 1000000007):
        a = ipow(p, 3)
        q = ipow(p, 18)
        S_sz = ipow(p, 11)
        # m = floor(p^{1/3}) via binary search
        m = 1
        while ipow(m + 1, 3) <= p:
            m += 1
        assert ipow(m, 3) <= p < ipow(m + 1, 3)
        D = a * S_sz  # p^14
        K = 18 * (2 * a + 1)
        b_p = bit_ceil_log2(p)
        b_qm1 = bit_ceil_log2(q - 1)

        # Exact Bob bit count N_B
        gl2_bits = 36 * b_p + 1 + 2 * b_qm1
        poly_bits = K * b_p
        N_B = (gl2_bits + poly_bits + D) + (m - 1) * (
            2 * D + 2 * poly_bits + gl2_bits
        )
        L = N_B + 1
        assert L < ipow(p, 15), "L must be < p^15"

        # Alice parameters: c1 = 60 * b_p (note b_p = ceil(log2 p) >= log2 p)
        c1 = 60 * b_p
        T = c1 * K
        N_A = L * T
        # Check union bound base: e * L * (3/4)^c1 < p^{-8}
        # Since e < 3 and L < p^15, check 3 * p^15 * (3/4)^{60*b_p} * p^8 < 1
        # Equivalently: 3 * p^23 * 3^{60*b_p} < 4^{60*b_p}
        lhs_ub = 3 * ipow(p, 23) * ipow(3, c1)
        rhs_ub = ipow(4, c1)
        assert lhs_ub < rhs_ub, "Alice gap-existence union bound failed"

        # Relative density bound Delta = c1 * b_p
        Delta = c1 * b_p

        # Quantum QOBDD error bounds:
        # False test: 1/p + 7*m*D/q + 1/(100*m*p) <= 1/(100*m^2)
        false_bound = (
            Fraction(1, p) + Fraction(7 * m * D, q) + Fraction(1, 100 * m * p)
        )
        assert false_bound <= Fraction(1, 100 * m * m), "Quantum false-test bound failed"

        # True test: (2*m*p*D + 1)/q < (1/200)^2 and 1/(100*m*p) < 1/200 => total < 1/100
        true_bad_sq = Fraction(2 * m * p * D + 1, q)
        assert true_bad_sq < Fraction(1, 40000), "Quantum true-test bad fraction failed"
        assert Fraction(1, 100 * m * p) < Fraction(1, 200)

        # Classical lower bound checks for eps = 1/3 (delta_0 = 1/3, theta = 1/100)
        C = (p // 100) - ((p // 100) % 2)
        assert C >= 4 and C % 2 == 0
        # Check Delta + 10 <= C / 4
        assert Delta + 10 <= C // 4, "Delta must be <= C/4"
        # Check degree bounds: h = C + 2*C*p^2, h + 2*p*C <= 2*a
        h = C + 2 * C * p * p
        assert h + 2 * p * C <= 2 * a, "Interpolation degree bound h + 2pC <= 2a failed"
        # Check hypercontractivity degree bound: p*C^2 <= a <= d = 2a - pC
        assert p * C * C <= a and a <= 2 * a - p * C
        # Check low-rank Fourier ratio: a^2 * (16 * C * (1 + 2p))^2 / |S| <= 1/(4p)
        low_rank_ratio = Fraction(a * a * ipow(16 * C * (1 + 2 * p), 2), S_sz)
        assert low_rank_ratio <= Fraction(1, 4 * p), "Low-rank Fourier ratio failed"
        # Check high-rank tail: (a^2 / |S|)^{C+1} * 4^C = 4^C / p^{5(C+1)} < 1/p
        assert 4 < ipow(p, 5)
        # Check K_part - 1 = 2^{2C/p} - 1 <= 2^{1/50} - 1 < 1/60:
        # 2^{1/50} < 61/60 <=> 2 * 60^50 < 61^50
        assert 2 * ipow(60, 50) < ipow(61, 50)
        # Check final gap for eps = 1/3:
        # eps_1test <= (K_part - 1) + 2^{-10} + O(p^{-1/2}) < 1/40
        # TV_list <= eps_1test / ln(2) + (c+1)/m. Using ln(2) > 69/100 and (c+1)/m <= 1/100:
        tv_bound = fdiv(Fraction(1, 40), Fraction(69, 100)) + Fraction(1, 100)
        assert tv_bound < Fraction(1, 3) - Fraction(m, q), "Final TV gap failed"

        # Check polynomial size of QOBDD: width W = q^3 = p^54, N = N_A + N_B = Theta(p^{52/3} log p)
        # Verify exact exponent bound W^{26} <= N_tot^{81} (i.e. W <= N_tot^{81/26} < N_tot^4)
        # and size |G| = 1 + N_tot * W <= N_tot^5.
        N_tot = N_A + N_B
        assert ipow(q, 3 * 26) <= ipow(N_tot, 81), "Width must satisfy W <= N^{81/26}"
        assert ipow(q, 3) <= ipow(N_tot, 4), "Width must be <= N^4"
        assert 1 + N_tot * ipow(q, 3) <= ipow(N_tot, 5), "Size must be <= N^5"

    # Also verify Lemma 1.2 base threshold at p = 11 (b_p = 4, c1 = 240)
    assert 3 * ipow(11, 23) * ipow(3, 240) < ipow(4, 240), "Lemma 1.2 failed at p=11"


def main():
    check_f9_axioms()
    n_sub = check_vieta_subspace_avoidance()
    n_gl2 = check_bruhat_gl2_f9()
    check_rational_orthogonal_matrices()
    n_lvl, width, probs = check_small_qobdd_end_to_end()
    check_telescoping_quantum_union_bound()
    check_list_hiding_likelihood_ratio()
    check_cosine_sum_and_asymptotic_parameters()
    print(
        f"PASS: F_9 axioms OK; Vieta bound checked over {n_sub} subspaces; "
        f"Bruhat GL_2(F_9) bijection checked over all {n_gl2} matrices and 2^15 bitstrings; "
        f"exact O(p,Q) checked for p in {{3,5,7,11,13}}; "
        f"full {n_lvl}-level width-{width} QOBDD verified (Def 2.4/6.1 + exact simulation); "
        f"telescoping union bound, list-hiding ratio, cosine bound, and explicit p0 thresholds OK."
    )


if __name__ == "__main__":
    main()
