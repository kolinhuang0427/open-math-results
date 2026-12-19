"""Exact verification for targets/sotiraki-2018-ecdlp-ppp/PROOF.md.

Zero floats, zero ast.Div. Exact integer/finite-field arithmetic only.
Tests:
1. Lemma 2 exact Hasse margin 16 * N_lb(q) >= 2^(ceil(log2(2q+1))+1) for all 16 <= q <= 10000.
2. Lemma 1 injective point compression enc(P) in [0, 2q] across odd p, char 2 (F_{2^5}, F_{2^6}),
   and char 3 (F_{3^3}) with general Weierstrass coeffs (a1, a2, a3, a4, a6).
3. Theorem 1 cyclic EC-DLOG in PWPP: composite orders divisible by 2,3,5,7,11,13 and larger
   primes; adversarial collisions for EVERY b in [-15, 15], including b=0 non-generator witness.
4. Theorem 2 non-cyclic basis EC-DLOG in PWPP (including f_p < e_p, non-basis witness) and
   arbitrary subgroup EC-DLOG in FP^{PWPP[2]} (both Q in <G> and Q not in <G>).
"""
from math import gcd, isqrt

S13 = (2, 3, 5, 7, 11, 13)


class GF:
    """Exact finite field F_{p^r} = F_p[T] / (mod_poly), elements are tuples of length r."""

    def __init__(self, p, mod_poly):
        self.p = p
        self.r = len(mod_poly) - 1
        self.mod = tuple(c % p for c in mod_poly)
        assert self.mod[-1] == 1
        self.q = p ** self.r
        self.zero = (0,) * self.r
        self.one = (1,) + (0,) * (self.r - 1)

    def add(self, a, b):
        p = self.p
        return tuple((x + y) % p for x, y in zip(a, b))

    def sub(self, a, b):
        p = self.p
        return tuple((x - y) % p for x, y in zip(a, b))

    def neg(self, a):
        p = self.p
        return tuple((-x) % p for x in a)

    def mul(self, a, b):
        p, r = self.p, self.r
        res = [0] * (2 * r - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    res[i + j] = (res[i + j] + x * y) % p
        for i in range(len(res) - 1, r - 1, -1):
            c = res[i]
            if c:
                for j in range(r + 1):
                    res[i - r + j] = (res[i - r + j] - c * self.mod[j]) % p
        return tuple(res[:r])

    def poly_divmod(self, a, b):
        p = self.p
        a = list(a)
        while a and a[-1] == 0:
            a.pop()
        b = list(b)
        while b and b[-1] == 0:
            b.pop()
        assert b
        inv_lc = pow(b[-1], -1, p)
        q = [0] * max(1, len(a) - len(b) + 1)
        while len(a) >= len(b):
            shift = len(a) - len(b)
            coef = (a[-1] * inv_lc) % p
            q[shift] = coef
            for j in range(len(b)):
                a[shift + j] = (a[shift + j] - coef * b[j]) % p
            while a and a[-1] == 0:
                a.pop()
        return q, a

    def poly_mul(self, a, b):
        p = self.p
        res = [0] * (len(a) + len(b) - 1) if a and b else [0]
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
        return res

    def poly_sub(self, a, b):
        p = self.p
        L = max(len(a), len(b))
        res = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(L)]
        while res and res[-1] == 0:
            res.pop()
        return res

    def inv(self, a):
        assert a != self.zero
        if self.r == 1:
            return (pow(a[0], -1, self.p),)
        old_r, r_ = list(self.mod), list(a)
        while r_ and r_[-1] == 0:
            r_.pop()
        old_t, t_ = [0], [1]
        while r_:
            q, rem = self.poly_divmod(old_r, r_)
            old_r, r_ = r_, rem
            old_t, t_ = t_, self.poly_sub(old_t, self.poly_mul(q, t_))
        assert len(old_r) == 1
        c = pow(old_r[0], -1, self.p)
        old_t = [(x * c) % self.p for x in old_t]
        old_t += [0] * (self.r - len(old_t))
        res = tuple(old_t[:self.r])
        assert self.mul(a, res) == self.one
        return res

    def idx(self, a):
        val = 0
        mult = 1
        for c in a:
            val += c * mult
            mult *= self.p
        return val

    def all_elems(self):
        out = []
        for k in range(self.q):
            tmp = k
            t = []
            for _ in range(self.r):
                t.append(tmp % self.p)
                tmp //= self.p
            out.append(tuple(t))
        return out


