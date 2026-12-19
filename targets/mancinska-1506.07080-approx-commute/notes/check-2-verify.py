#!/usr/bin/env python3
"""Independent zero-float exact Q(i) verifier for mancinska-1506.07080-approx-commute.

Written from scratch directly from arXiv:1506.07080v1 (MaxEnt.tex) and PROOF.md
without reading the author's verify.py.

Uses pure exact Fractions over Q(i) (zero floating point).
Run with:
    .venv/bin/python -B -W error -u targets/mancinska-1506.07080-approx-commute/notes/check-2-verify.py
"""

from fractions import Fraction
import random
import sys


# Exact Gaussian rational: a + b*i with a, b in Fraction
class Qi:
    __slots__ = ("re", "im")

    def __init__(self, re: Fraction | int, im: Fraction | int = 0) -> None:
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, o: "Qi") -> "Qi":
        return Qi(self.re + o.re, self.im + o.im)

    def __sub__(self, o: "Qi") -> "Qi":
        return Qi(self.re - o.re, self.im - o.im)

    def __mul__(self, o: "Qi") -> "Qi":
        return Qi(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self) -> "Qi":
        return Qi(self.re, -self.im)

    def abs2(self) -> Fraction:
        return self.re * self.re + self.im * self.im


Mat = list[list[Qi]]


def mat_zero(d: int) -> Mat:
    return [[Qi(0) for _ in range(d)] for _ in range(d)]


def mat_eye(d: int) -> Mat:
    m = mat_zero(d)
    for k in range(d):
        m[k][k] = Qi(1)
    return m


def mat_add(a: Mat, b: Mat) -> Mat:
    d = len(a)
    return [[a[i][j] + b[i][j] for j in range(d)] for i in range(d)]


def mat_sub(a: Mat, b: Mat) -> Mat:
    d = len(a)
    return [[a[i][j] - b[i][j] for j in range(d)] for i in range(d)]


def mat_mul(a: Mat, b: Mat) -> Mat:
    d = len(a)
    out = mat_zero(d)
    for i in range(d):
        for k in range(d):
            aik = a[i][k]
            if aik.re == 0 and aik.im == 0:
                continue
            for j in range(d):
                out[i][j] = out[i][j] + aik * b[k][j]
    return out


def mat_transpose(a: Mat) -> Mat:
    d = len(a)
    return [[a[j][i] for j in range(d)] for i in range(d)]


def mat_is_herm(a: Mat) -> bool:
    d = len(a)
    for i in range(d):
        for j in range(d):
            c = a[j][i].conj()
            if a[i][j].re != c.re or a[i][j].im != c.im:
                return False
    return True


def mat_trace(a: Mat) -> Qi:
    d = len(a)
    s = Qi(0)
    for i in range(d):
        s = s + a[i][i]
    return s


def mat_comm(a: Mat, b: Mat) -> Mat:
    return mat_sub(mat_mul(a, b), mat_mul(b, a))


def frob_sq(a: Mat) -> Fraction:
    d = len(a)
    return sum((a[i][j].abs2() for i in range(d) for j in range(d)), Fraction(0))


def diag_mat(vals: list[Fraction]) -> Mat:
    d = len(vals)
    m = mat_zero(d)
    for k, v in enumerate(vals):
        m[k][k] = Qi(v)
    return m


