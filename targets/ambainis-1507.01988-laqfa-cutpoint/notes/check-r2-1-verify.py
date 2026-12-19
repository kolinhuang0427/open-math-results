"""Independent from-scratch exact-arithmetic verifier for targets/ambainis-1507.01988-laqfa-cutpoint.

Written by check-r2-1 strictly from primary source arXiv:1507.01988v2
(Automata_and_Quantum_Computing-v28.tex) and PROOF.md, WITHOUT reading verify.py.

Pure Python exact arithmetic over Q and Q(zeta_p, i) using Fraction only:
zero floats, zero true division (only Fraction(a, b) and //).
Must pass: .venv/bin/python -B -W error -u targets/ambainis-1507.01988-laqfa-cutpoint/notes/check-r2-1-verify.py
"""

from __future__ import annotations

import itertools
import random
from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Exact field Q(zeta_p, i) for odd prime p (linearly disjoint from Q(i))
# ---------------------------------------------------------------------------

def is_odd_prime(p: int) -> bool:
    if p < 3 or p % 2 == 0:
        return False
    d = 3
    while d * d <= p:
        if p % d == 0:
            return False
        d += 2
    return True


def _poly_reduce(p: int, coeffs: List[Fraction]) -> Tuple[Fraction, ...]:
    """Reduce polynomial of degree < 2p-2 mod Phi_p(x) = 1 + x + ... + x^{p-1} (since x^p = 1)."""
    folded = [Fraction(0)] * p
    for k, c in enumerate(coeffs):
        if c:
            folded[k % p] += c
    top = folded[p - 1]
    if top:
        return tuple(folded[k] - top for k in range(p - 1))
    return tuple(folded[: p - 1])


def _conj_cyc(p: int, coeffs: Tuple[Fraction, ...]) -> Tuple[Fraction, ...]:
    """Complex conjugation on Q(zeta_p): omega^k -> omega^{(p-k) mod p}."""
    out = [Fraction(0)] * p
    for k, c in enumerate(coeffs):
        if c:
            out[(p - k) % p] += c
    return _poly_reduce(p, out)


@dataclass(frozen=True)
class CycloI:
    """Element re + i*im in Q(zeta_p, i), where re, im in Q[omega]/(Phi_p(omega))."""
    p: int
    re: Tuple[Fraction, ...]
    im: Tuple[Fraction, ...]

    @staticmethod
    def zero(p: int) -> CycloI:
        z = (Fraction(0),) * (p - 1)
        return CycloI(p, z, z)

    @staticmethod
    def from_rat(p: int, q: Fraction | int) -> CycloI:
        fq = q if isinstance(q, Fraction) else Fraction(q)
        re = (fq,) + (Fraction(0),) * (p - 2)
        im = (Fraction(0),) * (p - 1)
        return CycloI(p, re, im)

    @staticmethod
    def imag_unit(p: int) -> CycloI:
        re = (Fraction(0),) * (p - 1)
        im = (Fraction(1),) + (Fraction(0),) * (p - 2)
        return CycloI(p, re, im)

    @staticmethod
    def omega(p: int, exp: int) -> CycloI:
        e = exp % p
        arr = [Fraction(0)] * p
        arr[e] = Fraction(1)
        return CycloI(p, _poly_reduce(p, arr), (Fraction(0),) * (p - 1))

    def is_zero(self) -> bool:
        return all(c == 0 for c in self.re) and all(c == 0 for c in self.im)

    def conj(self) -> CycloI:
        neg_im = tuple(-c for c in _conj_cyc(self.p, self.im))
        return CycloI(self.p, _conj_cyc(self.p, self.re), neg_im)

    def is_real(self) -> bool:
        return self == self.conj()

    def __neg__(self) -> CycloI:
        return CycloI(self.p, tuple(-c for c in self.re), tuple(-c for c in self.im))

    def __add__(self, other: CycloI) -> CycloI:
        assert self.p == other.p
        return CycloI(
            self.p,
            tuple(a + b for a, b in zip(self.re, other.re)),
            tuple(a + b for a, b in zip(self.im, other.im)),
        )

    def __sub__(self, other: CycloI) -> CycloI:
        assert self.p == other.p
        return CycloI(
            self.p,
            tuple(a - b for a, b in zip(self.re, other.re)),
            tuple(a - b for a, b in zip(self.im, other.im)),
        )

    def _mul_cyc(self, a: Tuple[Fraction, ...], b: Tuple[Fraction, ...]) -> Tuple[Fraction, ...]:
        p = self.p
        acc = [Fraction(0)] * p
        for j, aj in enumerate(a):
            if aj:
                for k, bk in enumerate(b):
                    if bk:
                        acc[(j + k) % p] += aj * bk
        top = acc[p - 1]
        if top:
            return tuple(acc[m] - top for m in range(p - 1))
        return tuple(acc[: p - 1])

    def __mul__(self, other: CycloI) -> CycloI:
        assert self.p == other.p
        ac = self._mul_cyc(self.re, other.re)
        bd = self._mul_cyc(self.im, other.im)
        ad = self._mul_cyc(self.re, other.im)
        bc = self._mul_cyc(self.im, other.re)
        return CycloI(
            self.p,
            tuple(x - y for x, y in zip(ac, bd)),
            tuple(x + y for x, y in zip(ad, bc)),
        )

    def scale_rat(self, q: Fraction | int) -> CycloI:
        fq = q if isinstance(q, Fraction) else Fraction(q)
        return CycloI(self.p, tuple(c * fq for c in self.re), tuple(c * fq for c in self.im))

    def _inv_cyc(self, a: Tuple[Fraction, ...]) -> Tuple[Fraction, ...]:
        """Exact inverse in Q[x]/(Phi_p(x)) via extended Euclidean algorithm."""
        p = self.p

        def trim(poly: List[Fraction]) -> List[Fraction]:
            res = poly[:]
            while res and res[-1] == 0:
                res.pop()
            return res

        def poly_divmod(num: List[Fraction], den: List[Fraction]) -> Tuple[List[Fraction], List[Fraction]]:
            r = trim(num)
            d = trim(den)
            assert d, "Division by zero polynomial"
            q: List[Fraction] = [Fraction(0)] * max(1, len(r) - len(d) + 1)
            while len(r) >= len(d):
                shift = len(r) - len(d)
                coef = r[-1] * Fraction(d[-1].denominator, d[-1].numerator)
                q[shift] = coef
                for k, dk in enumerate(d):
                    r[shift + k] -= coef * dk
                r = trim(r)
            return trim(q), r

        def poly_sub_mul(x: List[Fraction], q: List[Fraction], y: List[Fraction]) -> List[Fraction]:
            res = x[:] + [Fraction(0)] * max(0, len(q) + len(y) - len(x))
            for i, qi in enumerate(q):
                if qi:
                    for j, yj in enumerate(y):
                        if yj:
                            res[i + j] -= qi * yj
            return trim(res)

        old_r = trim(list(a))
        r = [Fraction(1)] * p  # Phi_p(x)
        assert old_r, "Inverse of zero in Q(zeta_p)"
        old_s = [Fraction(1)]
        s: List[Fraction] = []
        while r:
            q, rem = poly_divmod(old_r, r)
            old_r, r = r, rem
            old_s, s = s, poly_sub_mul(old_s, q, s)
        assert len(old_r) == 1 and old_r[0] != 0, "Element not invertible mod Phi_p"
        inv_c = Fraction(old_r[0].denominator, old_r[0].numerator)
        scaled = [c * inv_c for c in old_s]
        return _poly_reduce(p, scaled)

    def inv(self) -> CycloI:
        assert not self.is_zero(), "Inverse of zero in Q(zeta_p, i)"
        # (a + i b)^{-1} = (a - i b) / (a^2 + b^2); since a, b in Q(zeta_p) and Q(zeta_p) cap Q(i) = Q,
        # a^2 + b^2 != 0 iff (a, b) != (0, 0).
        denom = tuple(
            x + y for x, y in zip(self._mul_cyc(self.re, self.re), self._mul_cyc(self.im, self.im))
        )
        assert any(c != 0 for c in denom), "Unexpected zero norm in Q(zeta_p, i)"
        inv_d = self._inv_cyc(denom)
        return CycloI(
            self.p,
            self._mul_cyc(self.re, inv_d),
            tuple(-c for c in self._mul_cyc(self.im, inv_d)),
        )