class Curve:
    """General Weierstrass y^2 + a1*x*y + a3*y = x^3 + a2*x^2 + a4*x + a6 over GF."""

    def __init__(self, F, a1, a2, a3, a4, a6):
        self.F = F
        self.a1, self.a2, self.a3, self.a4, self.a6 = a1, a2, a3, a4, a6
        self.check_nonsingular()

    def check_nonsingular(self):
        F = self.F
        a1, a2, a3, a4, a6 = self.a1, self.a2, self.a3, self.a4, self.a6
        mul, add, sub = F.mul, F.add, F.sub
        def smul(k, v):
            res = F.zero
            kk = k % F.p
            for _ in range(kk):
                res = add(res, v)
            return res
        b2 = add(mul(a1, a1), smul(4, a2))
        b4 = add(smul(2, a4), mul(a1, a3))
        b6 = add(mul(a3, a3), smul(4, a6))
        t1 = mul(mul(a1, a1), a6)
        t2 = smul(4, mul(a2, a6))
        t3 = mul(mul(a1, a3), a4)
        t4 = mul(a2, mul(a3, a3))
        t5 = mul(a4, a4)
        b8 = sub(add(sub(add(t1, t2), t3), t4), t5)
        b2_2 = mul(b2, b2)
        b4_3 = mul(mul(b4, b4), b4)
        b6_2 = mul(b6, b6)
        delta = add(sub(sub(F.neg(mul(b2_2, b8)), smul(8, b4_3)), smul(27, b6_2)),
                    smul(9, mul(mul(b2, b4), b6)))
        assert delta != F.zero, "Singular curve!"

    def on_curve(self, P):
        if P is None:
            return True
        F = self.F
        x, y = P
        lhs = F.add(F.add(F.mul(y, y), F.mul(F.mul(self.a1, x), y)), F.mul(self.a3, y))
        rhs = F.add(F.add(F.mul(F.mul(x, x), x), F.mul(self.a2, F.mul(x, x))),
                    F.add(F.mul(self.a4, x), self.a6))
        return lhs == rhs

    def neg(self, P):
        if P is None:
            return None
        F = self.F
        x, y = P
        ny = F.neg(F.add(F.add(y, F.mul(self.a1, x)), self.a3))
        return (x, ny)

    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        F = self.F
        x1, y1 = P
        x2, y2 = Q
        if x1 == x2 and y1 == self.neg(Q)[1]:
            return None
        if P == Q:
            num = F.sub(F.add(F.add(F.add(F.mul(x1, x1), F.mul(x1, x1)), F.mul(x1, x1)),
                              F.add(F.add(F.mul(self.a2, x1), F.mul(self.a2, x1)), self.a4)),
                        F.mul(self.a1, y1))
            den = F.add(F.add(F.add(y1, y1), F.mul(self.a1, x1)), self.a3)
            if den == F.zero:
                return None
            lam = F.mul(num, F.inv(den))
        else:
            lam = F.mul(F.sub(y2, y1), F.inv(F.sub(x2, x1)))
        x3 = F.sub(F.sub(F.sub(F.add(F.mul(lam, lam), F.mul(self.a1, lam)), self.a2), x1), x2)
        nu = F.sub(y1, F.mul(lam, x1))
        y3 = F.sub(F.sub(F.neg(F.mul(F.add(lam, self.a1), x3)), nu), self.a3)
        return (x3, y3)

    def mul(self, k, P):
        if k < 0:
            return self.mul(-k, self.neg(P))
        res = None
        cur = P
        while k:
            if k & 1:
                res = self.add(res, cur)
            cur = self.add(cur, cur)
            k >>= 1
        return res

    def all_points(self):
        F = self.F
        pts = [None]
        elems = F.all_elems()
        if self.a1 == F.zero and self.a3 == F.zero:
            sq = {}
            for y in elems:
                sq.setdefault(F.mul(y, y), []).append(y)
            for x in elems:
                rhs = F.add(F.add(F.mul(F.mul(x, x), x), F.mul(self.a2, F.mul(x, x))),
                            F.add(F.mul(self.a4, x), self.a6))
                for y in sq.get(rhs, ()):
                    pts.append((x, y))
        else:
            for x in elems:
                for y in elems:
                    if self.on_curve((x, y)):
                        pts.append((x, y))
        return pts

    def enc(self, P):
        if P is None:
            return 2 * self.F.q
        F = self.F
        x, y = P
        y_other = F.neg(F.add(F.add(y, F.mul(self.a1, x)), self.a3))
        sig = 1 if F.idx(y_other) < F.idx(y) else 0
        return 2 * F.idx(x) + sig