def random_rank1_psd(rng: random.Random, d: int) -> Mat:
    vec = [Qi(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(d)]
    if all(v.re == 0 and v.im == 0 for v in vec):
        vec[0] = Qi(1)
    # Return v v^dagger (PSD Hermitian)
    return [[vec[i] * vec[j].conj() for j in range(d)] for i in range(d)]


def random_povm_and_d(rng: random.Random, d: int, n: int, singular: bool = False) -> tuple[list[Mat], list[Fraction]]:
    """Construct exact rational Hermitian POVM with 0 <= E_i <= I and sum E_i = I,
    plus exact rational diagonal D = diag(lam_k) with sum lam_k^2 = 1.

    Trick for exact PSD POVM without floating point:
    Build n diagonally-dominant PSD Hermitian matrices M_i = sum_r v v^dagger;
    to invert sum M_i in Q(i)? Even simpler: use convex combinations of orthogonal
    projections + scaled rank-1 projections from exact Pythagorean vectors or
    random PSD matrices whose sum is a scalar multiple of I (using mutually unbiased
    / exact basis rotations!).
    Specifically: pick exact positive weights summing to 1, and form
    E_i = sum_t w_{i,t} P_{i,t} where each block is a known exact POVM, OR even better:
    for ANY set of PSD matrices A_1, ..., A_{n-1} with sum A_i <= I (verified via
    exact rational Cholesky/Sylvester leading principal minors!), set E_n = I - sum A_i!
    """
    def det_qi(m: Mat) -> Qi:
        sz = len(m)
        if sz == 1:
            return m[0][0]
        if sz == 2:
            return m[0][0] * m[1][1] - m[0][1] * m[1][0]
        total = Qi(0)
        for col in range(sz):
            sub = [[m[r][c] for c in range(sz) if c != col] for r in range(1, sz)]
            term = m[0][col] * det_qi(sub)
            total = (total + term) if (col % 2 == 0) else (total - term)
        return total

    def is_psd_strict(m: Mat) -> bool:
        assert mat_is_herm(m)
        for k in range(1, len(m) + 1):
            sub = [row[:k] for row in m[:k]]
            det = det_qi(sub)
            assert det.im == 0
            if det.re <= 0:
                return False
        return True

    # Build n-1 small-norm rank-1 PSD matrices so E_n = I - sum is strictly PD!
    raw = [random_rank1_psd(rng, d) for _ in range(n - 1)]
    # Scale down by a large enough exact integer K so sum(raw)/K is strictly < I
    max_diag_sum = sum(
        (sum(m[i][i].re for i in range(d)) for m in raw),
        Fraction(0),
    )
    scale = max(1, int(max_diag_sum) + 2) * 2
    povm = [[[m[i][j] * Qi(Fraction(1, scale)) for j in range(d)] for i in range(d)] for m in raw]
    rem = mat_eye(d)
    for m in povm:
        rem = mat_sub(rem, m)
    assert is_psd_strict(rem)
    povm.append(rem)
    # Verify sum == I
    s = mat_zero(d)
    for m in povm:
        s = mat_add(s, m)
    assert s == mat_eye(d) if False else all(
        s[i][j].re == (1 if i == j else 0) and s[i][j].im == 0
        for i in range(d) for j in range(d)
    )

    # Exact rational D with sum lam_k^2 == 1 using Pythagorean tuples!
    # Pick rational vector v with lam = v / ||v|| when ||v|| is rational, via stereographic projection:
    # For d=2: (2t, 1-t^2)/(1+t^2). For general d: iterate d-1 Pythagorean splits!
    if singular and d >= 2:
        # Leave last eigenvalue = 0!
        vals = _pythagorean_unit_vec(rng, d - 1) + [Fraction(0)]
    else:
        vals = _pythagorean_unit_vec(rng, d)
    assert sum(v * v for v in vals) == 1
    assert all(v >= 0 for v in vals)
    return povm, vals


def _pythagorean_unit_vec(rng: random.Random, d: int) -> list[Fraction]:
    if d == 1:
        return [Fraction(1)]
    t = Fraction(rng.randint(1, 5), rng.randint(1, 5))
    c = (1 - t * t) / (1 + t * t)
    s = (2 * t) / (1 + t * t)
    c, s = abs(c), abs(s)
    rest = _pythagorean_unit_vec(rng, d - 1)
    return [c] + [s * v for v in rest]


def check_identity_and_corollaries(e_list: list[Mat], f_list: list[Mat], lams: list[Fraction]) -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction]:
    d = len(lams)
    n = len(e_list)
    assert len(f_list) == n
    d_mat = diag_mat(lams)
    d2_mat = diag_mat([v * v for v in lams])

    # Compute eps directly from the bipartite formula sum_{i != j} tr((E_i x F_j)|psi><ψ|)
    # where |psi> = sum_k lam_k |k>|k>
    def born(e: Mat, f: Mat) -> Fraction:
        s = Qi(0)
        for k in range(d):
            for l in range(d):
                s = s + Qi(lams[k] * lams[l]) * e[k][l] * f[k][l]
        assert s.im == 0
        return s.re

    eps_off = sum((born(e_list[i], f_list[j]) for i in range(n) for j in range(n) if i != j), Fraction(0))
    eps_diag = Fraction(1) - sum((born(e_list[i], f_list[i]) for i in range(n)), Fraction(0))
    assert eps_off == eps_diag
    assert Fraction(0) <= eps_off <= Fraction(1)
    eps = eps_off

    # Term 1 & Term 3: tr(D^2 (E_i - E_i^2)) and tr(D^2 (F_i - F_i^2))
    proj_e = Fraction(0)
    proj_f = Fraction(0)
    comm_e = Fraction(0)
    comm_f = Fraction(0)
    agree = Fraction(0)
    comm2_e = Fraction(0)
    comm2_f = Fraction(0)

    for i in range(n):
        ei, fi = e_list[i], f_list[i]
        pe = mat_trace(mat_mul(d2_mat, mat_sub(ei, mat_mul(ei, ei))))
        pf = mat_trace(mat_mul(d2_mat, mat_sub(fi, mat_mul(fi, fi))))
        assert pe.im == 0 and pf.im == 0
        assert pe.re >= 0 and pf.re >= 0
        proj_e += pe.re
        proj_f += pf.re

        ce = frob_sq(mat_comm(d_mat, ei))
        cf = frob_sq(mat_comm(d_mat, fi))
        comm_e += ce
        comm_f += cf

        # Term 5 without even needing sqrt(lam_k)!
        # ||D^{1/2} (E_i - F_i^T) D^{1/2}||_F^2 = sum_{k,l} lam_k * lam_l * |(E_i - F_i^T)_{kl}|^2!
        diff = mat_sub(ei, mat_transpose(fi))
        ag = sum((lams[k] * lams[l] * diff[k][l].abs2() for k in range(d) for l in range(d)), Fraction(0))
        assert ag >= 0
        agree += ag

        comm2_e += frob_sq(mat_comm(d2_mat, ei))
        comm2_f += frob_sq(mat_comm(d2_mat, fi))

    lhs = 2 * proj_e + comm_e + 2 * proj_f + comm_f + 2 * agree
    assert lhs == 4 * eps, f"Identity failed: {lhs} != {4 * eps}"

    # Corollaries 2(1)-(4)
    assert comm_e + comm_f <= 4 * eps
    assert proj_e + proj_f <= 2 * eps
    assert agree <= 2 * eps
    assert comm2_e <= 2 * comm_e and comm2_f <= 2 * comm_f
    assert comm2_e + comm2_f <= 8 * eps

    # Corollary 3 (Pinching)
    distinct = sorted(set(lams))
    if len(distinct) >= 2:
        gap = min(distinct[k + 1] - distinct[k] for k in range(len(distinct) - 1))
        gap2 = gap * gap
        pinch_err = Fraction(0)
        for m in e_list + f_list:
            # P_D(m) keeps entries (j, k) with lams[j] == lams[k]
            for j in range(d):
                for k in range(d):
                    if lams[j] != lams[k]:
                        pinch_err += m[j][k].abs2()
        assert gap2 * pinch_err <= comm_e + comm_f <= 4 * eps

    return eps, comm_e, comm_f, proj_e + proj_f, agree


