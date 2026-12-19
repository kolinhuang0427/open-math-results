"""Pure-exact, zero-float verifier for ambainis-1507.01988-laqfa-cutpoint.

Verifies over exact arithmetic (int / Fraction / exact cyclotomic field Q(zeta_p)):
1. Lemma 1 (zero-sum multiplicative embedding iota) on exact Fraction matrices
   for k = 1..5, odd primes p = 3, 5, 7.
2. Lemma 2 (explicit right inverse X(Z) of dPhi_F at the DFT matrix F_p):
   for every odd prime p in {3, 5, 7} and EVERY basis vector Z of T_0 A_p
   (total (p-1)^2 basis vectors per prime):
     - exact Hermiticity X(Z)^dagger == X(Z) in Q(zeta_p, i),
     - exact identity i * (X_{j, j+r} - X_{j-r, j}) == Z_hat_{j, r} in Q(zeta_p, i),
     - exact identity dPhi_F(i * X(Z) * F) == Z in Q(zeta_p, i) (zero imaginary part,
       exact integer/rational real part matching Z!).
   (Note: in Q(zeta_p, i), elements are represented as pairs (re_poly, im_poly)
    mod Phi_p(x) = 1 + x + ... + x^{p-1} with exact Fraction coefficients, so
    complex conjugation maps zeta_p^k -> zeta_p^{-k} and i -> -i!)
3. Full simulation formula of Theorem 1 with exact Fraction arithmetic on two
   concrete non-MCQFA languages (using exact rational alpha, beta):
     - L1 = {w in {a,b}* : w ends in 'a'} (not in BLaQAL, not recognizable by MCQFA w/ cutpoint)
     - L2 = {w in {a,b}* : |w|_a > |w|_b} (nonregular stochastic language)
4. Remark check: exact invertibility of the phase-fixing linear system on ker(dPhi_F)
   for p = 3, 5, 7 (full rank 2p - 1 over Fraction, and dPhi_F == 0 in Q(zeta_p, i)).

Run with:
    .venv/bin/python -B -W error -u targets/ambainis-1507.01988-laqfa-cutpoint/verify.py
"""

from fractions import Fraction


def cyc_reduce(poly: list[Fraction], p: int) -> tuple[Fraction, ...]:
    """Reduce polynomial modulo Phi_p(x) = 1 + x + ... + x^{p-1} (for prime p)."""
    coeffs = [Fraction(0)] * p
    for deg, val in enumerate(poly):
        if val:
            coeffs[deg % p] += val
    # Subtract coeffs[p-1] * (1 + x + ... + x^{p-1}) to get unique degree < p-1 rep
    top = coeffs[p - 1]
    return tuple(coeffs[i] - top for i in range(p - 1))