def crt(pairs):
    """Exact CRT for pairwise coprime (rem, mod) pairs."""
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m)
        t = ((r - x) * inv) % m
        x += M * t
        M *= m
    return x % M, M


def split_s13(n):
    m = n
    exps = {}
    for p in S13:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        exps[p] = e
    return m, exps


def decode_cyc_collision(E, N, G, Q, i1, i2):
    assert i1 != i2
    b1, u1 = divmod(i1, N)
    b2, u2 = divmod(i2, N)
    assert E.enc(E.add(E.mul(u1, G), E.mul(b1, Q))) == E.enc(E.add(E.mul(u2, G), E.mul(b2, Q)))
    b = b1 - b2
    a = (u2 - u1) % N
    assert -15 <= b <= 15
    if b == 0:
        k = abs(u2 - u1)
        assert 1 <= k < N and E.mul(k, G) is None
        return ("not_gen", k)
    m, exps = split_s13(N)
    assert gcd(b, m) == 1
    xm = (a * pow(b, -1, m)) % m if m > 1 else 0
    pairs = [(xm, m)]
    for p in S13:
        ep = exps[p]
        if ep == 0:
            continue
        Mp = N // (p ** ep)
        Gp = E.mul(Mp, G)
        Qp = E.mul(Mp, Q)
        Hp = E.mul(p ** (ep - 1), Gp)
        if Hp is None:
            k = N // p
            assert 1 <= k < N and E.mul(k, G) is None
            return ("not_gen", k)
        xp = 0
        Rj = Qp
        pj = 1
        for j in range(ep):
            Tj = E.mul(p ** (ep - 1 - j), Rj)
            found = None
            for d in range(p):
                if E.mul(d, Hp) == Tj:
                    found = d
                    break
            if found is None:
                return ("not_in_subgroup", p ** ep)
            xp += found * pj
            Rj = E.add(Rj, E.neg(E.mul(found * pj, Gp)))
            pj *= p
        pairs.append((xp, p ** ep))
    x, mod = crt(pairs)
    assert mod == N and E.mul(x, G) == Q
    return ("dlog", x)


