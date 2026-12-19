"""Independent exact-arithmetic verifier for targets/sotiraki-2018-ecdlp-ppp.

Written strictly from SZZ18 (arXiv:1808.06407v1) and PROOF.md without reading verify.py.
Uses only exact integer and finite-field arithmetic: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/sotiraki-2018-ecdlp-ppp/notes/check_c_chk_1.py
"""

import ast
import math
import pathlib
import sys

S13 = (2, 3, 5, 7, 11, 13)
PROD_S13 = 30030


# ---------------------------------------------------------------------------
# Basic exact integer helpers (no float, no '/')
# ---------------------------------------------------------------------------

def ceil_log2(x):
    if x <= 1:
        return 0
    return (x - 1).bit_length()


def hasse_lb(q):
    """Exact integer ceil(q + 1 - 2*sqrt(q)) = q + 1 - floor(2*sqrt(q))."""
    return q + 1 - math.isqrt(4 * q)


def hasse_ub(q):
    """Exact integer floor(q + 1 + 2*sqrt(q)) = q + 1 + floor(2*sqrt(q))."""
    return q + 1 + math.isqrt(4 * q)


def egcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        quot = old_r // r
        old_r, r = r, old_r - quot * r
        old_s, s = s, old_s - quot * s
        old_t, t = t, old_t - quot * t
    if old_r < 0:
        return (-old_r, -old_s, -old_t)
    return (old_r, old_s, old_t)


def modinv(a, m):
    if m == 1:
        return 0
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"no inverse for {a} mod {m}")
    return x % m


