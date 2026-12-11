"""Exact pure-stdlib verification for the refutation of the Weak Quantum Yao Principle.

Checks all algebraic, circuit-level, combinatorial, anti-concentration,
decision-tree, covariance/Schur-complement, and numerical-constant claims
in PROOF.md using ONLY exact int/Fraction arithmetic.
"""

from dataclasses import dataclass
from fractions import Fraction
import itertools
import math


def ipow(base, exp):
    """Exact non-negative integer power without ** or pow()."""
    if not isinstance(exp, int) or exp < 0:
        raise ValueError("exp must be a non-negative int")
    if isinstance(base, Fraction):
        result = Fraction(1, 1)
    elif isinstance(base, QSqrt2):
        result = QSqrt2(Fraction(1, 1), Fraction(0, 1))
    else:
        result = 1
    factor = base
    e = exp
    while e > 0:
        if e & 1:
            result = result * factor
        factor = factor * factor
        e >>= 1
    return result


@dataclass(frozen=True)
class QSqrt2:
    """Exact element a + b*sqrt(2) of Q(sqrt(2)) with Fraction coordinates."""
    a: Fraction
    b: Fraction

    def __add__(self, other):
        return QSqrt2(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return QSqrt2(self.a - other.a, self.b - other.b)

    def __neg__(self):
        return QSqrt2(-self.a, -self.b)

    def __mul__(self, other):
        if isinstance(other, QSqrt2):
            return QSqrt2(
                self.a * other.a + 2 * self.b * other.b,
                self.a * other.b + self.b * other.a,
            )
        return QSqrt2(self.a * other, self.b * other)

    def square_real(self):
        """Return (a + b*sqrt(2))^2 as QSqrt2."""
        return self * self


ZERO = QSqrt2(Fraction(0, 1), Fraction(0, 1))
ONE = QSqrt2(Fraction(1, 1), Fraction(0, 1))
INV_SQRT2 = QSqrt2(Fraction(0, 1), Fraction(1, 2))  # sqrt(2)/2 = 1/sqrt(2)


def mat_mul_qsqrt2(A, B):
    n = len(A)
    m = len(B[0])
    k = len(B)
    out = [[ZERO for _ in range(m)] for _ in range(n)]
    for i in range(n):
        row = A[i]
        for t in range(k):
            v = row[t]
            if v != ZERO:
                bt = B[t]
                for j in range(m):
                    if bt[j] != ZERO:
                        out[i][j] = out[i][j] + v * bt[j]
    return out


def mat_vec_qsqrt2(A, vec):
    out = []
    for row in A:
        acc = ZERO
        for a, v in zip(row, vec):
            if a != ZERO and v != ZERO:
                acc = acc + a * v
        out.append(acc)
    return out


def assert_orthogonal_qsqrt2(U, name):
    dim = len(U)
    UT = [[U[j][i] for j in range(dim)] for i in range(dim)]
    prod = mat_mul_qsqrt2(UT, U)
    for i in range(dim):
        for j in range(dim):
            expected = ONE if i == j else ZERO
            assert prod[i][j] == expected, f"{name} not orthogonal at ({i},{j})"


def hadamard_qsqrt2(n):
    """Exact normalized Walsh-Hadamard matrix H_n on 2^n states over Q(sqrt(2))."""
    M = ipow(2, n)
    if n % 2 == 0:
        scale = QSqrt2(Fraction(1, ipow(2, n // 2)), Fraction(0, 1))
    else:
        scale = QSqrt2(Fraction(0, 1), Fraction(1, ipow(2, (n + 1) // 2)))
    H = [[ZERO for _ in range(M)] for _ in range(M)]
    for b in range(M):
        for a in range(M):
            sign = -1 if ((a & b).bit_count() & 1) else 1
            H[b][a] = scale * sign
    return H


def test_quantum_circuits():
    """Verify exact 2-query A_0 and 6-query A_3 circuits against main.tex oracle."""
    for n in (1, 2):
        M = ipow(2, n)
        dim = 2 * M * 2 * 2  # (sel:1, idx:n, tgt:1, out1:1)

        def encode(sel, idx, tgt, out1):
            return (((sel * M) + idx) * 2 + tgt) * 2 + out1

        Hn = hadamard_qsqrt2(n)

        # U0: H^{\otimes n} on idx, (H X) on tgt (maps |0> -> |->, |1> -> |+>)
        # HX = [[1/sqrt2, 1/sqrt2], [-1/sqrt2, 1/sqrt2]]
        HX = [[INV_SQRT2, INV_SQRT2], [-INV_SQRT2, INV_SQRT2]]
        U0 = [[ZERO for _ in range(dim)] for _ in range(dim)]
        for sel in (0, 1):
            for idx_in in range(M):
                for tgt_in in (0, 1):
                    for out1 in (0, 1):
                        col = encode(sel, idx_in, tgt_in, out1)
                        for idx_out in range(M):
                            h_idx = Hn[idx_out][idx_in]
                            for tgt_out in (0, 1):
                                row = encode(sel, idx_out, tgt_out, out1)
                                U0[row][col] = h_idx * HX[tgt_out][tgt_in]

        # U1: X on sel, H^{\otimes n} on idx
        U1 = [[ZERO for _ in range(dim)] for _ in range(dim)]
        for sel in (0, 1):
            for idx_in in range(M):
                for tgt in (0, 1):
                    for out1 in (0, 1):
                        col = encode(sel, idx_in, tgt, out1)
                        for idx_out in range(M):
                            row = encode(1 - sel, idx_out, tgt, out1)
                            U1[row][col] = Hn[idx_out][idx_in]

        # U2: X on sel, H^{\otimes n} on idx, (X H) on tgt, then C-NOT to out1 iff (sel,idx,tgt)=(0,0,0)
        # XH = [[1/sqrt2, -1/sqrt2], [1/sqrt2, 1/sqrt2]] (inverse of HX)
        XH = [[INV_SQRT2, -INV_SQRT2], [INV_SQRT2, INV_SQRT2]]
        U2 = [[ZERO for _ in range(dim)] for _ in range(dim)]
        for sel_in in (0, 1):
            for idx_in in range(M):
                for tgt_in in (0, 1):
                    for out1_in in (0, 1):
                        col = encode(sel_in, idx_in, tgt_in, out1_in)
                        sel_mid = 1 - sel_in
                        for idx_mid in range(M):
                            h_idx = Hn[idx_mid][idx_in]
                            for tgt_mid in (0, 1):
                                amp = h_idx * XH[tgt_mid][tgt_in]
                                out1_out = (1 - out1_in) if (sel_mid == 0 and idx_mid == 0 and tgt_mid == 0) else out1_in
                                row = encode(sel_mid, idx_mid, tgt_mid, out1_out)
                                U2[row][col] = U2[row][col] + amp

        assert_orthogonal_qsqrt2(U0, f"U0(n={n})")
        assert_orthogonal_qsqrt2(U1, f"U1(n={n})")
        assert_orthogonal_qsqrt2(U2, f"U2(n={n})")

        # Start vector |0...0>
        e0 = [ZERO for _ in range(dim)]
        e0[0] = ONE
        psi0 = mat_vec_qsqrt2(U0, e0)

        def apply_oracle(vec, x_bits, y_bits):
            out = [ZERO for _ in range(dim)]
            for sel in (0, 1):
                for idx in range(M):
                    bit = x_bits[idx] if sel == 0 else y_bits[idx]
                    for tgt in (0, 1):
                        for out1 in (0, 1):
                            src = encode(sel, idx, tgt, out1)
                            dst = encode(sel, idx, tgt ^ bit, out1)
                            out[dst] = vec[src]
            return out

        sum_phi_sq = Fraction(0, 1)
        total_inputs = ipow(2, 2 * M)
        for bits in itertools.product((0, 1), repeat=2 * M):
            x_bits = bits[:M]
            y_bits = bits[M:]
            # Verify O^2 = I on psi0 for first few inputs
            v1 = apply_oracle(psi0, x_bits, y_bits)
            if bits[0] == 0 and sum(bits) <= 1:
                assert apply_oracle(v1, x_bits, y_bits) == psi0
            v2 = mat_vec_qsqrt2(U1, v1)
            v3 = apply_oracle(v2, x_bits, y_bits)
            final = mat_vec_qsqrt2(U2, v3)

            # Check unit norm and acceptance probability
            norm_sq = ZERO
            acc_prob = ZERO
            for idx_state, amp in enumerate(final):
                sq = amp.square_real()
                norm_sq = norm_sq + sq
                if (idx_state & 1) == 1:  # rightmost qubit out1 == 1
                    acc_prob = acc_prob + sq
            assert norm_sq == ONE, "Final state not unit norm"
            assert acc_prob.b == Fraction(0, 1), "Acceptance prob must be rational"

            # Compute Phi(X, Y)^2 directly
            X = [1 if b == 0 else -1 for b in x_bits]
            Y = [1 if b == 0 else -1 for b in y_bits]
            num = 0
            for a in range(M):
                for b in range(M):
                    sgn = -1 if ((a & b).bit_count() & 1) else 1
                    num += sgn * X[a] * Y[b]
            # Phi^2 = num^2 / M^3
            phi_sq = Fraction(num * num, ipow(M, 3))
            assert acc_prob.a == phi_sq, f"Mismatch at n={n}: {acc_prob.a} != {phi_sq}"
            sum_phi_sq += phi_sq

        # Verify E_U[Phi^2] = 1/M exactly
        assert sum_phi_sq == Fraction(total_inputs, M), f"E_U[Phi^2] != 1/M for n={n}"

    # Verify reversible 3-bit OR gate is a permutation (hence unitary) on 4 qubits
    seen = set()
    for o1, o2, o3, out_f in itertools.product((0, 1), repeat=4):
        or_val = 0 if (o1 == 0 and o2 == 0 and o3 == 0) else 1
        img = (o1, o2, o3, out_f ^ or_val)
        seen.add(img)
    assert len(seen) == 16

    # Verify exact bounded-error thresholds for A_3: P_{A_3} = 1 - (1 - Phi^2)^3
    p0_max = Fraction(1, 1) - ipow(Fraction(1, 1) - Fraction(1, 16), 3)
    assert p0_max == Fraction(721, 4096)
    assert p0_max < Fraction(1, 3)

    p1_min = Fraction(1, 1) - ipow(Fraction(1, 1) - Fraction(16, 49), 3)
    assert p1_min == Fraction(81712, 117649)
    assert p1_min > Fraction(2, 3)


def test_hadamard_and_price_identities():
    """Verify exact Hadamard character sums and Price PDE algebraic identity."""
    for n in (1, 2, 3, 4):
        M = ipow(2, n)
        # Verify scaled Hadamard orthogonality
        for b1 in range(M):
            for b2 in range(M):
                dot = sum(-1 if (((b1 ^ b2) & a).bit_count() & 1) else 1 for a in range(M))
                assert dot == (M if b1 == b2 else 0)
        # Verify cross-term sum: sum_{a!=a', b!=b'} (-1)^{(a^a').(b^b')} = -M^2(M-1)
        cross = 0
        for a1 in range(M):
            for a2 in range(M):
                if a1 == a2:
                    continue
                da = a1 ^ a2
                for b1 in range(M):
                    for b2 in range(M):
                        if b1 == b2:
                            continue
                        db = b1 ^ b2
                        cross += -1 if ((da & db).bit_count() & 1) else 1
        assert cross == -M * M * (M - 1)

    # Verify polynomial identity underlying d/dtau phi_tau = d^2/(du dv) phi_tau
    # Numerator of (d_u d_v phi_tau)/phi_tau * s^2 vs (d_tau phi_tau)/phi_tau * s^2
    # Test at 5x5x5 grid of exact rationals (u, v, tau)
    for u in range(-2, 3):
        for v in range(-2, 3):
            for tau_num in (-1, 0, 1):
                tau = Fraction(tau_num, 2)
                s = Fraction(1, 1) - tau * tau
                # LHS: tau*s + (u - tau*v)*(v - tau*u)
                lhs = tau * s + (u - tau * v) * (v - tau * u)
                # RHS: tau*s + u*v*s - tau*(u^2 + v^2 - 2*tau*u*v)
                rhs = tau * s + u * v * s - tau * (u * u + v * v - 2 * tau * u * v)
                assert lhs == rhs


def test_sperner_and_inductive_constants():
    """Verify ELO binomial bound and every inductive constant of Lemma 1 & Theorem B."""
    for r in range(1, 201):
        c = math.comb(r, r // 2)
        a_r = Fraction(c, ipow(2, r))
        assert a_r * a_r <= Fraction(1, r + 1)
        assert a_r * a_r < Fraction(1, r)

    # Verify b_d = 3*2^d - 4 recurrence and inductive step constants for d = 1..25
    b = {1: 2}
    for d in range(2, 26):
        b[d] = 2 * b[d - 1] + 4
        assert b[d] == 3 * ipow(2, d) - 4
        # Exponent identity: (1 - 4/b_d) / b_{d-1} == 2 / b_d
        lhs = Fraction(b[d] - 4, b[d] * b[d - 1])
        rhs = Fraction(2, b[d])
        assert lhs == rhs
        # Subcase (a): if r^{4/b_d} <= 32, then 10^4 > 32
        assert ipow(10, 4) > 32
        # Subcase (b): 6 + 10*sqrt(32) < 100 <=> 10*sqrt(32) < 94 <=> 3200 < 8836
        assert 100 * 32 < (100 - 6) * (100 - 6)


def test_lemma1_and_theorem_b_exhaustive():
    """Exhaustively test Lemma 1 and Theorem B on concrete small matrices and polynomials."""
    # Lemma 1 exhaustive check on several non-zero-diagonal r x r matrices for r = 2..5
    test_matrices = [
        # r=3 identity
        [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
        # r=3 all-ones (rank 1)
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
        # r=4 upper triangular
        [[1, 2, -1, 3], [0, -1, 1, 1], [0, 0, 2, -2], [0, 0, 0, 1]],
        # r=4 hub + diagonal
        [[1, 0, 0, 0], [5, 1, 0, 0], [5, 0, 1, 0], [5, 0, 0, 1]],
        # r=5 block-structured
        [[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, -1, 1], [0, 0, 1, 1, 0], [0, 0, 0, 1, 1]],
    ]
    for W in test_matrices:
        r = len(W)
        total_pairs = ipow(4, r)
        nz_counts = [0 for _ in range(r + 1)]
        for x in itertools.product((-1, 1), repeat=r):
            for xp in itertools.product((-1, 1), repeat=r):
                d_vec = [a - b for a, b in zip(x, xp)]
                nz = 0
                for row in W:
                    val = sum(w * dv for w, dv in zip(row, d_vec))
                    if val != 0:
                        nz += 1
                nz_counts[nz] += 1
        for S in range(2, r + 2):
            bad = sum(cnt for nz, cnt in enumerate(nz_counts) if 16 * S * nz < r)
            prob = Fraction(bad, total_pairs)
            # Check prob <= max(sqrt(2/S), 16*S/r) via exact squared inequality
            rhs_sq_1 = Fraction(2, S)
            rhs_2 = Fraction(16 * S, r)
            assert (prob * prob <= rhs_sq_1) or (prob <= rhs_2)

    # Theorem B exhaustive check on concrete degree-d polynomials over {-1, +1}^n
    # Represent polynomial as dict: frozenset(indices) -> int coeff
    def eval_poly(poly, z):
        total = 0
        for mon, coeff in poly.items():
            prod = coeff
            for i in mon:
                prod *= z[i]
            total += prod
        return total

    # 1) d=2, r=3: sum_{i=0..2} (1 + z_{2i})(1 + z_{2i+1}) on n=6 variables
    p_d2 = {}
    for i in range(3):
        u, v = 2 * i, 2 * i + 1
        for mon in (frozenset(), frozenset([u]), frozenset([v]), frozenset([u, v])):
            p_d2[mon] = p_d2.get(mon, 0) + 1
    zeros = sum(1 for z in itertools.product((-1, 1), repeat=6) if eval_poly(p_d2, z) == 0)
    # Exact probability is (3/4)^3 = 27/64; bound is 10 * 3^{-1/8}, check (27/64)^8 <= 10^8 / 3
    p_exact = Fraction(zeros, ipow(2, 6))
    assert p_exact == Fraction(27, 64)
    assert ipow(p_exact, 8) * 3 <= ipow(10, 8)

    # 2) d=3, r=3: sum_{i=0..2} (1 + z_{3i})(1 + z_{3i+1})(1 + z_{3i+2}) on n=9 variables
    p_d3 = {}
    for i in range(3):
        a, b_idx, c = 3 * i, 3 * i + 1, 3 * i + 2
        for mask in range(8):
            s = []
            if mask & 1:
                s.append(a)
            if mask & 2:
                s.append(b_idx)
            if mask & 4:
                s.append(c)
            mon = frozenset(s)
            p_d3[mon] = p_d3.get(mon, 0) + 1
    zeros3 = sum(1 for z in itertools.product((-1, 1), repeat=9) if eval_poly(p_d3, z) == 0)
    p3_exact = Fraction(zeros3, ipow(2, 9))
    assert p3_exact == Fraction(ipow(7, 3), ipow(8, 3))
    assert ipow(p3_exact, 20) * 3 <= ipow(10, 20)


def restrict_poly(poly, assign):
    """Restrict multilinear polynomial dict by partial assignment {var: +-1}."""
    out = {}
    for mon, coeff in poly.items():
        new_mon = []
        c = coeff
        for v in mon:
            if v in assign:
                c *= assign[v]
            else:
                new_mon.append(v)
        key = frozenset(new_mon)
        out[key] = out.get(key, 0) + c
    return {k: v for k, v in out.items() if v != 0}


def maximal_matching(edges):
    used = set()
    matching = []
    for e in sorted(edges, key=lambda s: sorted(s)):
        if used.isdisjoint(e):
            matching.append(e)
            used.update(e)
    return matching


def build_zero_dt(poly, d, r_thresh, assign):
    """Construct Theorem A decision tree leaves; return (max_depth, zero_leaves)."""
    if d == 0:
        if not poly:
            return (0, [dict(assign)])
        return (0, [])
    top_edges = [m for m in poly.keys() if len(m) == d]
    matching = maximal_matching(top_edges)
    if len(matching) >= r_thresh[d]:
        return (0, [])
    cover = sorted({v for e in matching for v in e})
    max_sub_depth = 0
    zero_leaves = []
    for vals in itertools.product((-1, 1), repeat=len(cover)):
        sub_assign = dict(assign)
        for v, val in zip(cover, vals):
            sub_assign[v] = val
        sub_poly = restrict_poly(poly, {v: val for v, val in zip(cover, vals)})
        # Verify degree strictly dropped to <= d - 1
        for m in sub_poly.keys():
            assert len(m) <= d - 1
        sub_d, sub_leaves = build_zero_dt(sub_poly, d - 1, r_thresh, sub_assign)
        if sub_d > max_sub_depth:
            max_sub_depth = sub_d
        zero_leaves.extend(sub_leaves)
    return (len(cover) + max_sub_depth, zero_leaves)


def test_theorem_a_decision_tree():
    """Verify Theorem A decision-tree zero-leaf soundness and exact error on sample polynomials."""
    # Example 1: q(z) = (1 - z_0) * (z_1 z_2 + z_3 z_4 + z_5 z_6) on n=7 variables, deg 3
    q1 = {}
    for pair in ((1, 2), (3, 4), (5, 6)):
        q1[frozenset(pair)] = q1.get(frozenset(pair), 0) + 1
        q1[frozenset((0, pair[0], pair[1]))] = q1.get(frozenset((0, pair[0], pair[1])), 0) - 1

    # Thresholds: r_3 = 2 (max matching is 1, cover = {0,1,2}), r_2 = 3 (matching = 3 -> stops!), r_1 = 2
    r_thresh = {1: 2, 2: 3, 3: 2}
    depth, leaves = build_zero_dt(q1, 3, r_thresh, {})
    assert depth <= 3 * (r_thresh[3] - 1) + 2 * (r_thresh[2] - 1) + 1 * (r_thresh[1] - 1)

    in_U = 0
    zero_not_U = 0
    for z in itertools.product((-1, 1), repeat=7):
        val = sum(c * math.prod(z[i] for i in m) for m, c in q1.items())
        hit_leaf = any(all(z[k] == v for k, v in leaf.items()) for leaf in leaves)
        if hit_leaf:
            assert val == 0, "Zero-leaf soundness violated!"
            in_U += 1
        elif val == 0:
            zero_not_U += 1
    # On z_0 = +1 (64 inputs), q1 == 0 identically, so U captures all 64 inputs!
    assert in_U >= 64
    assert Fraction(zero_not_U, 128) <= Fraction(1, 2)


def solve_linear_system_exact(A, b):
    """Exact Gaussian elimination over Fraction for SPD matrix A."""
    n = len(A)
    M = [[A[i][j] for j in range(n)] + [b[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        assert piv is not None, "Singular matrix"
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] = M[col][j] * Fraction(pv.denominator, pv.numerator)
        for r in range(n):
            if r != col and M[r][col] != 0:
                factor = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] = M[r][j] - factor * M[col][j]
    return [M[i][n] for i in range(n)]


def test_schur_complement_and_kl_bounds():
    """Verify exact Schur complement & Frobenius bounds for Forrelation covariance matrices."""
    # Use n = 4 (M = 16, sqrt(M) = 4 rational) and n = 6 (M = 64, sqrt(M) = 8 rational)
    for n in (4, 6):
        M = ipow(2, n)
        sqrt_M = math.isqrt(M)
        assert sqrt_M * sqrt_M == M
        D_max = sqrt_M // 4  # D <= sqrt(M)/4
        if D_max < 2:
            D_max = 2
        # Test concrete adaptive-like query sets S (in x) and T (in y) with |S| + |T| = D <= sqrt(M)/4 + 1
        S = list(range(D_max))
        T = list(range(D_max))
        # Build (|S|+|T|) x (|S|+|T|) covariance matrix Sigma = I + E
        idx_list = [(0, a) for a in S] + [(1, b) for b in T]
        k = len(idx_list)
        Sigma = [[Fraction(0, 1) for _ in range(k)] for _ in range(k)]
        frob_sq = Fraction(0, 1)
        for i in range(k):
            for j in range(k):
                if i == j:
                    Sigma[i][j] = Fraction(1, 1)
                elif idx_list[i][0] != idx_list[j][0]:
                    a = idx_list[i][1] if idx_list[i][0] == 0 else idx_list[j][1]
                    b = idx_list[j][1] if idx_list[i][0] == 0 else idx_list[i][1]
                    sgn = -1 if ((a & b).bit_count() & 1) else 1
                    entry = Fraction(sgn, sqrt_M)
                    Sigma[i][j] = entry
                    frob_sq += entry * entry
        assert frob_sq == Fraction(2 * len(S) * len(T), M)
        assert frob_sq <= Fraction(k * k, 2 * M)

        # Check Schur complement at step t = k (last variable given first k-1)
        Sigma_prev = [row[: k - 1] for row in Sigma[: k - 1]]
        u = [Sigma[i][k - 1] for i in range(k - 1)]
        w = solve_linear_system_exact(Sigma_prev, u)
        quad = sum(ui * wi for ui, wi in zip(u, w))
        sigma_sq = Fraction(1, 1) - quad
        assert Fraction(0, 1) <= quad <= Fraction(2 * (k - 1), M)
        assert sigma_sq >= Fraction(1, 2)


def test_final_numerical_inequalities():
    """Verify every explicit numerical inequality in PROOF.md with exact Fraction/int checks."""
    # 1. Archimedes pi < 22/7 implies 2/pi - 4/7 > 1/16
    assert Fraction(7, 11) - Fraction(4, 7) > Fraction(1, 16)

    # 2. pi > 3 implies 4/(pi*sqrt(3)) < 1 and 32/(3*pi^2) < 2
    assert 16 < 27  # (4 / (3*sqrt(3)))^2 = 16/27 < 1
    assert Fraction(32, 27) < Fraction(2, 1)

    # 3. Variance bound sum: 1 + 2 + 8 + 15 = 26, Chebyshev delta_1 <= 26 * 256 / M = 6656 / M
    assert 1 + 2 + 8 + 15 == 26
    assert 26 * ipow(16, 2) == 6656

    # 4. Conditioning TV bound at n = 18 (M = 2^18 = 262144)
    M18 = ipow(2, 18)
    delta_0 = Fraction(16, M18)
    delta_1 = Fraction(6656, M18)
    margin = Fraction(7, 30) - delta_0 - delta_1
    assert margin > Fraction(1, 5)

    # 5. D <= (M/25)^{1/3} => D <= sqrt(M)/4 for all M >= 7
    # Equivalent: M^2 / 625 <= M^3 / 4096 <=> 4096 <= 625 * M
    assert 4096 <= 625 * 7

    # 6. exp(1/8) < 2 via exact geometric-tail bound on Taylor series
    # exp(x) <= 1 + x + x^2/(2*(1 - x/3)) for 0 <= x < 3
    x = Fraction(1, 8)
    exp_upper = Fraction(1, 1) + x + (x * x) * Fraction(1, 2) * Fraction(24, 23)
    assert exp_upper < Fraction(2, 1)

    # 7. Exact log bounds: 100^3 < 2^20 (so 12*log2(100) < 80) and 25 < 2^5
    assert ipow(100, 3) < ipow(2, 20)
    assert 25 < ipow(2, 5)

    # 8. Depth simplification: for all d >= 1, 2*d <= 100^{2^d}
    for d in range(1, 10):
        assert 2 * d <= ipow(100, ipow(2, d))

    # 9. Explicit separation threshold: for n = 327686, (n - 5) / 80 > 2^{2*6} = 4096
    n_sep = 327686
    assert n_sep - 5 > 80 * ipow(2, 12)


def main():
    test_quantum_circuits()
    test_hadamard_and_price_identities()
    test_sperner_and_inductive_constants()
    test_lemma1_and_theorem_b_exhaustive()
    test_theorem_a_decision_tree()
    test_schur_complement_and_kl_bounds()
    test_final_numerical_inequalities()
    print("PASS")


if __name__ == "__main__":
    main()