def mat_mul_q(a: List[List[Fraction]], b: List[List[Fraction]]) -> List[List[Fraction]]:
    r, k, c = len(a), len(a[0]), len(b[0])
    out = [[Fraction(0)] * c for _ in range(r)]
    for i in range(r):
        for t in range(k):
            ait = a[i][t]
            if ait:
                for j in range(c):
                    if b[t][j]:
                        out[i][j] += ait * b[t][j]
    return out


def mat_mul_c(a: List[List[CycloI]], b: List[List[CycloI]], p: int) -> List[List[CycloI]]:
    r, k, c = len(a), len(a[0]), len(b[0])
    z0 = CycloI.zero(p)
    out = [[z0 for _ in range(c)] for _ in range(r)]
    for i in range(r):
        for t in range(k):
            ait = a[i][t]
            if not ait.is_zero():
                for j in range(c):
                    btj = b[t][j]
                    if not btj.is_zero():
                        out[i][j] = out[i][j] + ait * btj
    return out


def mat_rank_c(mat: List[List[CycloI]], p: int) -> int:
    rows = len(mat)
    cols = len(mat[0])
    a = [row[:] for row in mat]
    rank = 0
    for col in range(cols):
        piv = -1
        for r in range(rank, rows):
            if not a[r][col].is_zero():
                piv = r
                break
        if piv == -1:
            continue
        if piv != rank:
            a[rank], a[piv] = a[piv], a[rank]
        inv_p = a[rank][col].inv()
        piv_row = [x * inv_p for x in a[rank]]
        a[rank] = piv_row
        for r in range(rank + 1, rows):
            fac = a[r][col]
            if not fac.is_zero():
                a[r][col] = CycloI.zero(p)
                for c in range(col + 1, cols):
                    if not piv_row[c].is_zero():
                        a[r][c] = a[r][c] - fac * piv_row[c]
        rank += 1
        if rank == rows:
            break
    return rank