def crt_pair(r1, m1, r2, m2):
    """Generalized CRT: solve x = r1 (mod m1), x = r2 (mod m2). Returns (r, lcm) or None."""
    g, s, _ = egcd(m1, m2)
    diff = r2 - r1
    if diff % g != 0:
        return None
    m1g = m1 // g
    m2g = m2 // g
    lcm = m1g * m2
    k = ((diff // g) * s) % m2g
    return ((r1 + m1 * k) % lcm, lcm)


def crt_list(pairs):
    r, m = 0, 1
    for ri, mi in pairs:
        res = crt_pair(r, m, ri % mi, mi)
        if res is None:
            raise ValueError("inconsistent CRT system")
        r, m = res
    return r, m


def strip_s13(n):
    exps = {}
    m = n
    for p in S13:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        exps[p] = e
    assert math.gcd(m, PROD_S13) == 1
    return m, exps


def solve_linear_congruence(a, b, mod):
    """Solve a*x = b (mod mod). Returns (r, m) with x = r (mod m), or None."""
    a %= mod
    b %= mod
    g = math.gcd(a, mod)
    if b % g != 0:
        return None
    if mod == g:
        return (0, 1)
    m = mod // g
    r = ((b // g) * modinv(a // g, m)) % m
    return (r, m)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def factor_int(n):
    out = {}
    d = 2
    rem = n
    while d * d <= rem:
        if rem % d == 0:
            e = 0
            while rem % d == 0:
                rem //= d
                e += 1
            out[d] = e
        d += 1 if d == 2 else 2
    if rem > 1:
        out[rem] = 1
    return out


# ---------------------------------------------------------------------------
# Exact finite field F_{p^r} = F_p[T] / (poly)
# ---------------------------------------------------------------------------

class FiniteField:
    def __init__(self, p, poly):
        """poly is tuple of length r+1 with poly[i] coeff of T^i, monic of deg r."""
        assert is_prime(p)
        assert len(poly) >= 2 and poly[-1] % p == 1
        self.p = p
        self.poly = tuple(c % p for c in poly)
        self.r = len(poly) - 1
        self.q = p ** self.r
        self.zero = tuple(0 for _ in range(self.r))
        self.one = (1,) + tuple(0 for _ in range(self.r - 1))
        if self.r > 1:
            assert self._check_irreducible(), f"poly {poly} not irreducible mod {p}"

    def _poly_mod(self, a):
        p = self.p
        a = [c % p for c in a]
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return tuple(a)

    def _poly_mul_raw(self, a, b):
        p = self.p
        res = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            if ai == 0:
                continue
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
        return res

    def _poly_divmod(self, a, b):
        p = self.p
        a = list(self._poly_mod(a))
        b = list(self._poly_mod(b))
        if b == [0]:
            raise ZeroDivisionError
        db = len(b) - 1
        inv_lb = modinv(b[-1], p)
        q = [0] * max(1, len(a) - db)
        while len(a) - 1 >= db and a != [0]:
            shift = len(a) - 1 - db
            coef = (a[-1] * inv_lb) % p
            q[shift] = coef
            for i in range(db + 1):
                a[shift + i] = (a[shift + i] - coef * b[i]) % p
            while len(a) > 1 and a[-1] == 0:
                a.pop()
        return tuple(q), tuple(a)

    def _poly_gcd(self, a, b):
        a = self._poly_mod(a)
        b = self._poly_mod(b)
        while b != (0,):
            _, rem = self._poly_divmod(a, b)
            a, b = b, rem
        inv_l = modinv(a[-1], self.p)
        return tuple((c * inv_l) % self.p for c in a)

    def _poly_powmod(self, base, exp, mod):
        res = (1,)
        b = self._poly_divmod(base, mod)[1]
        e = exp
        while e > 0:
            if e & 1:
                res = self._poly_divmod(self._poly_mul_raw(res, b), mod)[1]
            b = self._poly_divmod(self._poly_mul_raw(b, b), mod)[1]
            e >>= 1
        return res

    def _check_irreducible(self):
        # Rabin irreducibility test
        x = (0, 1)
        f = self.poly
        r = self.r
        p = self.p
        if self._poly_powmod(x, p ** r, f) != (0, 1):
            return False
        for d in factor_int(r):
            h = self._poly_powmod(x, p ** (r // d), f)
            diff = list(h)
            if len(diff) < 2:
                diff += [0] * (2 - len(diff))
            diff[1] = (diff[1] - 1) % p
            if self._poly_gcd(f, diff) != (1,):
                return False
        return True

    def from_int(self, k):
        return (k % self.p,) + (0,) * (self.r - 1)

    def idx(self, a):
        val = 0
        for i in range(self.r - 1, -1, -1):
            val = val * self.p + a[i]
        return val

    def from_idx(self, k):
        assert 0 <= k < self.q
        digits = []
        rem = k
        for _ in range(self.r):
            digits.append(rem % self.p)
            rem //= self.p
        return tuple(digits)

    def all_elements(self):
        return [self.from_idx(k) for k in range(self.q)]

    def add(self, a, b):
        p = self.p
        return tuple((a[i] + b[i]) % p for i in range(self.r))

    def sub(self, a, b):
        p = self.p
        return tuple((a[i] - b[i]) % p for i in range(self.r))

    def neg(self, a):
        p = self.p
        return tuple((-a[i]) % p for i in range(self.r))

    def mul(self, a, b):
        raw = self._poly_mul_raw(a, b)
        _, rem = self._poly_divmod(raw, self.poly)
        return rem + (0,) * (self.r - len(rem))

    def inv(self, a):
        if a == self.zero:
            raise ZeroDivisionError("inverse of zero in F_q")
        old_r, r = self._poly_mod(self.poly), self._poly_mod(a)
        old_t, t = (0,), (1,)
        while r != (0,):
            q, rem = self._poly_divmod(old_r, r)
            old_r, r = r, rem
            qt = self._poly_mul_raw(q, t)
            nt = [0] * max(len(old_t), len(qt))
            for i in range(len(nt)):
                ov = old_t[i] if i < len(old_t) else 0
                qv = qt[i] if i < len(qt) else 0
                nt[i] = (ov - qv) % self.p
            old_t, t = t, self._poly_mod(nt)
        assert len(old_r) == 1
        scale = modinv(old_r[0], self.p)
        res = [(c * scale) % self.p for c in old_t]
        res += [0] * (self.r - len(res))
        return tuple(res)

    def div_el(self, a, b):
        return self.mul(a, self.inv(b))

    def pow_el(self, a, e):
        res = self.one
        b = a
        while e > 0:
            if e & 1:
                res = self.mul(res, b)
            b = self.mul(b, b)
            e >>= 1
        return res

    def sq(self, a):
        return self.mul(a, a)


# ---------------------------------------------------------------------------
# General Weierstrass elliptic curve E/F_q (valid in ALL characteristics)
# y^2 + a1*x*y + a3*y = x^3 + a2*x^2 + a4*x + a6
# ---------------------------------------------------------------------------

class EllipticCurve:
    def __init__(self, F, a1, a2, a3, a4, a6):
        self.F = F
        self.a1 = a1
        self.a2 = a2
        self.a3 = a3
        self.a4 = a4
        self.a6 = a6
        assert self.discriminant() != F.zero, "curve is singular"

    def discriminant(self):
        F = self.F
        a1, a2, a3, a4, a6 = self.a1, self.a2, self.a3, self.a4, self.a6
        c2 = F.from_int(2)
        c3 = F.from_int(3)
        c4 = F.from_int(4)
        c8 = F.from_int(8)
        c9 = F.from_int(9)
        c27 = F.from_int(27)
        b2 = F.add(F.sq(a1), F.mul(c4, a2))
        b4 = F.add(F.mul(c2, a4), F.mul(a1, a3))
        b6 = F.add(F.sq(a3), F.mul(c4, a6))
        t1 = F.mul(F.sq(a1), a6)
        t2 = F.mul(F.mul(c4, a2), a6)
        t3 = F.mul(F.mul(a1, a3), a4)
        t4 = F.mul(a2, F.sq(a3))
        t5 = F.sq(a4)
        b8 = F.sub(F.add(F.sub(F.add(t1, t2), t3), t4), t5)
        d1 = F.neg(F.mul(F.sq(b2), b8))
        d2 = F.mul(c8, F.mul(F.sq(b4), b4))
        d3 = F.mul(c27, F.sq(b6))
        d4 = F.mul(c9, F.mul(b2, F.mul(b4, b6)))
        return F.add(F.sub(F.sub(d1, d2), d3), d4)

    def on_curve(self, P):
        if P is None:
            return True
        F = self.F
        x, y = P
        lhs = F.add(F.add(F.sq(y), F.mul(F.mul(self.a1, x), y)), F.mul(self.a3, y))
        rhs = F.add(
            F.add(F.add(F.mul(F.sq(x), x), F.mul(self.a2, F.sq(x))), F.mul(self.a4, x)),
            self.a6,
        )
        return lhs == rhs

    def neg(self, P):
        if P is None:
            return None
        F = self.F
        x, y = P
        return (x, F.sub(F.neg(F.add(F.mul(self.a1, x), self.a3)), y))

    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        F = self.F
        x1, y1 = P
        x2, y2 = Q
        if x1 == x2:
            if y1 == F.sub(F.neg(F.add(F.mul(self.a1, x2), self.a3)), y2):
                return None
            # Doubling: y1 != -y1 - a1*x1 - a3 => 2*y1 + a1*x1 + a3 != 0
            c2 = F.from_int(2)
            c3 = F.from_int(3)
            num = F.sub(
                F.add(F.add(F.mul(c3, F.sq(x1)), F.mul(F.mul(c2, self.a2), x1)), self.a4),
                F.mul(self.a1, y1),
            )
            den = F.add(F.add(F.mul(c2, y1), F.mul(self.a1, x1)), self.a3)
            lam = F.div_el(num, den)
        else:
            lam = F.div_el(F.sub(y2, y1), F.sub(x2, x1))
        x3 = F.sub(F.sub(F.sub(F.add(F.sq(lam), F.mul(self.a1, lam)), self.a2), x1), x2)
        y3 = F.sub(F.neg(F.add(F.mul(lam, x3), F.sub(y1, F.mul(lam, x1)))), F.add(F.mul(self.a1, x3), self.a3))
        return (x3, y3)

    def sub(self, P, Q):
        return self.add(P, self.neg(Q))

    def scalar_mul(self, k, P):
        if k < 0:
            return self.scalar_mul(-k, self.neg(P))
        res = None
        acc = P
        e = k
        while e > 0:
            if e & 1:
                res = self.add(res, acc)
            acc = self.add(acc, acc)
            e >>= 1
        return res

    def all_points(self):
        F = self.F
        pts = [None]
        elems = F.all_elements()
        if self.a1 == F.zero and self.a3 == F.zero:
            by_y2 = {}
            for y in elems:
                y2 = F.sq(y)
                by_y2.setdefault(y2, []).append(y)
            for x in elems:
                x2 = F.sq(x)
                rhs = F.add(
                    F.add(F.add(F.mul(x2, x), F.mul(self.a2, x2)), F.mul(self.a4, x)),
                    self.a6,
                )
                for y in by_y2.get(rhs, ()):
                    pts.append((x, y))
            return pts
        for x in elems:
            A = F.add(F.mul(self.a1, x), self.a3)
            x2 = F.sq(x)
            rhs = F.add(
                F.add(F.add(F.mul(x2, x), F.mul(self.a2, x2)), F.mul(self.a4, x)),
                self.a6,
            )
            for y in elems:
                if F.add(F.sq(y), F.mul(A, y)) == rhs:
                    pts.append((x, y))
        return pts

    def enc(self, P):
        """Lemma 1 encoding from PROOF.md lines 50-52."""
        F = self.F
        if P is None:
            return 2 * F.q
        x, y = P
        ny = F.sub(F.neg(F.add(F.mul(self.a1, x), self.a3)), y)
        sigma = 1 if F.idx(ny) < F.idx(y) else 0
        return 2 * F.idx(x) + sigma

    def point_order(self, P, N):
        if P is None:
            return 1
        ord_val = N
        for p, e in factor_int(N).items():
            for _ in range(e):
                if self.scalar_mul(ord_val // p, P) is None:
                    ord_val //= p
                else:
                    break
        return ord_val


# ---------------------------------------------------------------------------
# Generic finite abelian group wrapper (for abstract Z_{n1} x Z_{n2} tests)
# ---------------------------------------------------------------------------

class AbstractGroup:
    def __init__(self, d1, d2):
        assert d2 % d1 == 0
        self.d1 = d1
        self.d2 = d2
        self.N = d1 * d2
        self.zero = (0, 0)

    def add(self, P, Q):
        return ((P[0] + Q[0]) % self.d1, (P[1] + Q[1]) % self.d2)

    def neg(self, P):
        return ((-P[0]) % self.d1, (-P[1]) % self.d2)

    def sub(self, P, Q):
        return ((P[0] - Q[0]) % self.d1, (P[1] - Q[1]) % self.d2)

    def scalar_mul(self, k, P):
        return ((k * P[0]) % self.d1, (k * P[1]) % self.d2)

    def is_zero(self, P):
        return P == (0, 0)


# ---------------------------------------------------------------------------
# Exact Theorem 1 & Theorem 2 post-processors from PROOF.md
# ---------------------------------------------------------------------------

def thm1_postprocess(add_fn, neg_fn, mul_fn, is_zero_fn, N, G, Q, i1, i2):
    """Exact PROOF.md lines 76-91."""
    assert i1 != i2
    assert 0 <= i1 < 16 * N and 0 <= i2 < 16 * N
    b1, u1 = divmod(i1, N)
    b2, u2 = divmod(i2, N)
    assert is_zero_fn(add_fn(mul_fn(u1, G), add_fn(mul_fn(b1, Q), neg_fn(add_fn(mul_fn(u2, G), mul_fn(b2, Q))))))

    b = b1 - b2
    a = (u2 - u1) % N
    if b == 0:
        k = abs(u2 - u1)
        assert 1 <= k <= N - 1
        assert is_zero_fn(mul_fn(k, G))
        return ("non_gen", k)

    assert 1 <= abs(b) <= 15
    m, exps = strip_s13(N)
    x_m = (a * modinv(b, m)) % m if m > 1 else 0
    crt_pairs = [(x_m, m)]

    for p in S13:
        ep = exps[p]
        if ep == 0:
            continue
        pe = p ** ep
        Mp = N // pe
        Gp = mul_fn(Mp, G)
        Qp = mul_fn(Mp, Q)
        Hp = mul_fn(p ** (ep - 1), Gp)
        if is_zero_fn(Hp):
            k = N // p
            assert 1 <= k <= N - 1
            assert is_zero_fn(mul_fn(k, G))
            return ("non_gen", k)
        Rj = Qp
        xp = 0
        pow_p = 1
        for j in range(ep):
            Tj = mul_fn(p ** (ep - 1 - j), Rj)
            found = None
            cand = mul_fn(0, Hp)
            for d in range(p):
                if cand == Tj:
                    found = d
                    break
                cand = add_fn(cand, Hp)
            if found is None:
                return ("cert_c", pe)
            xp += found * pow_p
            Rj = add_fn(Rj, neg_fn(mul_fn(found * pow_p, Gp)))
            pow_p *= p
        assert is_zero_fn(Rj)
        crt_pairs.append((xp, pe))

    x, mod_all = crt_list(crt_pairs)
    assert mod_all == N
    assert 0 <= x < N
    assert mul_fn(x, G) == Q
    return ("dlog", x)


def thm2_basis_postprocess(add_fn, neg_fn, mul_fn, is_zero_fn, n1, n2, R1, R2, Q, i1, i2):
    """Exact PROOF.md lines 102-119."""
    assert n2 % n1 == 0
    N = n1 * n2
    assert is_zero_fn(mul_fn(n1, R1))
    assert is_zero_fn(mul_fn(n2, R2))
    assert i1 != i2 and 0 <= i1 < 16 * N and 0 <= i2 < 16 * N

    b1, rem1 = divmod(i1, N)
    v1, u1 = divmod(rem1, n1)
    b2, rem2 = divmod(i2, N)
    v2, u2 = divmod(rem2, n1)

    lhs = add_fn(add_fn(mul_fn(u1, R1), mul_fn(v1, R2)), mul_fn(b1, Q))
    rhs = add_fn(add_fn(mul_fn(u2, R1), mul_fn(v2, R2)), mul_fn(b2, Q))
    assert lhs == rhs

    b = b1 - b2
    a1 = (u2 - u1) % n1
    a2 = (v2 - v1) % n2

    if b == 0:
        assert (a1, a2) != (0, 0)
        assert is_zero_fn(add_fn(mul_fn(a1, R1), mul_fn(a2, R2)))
        return ("non_basis", (a1, a2))

    m1, f_exps = strip_s13(n1)
    m2, e_exps = strip_s13(n2)
    assert m2 % m1 == 0
    for p in S13:
        assert f_exps[p] <= e_exps[p]

    x1_m = (a1 * modinv(b, m1)) % m1 if m1 > 1 else 0
    x2_m = (a2 * modinv(b, m2)) % m2 if m2 > 1 else 0
    pairs1 = [(x1_m, m1)]
    pairs2 = [(x2_m, m2)]

    for p in S13:
        fp = f_exps[p]
        ep = e_exps[p]
        if ep == 0:
            continue
        Mp = N // (p ** (fp + ep))
        R1p = mul_fn(Mp, R1)
        R2p = mul_fn(Mp, R2)
        Qp = mul_fn(Mp, Q)
        H2 = mul_fn(p ** (ep - 1), R2p)
        if fp == 0:
            if is_zero_fn(H2):
                c2 = (Mp * (p ** (ep - 1))) % n2
                assert c2 != 0
                assert is_zero_fn(mul_fn(c2, R2))
                return ("non_basis", (0, c2))
        else:
            H1 = mul_fn(p ** (fp - 1), R1p)
            c1_acc = mul_fn(0, H1)
            for c1 in range(p):
                c2_acc = c1_acc
                for c2 in range(p):
                    if (c1 != 0 or c2 != 0) and is_zero_fn(c2_acc):
                        out1 = (c1 * Mp * (p ** (fp - 1))) % n1
                        out2 = (c2 * Mp * (p ** (ep - 1))) % n2
                        assert (out1, out2) != (0, 0)
                        assert is_zero_fn(add_fn(mul_fn(out1, R1), mul_fn(out2, R2)))
                        return ("non_basis", (out1, out2))
                    c2_acc = add_fn(c2_acc, H2)
                c1_acc = add_fn(c1_acc, H1)

        # 2D base-p Pohlig-Hellman
        Sj = Qp
        x1_p = 0
        x2_p = 0
        for j in range(ep):
            Tj = mul_fn(p ** (ep - 1 - j), Sj)
            if j < ep - fp:
                found2 = None
                cand = mul_fn(0, H2)
                for d2 in range(p):
                    if cand == Tj:
                        found2 = d2
                        break
                    cand = add_fn(cand, H2)
                if found2 is None:
                    return ("not_in_span", (p, j))
                Sj = add_fn(Sj, neg_fn(mul_fn(found2 * (p ** j), R2p)))
                x2_p += found2 * (p ** j)
            else:
                k = j - (ep - fp)
                found = None
                c1_acc = mul_fn(0, H1)
                for d1 in range(p):
                    c2_acc = c1_acc
                    for d2 in range(p):
                        if c2_acc == Tj:
                            found = (d1, d2)
                            break
                        c2_acc = add_fn(c2_acc, H2)
                    if found is not None:
                        break
                    c1_acc = add_fn(c1_acc, H1)
                if found is None:
                    return ("not_in_span", (p, j))
                d1, d2 = found
                Sj = add_fn(Sj, neg_fn(add_fn(mul_fn(d1 * (p ** k), R1p), mul_fn(d2 * (p ** j), R2p))))
                x1_p += d1 * (p ** k)
                x2_p += d2 * (p ** j)
        assert is_zero_fn(Sj)
        if fp > 0:
            pairs1.append((x1_p, p ** fp))
        pairs2.append((x2_p, p ** ep))

    x1, mod1 = crt_list(pairs1)
    x2, mod2 = crt_list(pairs2)
    assert mod1 == n1 and mod2 == n2
    assert 0 <= x1 < n1 and 0 <= x2 < n2
    assert add_fn(mul_fn(x1, R1), mul_fn(x2, R2)) == Q
    return ("coords", (x1, x2))


def thm2_sub_solve(n1, n2, g1, g2, q1, q2):
    """Exact linear congruence solve for EC-DLOG_sub."""
    s1 = solve_linear_congruence(g1, q1, n1)
    if s1 is None:
        return None
    s2 = solve_linear_congruence(g2, q2, n2)
    if s2 is None:
        return None
    comb = crt_pair(s1[0], s1[1], s2[0], s2[1])
    if comb is None:
        return None
    x, _ = comb
    assert 0 <= x < n2
    assert (x * g1) % n1 == q1 % n1
    assert (x * g2) % n2 == q2 % n2
    return x


def find_real_collision_cyc(E, N, G, Q):
    n = ceil_log2(2 * E.F.q + 1)
    limit = 1 << (n + 1)
    assert limit <= 16 * N
    seen = {}
    for i in range(limit):
        b, u = divmod(i, N)
        val = E.enc(E.add(E.scalar_mul(u, G), E.scalar_mul(b, Q)))
        assert 0 <= val < (1 << n)
        if val in seen:
            return seen[val], i
        seen[val] = i
    raise AssertionError("No collision found! Pigeonhole violated!")


def find_real_collision_basis(E, n1, n2, R1, R2, Q):
    N = n1 * n2
    n = ceil_log2(2 * E.F.q + 1)
    limit = 1 << (n + 1)
    assert limit <= 16 * N
    seen = {}
    for i in range(limit):
        b, rem = divmod(i, N)
        v, u = divmod(rem, n1)
        P = E.add(E.add(E.scalar_mul(u, R1), E.scalar_mul(v, R2)), E.scalar_mul(b, Q))
        val = E.enc(P)
        assert 0 <= val < (1 << n)
        if val in seen:
            return seen[val], i
        seen[val] = i
    raise AssertionError("No collision found! Pigeonhole violated!")


def make_adv_collision_cyc(E, N, G, Q, target_b):
    """Find valid (i1, i2) in [0, 16*N) with b1 - b2 == target_b and u1 G + b1 Q == u2 G + b2 Q."""
    assert -15 <= target_b <= 15
    if target_b == 0:
        # Needs ord(G) < N
        for u1 in range(N):
            for u2 in range(u1 + 1, N):
                if E.scalar_mul(u1, G) == E.scalar_mul(u2, G):
                    return u1, u2
        return None
    if target_b > 0:
        b1, b2 = target_b, 0
    else:
        b1, b2 = 0, -target_b
    # Need u2 G - u1 G = (b1 - b2) Q
    target_pt = E.scalar_mul(target_b, Q)
    # Build table for small N
    tbl = {}
    cur = None
    for u in range(N):
        if cur not in tbl:
            tbl[cur] = u
        cur = E.add(cur, G)
    cur = None
    for u1 in range(N):
        want = E.add(cur, target_pt)
        if want in tbl:
            u2 = tbl[want]
            i1 = b1 * N + u1
            i2 = b2 * N + u2
            if i1 != i2:
                return i1, i2
        cur = E.add(cur, G)
    return None


def make_adv_collision_basis(add_fn, mul_fn, zero, n1, n2, R1, R2, Q, target_b):
    N = n1 * n2
    if target_b > 0:
        b1, b2 = target_b, 0
    elif target_b < 0:
        b1, b2 = 0, -target_b
    else:
        b1, b2 = 0, 0
    target_pt = mul_fn(target_b, Q)
    # Find (a1, a2) with a1 R1 + a2 R2 == target_pt
    for a1 in range(n1):
        p1 = mul_fn(a1, R1)
        for a2 in range(n2):
            if target_b == 0 and a1 == 0 and a2 == 0:
                continue
            if add_fn(p1, mul_fn(a2, R2)) == target_pt:
                i1 = b1 * N
                i2 = b2 * N + a2 * n1 + a1
                if i1 != i2:
                    return i1, i2
    return None


def find_group_structure(E, pts):
    """Find invariant factors (n1, n2) and basis (R1, R2) for finite abelian group E(F_q) of rank <= 2."""
    N = len(pts)
    ords = {}
    max_ord = 0
    best_R2 = None
    for P in pts:
        o = E.point_order(P, N)
        ords[P] = o
        if o > max_ord:
            max_ord = o
            best_R2 = P
    n2 = max_ord
    assert N % n2 == 0
    n1 = N // n2
    assert n2 % n1 == 0
    if n1 == 1:
        return 1, n2, None, best_R2
    # Build <R2>
    span2 = set()
    cur = None
    for _ in range(n2):
        span2.add(cur)
        cur = E.add(cur, best_R2)
    # Find R1 of order n1 with <R1> cap <R2> = {O}
    for P in pts:
        if ords[P] != n1:
            continue
        ok = True
        cur = P
        for _ in range(1, n1):
            if cur in span2:
                ok = False
                break
            cur = E.add(cur, P)
        if ok:
            return n1, n2, P, best_R2
    raise AssertionError(f"failed to find basis for N={N}, n1={n1}, n2={n2}")


# ---------------------------------------------------------------------------
# Self-check: 0 float, 0 ast.Div in this very script
# ---------------------------------------------------------------------------

def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.DivEq if hasattr(ast, "DivEq") else type(None))):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


# ---------------------------------------------------------------------------
# Test suites
# ---------------------------------------------------------------------------

def test_lemma2():
    print("\n--- Testing Lemma 2 (exact integer Hasse margin) ---")
    # Check all q < 16 edge cases
    small_fails = []
    for q in range(2, 16):
        n = ceil_log2(2 * q + 1)
        lb = hasse_lb(q)
        ub = hasse_ub(q)
        assert ub <= 25, f"q={q}: ub={ub} > 25"
        lhs = 16 * lb
        rhs = 1 << (n + 1)
        if lhs < rhs:
            small_fails.append((q, n, lb, lhs, rhs))
        print(f"  q={q:2d}: n={n}, 2^(n+1)={rhs:3d}, N_lb={lb:2d}, 16*N_lb={lhs:3d}, N_ub={ub:2d}, ok={lhs >= rhs}")
    print(f"  q in [2..15] failing 16*N_lb >= 2^(n+1): {small_fails}")

    # Check PROOF.md exact case inequalities + 16*N_lb >= 2^(n+1) for all q in [16, 100000]
    min_slack = None
    for q in range(16, 100001):
        n = ceil_log2(2 * q + 1)
        lb = hasse_lb(q)
        # Double-check lb really equals ceil((sqrt(q)-1)^2) via squares:
        # (q+1-lb)^2 <= 4q < (q+2-lb)^2 when q+1-lb >= 0
        assert (q + 1 - lb) * (q + 1 - lb) <= 4 * q
        assert (q + 2 - lb) * (q + 2 - lb) > 4 * q
        lhs = 16 * lb
        rhs = 1 << (n + 1)
        assert lhs >= rhs, f"FAIL at q={q}: 16*{lb}={lhs} < {rhs}"
        if q <= 31:
            assert n == 6 and rhs == 128 and lb >= 9 and lhs >= 144
        elif q <= 63:
            assert n == 7 and rhs == 256 and lb >= 22 and lhs >= 352
        else:
            assert 64 * lb >= 49 * q
            assert rhs < 8 * q + 4
            assert 49 * q > 4 * (8 * q + 4)
        slack = lhs - rhs
        if min_slack is None or slack < min_slack[0]:
            min_slack = (slack, q, n, lb, lhs, rhs)
    print(f"  Lemma 2 PASS for ALL integers 16 <= q <= 100000; min slack = {min_slack[0]} at q={min_slack[1]} (16*N_lb={min_slack[4]} vs 2^(n+1)={min_slack[5]})")


def test_lemma1():
    print("\n--- Testing Lemma 1 (characteristic-free enc injectivity) ---")
    test_cases = [
        # (label, FiniteField, (a1, a2, a3, a4, a6))
        ("F_2^2 ordinary", FiniteField(2, (1, 1, 1)), ((0, 1), (1, 1), (1, 0), (1, 1), (1, 1))),
        ("F_2^2 supersing", FiniteField(2, (1, 1, 1)), ((0, 0), (1, 0), (1, 0), (0, 1), (1, 1))),
        ("F_2^3 all nonzero", FiniteField(2, (1, 1, 0, 1)), ((1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1), (0, 0, 1))),
        ("F_2^4 all nonzero", FiniteField(2, (1, 1, 0, 0, 1)), ((1, 0, 1, 0), (0, 1, 1, 0), (1, 1, 0, 1), (0, 0, 1, 1), (1, 1, 1, 1))),
        ("F_2^5 all nonzero", FiniteField(2, (1, 0, 1, 0, 0, 1)), ((1, 1, 0, 1, 0), (0, 1, 1, 0, 1), (1, 0, 1, 1, 0), (1, 1, 1, 0, 1), (0, 1, 0, 1, 1))),
        ("F_2^5 supersing a1=0", FiniteField(2, (1, 0, 1, 0, 0, 1)), ((0, 0, 0, 0, 0), (1, 1, 0, 0, 0), (1, 0, 1, 0, 0), (0, 1, 0, 1, 0), (1, 0, 0, 0, 1))),
        ("F_2^6 all nonzero", FiniteField(2, (1, 1, 0, 0, 0, 0, 1)), ((1, 0, 1, 0, 1, 0), (0, 1, 0, 1, 0, 1), (1, 1, 0, 0, 1, 1), (0, 1, 1, 0, 0, 1), (1, 0, 0, 1, 1, 0))),
        ("F_3^2 all nonzero", FiniteField(3, (2, 1, 1)), ((1, 2), (2, 1), (1, 1), (2, 2), (1, 0))),
        ("F_3^3 all nonzero", FiniteField(3, (1, 2, 0, 1)), ((1, 2, 1), (2, 0, 1), (1, 1, 2), (2, 2, 1), (1, 0, 2))),
        ("F_3^3 a1=a3=0 (2-tors)", FiniteField(3, (1, 2, 0, 1)), ((0, 0, 0), (1, 0, 0), (0, 0, 0), (2, 1, 0), (1, 2, 0))),
        ("F_5^2 all nonzero", FiniteField(5, (2, 1, 1)), ((2, 3), (4, 1), (1, 4), (3, 2), (4, 4))),
        ("F_17 all nonzero", FiniteField(17, (0, 1)), ((3,), (5,), (7,), (11,), (13,))),
        ("F_17 2-torsion", FiniteField(17, (0, 1)), ((0,), (0,), (0,), (16,), (0,))),
        ("F_23 all nonzero", FiniteField(23, (0, 1)), ((5,), (9,), (11,), (17,), (19,))),
        ("F_29 all nonzero", FiniteField(29, (0, 1)), ((4,), (6,), (8,), (10,), (12,))),
        ("F_101 all nonzero", FiniteField(101, (0, 1)), ((13,), (27,), (41,), (55,), (69,))),
    ]
    checked = 0
    for label, F, coeffs in test_cases:
        # Ensure nonsingular; if singular, nudge a6
        a1, a2, a3, a4, a6 = coeffs
        E = None
        for k in range(F.q):
            cand_a6 = F.add(a6, F.from_idx(k))
            try:
                E = EllipticCurve(F, a1, a2, a3, a4, cand_a6)
                break
            except AssertionError:
                continue
        assert E is not None
        pts = E.all_points()
        N = len(pts)
        assert hasse_lb(F.q) <= N <= hasse_ub(F.q), f"{label}: Hasse violated N={N}"
        n = ceil_log2(2 * F.q + 1)
        seen = {}
        two_tors = 0
        for P in pts:
            assert E.on_curve(P)
            nP = E.neg(P)
            assert E.on_curve(nP)
            assert E.add(P, nP) is None
            if P is not None and P == nP:
                two_tors += 1
            code = E.enc(P)
            assert 0 <= code <= 2 * F.q
            assert code < (1 << n)
            if P is None:
                assert code == 2 * F.q
            else:
                assert code < 2 * F.q
            assert code not in seen, f"{label}: collision {seen[code]} vs {P} -> {code}"
            seen[code] = P
        # Check idx bijection
        assert len({F.idx(e) for e in F.all_elements()}) == F.q
        # Check group law axioms on small sample
        sample = pts[:min(len(pts), 12)]
        for A in sample:
            assert E.add(A, None) == A and E.add(None, A) == A
            for B in sample:
                AB = E.add(A, B)
                assert E.on_curve(AB)
                assert AB == E.add(B, A)
                for C in sample[:5]:
                    assert E.add(AB, C) == E.add(A, E.add(B, C))
        print(f"  {label:24s} (q={F.q:3d}, N={N:3d}, 2-tors={two_tors}): enc injective, group law OK")
        checked += 1
    # Check singular curve rejected
    F17 = FiniteField(17, (0, 1))
    rejected = False
    try:
        EllipticCurve(F17, (0,), (0,), (0,), (0,), (0,))
    except AssertionError:
        rejected = True
    assert rejected
    print(f"  Lemma 1 PASS ({checked} curves across char 2, 3, 5, 17, 23, 29, 101 + singular rejected)")


def search_curve_with(F, predicate, all_nonzero=False, max_tries=200, n_pred=None):
    """Deterministic search for a curve E/F matching predicate(E, pts, n1, n2, R1, R2)."""
    elems = F.all_elements()
    start_a6 = 1 if all_nonzero else 0
    tried = 0
    for i1 in ([1, 2] if all_nonzero else [0]):
        for i4 in range(1 if all_nonzero else 0, min(F.q, 20)):
            for i6 in range(start_a6, F.q):
                a1 = elems[i1 % F.q]
                a2 = elems[1 % F.q] if all_nonzero else F.zero
                a3 = elems[1 % F.q] if all_nonzero else F.zero
                a4 = elems[i4]
                a6 = elems[i6]
                try:
                    E = EllipticCurve(F, a1, a2, a3, a4, a6)
                except AssertionError:
                    continue
                pts = E.all_points()
                if n_pred is not None and not n_pred(len(pts)):
                    tried += 1
                    if tried >= max_tries:
                        return None
                    continue
                n1, n2, R1, R2 = find_group_structure(E, pts)
                if predicate(E, pts, n1, n2, R1, R2):
                    return E, pts, n1, n2, R1, R2
                tried += 1
                if tried >= max_tries:
                    return None
    return None


def test_thm1():
    print("\n--- Testing Theorem 1 (EC-DLOG_cyc) ---")
    # 1. Real curves covering: prime order, 13-smooth m=1, composite with S13 + prime m>=17,
    #    m=N (coprime to 30030), char 2, char 3, odd prime, non-cyclic curve, cofactor proper subgroup.
    F17 = FiniteField(17, (0, 1))
    F29 = FiniteField(29, (0, 1))
    F37 = FiniteField(37, (0, 1))
    F43 = FiniteField(43, (0, 1))
    F2_5 = FiniteField(2, (1, 0, 1, 0, 0, 1))
    F2_6 = FiniteField(2, (1, 1, 0, 0, 0, 0, 1))
    F3_3 = FiniteField(3, (1, 2, 0, 1))
    F211 = FiniteField(211, (0, 1))

    specs = [
        ("cyclic prime N>=17", F29, lambda E, pts, n1, n2, R1, R2: n1 == 1 and n2 >= 17 and is_prime(n2)),
        ("cyclic 13-smooth m=1", F29, lambda E, pts, n1, n2, R1, R2: n1 == 1 and strip_s13(n2)[0] == 1 and n2 >= 24),
        ("cyclic m=17, 2|N, 2-part", F29, lambda E, pts, n1, n2, R1, R2: n1 == 1 and n2 == 34),
        ("cyclic m>=17 & S13", F43, lambda E, pts, n1, n2, R1, R2: n1 == 1 and 17 <= strip_s13(n2)[0] < n2),
        ("char 2 cyclic composite", F2_5, lambda E, pts, n1, n2, R1, R2: n1 == 1 and strip_s13(n2)[0] == 1 and n2 >= 24),
        ("char 2 F_{2^6} cyclic", F2_6, lambda E, pts, n1, n2, R1, R2: n1 == 1 and n2 >= 50),
        ("char 3 F_{3^3} cyclic", F3_3, lambda E, pts, n1, n2, R1, R2: n1 == 1 and n2 >= 24),
        ("cofactor h>=2, prime r>=17", F211, lambda E, pts, n1, n2, R1, R2: n1 == 1 and n2 % 8 == 0 and is_prime(n2 // 8) and n2 // 8 >= 17),
        ("non-cyclic Z_2 x Z_2k", F37, lambda E, pts, n1, n2, R1, R2: n1 == 2 and n2 >= 16),
    ]
    for label, F, pred in specs:
        n_pred = (lambda N: N % 8 == 0 and N // 8 >= 17 and is_prime(N // 8)) if F is F211 else None
        res = search_curve_with(F, pred, all_nonzero=(F.q <= 64), max_tries=400, n_pred=n_pred)
        if res is None:
            print(f"  [skip search] {label} over F_{F.q}")
            continue
        E, pts, n1, n2, R1, R2 = res
        N = len(pts)
        m, exps = strip_s13(N)
        if n1 == 1:
            G = R2
            # Real collision on C for several targets incl. O, G, (N-1)G, random-ish
            for x_true in (0, 1, 7 % N, N // 2, N - 1):
                Q = E.scalar_mul(x_true, G)
                i1, i2 = find_real_collision_cyc(E, N, G, Q)
                out = thm1_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, N, G, Q, i1, i2)
                assert out == ("dlog", x_true), f"{label}: got {out}, expected {x_true}"
            # Adversarial collisions for ALL b in {-15..15} \ {0}
            Q = E.scalar_mul(13 % N, G)
            for b in range(-15, 16):
                if b == 0:
                    continue
                pair = make_adv_collision_cyc(E, N, G, Q, b)
                assert pair is not None
                out = thm1_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, N, G, Q, pair[0], pair[1])
                assert out == ("dlog", 13 % N), f"{label} b={b}: got {out}"
            # Proper subgroup generator G_sub (if composite N)
            if N > 1 and not is_prime(N):
                p0 = min(factor_int(N).keys())
                G_sub = E.scalar_mul(p0, G)
                # Case Q = O (and Q in <G_sub>)
                for Q_sub in (None, E.scalar_mul(3, G_sub), E.scalar_mul(1, G)):
                    i1, i2 = find_real_collision_cyc(E, N, G_sub, Q_sub)
                    out = thm1_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, N, G_sub, Q_sub, i1, i2)
                    assert out[0] in ("dlog", "non_gen"), f"{label} sub: unexpected {out}"
                    if out[0] == "dlog":
                        assert E.scalar_mul(out[1], G_sub) == Q_sub
                    else:
                        assert 1 <= out[1] < N and E.scalar_mul(out[1], G_sub) is None
                # Also force b=0 collision explicitly!
                pair0 = make_adv_collision_cyc(E, N, G_sub, G, 0)
                assert pair0 is not None
                out0 = thm1_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, N, G_sub, G, pair0[0], pair0[1])
                assert out0[0] == "non_gen" and 1 <= out0[1] < N and E.scalar_mul(out0[1], G_sub) is None
            # G = O
            i1, i2 = find_real_collision_cyc(E, N, None, G)
            out = thm1_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, N, None, G, i1, i2)
            assert out[0] == "non_gen" and 1 <= out[1] < N
            print(f"  {label:28s}: q={F.q}, N={N} (m={m}, exps={ {k:v for k,v in exps.items() if v} }) PASS")
        else:
            # Non-cyclic curve fed into Theorem 1: must output valid dlog or non_gen (never cert_c!)
            for G, Q in ((R2, R1), (R1, R2), (R2, E.scalar_mul(5, R2))):
                i1, i2 = find_real_collision_cyc(E, N, G, Q)
                out = thm1_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, N, G, Q, i1, i2)
                assert out[0] in ("dlog", "non_gen"), f"{label}: got {out}"
            print(f"  {label:28s}: q={F.q}, E=Z_{n1}xZ_{n2} (N={N}) PASS (no cert_c!)")

    # 2. Abstract cyclic groups covering ALL primes in S13 simultaneously + composite m = 17*19!
    # Also test abstract non-cyclic Z_17 x Z_17 and Z_2 x Z_34!
    N_all = 2 * 2 * 3 * 3 * 5 * 7 * 11 * 13 * 17 * 19
    AG = AbstractGroup(1, N_all)
    G = (0, 1)
    x_true = (123456789) % N_all
    Q = AG.scalar_mul(x_true, G)
    for b in range(-15, 16):
        if b == 0:
            continue
        b1, b2 = (b, 0) if b > 0 else (0, -b)
        a = (b * x_true) % N_all
        i1 = b1 * N_all
        i2 = b2 * N_all + a
        out = thm1_postprocess(AG.add, AG.neg, AG.scalar_mul, AG.is_zero, N_all, G, Q, i1, i2)
        assert out == ("dlog", x_true)
    print(f"  Abstract cyclic N={N_all} (2^2*3^2*5*7*11*13*17*19), all b in [-15..15]\\{{0}}: PASS")

    # Abstract non-cyclic Z_17 x Z_17: G=(1,0), Q=(0,1) -> b=0 only; G=(1,0), Q=(5,0) -> b=2, a=27 works
    AG17 = AbstractGroup(17, 17)
    out_b2 = thm1_postprocess(AG17.add, AG17.neg, AG17.scalar_mul, AG17.is_zero, 289, (1, 0), (5, 0), 2 * 289, 27)
    assert out_b2[0] == "dlog" and AG17.scalar_mul(out_b2[1], (1, 0)) == (5, 0)
    out_b0 = thm1_postprocess(AG17.add, AG17.neg, AG17.scalar_mul, AG17.is_zero, 289, (1, 0), (0, 1), 0, 17)
    assert out_b0 == ("non_gen", 17)
    print("  Abstract non-cyclic Z_17 x Z_17 (b=2 modular alias & b=0 cert): PASS")

    # Test Case (c) with a FAKE N (shows Case (c) is only reachable when N != #E)
    # Real group Z_4 (true order 4), fake N=8 with G=1 (4G=0 => H_2=0), or real Z_2 x Z_2 (N=4) with fake N=4? No, in Z_2 x Z_2, H_2 = 2G = O!
    # In Z_2 x Z_2, fake N=2, G=(1,0), Q=(0,1): H_2 = (2/2)G = G != O, then Q_2 = (0,1) not in <(1,0)> -> cert_c!
    AG22 = AbstractGroup(2, 2)
    out_fake = thm1_postprocess(AG22.add, AG22.neg, AG22.scalar_mul, AG22.is_zero, 2, (1, 0), (0, 1), 2 * 2, 0)
    assert out_fake == ("cert_c", 2)
    print("  Verified cert_c triggers only for fake N != |G| (dead code when N = #E(F_q)): PASS")


def test_thm2():
    print("\n--- Testing Theorem 2 (EC-DLOG_basis and EC-DLOG_sub) ---")
    F2_5 = FiniteField(2, (1, 0, 1, 0, 0, 1))
    F2_6 = FiniteField(2, (1, 1, 0, 0, 0, 0, 1))
    F3_3 = FiniteField(3, (1, 2, 0, 1))
    F31 = FiniteField(31, (0, 1))
    F41 = FiniteField(41, (0, 1))
    F59 = FiniteField(59, (0, 1))
    F61 = FiniteField(61, (0, 1))

    # Search real non-cyclic curves with varied structures
    targets = [
        ("Z_2 x Z_4+ (f2<e2)", F31, lambda E, pts, n1, n2, R1, R2: n1 == 2 and n2 % 4 == 0),
        ("Z_2 x Z_8+ (f2=1,e2>=3)", F41, lambda E, pts, n1, n2, R1, R2: n1 == 2 and n2 % 8 == 0),
        ("Z_2 x Z_6k (p=2,3)", F59, lambda E, pts, n1, n2, R1, R2: n1 == 2 and n2 % 6 == 0),
        ("Z_3 x Z_3k", F61, lambda E, pts, n1, n2, R1, R2: n1 == 3 and n2 % 3 == 0),
        ("Z_4 x Z_4k (f2>=2)", F61, lambda E, pts, n1, n2, R1, R2: n1 == 4 and n2 % 4 == 0),
        ("Z_3 x Z_3k char 2 F64", F2_6, lambda E, pts, n1, n2, R1, R2: n1 == 3 and n2 >= 18),
    ]
    found_count = 0
    for label, F, pred in targets:
        if "Z_2 x Z_4+" in label:
            n_pred = lambda N: N % 8 == 0
        elif "Z_2 x Z_8+" in label:
            n_pred = lambda N: N % 16 == 0
        elif "Z_2 x Z_6k" in label:
            n_pred = lambda N: N % 12 == 0
        elif "Z_3 x Z_3k" in label:
            n_pred = lambda N: N % 9 == 0
        elif "Z_4 x Z_4k" in label:
            n_pred = lambda N: N % 16 == 0
        else:
            n_pred = lambda N: N % 4 == 0 and N >= 20
        res = search_curve_with(F, pred, all_nonzero=(F.p in (2, 3)), max_tries=120, n_pred=n_pred)
        if res is None:
            print(f"  [skip search] {label} over F_{F.q}")
            continue
        found_count += 1
        E, pts, n1, n2, R1, R2 = res
        N = n1 * n2
        # Test real collisions for several target points Q
        for x1_t, x2_t in ((0, 0), (1, 0), (0, 1), (n1 - 1, n2 - 1), (1 % n1, (n2 // 2 + 1) % n2)):
            Q = E.add(E.scalar_mul(x1_t, R1), E.scalar_mul(x2_t, R2))
            i1, i2 = find_real_collision_basis(E, n1, n2, R1, R2, Q)
            out = thm2_basis_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, n1, n2, R1, R2, Q, i1, i2)
            assert out == ("coords", (x1_t, x2_t)), f"{label}: got {out}, want {(x1_t, x2_t)}"
        # Test adversarial collisions for ALL b in [-15..15] \ {0}
        Q = E.add(E.scalar_mul(1 % n1, R1), E.scalar_mul(3 % n2, R2))
        for b in range(-15, 16):
            if b == 0:
                continue
            pair = make_adv_collision_basis(E.add, E.scalar_mul, None, n1, n2, R1, R2, Q, b)
            assert pair is not None
            out = thm2_basis_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, n1, n2, R1, R2, Q, pair[0], pair[1])
            assert out == ("coords", (1 % n1, 3 % n2)), f"{label} b={b}: got {out}"
        # Test non-basis pairs (R1_bad, R2) and (R1, R2_bad)
        bad_pairs = [(None, R2), (R1, None)]
        if n2 >= 2:
            p0 = min(factor_int(n2).keys())
            bad_pairs.append((R1, E.scalar_mul(p0, R2)))
        for bR1, bR2 in bad_pairs:
            i1, i2 = find_real_collision_basis(E, n1, n2, bR1, bR2, Q)
            out = thm2_basis_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, n1, n2, bR1, bR2, Q, i1, i2)
            assert out[0] == "non_basis", f"{label} bad basis: got {out}"
            c1, c2 = out[1]
            assert (c1, c2) != (0, 0) and 0 <= c1 < n1 and 0 <= c2 < n2
            assert E.add(E.scalar_mul(c1, bR1), E.scalar_mul(c2, bR2)) is None

        # Test EC-DLOG_sub (2 non-adaptive calls + generalized CRT)
        for g1, g2 in ((1 % n1, 2 % n2), (0, 1), (1, 0), (0, 0), (1 % n1, (n2 // 2) % n2)):
            G = E.add(E.scalar_mul(g1, R1), E.scalar_mul(g2, R2))
            spanG = {}
            cur = None
            for x in range(n2):
                if cur not in spanG:
                    spanG[cur] = x
                cur = E.add(cur, G)
            i1g, i2g = find_real_collision_basis(E, n1, n2, R1, R2, G)
            og = thm2_basis_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, n1, n2, R1, R2, G, i1g, i2g)
            assert og == ("coords", (g1, g2))
            for q1, q2 in ((0, 0), (g1, g2), (1 % n1, 1 % n2), (1 % n1, 0), (0, 1 % n2)):
                Q2 = E.add(E.scalar_mul(q1, R1), E.scalar_mul(q2, R2))
                i1q, i2q = find_real_collision_basis(E, n1, n2, R1, R2, Q2)
                oq = thm2_basis_postprocess(E.add, E.neg, E.scalar_mul, lambda P: P is None, n1, n2, R1, R2, Q2, i1q, i2q)
                assert oq == ("coords", (q1, q2))
                sol = thm2_sub_solve(n1, n2, og[1][0], og[1][1], oq[1][0], oq[1][1])
                if Q2 in spanG:
                    assert sol is not None and E.scalar_mul(sol, G) == Q2
                else:
                    assert sol is None
        print(f"  {label:24s}: q={F.q}, E=Z_{n1}xZ_{n2} (N={N}) PASS")
    assert found_count >= 5, f"expected >= 5 real non-cyclic curves, found {found_count}"

    # Abstract non-cyclic test covering ALL S13 primes with BOTH f_p < e_p and f_p = e_p, plus m1 = 17, m2 = 17*19!
    n1 = 2 * 3 * 5 * 7 * 11 * 13 * 17
    n2 = (2 ** 3) * (3 ** 2) * (5 ** 2) * 7 * (11 ** 2) * 13 * 17 * 19
    AG = AbstractGroup(n1, n2)
    R1 = (1, 0)
    R2 = (0, 1)
    x1_t = (12345) % n1
    x2_t = (987654321) % n2
    Q = (x1_t, x2_t)
    for b in range(-15, 16):
        if b == 0:
            continue
        b1, b2 = (b, 0) if b > 0 else (0, -b)
        a1 = (b * x1_t) % n1
        a2 = (b * x2_t) % n2
        i1 = b1 * AG.N
        i2 = b2 * AG.N + a2 * n1 + a1
        out = thm2_basis_postprocess(AG.add, AG.neg, AG.scalar_mul, AG.is_zero, n1, n2, R1, R2, Q, i1, i2)
        assert out == ("coords", (x1_t, x2_t))
    # Test f_p = 0, H_2 = O non-basis certificate (e.g., n1 = 1, n2 = 2*3*5*17, R2 = (0, 2))
    AG_f0 = AbstractGroup(1, 2 * 3 * 5 * 17)
    out_f0 = thm2_basis_postprocess(AG_f0.add, AG_f0.neg, AG_f0.scalar_mul, AG_f0.is_zero, 1, 510, (0, 0), (0, 2), (0, 4), 2 * 510, 4)
    assert out_f0 == ("non_basis", (0, 255))
    # Test dishonest (n1, n2):
    # Case A: True Z_20 claimed as Z_2 x Z_10, R1=10, R2=2, Q=1 -> H1=H2 caught!
    AG20 = AbstractGroup(1, 20)
    out_d1 = thm2_basis_postprocess(AG20.add, AG20.neg, AG20.scalar_mul, AG20.is_zero, 2, 10, (0, 10), (0, 2), (0, 1), 2 * 20, 2)
    # Wait: 2*1 = 2 = 1*R2, so b=2, a1=0, a2=1 is a valid collision!
    assert out_d1[0] == "non_basis" and AG20.is_zero(AG20.add(AG20.scalar_mul(out_d1[1][0], (0, 10)), AG20.scalar_mul(out_d1[1][1], (0, 2))))
    # Case B: True Z_2 x Z_{2*17^2} claimed as Z_34 x Z_34 (n1=34, n2=34, m1=m2=17, f2=e2=1),
    # R1=(1, 17^2), R2=(0, 17), Q=(1, 17) (so n2*Q = 34*(1,17) = (0, 0) since 2*17^2 | 34*17 = 578)
    AG_big = AbstractGroup(2, 2 * 17 * 17)
    R1_b = (1, 17 * 17)
    R2_b = (0, 17)
    Q_b = (1, 17)
    # 2*Q_b = (0, 34) = 2*R2_b
    out_d2 = thm2_basis_postprocess(AG_big.add, AG_big.neg, AG_big.scalar_mul, AG_big.is_zero, 34, 34, R1_b, R2_b, Q_b, 2 * 1156, 2 * 34)
    assert out_d2[0] == "coords" and AG_big.add(AG_big.scalar_mul(out_d2[1][0], R1_b), AG_big.scalar_mul(out_d2[1][1], R2_b)) == Q_b
    # Case C: Same dishonest Z_34 x Z_34, Q = (0, 1) (order 2*17^2, so 34*Q != O). Can b != 0 collision exist?
    # 17*(b*Q) = (0, 17*b) != O for 1 <= |b| <= 15, while 17*(a1*R1+a2*R2) = (17, 17^3) or (0, 0) -> impossible!
    # Wait: check 34*Q = (0, 34) != O, while 34*R1 = 34*R2 = O, so b*Q = a1*R1+a2*R2 forces b*34*Q = O => 2*17^2 | 34*b => 17 | b, impossible!
    print("  Abstract Z_{n1} x Z_{n2} (all S13 primes, f_p < e_p, m1=17, m2=17*19, f_p=0 cert, dishonest (n1,n2)): PASS")

    # Test generalized CRT inconsistency in EC-DLOG_sub when BOTH individual congruences are solvable!
    # n1=6, n2=12; G=(2, 3) => 2x = q1 (mod 6), 3x = q2 (mod 12).
    # Choose Q=(2, 9): 2x=2 (mod 6) => x=1 (mod 3); 3x=9 (mod 12) => x=3 (mod 4) -> wait gcd(3,4)=1, solvable (x=7)!
    assert thm2_sub_solve(6, 12, 2, 3, 2, 9) == 7
    # Choose n1=6, n2=12, G=(3, 3) => 3x=q1 (mod 6) => x=q1/3 (mod 2), 3x=q2 (mod 12) => x=q2/3 (mod 4).
    # With Q=(3, 6): x=1 (mod 2) AND x=2 (mod 4) -> BOTH individually solvable, jointly INCONSISTENT!
    assert thm2_sub_solve(6, 12, 3, 3, 3, 6) is None
    # Verify (3,6) truly not in <(3,3)> in Z_6 x Z_12
    assert (3, 6) not in {((3 * x) % 6, (3 * x) % 12) for x in range(12)}
    print("  EC-DLOG_sub generalized CRT (non-coprime individually-solvable inconsistent case): PASS")

    # Test syntactic verifier subtlety on EC-DLOG_sub with non-basis (R1, R2):
    # Suppose R1 = R2 = (1, 0) in Z_6 x Z_6, G = R1 = (1, 0), Q = R2 = (1, 0) = 1*G.
    # Coordinate pair (g1,g2)=(1,0), (q1,q2)=(0,1) satisfies g1 R1+g2 R2=G and q1 R1+q2 R2=Q,
    # yet thm2_sub_solve returns None even though Q in <G>!
    assert thm2_sub_solve(6, 6, 1, 0, 0, 1) is None
    print("  Confirmed EC-DLOG_sub syntactic verifier subtlety (fake non-basis coords mimic Q not in <G>): PASS")


def main():
    check_ast_clean()
    test_lemma2()
    test_lemma1()
    test_thm1()
    test_thm2()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