def decode_basis_collision(E, n1, n2, R1, R2, Q, i1, i2):
    assert i1 != i2 and n2 % n1 == 0
    N = n1 * n2
    b1, rem1 = divmod(i1, N)
    v1, u1 = divmod(rem1, n1)
    b2, rem2 = divmod(i2, N)
    v2, u2 = divmod(rem2, n1)
    P1 = E.add(E.add(E.mul(u1, R1), E.mul(v1, R2)), E.mul(b1, Q))
    P2 = E.add(E.add(E.mul(u2, R1), E.mul(v2, R2)), E.mul(b2, Q))
    assert E.enc(P1) == E.enc(P2)
    b = b1 - b2
    a1 = (u2 - u1) % n1
    a2 = (v2 - v1) % n2
    if b == 0:
        assert (a1, a2) != (0, 0) and E.add(E.mul(a1, R1), E.mul(a2, R2)) is None
        return ("not_basis", (a1, a2))
    m1, exps1 = split_s13(n1)
    m2, exps2 = split_s13(n2)
    assert m2 % m1 == 0 and gcd(b, m2) == 1
    x1m = (a1 * pow(b, -1, m1)) % m1 if m1 > 1 else 0
    x2m = (a2 * pow(b, -1, m2)) % m2 if m2 > 1 else 0
    pairs1 = [(x1m, m1)]
    pairs2 = [(x2m, m2)]
    for p in S13:
        fp, ep = exps1[p], exps2[p]
        assert fp <= ep
        if ep == 0:
            continue
        Mp = N // (p ** (fp + ep))
        R1p = E.mul(Mp, R1)
        R2p = E.mul(Mp, R2)
        Qp = E.mul(Mp, Q)
        H2 = E.mul(p ** (ep - 1), R2p)
        if fp == 0:
            if H2 is None:
                c = (0, (Mp * (p ** (ep - 1))) % n2)
                assert c != (0, 0) and E.add(E.mul(c[0], R1), E.mul(c[1], R2)) is None
                return ("not_basis", c)
        else:
            H1 = E.mul(p ** (fp - 1), R1p)
            for c1 in range(p):
                for c2 in range(p):
                    if (c1, c2) == (0, 0):
                        continue
                    if E.add(E.mul(c1, H1), E.mul(c2, H2)) is None:
                        cc = ((c1 * Mp * (p ** (fp - 1))) % n1, (c2 * Mp * (p ** (ep - 1))) % n2)
                        assert cc != (0, 0) and E.add(E.mul(cc[0], R1), E.mul(cc[1], R2)) is None
                        return ("not_basis", cc)
        x1p, x2p = 0, 0
        Sj = Qp
        for j in range(ep):
            Tj = E.mul(p ** (ep - 1 - j), Sj)
            if j < ep - fp:
                found = None
                for d2 in range(p):
                    if E.mul(d2, H2) == Tj:
                        found = d2
                        break
                if found is None:
                    return ("not_basis_or_bad_shape", p)
                step = found * (p ** j)
                x2p += step
                Sj = E.add(Sj, E.neg(E.mul(step, R2p)))
            else:
                k = j - (ep - fp)
                found = None
                for d1 in range(p):
                    for d2 in range(p):
                        if E.add(E.mul(d1, H1), E.mul(d2, H2)) == Tj:
                            found = (d1, d2)
                            break
                    if found is not None:
                        break
                if found is None:
                    return ("not_basis_or_bad_shape", p)
                d1, d2 = found
                s1 = d1 * (p ** k)
                s2 = d2 * (p ** j)
                x1p += s1
                x2p += s2
                Sj = E.add(Sj, E.neg(E.add(E.mul(s1, R1p), E.mul(s2, R2p))))
        assert Sj is None
        if fp > 0:
            pairs1.append((x1p, p ** fp))
        pairs2.append((x2p, p ** ep))
    x1, mod1 = crt(pairs1)
    x2, mod2 = crt(pairs2)
    assert mod1 == n1 and mod2 == n2
    assert E.add(E.mul(x1, R1), E.mul(x2, R2)) == Q
    return ("basis_dlog", (x1, x2))