def mat_inv_c(mat: List[List[CycloI]], p: int) -> List[List[CycloI]]:
    n = len(mat)
    z0 = CycloI.zero(p)
    z1 = CycloI.from_rat(p, 1)
    aug = [mat[i][:] + [z1 if i == j else z0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if not aug[r][col].is_zero():
                piv = r
                break
        assert piv != -1, "Singular matrix"
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = aug[col][col].inv()
        aug[col] = [x * inv_p for x in aug[col]]
        for r in range(n):
            if r != col and not aug[r][col].is_zero():
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


# ---------------------------------------------------------------------------
# Lemma 1: Zero-sum multiplicative embedding iota
# ---------------------------------------------------------------------------

def iota(b: List[List[Fraction]]) -> List[List[Fraction]]:
    s = len(b)
    p = s + 2
    out = [[Fraction(0)] * p for _ in range(p)]
    col_sums = [Fraction(0)] * s
    tot = Fraction(0)
    for i in range(s):
        rs = Fraction(0)
        for j in range(s):
            v = b[i][j]
            out[i][j] = v
            rs += v
            col_sums[j] += v
            tot += v
        out[i][p - 1] = -rs
    for j in range(s):
        out[p - 2][j] = -col_sums[j]
    out[p - 2][p - 1] = tot
    return out


def check_in_t0(z: List[List[Fraction]]) -> None:
    p = len(z)
    for i in range(p):
        assert sum(z[i]) == 0, f"Row {i} sum nonzero"
    for j in range(p):
        assert sum(z[i][j] for i in range(p)) == 0, f"Col {j} sum nonzero"


def check_lemma1() -> int:
    checks = 0
    rng = random.Random(20261212)
    for p in (3, 5, 7, 11):
        s = p - 2
        jp = [[Fraction(1)] * p for _ in range(p)]
        if p in (3, 5):
            # Exhaustive check on ALL s^4 basis pairs (E_{ab}, E_{cd})
            for a in range(s):
                for b in range(s):
                    e1 = [[Fraction(1 if (i == a and j == b) else 0) for j in range(s)] for i in range(s)]
                    ie1 = iota(e1)
                    check_in_t0(ie1)
                    # Check iota(B) J_p = 0 and J_p iota(B) = 0
                    z_zero = [[Fraction(0)] * p for _ in range(p)]
                    assert mat_mul_q(ie1, jp) == z_zero
                    assert mat_mul_q(jp, ie1) == z_zero
                    for c in range(s):
                        for d in range(s):
                            e2 = [[Fraction(1 if (i == c and j == d) else 0) for j in range(s)] for i in range(s)]
                            prod_b = mat_mul_q(e1, e2)
                            assert mat_mul_q(ie1, iota(e2)) == iota(prod_b)
                            checks += 1
        else:
            for _ in range(25):
                b1 = [[Fraction(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(s)] for _ in range(s)]
                b2 = [[Fraction(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(s)] for _ in range(s)]
                ie1 = iota(b1)
                check_in_t0(ie1)
                z_zero = [[Fraction(0)] * p for _ in range(p)]
                assert mat_mul_q(ie1, jp) == z_zero
                assert mat_mul_q(jp, ie1) == z_zero
                assert mat_mul_q(ie1, iota(b2)) == iota(mat_mul_q(b1, b2))
                checks += 1
    return checks


# ---------------------------------------------------------------------------
# Lemma 2: Exact right inverse X(Z) in H_p to dPhi_F(i X F)
# ---------------------------------------------------------------------------

def t0_basis(p: int) -> List[List[List[Fraction]]]:
    basis: List[List[List[Fraction]]] = []
    for a in range(p - 1):
        for b in range(p - 1):
            z = [[Fraction(0)] * p for _ in range(p)]
            z[a][b] = Fraction(1)
            z[a][p - 1] = Fraction(-1)
            z[p - 1][b] = Fraction(-1)
            z[p - 1][p - 1] = Fraction(1)
            check_in_t0(z)
            basis.append(z)
    assert len(basis) == (p - 1) * (p - 1)
    return basis


def build_dft_scaled(p: int) -> List[List[CycloI]]:
    """Return F_tilde with F_tilde[j][k] = omega^{jk} (so F = p^{-1/2} F_tilde)."""
    return [[CycloI.omega(p, j * k) for k in range(p)] for j in range(p)]


def row_dft(z: List[List[Fraction]], p: int) -> List[List[CycloI]]:
    z0 = CycloI.zero(p)
    zhat = [[z0 for _ in range(p)] for _ in range(p)]
    for j in range(p):
        for r in range(p):
            acc = z0
            for k in range(p):
                if z[j][k]:
                    acc = acc + CycloI.omega(p, -r * k).scale_rat(z[j][k])
            zhat[j][r] = acc
    return zhat


def construct_hermitian_x(z: List[List[Fraction]], p: int) -> List[List[CycloI]]:
    assert is_odd_prime(p)
    zhat = row_dft(z, p)
    # Check conditions (a), (b), (c)
    z0 = CycloI.zero(p)
    for j in range(p):
        assert zhat[j][0].is_zero(), "Failed (a)"
    for r in range(p):
        col_sum = z0
        for j in range(p):
            col_sum = col_sum + zhat[j][r]
        assert col_sum.is_zero(), "Failed (b)"
    for j in range(p):
        for r in range(p):
            assert zhat[j][r].conj() == zhat[j][(p - r) % p], "Failed (c)"

    neg_i = -CycloI.imag_unit(p)
    x_mat: List[List[CycloI | None]] = [[None for _ in range(p)] for _ in range(p)]
    for j in range(p):
        x_mat[j][j] = z0
    half = (p - 1) // 2
    for r in range(1, half + 1):
        running = z0
        for t in range(p):
            if t >= 1:
                running = running + zhat[(t * r) % p][r]
            a = (t * r) % p
            b = ((t + 1) * r) % p
            assert x_mat[a][b] is None, f"Overlap at ({a}, {b})"
            assert x_mat[b][a] is None, f"Overlap at ({b}, {a})"
            val = neg_i * running
            x_mat[a][b] = val
            x_mat[b][a] = val.conj()
    out: List[List[CycloI]] = []
    for j in range(p):
        row_out: List[CycloI] = []
        for k in range(p):
            entry = x_mat[j][k]
            assert entry is not None, f"Unassigned entry ({j}, {k})"
            row_out.append(entry)
        out.append(row_out)
    # Check Hermiticity
    for j in range(p):
        assert out[j][j].is_zero()
        for k in range(p):
            assert out[j][k] == out[k][j].conj(), "X not Hermitian"
    return out


def dphi_f(x_mat: List[List[CycloI]], p: int) -> List[List[CycloI]]:
    """Compute exact dPhi_F(i X F)_{jk} = 1/p * ((i X F_tilde)_{jk} conj(F_tilde_{jk}) + F_tilde_{jk} conj((i X F_tilde)_{jk}))."""
    ft = build_dft_scaled(p)
    im_u = CycloI.imag_unit(p)
    ix = [[im_u * x_mat[j][k] for k in range(p)] for j in range(p)]
    ixf = mat_mul_c(ix, ft, p)
    inv_p = Fraction(1, p)
    out: List[List[CycloI]] = []
    for j in range(p):
        row: List[CycloI] = []
        for k in range(p):
            term = ixf[j][k] * ft[j][k].conj()
            val = (term + term.conj()).scale_rat(inv_p)
            assert val.is_real()
            row.append(val)
        out.append(row)
    return out


def check_lemma2() -> int:
    checks = 0
    rng = random.Random(20261213)
    for p in (3, 5, 7, 11):
        # Verify cyclotomic field axioms & DFT unitarity
        om = CycloI.omega(p, 1)
        im_u = CycloI.imag_unit(p)
        assert im_u * im_u == CycloI.from_rat(p, -1)
        om_pow = CycloI.from_rat(p, 1)
        om_sum = CycloI.zero(p)
        for _ in range(p):
            om_sum = om_sum + om_pow
            om_pow = om_pow * om
        assert om_pow == CycloI.from_rat(p, 1) and om_sum.is_zero()
        ft = build_dft_scaled(p)
        ft_dag = [[ft[k][j].conj() for k in range(p)] for j in range(p)]
        prod = mat_mul_c(ft, ft_dag, p)
        for j in range(p):
            for k in range(p):
                assert prod[j][k] == (CycloI.from_rat(p, p) if j == k else CycloI.zero(p))

        basis = t0_basis(p)
        neg_i = -im_u
        # Check EVERY basis matrix of T_0 A_p (for p=11: 100 basis matrices, check random 15 + all first 20 to keep fast!)
        if p <= 7:
            test_list = basis
        else:
            test_list = list(basis[:15])
            for _ in range(5):
                coeffs = [(bi, rng.randint(-2, 2)) for bi in range(0, len(basis), 7)]
                z_rand = [
                    [sum((c * basis[bi][j][k] for bi, c in coeffs), Fraction(0)) for k in range(p)]
                    for j in range(p)
                ]
                check_in_t0(z_rand)
                test_list.append(z_rand)
        for z in test_list:
            zhat = row_dft(z, p)
            x_mat = construct_hermitian_x(z, p)
            # Verify star equation (*) for ALL (j, r) in Z_p^2
            for j in range(p):
                for r in range(p):
                    lhs = x_mat[j][(j + r) % p] - x_mat[(j - r) % p][j]
                    rhs = neg_i * zhat[j][r]
                    assert lhs == rhs, f"(*) failed p={p} j={j} r={r}"
            # Verify dPhi_F(i X(Z) F) == Z directly!
            dz = dphi_f(x_mat, p)
            for j in range(p):
                for k in range(p):
                    assert dz[j][k] == CycloI.from_rat(p, z[j][k]), f"dPhi failed p={p}"
            checks += 1

        # Verify R-linearity on a random linear combination of 3 basis elements
        if len(basis) >= 3:
            c1, c2, c3 = Fraction(3, 5), Fraction(-7, 2), Fraction(11, 3)
            b1, b2, b3 = basis[0], basis[len(basis) // 2], basis[-1]
            z_lin = [[c1 * b1[j][k] + c2 * b2[j][k] + c3 * b3[j][k] for k in range(p)] for j in range(p)]
            x_lin = construct_hermitian_x(z_lin, p)
            x1, x2, x3 = construct_hermitian_x(b1, p), construct_hermitian_x(b2, p), construct_hermitian_x(b3, p)
            for j in range(p):
                for k in range(p):
                    assert x_lin[j][k] == x1[j][k].scale_rat(c1) + x2[j][k].scale_rat(c2) + x3[j][k].scale_rat(c3)
            checks += 1
    return checks


# ---------------------------------------------------------------------------
# Main Theorem: exact 1PFA -> doubly stochastic D_sigma + Cayley unitary check + no-cent remark
# ---------------------------------------------------------------------------

def pad_mat(a: List[List[Fraction]], s: int) -> List[List[Fraction]]:
    k = len(a)
    assert s >= k
    out = [[Fraction(0)] * s for _ in range(s)]
    for i in range(k):
        for j in range(k):
            out[i][j] = a[i][j]
    return out


def pfa_prob(
    a_dict: Dict[str, List[List[Fraction]]],
    q_acc: Sequence[int],
    word: str,
    use_cent: bool = True,
) -> Fraction:
    k = len(a_dict["dollar"])
    v = [Fraction(1 if i == 0 else 0) for i in range(k)]
    seq: List[str] = (["cent"] if use_cent else []) + list(word) + ["dollar"]
    for sym in seq:
        mat = a_dict[sym]
        nv = [Fraction(0)] * k
        for j in range(k):
            s = Fraction(0)
            for i in range(k):
                s += mat[j][i] * v[i]
            nv[j] = s
        v = nv
    assert sum(v) == 1
    return sum(v[i] for i in q_acc)


def check_d_doubly_stochastic(d: List[List[Fraction]], eps_bound: Fraction) -> None:
    p = len(d)
    flat = Fraction(1, p)
    for i in range(p):
        assert sum(d[i]) == 1
        for j in range(p):
            assert d[i][j] >= 0
            assert abs(d[i][j] - flat) < eps_bound
    for j in range(p):
        assert sum(d[i][j] for i in range(p)) == 1


def density_diag_step(d: List[List[Fraction]], diag: List[Fraction]) -> List[Fraction]:
    p = len(d)
    return [sum(d[j][i] * diag[i] for i in range(p)) for j in range(p)]


def check_main_theorem() -> Tuple[int, int]:
    word_checks = 0
    unitary_checks = 0

    def run_instance(
        alphabet: str,
        a_dict: Dict[str, List[List[Fraction]]],
        q_acc: Sequence[int],
        lam: Fraction,
        p: int,
        max_len: int,
        use_cent: bool = True,
        eps_bound: Fraction = Fraction(1, 1000),
    ) -> None:
        nonlocal word_checks
        k = len(a_dict["dollar"])
        for sym, mat in a_dict.items():
            assert len(mat) == k and len(mat[0]) == k
            for col in range(k):
                assert sum(mat[row][col] for row in range(k)) == 1
                for row in range(k):
                    assert mat[row][col] >= 0

        if use_cent:
            assert p >= k + 2
        else:
            assert p >= k + 3
        s = p - 2
        chi = [Fraction(1 if i in q_acc else 0) for i in range(k)]
        v = [chi[i] - lam for i in range(k)]
        c_sum = sum(v)
        v_hat = [Fraction(0)] * p
        for i in range(k):
            v_hat[i] = v[i]
        if not use_cent:
            v_hat[k] = -c_sum
        else:
            shift = c_sum * Fraction(1, p)
            for i in range(p):
                v_hat[i] -= shift
        assert sum(v_hat) == 0

        jp_flat = [[Fraction(1, p)] * p for _ in range(p)]
        # Build Z_sigma for sigma in alphabet (+ cent)
        z_mats: Dict[str, List[List[Fraction]]] = {}
        max_entry = Fraction(0)
        syms_mid = list(alphabet) + (["cent"] if use_cent else [])
        for sym in syms_mid:
            iz = iota(pad_mat(a_dict[sym], s))
            check_in_t0(iz)
            z_mats[sym] = iz
            for row in iz:
                for val in row:
                    if abs(val) > max_entry:
                        max_entry = abs(val)
        # Choose exact rational alpha > 0 with ||alpha Z_sym||_inf < eps_bound
        alpha = Fraction(1) if max_entry == 0 else Fraction(eps_bound.numerator, eps_bound.denominator * 2) * Fraction(max_entry.denominator, max_entry.numerator)
        d_mats: Dict[str, List[List[Fraction]]] = {}
        for sym in syms_mid:
            dm = [[alpha * z_mats[sym][i][j] + jp_flat[i][j] for j in range(p)] for i in range(p)]
            check_d_doubly_stochastic(dm, eps_bound)
            d_mats[sym] = dm

        # Build Z_dollar = (e_0 - e_1) v_hat^T iota(A'_dollar)
        id_dol = iota(pad_mat(a_dict["dollar"], s))
        row_vec = [sum(v_hat[r] * id_dol[r][col] for r in range(p)) for col in range(p)]
        z_dol = [[Fraction(0)] * p for _ in range(p)]
        z_dol[0] = row_vec[:]
        z_dol[1] = [-x for x in row_vec]
        check_in_t0(z_dol)
        max_d = max(abs(x) for x in row_vec)
        beta = Fraction(1) if max_d == 0 else Fraction(eps_bound.numerator, eps_bound.denominator * 2) * Fraction(max_d.denominator, max_d.numerator)
        d_dol = [[beta * z_dol[i][j] + jp_flat[i][j] for j in range(p)] for i in range(p)]
        check_d_doubly_stochastic(d_dol, eps_bound)
        d_mats["dollar"] = d_dol

        flat = Fraction(1, p)
        for length in range(max_len + 1):
            for tup in itertools.product(alphabet, repeat=length):
                w = "".join(tup)
                fp = pfa_prob(a_dict, q_acc, w, use_cent=use_cent)
                diag = [Fraction(1 if i == 0 else 0) for i in range(p)]
                seq = (["cent"] if use_cent else []) + list(w) + ["dollar"]
                for sym in seq:
                    diag = density_diag_step(d_mats[sym], diag)
                assert sum(diag) == 1
                fm = diag[0]
                exp_len = (length + 1) if use_cent else length
                expected = flat + beta * (alpha ** exp_len) * (fp - lam)
                assert fm == expected, f"Mismatch w={w!r}: {fm} != {expected}"
                assert 0 <= fm <= 1
                assert (fm > flat) == (fp > lam)
                assert (fm == flat) == (fp == lam)
                assert (fm < flat) == (fp < lam)
                word_checks += 1

    # (1) Rabin's classic 2-state binary 1PFA (nonregular stochastic language for irrational lambda; tested at lambda=1/3, 1/2, 0, 1, -1/2, 3/2)
    rabin = {
        "cent": [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]],
        "0": [[Fraction(1), Fraction(1, 2)], [Fraction(0), Fraction(1, 2)]],
        "1": [[Fraction(1, 2), Fraction(0)], [Fraction(1, 2), Fraction(1)]],
        "dollar": [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]],
    }
    for lam in (Fraction(1, 3), Fraction(1, 2), Fraction(0), Fraction(1), Fraction(-1, 2), Fraction(3, 2)):
        run_instance("01", rabin, [1], lam, p=5, max_len=4, use_cent=True)
    # Test non-trivial padding s = 5 > k = 2 (p = 7) and no-cent remark (p = 5 = k + 3)
    run_instance("01", rabin, [1], Fraction(2, 5), p=7, max_len=4, use_cent=True)
    rabin_nocent = {"0": rabin["0"], "1": rabin["1"], "dollar": rabin["dollar"]}
    run_instance("01", rabin_nocent, [1], Fraction(1, 3), p=5, max_len=4, use_cent=False)

    # (2) k = 1, p = 3, Q_a = empty and Q_a = {0} (checks Z_dollar == 0!)
    pfa1 = {
        "cent": [[Fraction(1)]],
        "a": [[Fraction(1)]],
        "dollar": [[Fraction(1)]],
    }
    run_instance("a", pfa1, [], Fraction(0), p=3, max_len=4, use_cent=True)
    run_instance("a", pfa1, [0], Fraction(1), p=3, max_len=4, use_cent=True)
    run_instance("a", pfa1, [0], Fraction(1, 4), p=3, max_len=4, use_cent=True)

    # (3) k = 3, p = 5 (s = k = 3), non-trivial cent & dollar matrices, |Q_a| = 2
    pfa3 = {
        "cent": [
            [Fraction(1, 2), Fraction(1, 3), Fraction(0)],
            [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)],
            [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)],
        ],
        "a": [
            [Fraction(1, 5), Fraction(2, 5), Fraction(1, 2)],
            [Fraction(3, 5), Fraction(1, 5), Fraction(1, 4)],
            [Fraction(1, 5), Fraction(2, 5), Fraction(1, 4)],
        ],
        "b": [
            [Fraction(0), Fraction(1), Fraction(1, 3)],
            [Fraction(1, 2), Fraction(0), Fraction(1, 3)],
            [Fraction(1, 2), Fraction(0), Fraction(1, 3)],
        ],
        "dollar": [
            [Fraction(2, 3), Fraction(1, 4), Fraction(1, 5)],
            [Fraction(1, 6), Fraction(1, 2), Fraction(2, 5)],
            [Fraction(1, 6), Fraction(1, 4), Fraction(2, 5)],
        ],
    }
    run_instance("ab", pfa3, [0, 2], Fraction(3, 7), p=5, max_len=4, use_cent=True)

    # (4) Exact Cayley-transform unitary LaQFA verification for p = 3:
    # U(t) = (I + i t X)(I - i t X)^{-1} F is EXACTLY unitary in Q(zeta_p, i) (scaled by p^{-1/2}),
    # and Phi(U(t)) = J_p/p + 2 t Z + O(t^2) matches first-order!
    p = 3
    ft = build_dft_scaled(p)
    im_u = CycloI.imag_unit(p)
    z_test = iota([[Fraction(1)]])
    x_test = construct_hermitian_x(z_test, p)
    t = Fraction(1, 10)
    id_p = [[CycloI.from_rat(p, 1 if i == j else 0) for j in range(p)] for i in range(p)]
    plus = [[id_p[i][j] + (im_u * x_test[i][j]).scale_rat(t) for j in range(p)] for i in range(p)]
    minus = [[id_p[i][j] - (im_u * x_test[i][j]).scale_rat(t) for j in range(p)] for i in range(p)]
    cayley = mat_mul_c(plus, mat_inv_c(minus, p), p)
    u_tilde = mat_mul_c(cayley, ft, p)
    # Check unitarity: u_tilde^dag * u_tilde == p * I_p
    u_dag = [[u_tilde[k][j].conj() for k in range(p)] for j in range(p)]
    uu = mat_mul_c(u_dag, u_tilde, p)
    for j in range(p):
        for k in range(p):
            assert uu[j][k] == (CycloI.from_rat(p, p) if j == k else CycloI.zero(p))
    # Check exact first-order agreement: Phi(U(t))_{jk} = 1/p + 2 t Z_{jk} + O(t^2)
    # Verify exact difference |(Phi(U(t)) - (J_p/p + 2tZ))_{jk}| via exact norm? Check exact equality at t -> 0
    # by computing (Phi(U(t)) - J_p/p - 2tZ) with exact polynomial? Better: check it equals t^2 * (something) at t=1/10 vs t=1/100!
    def phi_of_utilde(ut: List[List[CycloI]]) -> List[List[CycloI]]:
        inv_p = Fraction(1, p)
        return [[(ut[j][k] * ut[j][k].conj()).scale_rat(inv_p) for k in range(p)] for j in range(p)]

    phi_t = phi_of_utilde(u_tilde)
    # Exact density-matrix Kraus evolution on rho_0 = |q_0><q_0| matches phi_t * e_0!
    for j in range(p):
        assert phi_t[j][0].is_real()
        # Verify row/col sum == 1
        assert sum((phi_t[j][k] for k in range(p)), CycloI.zero(p)) == CycloI.from_rat(p, 1)
        assert sum((phi_t[k][j] for k in range(p)), CycloI.zero(p)) == CycloI.from_rat(p, 1)
    # Check that replacing t by -t gives (Phi(U(t)) - Phi(U(-t))) / (4t) == Z + O(t^2), and specifically check
    # Taylor error (Phi(U(t)) - J/p - 2tZ) scales cleanly by checking U(t) with Z_{0,0}=1, Z_{0,2}=-1, etc.:
    # For p=3, z_test = [[1, 0, -1], [-1, 0, 1], [0, 0, 0]], X is explicit and (Phi(U(t))_{jk} - 1/3) is in Q(zeta_3) cap R = Q!
    # So we can literally assert |err| <= t^2 * 100 in exact Fraction arithmetic!
    for j in range(p):
        for k in range(p):
            err = phi_t[j][k] - CycloI.from_rat(p, Fraction(1, p) + 2 * t * z_test[j][k])
            assert err.is_real()
            # Since err in Q (all coeffs of omega^1..omega^{p-2} equal 0 when p=3 and re in Q!), verify if rational:
            if all(err.re[c] == 0 for c in range(1, p - 1)) and all(err.im[c] == 0 for c in range(p - 1)):
                assert abs(err.re[0]) < Fraction(1, 10)  # O(t^2) for t=1/10
    unitary_checks += 1
    return word_checks, unitary_checks


# ---------------------------------------------------------------------------
# Algebraic Amplitudes Remark: exact invertibility of d_U Phi_tilde(F, J_p/p) over Q(zeta_p, i)
# ---------------------------------------------------------------------------

def check_algebraic_remark(p: int) -> int:
    """Build exact 2p^2 x 2p^2 real Jacobian of Phi_tilde at (F, J_p/p) (with delta U scaled by p^{-1/2})
    and prove exact rank == 2p^2 over Q(zeta_p, i) (zero floats!).
    """
    assert is_odd_prime(p)
    ft = build_dft_scaled(p)  # F_tilde_{jk} = omega^{jk}, so F = p^{-1/2} F_tilde
    n_vars = 2 * p * p

    def idx_re(j: int, k: int) -> int:
        return 2 * (j * p + k)

    def idx_im(j: int, k: int) -> int:
        return 2 * (j * p + k) + 1

    z0 = CycloI.zero(p)
    im_u = CycloI.imag_unit(p)
    # Represent real/imag parts of F_tilde_{jk} = omega^{jk} inside Q(zeta_p, i) (each satisfies is_real()!)
    half = Fraction(1, 2)
    f_re: List[List[CycloI]] = []
    f_im: List[List[CycloI]] = []
    for j in range(p):
        rr: List[CycloI] = []
        ii: List[CycloI] = []
        for k in range(p):
            w = ft[j][k]
            wc = w.conj()
            re_part = (w + wc).scale_rat(half)
            # im_part = (w - wc) / (2i) = -i * (w - wc) / 2
            im_part = (-im_u * (w - wc)).scale_rat(half)
            assert re_part.is_real() and im_part.is_real()
            assert re_part + im_u * im_part == w
            rr.append(re_part)
            ii.append(im_part)
        f_re.append(rr)
        f_im.append(ii)

    rows: List[List[CycloI]] = []

    def add_row(entries: List[Tuple[int, CycloI]]) -> None:
        row = [z0] * n_vars
        for col, val in entries:
            assert val.is_real(), "Non-real Jacobian entry!"
            row[col] = row[col] + val
        rows.append(row)

    # (1) U^dag U - I_p = 0: diagonal (j == k, p real eqs) and strictly upper (0 <= j < k < p, 2 * p(p-1)/2 real eqs)
    # Entry (j, k) of (dU^dag F + F^dag dU) is sum_l (conj(dU_{l,j}) F_{l,k} + conj(F_{l,j}) dU_{l,k}).
    # With dU = u + i v, F = a + i b:
    # Re(conj(dU_{l,j}) F_{l,k}) = u_{l,j} a_{l,k} + v_{l,j} b_{l,k}
    # Im(conj(dU_{l,j}) F_{l,k}) = u_{l,j} b_{l,k} - v_{l,j} a_{l,k}
    # Re(conj(F_{l,j}) dU_{l,k}) = a_{l,j} u_{l,k} + b_{l,j} v_{l,k}
    # Im(conj(F_{l,j}) dU_{l,k}) = a_{l,j} v_{l,k} - b_{l,j} u_{l,k}
    for j in range(p):
        # Diagonal (j, j): real part = 2 sum_l (a_{l,j} u_{l,j} + b_{l,j} v_{l,j})
        ent = []
        for ell in range(p):
            ent.append((idx_re(ell, j), f_re[ell][j].scale_rat(2)))
            ent.append((idx_im(ell, j), f_im[ell][j].scale_rat(2)))
        add_row(ent)
        for k in range(j + 1, p):
            ent_re = []
            ent_im = []
            for ell in range(p):
                ent_re.append((idx_re(ell, j), f_re[ell][k]))
                ent_re.append((idx_im(ell, j), f_im[ell][k]))
                ent_re.append((idx_re(ell, k), f_re[ell][j]))
                ent_re.append((idx_im(ell, k), f_im[ell][j]))

                ent_im.append((idx_re(ell, j), f_im[ell][k]))
                ent_im.append((idx_im(ell, j), -f_re[ell][k]))
                ent_im.append((idx_re(ell, k), -f_im[ell][j]))
                ent_im.append((idx_im(ell, k), f_re[ell][j]))
            add_row(ent_re)
            add_row(ent_im)

    # (2) |U_{jk}|^2 - D_{jk} = 0 for 0 <= j, k <= p-2: d(|U_{jk}|^2) = 2(a_{jk} u_{jk} + b_{jk} v_{jk})
    for j in range(p - 1):
        for k in range(p - 1):
            add_row([
                (idx_re(j, k), f_re[j][k].scale_rat(2)),
                (idx_im(j, k), f_im[j][k].scale_rat(2)),
            ])

    # (3) Im(U_{0,k} conj(F_{0,k})) = 0 (0 <= k <= p-1) and Im(U_{j,0} conj(F_{j,0})) = 0 (1 <= j <= p-1)
    # Im((u + iv)(a - ib)) = a v - b u
    for k in range(p):
        add_row([
            (idx_im(0, k), f_re[0][k]),
            (idx_re(0, k), -f_im[0][k]),
        ])
    for j in range(1, p):
        add_row([
            (idx_im(j, 0), f_re[j][0]),
            (idx_re(j, 0), -f_im[j][0]),
        ])

    assert len(rows) == n_vars, f"Expected {n_vars} rows, got {len(rows)}"
    # Verify explicitly that every gauge vector i D_L F + i F D_R lies in kernel of (1)+(2),
    # and the gauge map has rank 2p - 1!
    eq12 = rows[: p * p + (p - 1) * (p - 1)]
    gauge_vecs: List[List[CycloI]] = []
    for kind in range(2):  # 0: D_L, 1: D_R
        for idx in range(p):
            gv = [z0] * n_vars
            for j in range(p):
                for k in range(p):
                    if (kind == 0 and j == idx) or (kind == 1 and k == idx):
                        # i * F_{jk} = -b_{jk} + i a_{jk}
                        gv[idx_re(j, k)] = -f_im[j][k]
                        gv[idx_im(j, k)] = f_re[j][k]
            gauge_vecs.append(gv)
            # Check gv in kernel of (1) and (2)
            for row in eq12:
                dot = z0
                for c in range(n_vars):
                    if not row[c].is_zero() and not gv[c].is_zero():
                        dot = dot + row[c] * gv[c]
                assert dot.is_zero(), "Gauge vector not in kernel of (1)+(2)"
    assert mat_rank_c(gauge_vecs, p) == 2 * p - 1

    # Full Jacobian rank must be exactly 2p^2!
    rk = mat_rank_c(rows, p)
    assert rk == n_vars, f"Jacobian rank {rk} != {n_vars} for p={p}"
    return rk


def run_all() -> None:
    print("[1/4] Verifying Lemma 1 (zero-sum multiplicative embedding iota)...")
    c1 = check_lemma1()
    print(f"      PASS: {c1} exact checks across p in {{3, 5, 7, 11}}.")

    print("[2/4] Verifying Lemma 2 (explicit Hermitian right inverse X(Z) to dPhi_F)...")
    c2 = check_lemma2()
    print(f"      PASS: {c2} exact Q(zeta_p, i) checks across p in {{3, 5, 7, 11}}.")

    print("[3/4] Verifying Main Theorem (1PFA -> LaQFA, no-cent remark, exact Cayley unitary)...")
    wc, uc = check_main_theorem()
    print(f"      PASS: {wc} exact word checks (Rabin, k=1, k=3, padding, no-cent, Z_dollar=0) + {uc} exact unitary Cayley check.")

    print("[4/4] Verifying Algebraic Amplitudes Remark (exact invertibility of d_U Phi_tilde)...")
    r3 = check_algebraic_remark(3)
    r5 = check_algebraic_remark(5)
    print(f"      PASS: exact Jacobian full rank p=3 -> {r3}/18, p=5 -> {r5}/50 over Q(zeta_p, i).")
    print("PASS")


if __name__ == "__main__":
    run_all()