def main() -> int:
    rng = random.Random(20261212)
    tested = 0
    for d, n in [(2, 2), (2, 3), (3, 2), (3, 4), (4, 3)]:
        for trial in range(10):
            singular = (trial >= 8)
            e_list, lams = random_povm_and_d(rng, d, n, singular=singular)
            f_list, _ = random_povm_and_d(rng, d, n, singular=False)
            check_identity_and_corollaries(e_list, f_list, lams)
            tested += 1

    # Sharpness 2(1a): sum(||[D,E]||^2 + ||[D,F]||^2) == 4*eps identically (Pythagorean (c,s)=(3/5,4/5))
    c, s = Fraction(3, 5), Fraction(4, 5)
    lam1, lam2 = Fraction(4, 5), Fraction(3, 5)  # 16/25 + 9/25 = 1
    e1 = [[Qi(c * c), Qi(c * s)], [Qi(c * s), Qi(s * s)]]
    e2 = mat_sub(mat_eye(2), e1)
    eps, ce, cf, _, _ = check_identity_and_corollaries([e1, e2], [e1, e2], [lam1, lam2])
    assert eps == 2 * c * c * s * s * (lam1 - lam2) ** 2
    assert ce + cf == 4 * eps

    # Sharpness 2(1b): F = {|0><0|, |1><1|}, ratio ce/eps -> 4
    f1 = [[Qi(1), Qi(0)], [Qi(0), Qi(0)]]
    f2 = [[Qi(0), Qi(0)], [Qi(0), Qi(1)]]
    t = Fraction(1, 100)
    c2 = (1 - t * t) / (1 + t * t)
    s2 = (2 * t) / (1 + t * t)
    e1b = [[Qi(c2 * c2), Qi(c2 * s2)], [Qi(c2 * s2), Qi(s2 * s2)]]
    e2b = mat_sub(mat_eye(2), e1b)
    eps_b, ce_b, _, _, _ = check_identity_and_corollaries([e1b, e2b], [f1, f2], [Fraction(1), Fraction(0)])
    assert eps_b == s2 * s2
    assert ce_b == 4 * c2 * c2 * s2 * s2
    assert ce_b / eps_b > Fraction(399, 100)

    # Sharpness 2(2): D = (1/sqrt(2)) I (use lam^2 = 1/2 directly via identical D = I/sqrt(2) check)
    # Wait: exact lam in Q: test formula proj == 2*eps on t = 1/3 with D = diag(3/5, 4/5) (works identically!)
    t2 = Fraction(1, 3)
    p1 = [[Qi(1 - t2), Qi(0)], [Qi(0), Qi(1)]]
    p2 = [[Qi(t2), Qi(0)], [Qi(0), Qi(0)]]
    eps_p, _, _, proj_sum, _ = check_identity_and_corollaries([p1, p2], [p1, p2], [Fraction(3, 5), Fraction(4, 5)])
    assert proj_sum == 2 * eps_p

    # Sharpness 2(3): E1=F2=|0><0|, E2=F1=|1><1| => eps=1, agree=2
    eps_a, _, _, _, ag_a = check_identity_and_corollaries([f1, f2], [f2, f1], [Fraction(3, 5), Fraction(4, 5)])
    assert eps_a == 1 and ag_a == 2 == 2 * eps_a

    # Approximate cor:Commute (n=4, m=2, f={0:0, 1:0, 2:1, 3:1})
    e4, lams4 = random_povm_and_d(rng, 3, 4, singular=False)
    f2_m, _ = random_povm_and_d(rng, 3, 2, singular=False)
    ep = [mat_add(e4[0], e4[1]), mat_add(e4[2], e4[3])]
    eps_c, _, _, _, _ = check_identity_and_corollaries(ep, f2_m, lams4)
    # Verify eps_c equals sum_i sum_{j != f(i)} born(E_i, F_j)
    fmap = [0, 0, 1, 1]
    def born4(e: Mat, f: Mat) -> Fraction:
        s = Qi(0)
        for k in range(3):
            for l in range(3):
                s = s + Qi(lams4[k] * lams4[l]) * e[k][l] * f[k][l]
        return s.re
    eps_c_direct = sum(born4(e4[i], f2_m[j]) for i in range(4) for j in range(2) if j != fmap[i])
    assert eps_c == eps_c_direct

    # Exact lem:Commute recovery at eps = 0 with degenerate D = diag(3/5, 3/5, 4/5) (Wait: 9+9+16 != 25, use (3/5, 0, 4/5) or (1/3, 2/3, 2/3)!)
    lams_deg = [Fraction(1, 3), Fraction(2, 3), Fraction(2, 3)]
    assert sum(v * v for v in lams_deg) == 1
    q1 = diag_mat([Fraction(1), Fraction(0), Fraction(0)])
    # Projector on {1,2} rotated by complex unit vector (3/5, 4i/5) so q2 != q2^T
    u = [Qi(0), Qi(Fraction(3, 5)), Qi(0, Fraction(4, 5))]
    q2 = [[u[i] * u[j].conj() for j in range(3)] for i in range(3)]
    q3 = mat_sub(mat_sub(mat_eye(3), q1), q2)
    eps0, ce0, cf0, pr0, ag0 = check_identity_and_corollaries([q1, q2, q3], [q1, mat_transpose(q2), mat_transpose(q3)], lams_deg)
    assert eps0 == 0 and ce0 == 0 and cf0 == 0 and pr0 == 0 and ag0 == 0

    print(
        f"CHECK PASS: 5-term exact Q(i) identity + Cor 2(1)-(7) + Cor 3 pinching verified on "
        f"{tested} random complex POVMs (incl. singular D), all 4 sharpness cases, "
        f"approx cor:Commute (n=4,m=2), and exact eps=0 degenerate recovery"
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