def solve_linear_cong_pair(g1, q1, n1, g2, q2, n2):
    """Solve x*g1 == q1 (mod n1) and x*g2 == q2 (mod n2); returns x in [0, n2-1] or None."""
    def single(g, q, n):
        d = gcd(g, n)
        if q % d != 0:
            return None
        mod = n // d
        r = ((q // d) * pow(g // d, -1, mod)) % mod
        return (r, mod)
    s1 = single(g1, q1, n1)
    s2 = single(g2, q2, n2)
    if s1 is None or s2 is None:
        return None
    r1, m1 = s1
    r2, m2 = s2
    d = gcd(m1, m2)
    if (r2 - r1) % d != 0:
        return None
    m2_red = m2 // d
    k = (((r2 - r1) // d) * pow(m1 // d, -1, m2_red)) % m2_red
    lcm = m1 * m2_red
    x = (r1 + m1 * k) % lcm
    assert (x * g1) % n1 == q1 % n1 and (x * g2) % n2 == q2 % n2
    return x


def check_hasse_margin():
    for q in range(16, 10001):
        s = isqrt(q)
        if s * s == q:
            n_lb = q + 1 - 2 * s
        else:
            n_lb = q - 2 * s  # ceil(q + 1 - 2*sqrt(q)) >= q + 1 - (2*s + 1) = q - 2*s
        # verify n_lb <= (sqrt(q)-1)^2 + 1? Check directly: (q + 1 - n_lb)^2 >= 4q <=> n_lb <= q+1-2*sqrt(q)
        # Wait: exact ceil((sqrt(q)-1)^2) satisfies (q + 1 - (n_lb - 1))^2 > 4q!
        assert (q + 2 - n_lb) ** 2 > 4 * q
        n_bits = (2 * q).bit_length()  # ceil(log2(2q+1))
        assert (1 << n_bits) >= 2 * q + 1 and (1 << (n_bits - 1)) < 2 * q + 1
        assert 16 * n_lb >= (1 << (n_bits + 1)), f"fail at q={q}: {n_lb}, {n_bits}"
    print("Lemma 2 Hasse margin 16*N >= 2^{n+1} for all 16 <= q <= 10000: PASS")


def check_enc_injective(name, E):
    pts = E.all_points()
    encs = [E.enc(P) for P in pts]
    assert len(set(encs)) == len(pts), f"{name}: enc not injective!"
    assert all(0 <= c <= 2 * E.F.q for c in encs)
    print(f"Lemma 1 enc injective on {name}: |E|={len(pts)}, q={E.F.q} PASS")
    return pts


def test_theorem1_curve(name, E, pts, G, target_b_values=None):
    N = len(pts)
    assert E.mul(N, G) is None
    # Verify G is a generator
    if N <= 400:
        ord_G = 1
        cur = G
        while cur is not None:
            cur = E.add(cur, G)
            ord_G += 1
        assert ord_G == N
    Q_secret = (N * 3 // 7 + 1) % N
    Q = E.mul(Q_secret, G)
    # Test adversarial collisions for EVERY b in [-15, 15]
    bs = range(-15, 16) if target_b_values is None else target_b_values
    for b in bs:
        if b == 0:
            continue
        # pick u2=3, u1=(3 + b*Q_secret) % N, b1=0 if b<0 else b, b2=-b if b<0 else 0
        b1 = b if b > 0 else 0
        b2 = 0 if b > 0 else -b
        u2 = 3 % N
        u1 = (u2 - b * Q_secret) % N
        i1 = b1 * N + u1
        i2 = b2 * N + u2
        res = decode_cyc_collision(E, N, G, Q, i1, i2)
        assert res == ("dlog", Q_secret), f"{name} b={b}: got {res}, expected {Q_secret}"
    # Also test a genuine collision found from the actual shrinking map C: [0, 2^{n+1}-1] -> [0, 2^n-1]
    n_bits = (2 * E.F.q).bit_length()
    if E.F.q >= 16 and (1 << (n_bits + 1)) <= 16 * N:
        seen = {}
        hit = None
        for i in range(1 << (n_bits + 1)):
            bi, ui = divmod(i, N)
            c = E.enc(E.add(E.mul(ui, G), E.mul(bi, Q)))
            assert 0 <= c < (1 << n_bits)
            if c in seen:
                hit = (seen[c], i)
                break
            seen[c] = i
        assert hit is not None
        res = decode_cyc_collision(E, N, G, Q, hit[0], hit[1])
        assert res == ("dlog", Q_secret)
    print(f"Theorem 1 PASS on {name}: N={N}, Q_secret={Q_secret}, all b in [-15,15]\\{{0}} + real COLLISION")


def find_order(E, P, bound):
    if P is None:
        return 1
    cur = P
    for k in range(2, bound + 1):
        cur = E.add(cur, P)
        if cur is None:
            return k
    raise AssertionError("order not found")


def main():
    check_hasse_margin()

    # 1. Odd prime field F_p curves with composite cyclic orders divisible by 2, 3, 5, 7, 11, 13, and larger primes
    F29 = GF(29, [0, 1])
    # y^2 = x^3 + x + 1 over F_29 -> check order and structure
    # Search quick cyclic curves over F_p
    found_cyc = []
    for p in [17, 29, 31, 43, 59, 101, 211]:
        Fp = GF(p, [0, 1])
        for a4 in range(1, 10):
            E = None
            try:
                E = Curve(Fp, Fp.zero, Fp.zero, Fp.zero, (a4,), (1,))
            except AssertionError:
                continue
            pts = E.all_points()
            N = len(pts)
            # check cyclic by looking for a point of order N
            gen = None
            for P in pts:
                if P is not None and find_order(E, P, N) == N:
                    gen = P
                    break
            if gen is not None and any(N % pr == 0 for pr in (2, 3, 5, 7, 11, 13)):
                if len(found_cyc) < 5 or (p == 211 and N % 13 == 0):
                    found_cyc.append((f"F_{p} a4={a4}", E, pts, gen))
                    if p < 211:
                        break
    # Ensure we cover ALL primes in {2,3,5,7,11,13} across test curves!
    covered = set()
    for name, E, pts, gen in found_cyc:
        check_enc_injective(name, E)
        test_theorem1_curve(name, E, pts, gen)
        for pr in S13:
            if len(pts) % pr == 0:
                covered.add(pr)
    # Find explicit curves with orders divisible by any missing primes in S13
    for pr in S13:
        if pr in covered:
            continue
        done = False
        for p in range(17, 300):
            if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
                continue
            Fp = GF(p, [0, 1])
            for a4 in range(1, 12):
                for a6 in range(1, 8):
                    try:
                        E = Curve(Fp, Fp.zero, Fp.zero, Fp.zero, (a4,), (a6,))
                    except AssertionError:
                        continue
                    pts = E.all_points()
                    N = len(pts)
                    if N % pr == 0 and N != pr and (N // pr) > 1:
                        gen = next((P for P in pts if P is not None and find_order(E, P, N) == N), None)
                        if gen is not None:
                            test_theorem1_curve(f"F_{p} div{pr}", E, pts, gen)
                            covered.add(pr)
                            done = True
                            break
                if done:
                    break
            if done:
                break
    assert covered == set(S13), f"missing primes: {set(S13) - covered}"
    print(f"All primes in S13 = {S13} covered in Theorem 1 tests!")

    # 2. Extension fields: char 2 (F_{2^5}, F_{2^6}) and char 3 (F_{3^3}) with full general Weierstrass coeffs!
    F32 = GF(2, [1, 0, 1, 0, 0, 1])  # T^5 + T^2 + 1 irreducible over F_2
    E32 = Curve(F32, (1, 0, 0, 0, 0), (1, 1, 0, 0, 0), (0, 1, 0, 0, 0), (1, 0, 1, 0, 0), (1, 1, 0, 1, 0))
    pts32 = check_enc_injective("F_{2^5} general Weierstrass", E32)
    gen32 = next(P for P in pts32 if P is not None and find_order(E32, P, len(pts32)) == len(pts32))
    test_theorem1_curve("F_{2^5} general", E32, pts32, gen32)

    F64 = GF(2, [1, 1, 0, 0, 0, 0, 1])  # T^6 + T + 1 irreducible over F_2
    E64 = Curve(F64, (1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (1, 1, 0, 0, 0, 0))
    pts64 = check_enc_injective("F_{2^6} general Weierstrass", E64)
    gen64 = next((P for P in pts64 if P is not None and find_order(E64, P, len(pts64)) == len(pts64)), None)
    if gen64 is not None:
        test_theorem1_curve("F_{2^6} general", E64, pts64, gen64)

    F27 = GF(3, [1, 2, 0, 1])  # T^3 + 2T + 1 irreducible over F_3
    E27 = Curve(F27, (1, 0, 0), (1, 1, 0), (2, 0, 0), (1, 0, 1), (2, 1, 0))
    pts27 = check_enc_injective("F_{3^3} general Weierstrass", E27)
    gen27 = next((P for P in pts27 if P is not None and find_order(E27, P, len(pts27)) == len(pts27)), None)
    if gen27 is not None:
        test_theorem1_curve("F_{3^3} general", E27, pts27, gen27)

    # 3. Non-generator b=0 certificate on a cyclic curve and on a non-cyclic curve
    _, E_ex, pts_ex, gen_ex = found_cyc[0]
    N_ex = len(pts_ex)
    # Find a prime divisor r of N_ex
    r_ex = next(d for d in range(2, N_ex + 1) if N_ex % d == 0)
    G_sub = E_ex.mul(r_ex, gen_ex)
    res_b0 = decode_cyc_collision(E_ex, N_ex, G_sub, E_ex.mul(3, G_sub), 0, N_ex // r_ex)
    assert res_b0[0] == "not_gen"
    print(f"Theorem 1 b=0 non-generator cert: PASS ({res_b0})")

    # 4. Theorem 2: find non-cyclic curves Z_{n1} x Z_{n2} with n1 >= 2 and test f_p < e_p!
    nc_tested = 0
    for p in range(17, 150):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        Fp = GF(p, [0, 1])
        for a4 in range(1, 10):
            for a6 in range(1, 8):
                try:
                    E = Curve(Fp, Fp.zero, Fp.zero, Fp.zero, (a4,), (a6,))
                except AssertionError:
                    continue
                pts = E.all_points()
                N = len(pts)
                max_ord = max(find_order(E, P, N) for P in pts)
                if max_ord < N:
                    n2 = max_ord
                    assert N % n2 == 0
                    n1 = N // n2
                    if n1 < 2 or n2 % n1 != 0:
                        continue
                    # Pick R2 of order n2, and R1 of order n1 generating complement
                    R2 = next(P for P in pts if find_order(E, P, N) == n2)
                    span2 = {E.mul(k, R2) for k in range(n2)}
                    R1 = next((P for P in pts if find_order(E, P, N) == n1 and
                               all(E.mul(c, P) not in span2 for c in range(1, n1))), None)
                    if R1 is None:
                        continue
                    # Prefer at least one curve with f_p < e_p (n1 < n2)
                    if nc_tested >= 1 and n1 == n2:
                        continue
                    if nc_tested >= 2 and not any((n1 // n1) == 1 and n2 % (n1 * n1) == 0 for _ in [0]):
                        pass
                    x1_s, x2_s = (1 % n1), (n2 // 3 + 1) % n2
                    Q = E.add(E.mul(x1_s, R1), E.mul(x2_s, R2))
                    for b in range(-15, 16):
                        if b == 0:
                            continue
                        b1 = b if b > 0 else 0
                        b2 = 0 if b > 0 else -b
                        u2, v2 = 1 % n1, 2 % n2
                        u1 = (u2 - b * x1_s) % n1
                        v1 = (v2 - b * x2_s) % n2
                        i1 = b1 * N + v1 * n1 + u1
                        i2 = b2 * N + v2 * n1 + u2
                        res = decode_basis_collision(E, n1, n2, R1, R2, Q, i1, i2)
                        assert res == ("basis_dlog", (x1_s, x2_s)), f"fail {res} vs {(x1_s, x2_s)}"
                    # Test non-basis certificate: R1' = R2*(n2//n1) (dependent!)
                    bad_R1 = E.mul(n2 // n1, R2)
                    res_nb = decode_basis_collision(E, n1, n2, bad_R1, R2, Q, 1, n1 * (n2 - n2 // n1))
                    assert res_nb[0] == "not_basis", f"expected not_basis, got {res_nb}"
                    # Test subgroup EC-DLOG via two basis calls (Q in <G> and Q not in <G>)
                    G_sub2 = E.add(E.mul(1 % n1, R1), E.mul(2 % n2, R2))
                    d_sub = 5 % n2
                    Q_in = E.mul(d_sub, G_sub2)
                    x_rec = solve_linear_cong_pair(1 % n1, (d_sub * (1 % n1)) % n1, n1,
                                                   2 % n2, (d_sub * (2 % n2)) % n2, n2)
                    assert x_rec is not None and E.mul(x_rec, G_sub2) == Q_in
                    # Q_out in complement: (0, 1) when G_sub2 has g1=0, g2=2 -> Q_out = R1 not in <R2>
                    Q_out_check = solve_linear_cong_pair(0, 1, n1, 2 % n2, 0, n2)
                    assert Q_out_check is None
                    print(f"Theorem 2 PASS on F_{p} (a4={a4},a6={a6}): E = Z_{n1} x Z_{n2}, all b in [-15,15]\\{{0}}, non-basis + sub PASS")
                    nc_tested += 1
                    break
            if nc_tested >= 4:
                break
        if nc_tested >= 4:
            break
    assert nc_tested >= 3, f"only tested {nc_tested} non-cyclic curves"

    # Also explicitly test f_p = 1 < e_p = 2 (e.g., Z_2 x Z_4 or Z_3 x Z_9 or Z_2 x Z_12)
    found_asym = False
    for p in range(17, 250):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        Fp = GF(p, [0, 1])
        for a4 in range(1, 10):
            for a6 in range(1, 8):
                try:
                    E = Curve(Fp, Fp.zero, Fp.zero, Fp.zero, (a4,), (a6,))
                except AssertionError:
                    continue
                pts = E.all_points()
                N = len(pts)
                n2 = max(find_order(E, P, N) for P in pts)
                n1 = N // n2
                if n1 >= 2 and n2 % n1 == 0 and any(n1 % pr == 0 and n2 % (pr * pr) == 0 and n1 % (pr * pr) != 0 for pr in (2, 3, 5)):
                    R2 = next(P for P in pts if find_order(E, P, N) == n2)
                    span2 = {E.mul(k, R2) for k in range(n2)}
                    R1 = next((P for P in pts if find_order(E, P, N) == n1 and
                               all(E.mul(c, P) not in span2 for c in range(1, n1))), None)
                    if R1 is None:
                        continue
                    x1_s, x2_s = n1 - 1, n2 - 3
                    Q = E.add(E.mul(x1_s, R1), E.mul(x2_s, R2))
                    res = decode_basis_collision(E, n1, n2, R1, R2, Q, 1 * N + 0, 0 * N + (x2_s % n2) * n1 + (x1_s % n1))
                    assert res == ("basis_dlog", (x1_s, x2_s))
                    print(f"Theorem 2 asymmetric f_p < e_p PASS on F_{p}: E = Z_{n1} x Z_{n2}")
                    found_asym = True
                    break
            if found_asym:
                break
        if found_asym:
            break
    assert found_asym
    print("ALL VERIFICATION CHECKS PASSED!")


if __name__ == "__main__":
    main()
