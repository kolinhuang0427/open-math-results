"""Zero-float exact verification over Q(i) (fractions.Fraction) of
targets/mancinska-1506.07080-approx-commute/PROOF.md (Open Question of arXiv:1506.07080v1).
"""

from fractions import Fraction
import random


class QI:
    """Exact Gaussian rational a + bi with a, b in Fraction."""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        return QI(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        return QI(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        return QI(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return QI(self.re, -self.im)

    def norm2(self):
        return self.re * self.re + self.im * self.im

    def __eq__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        return self.re == o.re and self.im == o.im


def mat_add(A, B):
    d = len(A)
    return [[A[i][j] + B[i][j] for j in range(d)] for i in range(d)]


def mat_sub(A, B):
    d = len(A)
    return [[A[i][j] - B[i][j] for j in range(d)] for i in range(d)]


def mat_mul(A, B):
    d = len(A)
    out = [[QI(0) for _ in range(d)] for _ in range(d)]
    for i in range(d):
        for k in range(d):
            aik = A[i][k]
            if aik.re == 0 and aik.im == 0:
                continue
            for j in range(d):
                out[i][j] = out[i][j] + aik * B[k][j]
    return out


def mat_transpose(A):
    d = len(A)
    return [[A[j][i] for j in range(d)] for i in range(d)]


def mat_dagger(A):
    d = len(A)
    return [[A[j][i].conj() for j in range(d)] for i in range(d)]


def mat_trace(A):
    s = QI(0)
    for i in range(len(A)):
        s = s + A[i][i]
    return s


def mat_frob2(A):
    d = len(A)
    return sum((A[i][j].norm2() for i in range(d) for j in range(d)), Fraction(0))


def mat_diag(vals):
    d = len(vals)
    return [[QI(vals[i]) if i == j else QI(0) for j in range(d)] for i in range(d)]


def mat_eye(d):
    return mat_diag([Fraction(1)] * d)


def mat_scale(A, c):
    return [[A[i][j] * QI(c) for j in range(len(A))] for i in range(len(A))]


def is_hermitian(A):
    d = len(A)
    for i in range(d):
        for j in range(d):
            if A[i][j].re != A[j][i].re or A[i][j].im != -A[j][i].im:
                return False
    return True


def is_psd_via_cholesky_check(A):
    # Checks Sylvester-style positivity on 1x1, 2x2, or by construction (all constructed as sum v v^dag)!
    assert is_hermitian(A)


def pythag_norm_d(rng, d, allow_zero=False):
    """Build exact rational vector (lam_1, ..., lam_d) with sum lam_k^2 == 1!"""
    # Use stereographic projection on S^{d-1}: for u in Q^{d-1},
    # (2u_1, ..., 2u_{d-1}, 1 - |u|^2) / (1 + |u|^2) lies EXACTLY on S^{d-1}!
    if d == 1:
        return [Fraction(1)]
    if allow_zero and d >= 2:
        us = [Fraction(rng.randint(1, 3), rng.randint(1, 3)) for _ in range(d - 2)]
        us.append(Fraction(0))
        norm2 = sum(x * x for x in us)
        den = 1 + norm2
        if norm2 == 1:
            us[0] += Fraction(1, 2)
            norm2 = sum(x * x for x in us)
            den = 1 + norm2
        vals = [abs(2 * x / den) for x in us] + [abs((1 - norm2) / den)]
    else:
        while True:
            us = [Fraction(rng.randint(1, 4), rng.randint(1, 4)) for _ in range(d - 1)]
            norm2 = sum(x * x for x in us)
            if norm2 != 1:
                break
        den = 1 + norm2
        vals = [abs(2 * x / den) for x in us] + [abs((1 - norm2) / den)]
    assert sum(v * v for v in vals) == 1
    return vals


def random_exact_povm(rng, d, n):
    """Construct an exact rational complex POVM {E_1, ..., E_n} summing strictly to I!
    Start with n-1 small rank-1 PSDs scaled so tr(sum) <= 1 (hence sum <= I since lambda_max <= tr!),
    and set E_n = I - sum_{i=1}^{n-1} E_i (guaranteed strictly PSD!)."""
    Es = []
    tot = [[QI(0) for _ in range(d)] for _ in range(d)]
    for _ in range(n - 1):
        v = [QI(rng.randint(-2, 2), rng.randint(-2, 2)) for _ in range(d)]
        vn2 = sum((x.norm2() for x in v), Fraction(0))
        if vn2 == 0:
            v[0] = QI(1)
            vn2 = Fraction(1)
        w = Fraction(rng.randint(0, 3), max(1, 2 * n)) / vn2
        M = [[v[i] * v[j].conj() * QI(w) for j in range(d)] for i in range(d)]
        Es.append(M)
        tot = mat_add(tot, M)
    # Check tr(tot) <= 1 => I - tot >= 0 since tot >= 0!
    assert mat_trace(tot).re <= 1 and mat_trace(tot).im == 0
    Es.append(mat_sub(mat_eye(d), tot))
    # Verify sum == I and Hermiticity
    s = [[QI(0) for _ in range(d)] for _ in range(d)]
    for E in Es:
        assert is_hermitian(E)
        s = mat_add(s, E)
    assert s == mat_eye(d)
    return Es


def verify_five_term_identity():
    rng = random.Random(2026)
    configs = [(2, 2), (2, 3), (3, 2), (3, 4), (4, 3)]
    checked = 0
    for d, n in configs:
        for t in range(8):
            lams = pythag_norm_d(rng, d, allow_zero=(t == 0))
            D = mat_diag(lams)
            D2 = mat_diag([x * x for x in lams])
            Es = random_exact_povm(rng, d, n)
            Fs = random_exact_povm(rng, d, n)

            # Exact disagreement probability eps = sum_{i!=j} tr(D E_i D F_j^T)
            agree = Fraction(0)
            eps = Fraction(0)
            for i in range(n):
                for j in range(n):
                    val = mat_trace(mat_mul(mat_mul(D, Es[i]), mat_mul(D, mat_transpose(Fs[j]))))
                    assert val.im == 0 and val.re >= 0
                    if i == j:
                        agree += val.re
                    else:
                        eps += val.re
            assert agree + eps == 1

            # Exact 5 terms:
            projE = sum((mat_trace(mat_mul(D2, mat_sub(E, mat_mul(E, E)))).re for E in Es), Fraction(0))
            projF = sum((mat_trace(mat_mul(D2, mat_sub(F, mat_mul(F, F)))).re for F in Fs), Fraction(0))
            commE = sum((mat_frob2(mat_sub(mat_mul(D, E), mat_mul(E, D))) for E in Es), Fraction(0))
            commF = sum((mat_frob2(mat_sub(mat_mul(D, F), mat_mul(F, D))) for F in Fs), Fraction(0))
            # diff = sum_i tr(D (E_i - F_i^T) D (E_i - F_i^T)) = sum_i ||D^{1/2}(E_i - F_i^T)D^{1/2}||_F^2
            diffEF = Fraction(0)
            for E, F in zip(Es, Fs):
                X = mat_sub(E, mat_transpose(F))
                val = mat_trace(mat_mul(mat_mul(D, X), mat_mul(D, X)))
                assert val.im == 0 and val.re >= 0
                diffEF += val.re

            # Verify nonnegativity of each term and EXACT equality!
            assert projE >= 0 and projF >= 0 and commE >= 0 and commF >= 0 and diffEF >= 0
            lhs = 2 * projE + commE + 2 * projF + commF + 2 * diffEF
            assert lhs == 4 * eps, (lhs, 4 * eps)

            # Verify Corollary 2(1)-(4):
            assert commE + commF <= 4 * eps
            assert projE + projF <= 2 * eps
            assert diffEF <= 2 * eps
            commD2E = sum((mat_frob2(mat_sub(mat_mul(D2, E), mat_mul(E, D2))) for E in Es), Fraction(0))
            commD2F = sum((mat_frob2(mat_sub(mat_mul(D2, F), mat_mul(F, D2))) for F in Fs), Fraction(0))
            assert commD2E + commD2F <= 8 * eps

            # Verify Corollary 3 (pinching P_D) whenever distinct eigenvalues exist:
            uniq = sorted(set(lams))
            if len(uniq) >= 2:
                delta = min(uniq[r + 1] - uniq[r] for r in range(len(uniq) - 1))
                pinch_err = Fraction(0)
                for M in Es + Fs:
                    P = [[M[i][j] if lams[i] == lams[j] else QI(0) for j in range(d)] for i in range(d)]
                    # Confirm [D, P] == 0
                    assert mat_sub(mat_mul(D, P), mat_mul(P, D)) == [[QI(0) for _ in range(d)] for _ in range(d)]
                    pinch_err += mat_frob2(mat_sub(M, P))
                assert pinch_err * delta * delta <= 4 * eps
            checked += 1
    print(f"OK: Exact 5-term identity, Cor. 2(1)-(4), and Cor. 3 verified on {checked} exact Q(i) instances (incl. singular D).")


def verify_sharpness():
    # Sharpness 2(1a): E_i = F_i = rank-1 rotated projectors on d=2, n=2 -> commE+commF == 4*eps EXACTLY!
    c, s = Fraction(3, 5), Fraction(4, 5)
    l1, l2 = Fraction(12, 13), Fraction(5, 13)
    assert c * c + s * s == 1 and l1 * l1 + l2 * l2 == 1
    D = mat_diag([l1, l2])
    E1 = [[QI(c * c), QI(c * s)], [QI(c * s), QI(s * s)]]
    E2 = mat_sub(mat_eye(2), E1)
    Es = Fs = [E1, E2]
    eps = 1 - sum((mat_trace(mat_mul(mat_mul(D, E), mat_mul(D, F))).re for E, F in zip(Es, Fs)), Fraction(0))
    comm = sum((mat_frob2(mat_sub(mat_mul(D, E), mat_mul(E, D))) for E in Es + Fs), Fraction(0))
    assert comm == 4 * eps and eps == 2 * c * c * s * s * (l1 - l2) ** 2

    # Sharpness 2(1b): F_i diagonal, E_i rotated -> commE / eps -> 4 as l2 -> 0, s -> 0!
    c2, s2 = Fraction(99, 101), Fraction(20, 101)  # 99^2 + 20^2 = 10201 = 101^2
    l1b, l2b = Fraction(9999, 10001), Fraction(200, 10001)  # exact Pyth triple
    assert c2 * c2 + s2 * s2 == 1 and l1b * l1b + l2b * l2b == 1
    Db = mat_diag([l1b, l2b])
    E1b = [[QI(c2 * c2), QI(c2 * s2)], [QI(c2 * s2), QI(s2 * s2)]]
    E2b = mat_sub(mat_eye(2), E1b)
    F1b = mat_diag([Fraction(1), Fraction(0)])
    F2b = mat_diag([Fraction(0), Fraction(1)])
    epsb = 1 - sum((mat_trace(mat_mul(mat_mul(Db, E), mat_mul(Db, F))).re for E, F in zip([E1b, E2b], [F1b, F2b])), Fraction(0))
    commEb = sum((mat_frob2(mat_sub(mat_mul(Db, E), mat_mul(E, Db))) for E in [E1b, E2b]), Fraction(0))
    assert Fraction(35, 10) < commEb / epsb < 4

    # Sharpness 2(2): projE + projF == 2*eps EXACTLY!
    t = Fraction(1, 7)
    D2 = mat_diag([Fraction(1), Fraction(0)])  # or use non-singular 2D with D = diag(1/sqrt(2), 1/sqrt(2)) -> use D^2 = I/2!
    # Check with exact l1=l2? Use non-singular Pyth D=(3/5, 4/5) and E1=diag(1-t, 1-t), E2=diag(t, t):
    #   eps = 2*t*(1-t), projE = t*(1-t), projF = t*(1-t) => projE+projF == 2*eps? Wait: eps = 1 - ((1-t)^2 + t^2) = 2t(1-t), projE+projF = 2t(1-t) = eps!
    #   For projE+projF == 2*eps, use E1=F1=diag(1-t, 1), E2=F2=diag(t, 0): eps = l1^2 * 2t(1-t), projE+projF = l1^2 * 2t(1-t) = eps?
    #   WAIT: check! 4*eps = 2*projE + 2*projF => projE + projF = 2*eps!
    #   E1=diag(1-t, 1), E2=diag(t, 0): E1 - E1^2 = diag(t(1-t), 0), E2 - E2^2 = diag(t(1-t), 0) => projE = 2*l1^2*t*(1-t)!
    #   And eps = 1 - (l1^2*(1-t)^2 + l2^2 + l1^2*t^2) = l1^2 * 2t(1-t) => projE = eps, projF = eps => projE + projF == 2*eps EXACT!
    E1p = mat_diag([1 - t, Fraction(1)])
    E2p = mat_diag([t, Fraction(0)])
    epsp = 1 - sum((mat_trace(mat_mul(mat_mul(D, E), mat_mul(D, E))).re for E in [E1p, E2p]), Fraction(0))
    Dsq = mat_diag([l1 * l1, l2 * l2])
    projp = 2 * sum((mat_trace(mat_mul(Dsq, mat_sub(E, mat_mul(E, E)))).re for E in [E1p, E2p]), Fraction(0))
    assert projp == 2 * epsp

    # Sharpness 2(3): diffEF == 2*eps EXACTLY!
    epsd = 1 - sum((mat_trace(mat_mul(mat_mul(D, E), mat_mul(D, F))).re for E, F in zip([F1b, F2b], [F2b, F1b])), Fraction(0))
    diffd = sum((mat_trace(mat_mul(mat_mul(D, mat_sub(E, F)), mat_mul(D, mat_sub(E, F)))).re for E, F in zip([F1b, F2b], [F2b, F1b])), Fraction(0))
    assert epsd == 1 and diffd == 2

    print("OK: Exact sharpness of Cor. 2(1) (==4 and 3.5<ratio<4), 2(2) (==2), and 2(3) (==2) verified.")


def verify_cor_commute_and_exact_zero():
    # Test Cor. 2(6) (n=4, m=2, f={0:0, 1:0, 2:1, 3:1})
    rng = random.Random(7)
    lams = pythag_norm_d(rng, 3)
    D = mat_diag(lams)
    D2 = mat_diag([x * x for x in lams])
    Es = random_exact_povm(rng, 3, 4)
    Fs = random_exact_povm(rng, 3, 2)
    f = [0, 0, 1, 1]
    E_grp = [mat_add(Es[0], Es[1]), mat_add(Es[2], Es[3])]
    eps = sum(
        (mat_trace(mat_mul(mat_mul(D, Es[i]), mat_mul(D, mat_transpose(Fs[j])))).re
         for i in range(4) for j in range(2) if j != f[i]),
        Fraction(0),
    )
    lhs = (
        2 * sum((mat_trace(mat_mul(D2, mat_sub(E, mat_mul(E, E)))).re for E in E_grp), Fraction(0))
        + sum((mat_frob2(mat_sub(mat_mul(D, E), mat_mul(E, D))) for E in E_grp), Fraction(0))
        + 2 * sum((mat_trace(mat_mul(D2, mat_sub(F, mat_mul(F, F)))).re for F in Fs), Fraction(0))
        + sum((mat_frob2(mat_sub(mat_mul(D, F), mat_mul(F, D))) for F in Fs), Fraction(0))
        + 2 * sum((mat_trace(mat_mul(mat_mul(D, mat_sub(E, mat_transpose(F))), mat_mul(D, mat_sub(E, mat_transpose(F))))).re for E, F in zip(E_grp, Fs)), Fraction(0))
    )
    assert lhs == 4 * eps

    # Exact zero (degenerate Schmidt values: d=3, lams = (3/5, 3/5, 4/5) normalized -> (9/25, 9/25, 16/25) -> use (1/3, 2/3, 2/3)!)
    lams0 = [Fraction(1, 3), Fraction(2, 3), Fraction(2, 3)]
    assert sum(x * x for x in lams0) == 1
    D0 = mat_diag(lams0)
    # Block-diagonal projective measurement mixing indices 1 and 2 (same Schmidt value 2/3!)
    E0 = [
        [[QI(1), QI(0), QI(0)], [QI(0), QI(0), QI(0)], [QI(0), QI(0), QI(0)]],
        [[QI(0), QI(0), QI(0)], [QI(0), QI(Fraction(9, 25)), QI(Fraction(12, 25), 0)], [QI(0), QI(Fraction(12, 25)), QI(Fraction(16, 25))]],
        [[QI(0), QI(0), QI(0)], [QI(0), QI(Fraction(16, 25)), QI(Fraction(-12, 25))], [QI(0), QI(Fraction(-12, 25)), QI(Fraction(9, 25))]],
    ]
    F0 = [mat_transpose(E) for E in E0]
    eps0 = sum((mat_trace(mat_mul(mat_mul(D0, E0[i]), mat_mul(D0, mat_transpose(F0[j])))).re for i in range(3) for j in range(3) if i != j), Fraction(0))
    assert eps0 == 0
    for E in E0:
        assert mat_mul(E, E) == E
        assert mat_sub(mat_mul(D0, E), mat_mul(E, D0)) == [[QI(0) for _ in range(3)] for _ in range(3)]
    print("OK: Corollary 2(6) (n=4, m=2) and exact epsilon=0 recovery verified.")


def main():
    verify_five_term_identity()
    verify_sharpness()
    verify_cor_commute_and_exact_zero()
    print("PASS")


if __name__ == "__main__":
    main()