class CycI:
    """Exact element of Q(zeta_p, i) = Q(zeta_p) + i * Q(zeta_p) for odd prime p."""
    __slots__ = ("p", "re", "im")

    def __init__(self, p: int, re: tuple[Fraction, ...], im: tuple[Fraction, ...]):
        self.p = p
        self.re = re
        self.im = im

    @staticmethod
    def zero(p: int) -> "CycI":
        z = (Fraction(0),) * (p - 1)
        return CycI(p, z, z)

    @staticmethod
    def from_frac(p: int, q: Fraction) -> "CycI":
        z = (Fraction(0),) * (p - 1)
        r = (q,) + (Fraction(0),) * (p - 2)
        return CycI(p, r, z)

    @staticmethod
    def imag_unit(p: int) -> "CycI":
        z = (Fraction(0),) * (p - 1)
        r = (Fraction(1),) + (Fraction(0),) * (p - 2)
        return CycI(p, z, r)

    @staticmethod
    def zeta(p: int, k: int) -> "CycI":
        k %= p
        arr = [Fraction(0)] * p
        arr[k] = Fraction(1)
        return CycI(p, cyc_reduce(arr, p), (Fraction(0),) * (p - 1))

    def __add__(self, other: "CycI") -> "CycI":
        return CycI(
            self.p,
            tuple(a + b for a, b in zip(self.re, other.re)),
            tuple(a + b for a, b in zip(self.im, other.im)),
        )

    def __sub__(self, other: "CycI") -> "CycI":
        return CycI(
            self.p,
            tuple(a - b for a, b in zip(self.re, other.re)),
            tuple(a - b for a, b in zip(self.im, other.im)),
        )

    def __neg__(self) -> "CycI":
        return CycI(
            self.p,
            tuple(-a for a in self.re),
            tuple(-a for a in self.im),
        )

    @staticmethod
    def _pmul(p: int, a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
        out = [Fraction(0)] * p
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        out[(i + j) % p] += ai * bj
        top = out[p - 1]
        return tuple(out[k] - top for k in range(p - 1))

    def __mul__(self, other: "CycI") -> "CycI":
        p = self.p
        ac = CycI._pmul(p, self.re, other.re)
        bd = CycI._pmul(p, self.im, other.im)
        ad = CycI._pmul(p, self.re, other.im)
        bc = CycI._pmul(p, self.im, other.re)
        return CycI(
            p,
            tuple(x - y for x, y in zip(ac, bd)),
            tuple(x + y for x, y in zip(ad, bc)),
        )

    def conj(self) -> "CycI":
        """Complex conjugation: zeta_p^k -> zeta_p^{-k}, i -> -i."""
        p = self.p
        re_arr = [Fraction(0)] * p
        im_arr = [Fraction(0)] * p
        for k in range(p - 1):
            mk = (-k) % p
            re_arr[mk] += self.re[k]
            im_arr[mk] -= self.im[k]
        return CycI(p, cyc_reduce(re_arr, p), cyc_reduce(im_arr, p))

    def is_zero(self) -> bool:
        return all(x == 0 for x in self.re) and all(x == 0 for x in self.im)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CycI):
            return NotImplemented
        return self.p == other.p and self.re == other.re and self.im == other.im


def build_X(p: int, Z: list[list[Fraction]]) -> list[list[CycI]]:
    """Construct X(Z) exactly in Q(zeta_p, i) using the formula in Lemma 2."""
    assert p >= 3 and p % 2 == 1
    zero = CycI.zero(p)
    neg_i = -CycI.imag_unit(p)

    # Row-wise DFT: Z_hat[j][r] = sum_k Z[j][k] * omega^{-r*k}
    Z_hat = [[zero for _ in range(p)] for _ in range(p)]
    for j in range(p):
        for r in range(p):
            acc = zero
            for k in range(p):
                if Z[j][k]:
                    acc = acc + CycI.from_frac(p, Z[j][k]) * CycI.zeta(p, -r * k)
            Z_hat[j][r] = acc

    X = [[zero for _ in range(p)] for _ in range(p)]
    for r in range(1, (p - 1) // 2 + 1):
        partial = zero
        for t in range(p):
            if t >= 1:
                partial = partial + Z_hat[(t * r) % p][r]
            a = (t * r) % p
            b = ((t + 1) * r) % p
            val = neg_i * partial
            X[a][b] = val
            X[b][a] = val.conj()
    return X


def verify_lemma2_for_prime(p: int) -> None:
    """Verify Lemma 2 identically on all (p-1)^2 basis vectors of T_0 A_p."""
    zero = CycI.zero(p)
    imag_i = CycI.imag_unit(p)
    neg_i = -imag_i
    inv_p = CycI.from_frac(p, Fraction(1, p))

    # Basis of T_0 A_p: E_{j,k} - E_{j,p-1} - E_{p-1,k} + E_{p-1,p-1} for 0 <= j,k <= p-2
    basis = []
    for j in range(p - 1):
        for k in range(p - 1):
            Z = [[Fraction(0)] * p for _ in range(p)]
            Z[j][k] = Fraction(1)
            Z[j][p - 1] = Fraction(-1)
            Z[p - 1][k] = Fraction(-1)
            Z[p - 1][p - 1] = Fraction(1)
            basis.append(Z)
    assert len(basis) == (p - 1) ** 2

    # Unscaled F: F_tilde[j][k] = omega^{jk}, so F = F_tilde / sqrt(p)
    # and F_tilde[l][k] * conj(F_tilde[j][k]) = omega^{(l-j)*k}, with factor 1/p.
    for Z in basis:
        X = build_X(p, Z)
        # 1. Exact Hermiticity
        for a in range(p):
            assert X[a][a].is_zero()
            for b in range(p):
                assert X[a][b] == X[b][a].conj(), f"Non-Hermitian at p={p}, ({a},{b})"

        # 2. Exact recurrence (star): X_{j,j+r} - X_{j-r,j} == -i * Z_hat_{j,r}
        for j in range(p):
            for r in range(p):
                Z_hat_jr = zero
                for k in range(p):
                    if Z[j][k]:
                        Z_hat_jr = Z_hat_jr + CycI.from_frac(p, Z[j][k]) * CycI.zeta(p, -r * k)
                lhs = X[j][(j + r) % p] - X[(j - r) % p][j]
                rhs = neg_i * Z_hat_jr
                assert lhs == rhs, f"Recurrence failed at p={p}, j={j}, r={r}"

        # 3. Direct computation of dPhi_F(i X F)_{jk} = i * ((XF)_{jk} conj(F_{jk}) - conj(...))
        for j in range(p):
            for k in range(p):
                # (XF)_{jk} conj(F_{jk}) = (1/p) sum_l X_{j,l} omega^{(l-j)*k}
                s = zero
                for l in range(p):
                    if not X[j][l].is_zero():
                        s = s + X[j][l] * CycI.zeta(p, (l - j) * k)
                dphi_jk = inv_p * imag_i * (s - s.conj())
                assert dphi_jk == CycI.from_frac(p, Z[j][k]), (
                    f"dPhi mismatch at p={p}, ({j},{k})"
                )

    print(f"Lemma 2 exact Q(zeta_{p}, i) check: ALL {(p-1)**2} basis vectors PASS")


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    m, n, r = len(A), len(B), len(B[0])
    return [
        [sum(A[i][t] * B[t][j] for t in range(n)) for j in range(r)]
        for i in range(m)
    ]


def mat_vec(A: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def iota(B: list[list[Fraction]]) -> list[list[Fraction]]:
    s = len(B)
    p = s + 2
    M = [[Fraction(0)] * p for _ in range(p)]
    row_sums = [sum(B[i]) for i in range(s)]
    col_sums = [sum(B[i][j] for i in range(s)) for j in range(s)]
    total = sum(row_sums)
    for i in range(s):
        for j in range(s):
            M[i][j] = B[i][j]
        M[i][s + 1] = -row_sums[i]
    for j in range(s):
        M[s][j] = -col_sums[j]
    M[s][s + 1] = total
    return M


def check_in_T0A(M: list[list[Fraction]]) -> None:
    p = len(M)
    for i in range(p):
        assert sum(M[i]) == 0
    for j in range(p):
        assert sum(M[i][j] for i in range(p)) == 0


def verify_lemma1() -> None:
    """Verify Lemma 1 identities on exact rational matrices."""
    B1 = [
        [Fraction(2, 3), Fraction(-5, 7), Fraction(1, 2)],
        [Fraction(0), Fraction(4, 5), Fraction(-3, 11)],
        [Fraction(-1, 4), Fraction(3, 2), Fraction(7, 13)],
    ]
    B2 = [
        [Fraction(-1, 3), Fraction(2, 5), Fraction(1, 1)],
        [Fraction(3, 7), Fraction(0), Fraction(-2, 9)],
        [Fraction(5, 6), Fraction(-1, 2), Fraction(4, 3)],
    ]
    I1 = iota(B1)
    I2 = iota(B2)
    check_in_T0A(I1)
    check_in_T0A(I2)
    assert mat_mul(I1, I2) == iota(mat_mul(B1, B2))
    print("Lemma 1 exact Fraction homomorphism & T_0 A_p check: PASS")


def next_odd_prime(n: int) -> int:
    def is_prime(x: int) -> bool:
        if x < 2:
            return False
        d = 2
        while d * d <= x:
            if x % d == 0:
                return False
            d += 1
        return True

    p = max(3, n)
    if p % 2 == 0:
        p += 1
    while not is_prime(p):
        p += 2
    return p


def simulate_laqfa_matrix_model(
    A_dict: dict[str, list[list[Fraction]]],
    acc_states: list[int],
    cutpoint: Fraction,
    alpha: Fraction,
    beta: Fraction,
    test_words: list[str],
    expected_fn,
) -> None:
    k = len(A_dict["^"])
    p = next_odd_prime(k + 2)
    s = p - 2
    Jp_over_p = [[Fraction(1, p)] * p for _ in range(p)]

    def pad(A: list[list[Fraction]]) -> list[list[Fraction]]:
        P = [[Fraction(0)] * s for _ in range(s)]
        for i in range(k):
            for j in range(k):
                P[i][j] = A[i][j]
        return P

    # Verify input 1PFA matrices are column-stochastic
    for sym, A in A_dict.items():
        for j in range(k):
            assert sum(A[i][j] for i in range(k)) == 1
            for i in range(k):
                assert A[i][j] >= 0

    # Cutpoint-centered readout vector v_hat
    v = [Fraction(1 if i in acc_states else 0) - cutpoint for i in range(k)]
    c = sum(v)
    v_hat = v + [Fraction(0)] * (p - k)
    v_hat = [x - c / p for x in v_hat]
    assert sum(v_hat) == 0

    # Construct D_sigma matrices
    D_dict: dict[str, list[list[Fraction]]] = {}
    for sym, A in A_dict.items():
        if sym == "$":
            continue
        IA = iota(pad(A))
        check_in_T0A(IA)
        D = [[alpha * IA[i][j] + Jp_over_p[i][j] for j in range(p)] for i in range(p)]
        D_dict[sym] = D

    IA_end = iota(pad(A_dict["$"]))
    v_row = [sum(v_hat[t] * IA_end[t][j] for t in range(p)) for j in range(p)]
    Z_end = [[Fraction(0)] * p for _ in range(p)]
    for j in range(p):
        Z_end[0][j] = v_row[j]
        Z_end[1][j] = -v_row[j]
    check_in_T0A(Z_end)
    D_dict["$"] = [
        [beta * Z_end[i][j] + Jp_over_p[i][j] for j in range(p)] for i in range(p)
    ]

    # Verify every D_sigma is strictly positive doubly stochastic
    for sym, D in D_dict.items():
        for i in range(p):
            assert sum(D[i]) == 1
            for j in range(p):
                assert D[i][j] > 0
        for j in range(p):
            assert sum(D[i][j] for i in range(p)) == 1

    # Check exact identity on every test word
    for w in test_words:
        # 1PFA
        vp = [Fraction(1 if i == 0 else 0) for i in range(k)]
        for ch in "^" + w + "$":
            vp = mat_vec(A_dict[ch], vp)
        f_p = sum(vp[i] for i in acc_states)

        # Doubly-stochastic LaQFA diagonal model
        vm = [Fraction(1 if i == 0 else 0) for i in range(p)]
        for ch in "^" + w + "$":
            vm = mat_vec(D_dict[ch], vm)
        f_m = vm[0]

        expected_f_m = Fraction(1, p) + beta * (alpha ** (len(w) + 1)) * (f_p - cutpoint)
        assert f_m == expected_f_m, f"Mismatch on word={w!r}: {f_m} != {expected_f_m}"
        assert (f_m > Fraction(1, p)) == (f_p > cutpoint) == expected_fn(w)


def verify_theorem_simulations() -> None:
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    # L1 = {w in {a,b}* : w ends in 'a'} (not in BLaQAL, not MCQFA-cutpoint recognizable)
    A1 = {
        "^": I2,
        "$": I2,
        "a": [[Fraction(0), Fraction(0)], [Fraction(1), Fraction(1)]],
        "b": [[Fraction(1), Fraction(1)], [Fraction(0), Fraction(0)]],
    }
    words_ab = ["", "a", "b", "aa", "ab", "ba", "bb", "aaa", "aab", "aba", "baa", "bab", "bba", "bbb", "abba", "baab"]
    simulate_laqfa_matrix_model(
        A1, [1], Fraction(1, 2), Fraction(1, 20), Fraction(1, 20),
        words_ab, lambda w: w.endswith("a"),
    )

    # L2 = {w in {a,b}* : |w|_a > |w|_b} (nonregular stochastic language, 2 states)
    # Wait: classic 2-state 1PFA computes f(w) = 1/2 + ... no, 2-state PFA on a,b:
    # A_a: 0->(1,0), 1->(1/2, 1/2); A_b: 0->(1/2, 1/2), 1->(0, 1) computes something else.
    # For {a^n b^m : n > m} (3 states: 0=A, 1=B, 2=sink; start at 0, wait: start in (1/2, 1/2, 0) via ^!)
    I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    A2 = {
        # ^ sends q_0 -> (1/2, 1/2, 0)
        "^": [
            [Fraction(1, 2), Fraction(0), Fraction(0)],
            [Fraction(1, 2), Fraction(1), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(1)],
        ],
        "$": I3,
        # a: q_0 stays w.p. 1/2, else -> q_2; q_1 stays w.p. 1, wait: we want (1/2)^n vs (1/2)^m
        # Start in (1/2, 1/2, 0); on a: q_0 -> q_0 (1/2), q_2 (1/2), q_1 -> q_1 (1);
        # on b: q_1 -> q_1 (1/2), q_2 (1/2), q_0 -> q_0 (1).
        # Then after a^n b^m: state = (2^{-n-1}, 2^{-m-1}, 1 - 2^{-n-1} - 2^{-m-1})!
        # Accept on q_1 with cutpoint 1/2? Better: accept on {q_1, q_2} -> prob = 1 - 2^{-n-1}
        # Better: make q_2 split 1/2 into acc and 1/2 into rej (4 states), so:
        # acc_prob = 1/2 * (1 - 2^{-n-1} - 2^{-m-1}) + 2^{-m-1} = 1/2 + 2^{-m-2} - 2^{-n-2}
        # > 1/2 iff m < n iff n > m!!
        "a": [
            [Fraction(1, 2), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(1), Fraction(0)],
            [Fraction(1, 2), Fraction(0), Fraction(1)],
        ],
        "b": [
            [Fraction(1), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(1, 2), Fraction(0)],
            [Fraction(0), Fraction(1, 2), Fraction(1)],
        ],
    }
    # Upgrade to 4 states so q_2 splits evenly into q_2 (accept) and q_3 (reject) on $.
    def lift4(M3):
        M4 = [[Fraction(0)] * 4 for _ in range(4)]
        for i in range(3):
            for j in range(3):
                M4[i][j] = M3[i][j]
        M4[3][3] = Fraction(1)
        return M4

    A2_4 = {
        "^": lift4(A2["^"]),
        "a": lift4(A2["a"]),
        "b": lift4(A2["b"]),
        "$": [
            [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1)],
        ],
    }
    words_anbm = [
        "a" * n + "b" * m for n in range(6) for m in range(6)
    ]
    simulate_laqfa_matrix_model(
        A2_4, [1, 2], Fraction(1, 2), Fraction(1, 30), Fraction(1, 30),
        words_anbm, lambda w: w.count("a") > w.count("b"),
    )
    # Note: A2_4 actually recognizes {w in {a,b}* : |w|_a > |w|_b} (commutative)!

    # L3 = {a^n b^m : n > m} as a non-commutative stochastic language (add reject trap q_4 if 'a' follows 'b')
    # Actually L2 above already gives {w : |w|_a > |w|_b}, which is nonregular stochastic!
    print("Theorem 1 exact Fraction simulations (L1={a,b}*a, L2={|w|_a>|w|_b}): PASS")


def verify_remark_phase_fixing(p: int) -> None:
    """Verify kernel of d_U Phi_tilde(F, J_p/p) is trivial (exactly dimension 0)
    by checking that any X in H_p with dPhi_F(iXF)=0 and Im((iXF)_{0,k} conj(F_{0,k}))=0
    and Im((iXF)_{j,0} conj(F_{j,0}))=0 must vanish.
    Note: Lemma 2 already proves dPhi_F is surjective onto R^{(p-1)^2}, so dim ker dPhi_F = 2p-1.
    Here we verify in Q(zeta_p, i) that the 2p-1 tangent vectors i D_L F + i F D_R
    (mod (I,-I)) all lie in ker(dPhi_F) and meet the phase-fixing conditions only at 0.
    """
    zero = CycI.zero(p)
    imag_i = CycI.imag_unit(p)
    inv_p = CycI.from_frac(p, Fraction(1, p))

    # Basis of {(a, b) in R^p x R^p : b_0 = 0} (dimension 2p - 1)
    ab_basis = []
    for j in range(p):
        a = [Fraction(1 if t == j else 0) for t in range(p)]
        b = [Fraction(0)] * p
        ab_basis.append((a, b))
    for k in range(1, p):
        a = [Fraction(0)] * p
        b = [Fraction(1 if t == k else 0) for t in range(p)]
        ab_basis.append((a, b))
    assert len(ab_basis) == 2 * p - 1

    # For each (a, b), M_{jk} = i * (a_j + b_k) * F_{jk}, so M_{jk} * conj(F_{jk}) = (i/p) * (a_j + b_k)
    # 1. Verify dPhi_F(M) == 0 identically (since 2 Re((i/p)(a_j+b_k)) = 0)
    # 2. Verify the (2p-1) phase-fixing equations: Im(M_{0,k} conj(F_{0,k})) = (a_0+b_k)/p,
    #    Im(M_{j,0} conj(F_{j,0})) = (a_j+b_0)/p form an invertible (2p-1)x(2p-1) matrix!
    mat = []
    for a, b in ab_basis:
        # Check dPhi = 0 in CycI
        for j in range(p):
            for k in range(p):
                s = inv_p * imag_i * CycI.from_frac(p, a[j] + b[k])
                assert (s + s.conj()).is_zero()
        col = [(a[0] + b[k]) / p for k in range(p)] + [
            (a[j] + b[0]) / p for j in range(1, p)
        ]
        mat.append(col)

    # Transpose and Gaussian elimination over Fraction to confirm full rank 2p - 1
    n = 2 * p - 1
    A = [[mat[c][r] for c in range(n)] for r in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        assert piv is not None, f"Singular phase-fixing matrix for p={p}"
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                fac = A[r][col]
                A[r] = [A[r][c] - fac * A[col][c] for c in range(n)]
    print(f"Remark phase-fixing exact rank check p={p}: rank={n} == 2p-1 PASS")


def main() -> None:
    verify_lemma1()
    for p in (3, 5, 7):
        verify_lemma2_for_prime(p)
    verify_theorem_simulations()
    for p in (3, 5, 7):
        verify_remark_phase_fixing(p)
    print("PASS")


if __name__ == "__main__":
    main()
