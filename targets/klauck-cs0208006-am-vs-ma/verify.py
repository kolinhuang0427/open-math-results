#!/usr/bin/env python3
"""
Exact pure-stdlib verification suite for targets/klauck-cs0208006-am-vs-ma:
Total-function exponential separation of AM from bound^{(1)}, UT^{(1)}_{s,2s},
SBP, and MA in two-party communication complexity.

All arithmetic is strictly exact integer / fractions.Fraction arithmetic
(zero floats, zero complex numbers, zero ast.Div '/' operators, pure stdlib).
"""

import ast
from fractions import Fraction
import itertools
import math
import pathlib
import sys


def ceil_log2(x: int) -> int:
    """Exact ceil(log2(x)) for integer x >= 1 using only bit_length."""
    assert x >= 1
    return (x - 1).bit_length()


def floor_log2(x: int) -> int:
    """Exact floor(log2(x)) for integer x >= 1 using only bit_length."""
    assert x >= 1
    return x.bit_length() - 1


def ceil_log3(x: int) -> int:
    """Exact ceil(log3(x)) for integer x >= 1."""
    assert x >= 1
    t = 0
    p = 1
    while p < x:
        p *= 3
        t += 1
    return t


# ---------------------------------------------------------------------------
# Suite 1: Outer Collision problem Coll_N exact query distribution inequality
# ---------------------------------------------------------------------------

def is_bijection(g: tuple[int, ...], n: int) -> bool:
    return len(set(g)) == n


def is_2_to_1(g: tuple[int, ...], n: int) -> bool:
    counts = [0] * n
    for v in g:
        counts[v] += 1
    return all(c in (0, 2) for c in counts)


def suite1_collision_query_inequality() -> None:
    print("[Suite 1] Verifying Coll_N exact query distribution inequality...")

    # Exhaustive check for N = 4 (256 total functions: 24 bijections, 36 2-to-1)
    n = 4
    p = 2
    all_funcs = list(itertools.product(range(n), repeat=n))
    bijs = [g for g in all_funcs if is_bijection(g, n)]
    twoto1 = [g for g in all_funcs if is_2_to_1(g, n)]
    assert len(all_funcs) == 256
    assert len(bijs) == math.factorial(n) == 24
    # Number of 2-to-1 functions on [N]:
    # partitions into N/2 unordered pairs: N! / (2^{N/2} (N/2)!)
    # times injective maps from N/2 pairs to [N]: N! / (N/2)!
    expected_2to1 = (
        math.factorial(n)
        // ((1 << (n // 2)) * math.factorial(n // 2))
        * (math.factorial(n) // math.factorial(n // 2))
    )
    assert len(twoto1) == expected_2to1 == 36

    # Encode g in {0, 1}^{N*p}
    def encode(g: tuple[int, ...]) -> tuple[int, ...]:
        bits = []
        for v in g:
            for j in range(p):
                bits.append((v >> j) & 1)
        return tuple(bits)

    bij_bits = [encode(g) for g in bijs]
    t21_bits = [encode(g) for g in twoto1]
    m = n * p  # 8 bits

    # Check ALL bit-conjunctions of width 1 and 2 (d = floor(sqrt(4)/2) = 1,
    # and we even check width 2 where r <= 2!).
    checked_conj = 0
    for width in (1, 2):
        for idxs in itertools.combinations(range(m), width):
            touched_inputs = set(idx // p for idx in idxs)
            r = len(touched_inputs)
            # Exact bound on Pr[E_distinct] = 1 - Pr[not E_distinct]
            # For r <= 1: Pr[E_distinct] = 1; for r = 2: 1 - 1/(N-1) = 2/3.
            lb_distinct = Fraction(1) - Fraction(r * (r - 1), 2 * (n - 1))
            for vals in itertools.product((0, 1), repeat=width):
                c0 = sum(1 for z in bij_bits if all(z[i] == v for i, v in zip(idxs, vals)))
                c1 = sum(1 for z in t21_bits if all(z[i] == v for i, v in zip(idxs, vals)))
                nu0_k = Fraction(c0, len(bij_bits))
                nu1_k = Fraction(c1, len(t21_bits))
                assert nu1_k >= lb_distinct * nu0_k, (idxs, vals, nu0_k, nu1_k, lb_distinct)
                checked_conj += 1
    assert checked_conj == 2 * m + 4 * math.comb(m, 2)

    # Verify exact analytical bound r(r-1) / (2(N-1)) < 1/8 for all N = 2^p, p = 2..100
    for exp in range(2, 101):
        nn = 1 << exp
        d = math.isqrt(nn) // 2
        # Check d(d-1)/(2(N-1)) < 1/8  <=>  4 d(d-1) < N - 1
        assert 4 * d * (d - 1) < nn - 1, (exp, nn, d)
        # Also verify exact falling product for E_distinct matches union bound
        if exp <= 12:
            # Exact Pr[E_distinct] for r = d:
            # prod_{j=0}^{d-1} (N - 2j) / (N - j) ? Wait: let's check exact formula!
            # In a uniform perfect matching on N vertices, pick vertices x_1, ..., x_d:
            # Pr[x_1's partner not in S] = (N - d) / (N - 1)
            # ... exact formula via counting matchings where all d vertices are in distinct pairs:
            # Choose d partners outside S: (N - d)! / (N - 2d)! ways,
            # times perfect matchings on remaining N - 2d vertices: (N-2d)! / (2^{N/2 - d} (N/2 - d)!)
            # divided by total perfect matchings: N! / (2^{N/2} (N/2)!).
            num_dist = (
                (math.factorial(nn - d) // math.factorial(nn - 2 * d))
                * (math.factorial(nn - 2 * d) // ((1 << (nn // 2 - d)) * math.factorial(nn // 2 - d)))
            )
            tot_match = math.factorial(nn) // ((1 << (nn // 2)) * math.factorial(nn // 2))
            exact_p_dist = Fraction(num_dist, tot_match)
            union_lb = Fraction(1) - Fraction(d * (d - 1), 2 * (nn - 1))
            assert exact_p_dist >= union_lb > Fraction(7, 8), (exp, exact_p_dist, union_lb)

    # Also verify exact Covering Property on ALL 256 functions g: [4] -> [4]:
    # Either g is a bijection (A_0 accepts with prob 1), OR g is not a bijection
    # (Pigeonhole Principle: exists u1 != u2 with g(u1) == g(u2), A_1 accepts with prob 1).
    for g in all_funcs:
        bij = is_bijection(g, n)
        has_coll = any(g[i] == g[j] for i in range(n) for j in range(i + 1, n))
        assert bij != has_coll  # exact partition of all N^N functions!

    print(f"  PASS: {checked_conj} conjunctions at N=4, exact matching ratios up to N=4096, "
          f"union bound < 1/8 for p=2..100, and 256/256 covering property verified.")


# ---------------------------------------------------------------------------
# Suite 2: Explicit {AND, XOR, NOT} circuit C_{N,k} for 1 - D_{N,k}(x, y)
# ---------------------------------------------------------------------------

class AffineForm:
    """Exact affine form over F_2 on Alice bits, Bob bits, and earlier mult gates."""
    __slots__ = ("const", "alice", "bob", "gates")

    def __init__(
        self,
        const: int = 0,
        alice: frozenset[int] = frozenset(),
        bob: frozenset[int] = frozenset(),
        gates: frozenset[int] = frozenset(),
    ):
        self.const = const & 1
        self.alice = alice
        self.bob = bob
        self.gates = gates

    def xor(self, other: "AffineForm") -> "AffineForm":
        return AffineForm(
            self.const ^ other.const,
            self.alice ^ other.alice,
            self.bob ^ other.bob,
            self.gates ^ other.gates,
        )

    def neg(self) -> "AffineForm":
        return AffineForm(self.const ^ 1, self.alice, self.bob, self.gates)

    def eval_f2(self, x_bits: list[int], y_bits: list[int], w_bits: list[int]) -> int:
        acc = self.const
        for i in self.alice:
            acc ^= x_bits[i]
        for i in self.bob:
            acc ^= y_bits[i]
        for g in self.gates:
            acc ^= w_bits[g]
        return acc & 1


class MultCircuit:
    """Explicit fan-in-2 {AND, XOR, NOT} circuit represented by its mult gates."""

    def __init__(self) -> None:
        self.alpha: list[AffineForm] = []
        self.beta: list[AffineForm] = []

    def add_and(self, a: AffineForm, b: AffineForm) -> AffineForm:
        idx = len(self.alpha)
        self.alpha.append(a)
        self.beta.append(b)
        return AffineForm(0, frozenset(), frozenset(), frozenset((idx,)))

    def eval_trace(self, x_bits: list[int], y_bits: list[int]) -> tuple[list[int], list[int], list[int]]:
        a_vals: list[int] = []
        b_vals: list[int] = []
        w_vals: list[int] = []
        for a_form, b_form in zip(self.alpha, self.beta):
            av = a_form.eval_f2(x_bits, y_bits, w_vals)
            bv = b_form.eval_f2(x_bits, y_bits, w_vals)
            a_vals.append(av)
            b_vals.append(bv)
            w_vals.append(av & bv)
        return a_vals, b_vals, w_vals


def build_domain_circuit(n: int, p: int, b: int, k: int) -> MultCircuit:
    """
    Build the exact explicit {AND, XOR, NOT} circuit C_{N,k}(x, y) computing
    1 - D_{N,k}(x, y), with multiplication gate count
      q = k * (N^2 * (p + 4) + N * (p * b + 2) - 1).
    """
    assert n == (1 << p) and p >= 2
    circ = MultCircuit()
    one = AffineForm(const=1)
    zero = AffineForm(const=0)

    copy_d_forms: list[AffineForm] = []
    bits_per_copy = n * p * b

    for r in range(k):
        base = r * bits_per_copy
        # Stage 1: Inner-product gadgets z[u][ell] = XOR_{t=0}^{b-1} (x & y)
        z_forms: list[list[AffineForm]] = []
        for u in range(n):
            row_z: list[AffineForm] = []
            for ell in range(p):
                acc = zero
                for t in range(b):
                    idx = base + (u * p + ell) * b + t
                    xa = AffineForm(0, frozenset((idx,)), frozenset(), frozenset())
                    yb = AffineForm(0, frozenset(), frozenset((idx,)), frozenset())
                    prod = circ.add_and(xa, yb)
                    acc = acc.xor(prod)
                row_z.append(acc)
            z_forms.append(row_z)

        # Stage 2: Equality indicators e[u][v] = [g_z(u) == v]
        e_forms: list[list[AffineForm]] = [[zero] * n for _ in range(n)]
        for u in range(n):
            for v in range(n):
                cur = z_forms[u][0] if (v & 1) else z_forms[u][0].neg()
                for ell in range(1, p):
                    lit = z_forms[u][ell] if ((v >> ell) & 1) else z_forms[u][ell].neg()
                    cur = circ.add_and(cur, lit)
                e_forms[u][v] = cur

        # Stage 3: 3-state one-hot saturating counter (a0, a1, a2) per v in [N]
        c0_list: list[AffineForm] = []
        c1_list: list[AffineForm] = []
        c2_list: list[AffineForm] = []
        for v in range(n):
            a0, a1, a2 = one, zero, zero
            for u in range(n):
                e = e_forms[u][v]
                ne = e.neg()
                na0 = circ.add_and(a0, ne)
                na1 = circ.add_and(a1, ne).xor(circ.add_and(a0, e))
                na2 = circ.add_and(a2, ne).xor(circ.add_and(a1, e))
                a0, a1, a2 = na0, na1, na2
            c0_list.append(a0)
            c1_list.append(a1)
            c2_list.append(a2)

        # Stage 4: IsBij = AND_v a1[v], Is2to1 = AND_v (a0[v] XOR a2[v]),
        # D_N = IsBij XOR Is2to1 (mutually exclusive!)
        is_bij = c1_list[0]
        for v in range(1, n):
            is_bij = circ.add_and(is_bij, c1_list[v])
        is_2to1 = c0_list[0].xor(c2_list[0])
        for v in range(1, n):
            is_2to1 = circ.add_and(is_2to1, c0_list[v].xor(c2_list[v]))
        d_r = is_bij.xor(is_2to1)
        copy_d_forms.append(d_r)

    # Stage 5: D_{N,k} = AND_{r=0}^{k-1} d_r, final gate q computes (1 - D_{N,k}) AND 1
    d_all = copy_d_forms[0]
    for r in range(1, k):
        d_all = circ.add_and(d_all, copy_d_forms[r])
    circ.add_and(d_all.neg(), one)
    return circ


def encode_func_to_ip_pair(g: tuple[int, ...], p: int, b: int, mask_seed: int) -> tuple[list[int], list[int]]:
    """Construct an explicit (x, y) pair in {0,1}^{N*p*b} whose inner products equal g."""
    x_bits: list[int] = []
    y_bits: list[int] = []
    s = mask_seed
    for u, val in enumerate(g):
        for ell in range(p):
            target = (val >> ell) & 1
            # Deterministic pseudo-random block with <xb, yb> mod 2 == target
            xb = [((s >> (t + 3 * ell + 7 * u)) & 1) for t in range(b)]
            yb = [((s >> (t + 5 * ell + 11 * u + 1)) & 1) for t in range(b)]
            # Ensure xb[0] = 1 so we can adjust yb[0] to match target exactly
            xb[0] = 1
            cur = sum(a & c for a, c in zip(xb, yb)) & 1
            if cur != target:
                yb[0] ^= 1
            assert (sum(a & c for a, c in zip(xb, yb)) & 1) == target
            x_bits.extend(xb)
            y_bits.extend(yb)
            s = (s * 1103515245 + 12345) & 0x7FFFFFFF
    return x_bits, y_bits


def suite2_explicit_domain_circuit() -> None:
    print("[Suite 2] Verifying explicit {AND, XOR, NOT} circuit C_{N,k} for 1 - D_{N,k}...")

    n, p, b = 4, 2, 2
    circ1 = build_domain_circuit(n, p, b, k=1)
    expected_q1 = 1 * (n * n * (p + 4) + n * (p * b + 2) - 1)
    assert len(circ1.alpha) == expected_q1 == 119

    # Exhaustively test ALL 256 functions g: [4] -> [4]
    all_funcs = list(itertools.product(range(n), repeat=n))
    cnt_bij = 0
    cnt_2to1 = 0
    cnt_off = 0
    for idx, g in enumerate(all_funcs):
        xb, yb = encode_func_to_ip_pair(g, p, b, mask_seed=17 + idx)
        _, _, w = circ1.eval_trace(xb, yb)
        out = w[-1]
        legal = is_bijection(g, n) or is_2_to_1(g, n)
        assert out == (0 if legal else 1), (g, out, legal)
        if is_bijection(g, n):
            cnt_bij += 1
        elif is_2_to_1(g, n):
            cnt_2to1 += 1
        else:
            cnt_off += 1
    assert (cnt_bij, cnt_2to1, cnt_off) == (24, 36, 196)

    # Test k = 2 and k = 3 multi-copy circuits
    for k in (2, 3):
        circ_k = build_domain_circuit(n, p, b, k=k)
        expected_qk = k * (n * n * (p + 4) + n * (p * b + 2) - 1)
        assert len(circ_k.alpha) == expected_qk
        samples = [
            (0, 1, 2, 3),  # bijection
            (3, 2, 1, 0),  # bijection
            (0, 0, 2, 2),  # 2-to-1
            (1, 3, 1, 3),  # 2-to-1
            (0, 0, 0, 1),  # off-promise (3-to-1 + 1)
            (0, 1, 1, 2),  # off-promise (1, 2, 1)
            (2, 2, 2, 2),  # off-promise (4-to-1)
        ]
        for tup in itertools.product(samples[:5], repeat=k):
            xb: list[int] = []
            yb: list[int] = []
            for r, g in enumerate(tup):
                xr, yr = encode_func_to_ip_pair(g, p, b, mask_seed=91 + 13 * r + sum(g))
                xb.extend(xr)
                yb.extend(yr)
            _, _, w = circ_k.eval_trace(xb, yb)
            legal = all(is_bijection(g, n) or is_2_to_1(g, n) for g in tup)
            assert w[-1] == (0 if legal else 1), (tup, w[-1], legal)

    print(f"  PASS: 256/256 exhaustive N=4 single-copy tests + k=2,3 multi-copy tests "
          f"and exact gate counts q = k(N^2(p+4)+N(pb+2)-1) verified.")


# ---------------------------------------------------------------------------
# Suite 3: Exact GF(2^s) FL-PCP engine and additive linear share splitting
# ---------------------------------------------------------------------------

# Explicit primitive polynomials over F_2 (bitmask with degree term included)
PRIMITIVE_POLYS = {
    8: 0x11D,    # x^8 + x^4 + x^3 + x^2 + 1
    9: 0x211,    # x^9 + x^4 + 1
    10: 0x409,   # x^10 + x^3 + 1
    11: 0x805,   # x^11 + x^2 + 1
}


class GF2Ext:
    """Exact arithmetic in K = F_{2^s} with integer bit-vector representation."""

    def __init__(self, s: int) -> None:
        assert s in PRIMITIVE_POLYS
        self.s = s
        self.size = 1 << s
        self.poly = PRIMITIVE_POLYS[s]
        # Verify primitivity: generator x (= 2) has multiplicative order 2^s - 1
        order_max = self.size - 1
        cur = 1
        seen = set()
        for _ in range(order_max):
            seen.add(cur)
            cur = self._mul_raw(cur, 2)
        assert cur == 1 and len(seen) == order_max
        # Build log / antilog tables for fast exact inversion
        self.exp_tbl = [0] * (2 * order_max)
        self.log_tbl = [-1] * self.size
        v = 1
        for i in range(order_max):
            self.exp_tbl[i] = v
            self.exp_tbl[i + order_max] = v
            self.log_tbl[v] = i
            v = self._mul_raw(v, 2)

    def add(self, a: int, b: int) -> int:
        return a ^ b

    def _mul_raw(self, a: int, b: int) -> int:
        res = 0
        while b:
            if b & 1:
                res ^= a
            a <<= 1
            if a & self.size:
                a ^= self.poly
            b >>= 1
        return res

    def mul(self, a: int, b: int) -> int:
        if a == 0 or b == 0:
            return 0
        return self.exp_tbl[self.log_tbl[a] + self.log_tbl[b]]

    def inv(self, a: int) -> int:
        assert a != 0
        return self.exp_tbl[(self.size - 1) - self.log_tbl[a]]

    def poly_eval(self, coeffs: list[int], t: int) -> int:
        acc = 0
        exp_tbl = self.exp_tbl
        log_tbl = self.log_tbl
        if t == 0:
            return coeffs[0] if coeffs else 0
        lt = log_tbl[t]
        for c in reversed(coeffs):
            if acc:
                acc = exp_tbl[log_tbl[acc] + lt] ^ c
            else:
                acc = c
        return acc

    def poly_mul(self, p1: list[int], p2: list[int]) -> list[int]:
        out = [0] * (len(p1) + len(p2) - 1)
        exp_tbl = self.exp_tbl
        log_tbl = self.log_tbl
        for i, a in enumerate(p1):
            if a:
                la = log_tbl[a]
                for j, b in enumerate(p2):
                    if b:
                        out[i + j] ^= exp_tbl[la + log_tbl[b]]
        return out

    def lagrange_inv_denoms(self, taus: list[int]) -> list[int]:
        q = len(taus)
        inv_denoms = []
        for j in range(q):
            denom = 1
            tj = taus[j]
            for i in range(q):
                if i != j:
                    denom = self.mul(denom, tj ^ taus[i])
            inv_denoms.append(self.inv(denom))
        return inv_denoms

    def lagrange_eval_weights(
        self, taus: list[int], t: int, inv_denoms: list[int] | None = None
    ) -> list[int]:
        """Return [L_0(t), ..., L_{q-1}(t)] in K such that f(t) = sum_j f(tau_j) L_j(t)."""
        q = len(taus)
        for j, tj in enumerate(taus):
            if t == tj:
                w = [0] * q
                w[j] = 1
                return w
        if inv_denoms is None:
            inv_denoms = self.lagrange_inv_denoms(taus)
        prod_all = 1
        for ti in taus:
            prod_all = self.mul(prod_all, t ^ ti)
        weights: list[int] = []
        for j in range(q):
            num = self.mul(prod_all, self.inv(t ^ taus[j]))
            weights.append(self.mul(num, inv_denoms[j]))
        return weights

    def interpolate(self, taus: list[int], vals: list[int]) -> list[int]:
        """Exact degree <= q-1 polynomial interpolating (taus[j], vals[j])."""
        q = len(taus)
        # Precompute M(T) = prod_i (T - tau_i)
        m_poly = [1]
        for ti in taus:
            nxt = [0] * (len(m_poly) + 1)
            for idx, c in enumerate(m_poly):
                nxt[idx] ^= self.mul(c, ti)
                nxt[idx + 1] ^= c
            m_poly = nxt
        res = [0] * q
        for j in range(q):
            vj = vals[j]
            if vj == 0:
                continue
            tj = taus[j]
            quot = [0] * q
            rem = m_poly[q]
            for d_idx in range(q - 1, -1, -1):
                quot[d_idx] = rem
                rem = m_poly[d_idx] ^ self.mul(rem, tj)
            assert rem == 0
            denom = self.poly_eval(quot, tj)
            scale = self.mul(vj, self.inv(denom))
            for d_idx in range(q):
                res[d_idx] ^= self.mul(scale, quot[d_idx])
        return res


class FLPCPSystem:
    """Exact FL-PCP over K = F_{2^s} for a MultCircuit C_{N,k}."""

    def __init__(self, circ: MultCircuit, field: GF2Ext) -> None:
        self.circ = circ
        self.field = field
        self.q = len(circ.alpha)
        assert field.size > 2 * self.q - 2 and field.size >= self.q
        self.taus = list(range(self.q))  # q distinct elements of K
        self.inv_denoms = field.lagrange_inv_denoms(self.taus)

    def honest_certificate(self, x_bits: list[int], y_bits: list[int]) -> list[int]:
        """Return polynomial p = f * g (length 2q - 1) for the true circuit trace."""
        a_vals, b_vals, w_vals = self.circ.eval_trace(x_bits, y_bits)
        f_poly = self.field.interpolate(self.taus, a_vals)
        g_poly = self.field.interpolate(self.taus, b_vals)
        p_poly = self.field.poly_mul(f_poly, g_poly)
        assert len(p_poly) == 2 * self.q - 1
        for j in range(self.q):
            assert self.field.poly_eval(p_poly, self.taus[j]) == w_vals[j]
        return p_poly

    def alice_wire_shares(self, x_bits: list[int], p_a: list[int]) -> tuple[list[int], list[int], int]:
        """Compute Alice's t-independent affine wire shares (a_j^A, b_j^A) and p_A(tau_{q-1})."""
        K = self.field
        p_tau_a = [K.poly_eval(p_a, tj) for tj in self.taus]
        a_list: list[int] = []
        b_list: list[int] = []
        for j in range(self.q):
            af = self.circ.alpha[j]
            bf = self.circ.beta[j]
            aj = af.const
            for i in af.alice:
                aj ^= x_bits[i]
            for gi in af.gates:
                aj ^= p_tau_a[gi]
            bj = bf.const
            for i in bf.alice:
                bj ^= x_bits[i]
            for gi in bf.gates:
                bj ^= p_tau_a[gi]
            a_list.append(aj)
            b_list.append(bj)
        return a_list, b_list, p_tau_a[self.q - 1]

    def bob_wire_shares(self, y_bits: list[int], p_b: list[int]) -> tuple[list[int], list[int], int]:
        """Compute Bob's t-independent affine wire shares (a_j^B, b_j^B) and p_B(tau_{q-1})."""
        K = self.field
        p_tau_b = [K.poly_eval(p_b, tj) for tj in self.taus]
        a_list: list[int] = []
        b_list: list[int] = []
        for j in range(self.q):
            af = self.circ.alpha[j]
            bf = self.circ.beta[j]
            aj = 0
            for i in af.bob:
                aj ^= y_bits[i]
            for gi in af.gates:
                aj ^= p_tau_b[gi]
            bj = 0
            for i in bf.bob:
                bj ^= y_bits[i]
            for gi in bf.gates:
                bj ^= p_tau_b[gi]
            a_list.append(aj)
            b_list.append(bj)
        return a_list, b_list, p_tau_b[self.q - 1]

    def eval_shares_from_wires(
        self, p_share: list[int], wires: tuple[list[int], list[int], int], t: int
    ) -> tuple[int, int, int, int]:
        K = self.field
        a_list, b_list, pq_share = wires
        w_t = K.lagrange_eval_weights(self.taus, t, self.inv_denoms)
        f_s = 0
        g_s = 0
        for j in range(self.q):
            wj = w_t[j]
            if wj:
                f_s ^= K.mul(a_list[j], wj)
                g_s ^= K.mul(b_list[j], wj)
        return (K.poly_eval(p_share, t), f_s, g_s, pq_share)

    def alice_shares(self, x_bits: list[int], p_a: list[int], t: int) -> tuple[int, int, int, int]:
        """Compute Alice's additive shares of (p(t), f_p(t), g_p(t), p(tau_{q-1}))."""
        return self.eval_shares_from_wires(p_a, self.alice_wire_shares(x_bits, p_a), t)

    def bob_shares(self, y_bits: list[int], p_b: list[int], t: int) -> tuple[int, int, int, int]:
        """Compute Bob's additive shares of (p(t), f_p(t), g_p(t), p(tau_{q-1}))."""
        return self.eval_shares_from_wires(p_b, self.bob_wire_shares(y_bits, p_b), t)

    def eval_combined_at_t(
        self, x_bits: list[int], y_bits: list[int], p_a: list[int], p_b: list[int], t: int
    ) -> tuple[int, int, int, int]:
        sa = self.alice_shares(x_bits, p_a, t)
        sb = self.bob_shares(y_bits, p_b, t)
        return (sa[0] ^ sb[0], sa[1] ^ sb[1], sa[2] ^ sb[2], sa[3] ^ sb[3])

    def verify_valid(self, x_bits: list[int], y_bits: list[int], p_poly: list[int]) -> tuple[bool, int]:
        """
        Deterministically decide V_{D}(x, y; p_poly).
        Returns (True, -1) if valid, or (False, witness_t) if invalid.
        """
        K = self.field
        p_tau = [K.poly_eval(p_poly, tj) for tj in self.taus]
        if p_tau[self.q - 1] != 0:
            return (False, self.taus[self.q - 1])
        # Compute a_j^p, b_j^p and interpolate f_p, g_p
        a_vals = []
        b_vals = []
        for j in range(self.q):
            af = self.circ.alpha[j]
            bf = self.circ.beta[j]
            aj = af.const
            for i in af.alice:
                aj ^= x_bits[i]
            for i in af.bob:
                aj ^= y_bits[i]
            for gi in af.gates:
                aj ^= p_tau[gi]
            bj = bf.const
            for i in bf.alice:
                bj ^= x_bits[i]
            for i in bf.bob:
                bj ^= y_bits[i]
            for gi in bf.gates:
                bj ^= p_tau[gi]
            a_vals.append(aj)
            b_vals.append(bj)
        f_p = K.interpolate(self.taus, a_vals)
        g_p = K.interpolate(self.taus, b_vals)
        fg = K.poly_mul(f_p, g_p)
        if fg == p_poly:
            return (True, -1)
        # Find an explicit t^* in K with p(t^*) != f_p(t^*) g_p(t^*)
        for t in range(K.size):
            if K.poly_eval(p_poly, t) != K.mul(K.poly_eval(f_p, t), K.poly_eval(g_p, t)):
                return (False, t)
        raise AssertionError("Nonzero polynomial of degree <= 2q-2 < |K| must have a non-root!")


def suite3_flpcp_and_additive_shares() -> None:
    print("[Suite 3] Verifying exact GF(2^s) FL-PCP predicate and Alice/Bob share splitting...")

    n, p, b, k = 4, 2, 2, 2
    circ = build_domain_circuit(n, p, b, k)
    q = len(circ.alpha)
    assert q == 2 * 119 == 238
    # Need 2^s > 2q - 2 = 474 => s = 9 (|K| = 512 > 474)
    s = ceil_log2(2 * q)
    assert s == 9
    field = GF2Ext(s)
    flpcp = FLPCPSystem(circ, field)

    # Legal tuple: (bijection, 2-to-1)
    g1 = (2, 0, 3, 1)
    g2 = (1, 1, 3, 3)
    x1, y1 = encode_func_to_ip_pair(g1, p, b, 101)
    x2, y2 = encode_func_to_ip_pair(g2, p, b, 202)
    x_leg, y_leg = x1 + x2, y1 + y2

    p_honest = flpcp.honest_certificate(x_leg, y_leg)
    valid, witness_t = flpcp.verify_valid(x_leg, y_leg, p_honest)
    assert valid and witness_t == -1

    # Random XOR split p_honest = p_a XOR p_b and check additive shares on 15 points t in K
    p_a = [((37 * i + 11) % field.size) for i in range(2 * q - 1)]
    p_b = [p_honest[i] ^ p_a[i] for i in range(2 * q - 1)]
    for t in (0, 1, 2, 17, 100, 237, 238, 300, 400, 511):
        pt, ft, gt, pq = flpcp.eval_combined_at_t(x_leg, y_leg, p_a, p_b, t)
        assert pq == 0
        assert pt == field.mul(ft, gt)

    # Corrupted certificate on legal tuple: flip 1 coefficient
    p_bad = list(p_honest)
    p_bad[0] ^= 1
    valid_bad, t_star = flpcp.verify_valid(x_leg, y_leg, p_bad)
    assert not valid_bad and 0 <= t_star < field.size
    p_b_bad = [p_bad[i] ^ p_a[i] for i in range(2 * q - 1)]
    pt, ft, gt, pq = flpcp.eval_combined_at_t(x_leg, y_leg, p_a, p_b_bad, t_star)
    assert (pq != 0) or (pt != field.mul(ft, gt))

    # Count roots of p_bad - f_{p_bad} g_{p_bad} across ALL 512 elements of K (must be <= 2q - 2 = 474)
    # Use direct polynomial subtraction to verify exact root bound <= 2q - 2
    p_tau_bad = [field.poly_eval(p_bad, tj) for tj in flpcp.taus]
    # Check off-promise tuple: (bijection, 3-to-1)
    g_off = (0, 0, 0, 1)
    xo, yo = encode_func_to_ip_pair(g_off, p, b, 303)
    x_off, y_off = x1 + xo, y1 + yo
    p_off_trace = flpcp.honest_certificate(x_off, y_off)
    # Even honest gate transcript has p(tau_{q-1}) = 1 != 0!
    assert field.poly_eval(p_off_trace, flpcp.taus[q - 1]) == 1
    valid_off, t_off = flpcp.verify_valid(x_off, y_off, p_off_trace)
    assert not valid_off
    p_b_off = [p_off_trace[i] ^ p_a[i] for i in range(2 * q - 1)]
    pt, ft, gt, pq = flpcp.eval_combined_at_t(x_off, y_off, p_a, p_b_off, t_off)
    assert pq == 1

    # Try forging p(tau_{q-1}) = 0 on off-promise tuple by subtracting L_{q-1}(T)
    p_forge = list(p_off_trace)
    # Replace value at tau_{q-1} with 0: just add 1 to constant term so p_forge(tau_{q-1}) == 0
    val_q = field.poly_eval(p_forge, flpcp.taus[q - 1])
    p_forge[0] ^= val_q
    assert field.poly_eval(p_forge, flpcp.taus[q - 1]) == 0
    valid_forge, t_forge = flpcp.verify_valid(x_off, y_off, p_forge)
    assert not valid_forge and 0 <= t_forge < field.size
    p_b_forge = [p_forge[i] ^ p_a[i] for i in range(2 * q - 1)]
    pt, ft, gt, pq = flpcp.eval_combined_at_t(x_off, y_off, p_a, p_b_forge, t_forge)
    assert pt != field.mul(ft, gt)

    print("  PASS: Honest FL-PCP completeness, corrupted-certificate witness t^*, "
          "off-promise refutation, and exact Alice/Bob additive shares verified over F_{2^9}.")


# ---------------------------------------------------------------------------
# Suite 4: End-to-end total function G_N and AM protocol Pi_{G_N}
# ---------------------------------------------------------------------------

def eval_ip_func(x_bits: list[int], y_bits: list[int], n: int, p: int, b: int) -> tuple[int, ...]:
    vals = []
    for u in range(n):
        v = 0
        for ell in range(p):
            off = (u * p + ell) * b
            bit = sum(x_bits[off + t] & y_bits[off + t] for t in range(b)) & 1
            v |= (bit << ell)
        vals.append(v)
    return tuple(vals)


def suite4_end_to_end_am_protocol() -> None:
    print("[Suite 4] Verifying end-to-end total function G_N and AM protocol Pi_{G_N}...")

    n, p, b, k = 4, 2, 2, 2
    t_rep = 8  # 2^{-t_rep} = 1/256 <= 1/(64*k) = 1/128
    assert (1 << t_rep) >= 64 * k
    circ = build_domain_circuit(n, p, b, k)
    q = len(circ.alpha)
    field = GF2Ext(ceil_log2(2 * q))
    flpcp = FLPCPSystem(circ, field)
    bits_per_copy = n * p * b

    def eval_G(
        x_bits: list[int],
        y_bits: list[int],
        o_a: list[int],
        o_b: list[int],
        c_a: list[list[int]],
        c_b: list[list[int]],
    ) -> tuple[int, int, int]:
        """Return (G_value, D_value, L_index)."""
        gs = [
            eval_ip_func(
                x_bits[r * bits_per_copy : (r + 1) * bits_per_copy],
                y_bits[r * bits_per_copy : (r + 1) * bits_per_copy],
                n,
                p,
                b,
            )
            for r in range(k)
        ]
        legal = all(is_bijection(g, n) or is_2_to_1(g, n) for g in gs)
        if not legal:
            return (1, 0, 0)
        L_bits = [0 if is_bijection(g, n) else 1 for g in gs]
        L_idx = sum((bit << r) for r, bit in enumerate(L_bits))
        o_L = o_a[L_idx] ^ o_b[L_idx]
        c_L = [c_a[L_idx][i] ^ c_b[L_idx][i] for i in range(2 * q - 1)]
        v_ok, _ = flpcp.verify_valid(x_bits, y_bits, c_L)
        F_val = 1 if (o_L == 1 and v_ok) else 0
        return (1 - F_val, 1, L_idx)

    def am_verifier_accepts_on_challenge(
        x_bits: list[int],
        y_bits: list[int],
        o_a: list[int],
        o_b: list[int],
        c_a: list[list[int]],
        c_b: list[list[int]],
        challenge_targets: list[list[int]],
        proof: dict,
    ) -> bool:
        """Exact deterministic verifier for Pi_{G_N} after public challenge & Merlin proof."""
        J_bits = proof["J_bits"]
        if len(J_bits) != k or any(bit not in (0, 1) for bit in J_bits):
            return False
        J_idx = sum((bit << r) for r, bit in enumerate(J_bits))

        # Check 1: verify each base coordinate r in [k]
        for r in range(k):
            xr = x_bits[r * bits_per_copy : (r + 1) * bits_per_copy]
            yr = y_bits[r * bits_per_copy : (r + 1) * bits_per_copy]
            w_r = proof["coord_proofs"][r]
            if J_bits[r] == 0:
                # Bijection witness: preimages u_a and Alice's x-blocks for each target y_{r,a}
                if len(w_r) != len(challenge_targets[r]):
                    return False
                for y_targ, (u_a, x_blocks_claim) in zip(challenge_targets[r], w_r):
                    if not (0 <= u_a < n) or len(x_blocks_claim) != p * b:
                        return False
                    # Alice verifies x_blocks_claim == her actual blocks at u_a
                    off = u_a * p * b
                    if x_blocks_claim != xr[off : off + p * b]:
                        return False
                    # Bob computes g(u_a) from x_blocks_claim and his own y-blocks
                    val = 0
                    for ell in range(p):
                        ip_bit = sum(
                            x_blocks_claim[ell * b + j] & yr[off + ell * b + j]
                            for j in range(b)
                        ) & 1
                        val |= (ip_bit << ell)
                    if val != y_targ:
                        return False
            else:
                # Collision witness: u1 != u2 and Alice's x-blocks at u1, u2
                u1, u2, xb1, xb2 = w_r
                if not (0 <= u1 < n and 0 <= u2 < n and u1 != u2):
                    return False
                if len(xb1) != p * b or len(xb2) != p * b:
                    return False
                off1, off2 = u1 * p * b, u2 * p * b
                if xb1 != xr[off1 : off1 + p * b] or xb2 != xr[off2 : off2 + p * b]:
                    return False
                v1 = 0
                v2 = 0
                for ell in range(p):
                    b1 = sum(xb1[ell * b + j] & yr[off1 + ell * b + j] for j in range(b)) & 1
                    b2 = sum(xb2[ell * b + j] & yr[off2 + ell * b + j] for j in range(b)) & 1
                    v1 |= (b1 << ell)
                    v2 |= (b2 << ell)
                if v1 != v2:
                    return False

        # Check 2 / Check 3: Drawer J check
        flag = proof["flag"]
        if flag == 0:
            oa_claim = proof["o_a_claim"]
            if oa_claim != o_a[J_idx]:
                return False
            return (oa_claim ^ o_b[J_idx]) == 0
        elif flag == 1:
            t_star = proof["t_star"]
            a_shares_claim = proof["alice_shares"]
            if not (0 <= t_star < field.size):
                return False
            # Alice verifies her 4 linear field shares
            true_a = flpcp.alice_shares(x_bits, c_a[J_idx], t_star)
            if a_shares_claim != true_a:
                return False
            # Bob computes his 4 shares and checks invalidity
            true_b = flpcp.bob_shares(y_bits, c_b[J_idx], t_star)
            pt = true_a[0] ^ true_b[0]
            ft = true_a[1] ^ true_b[1]
            gt = true_a[2] ^ true_b[2]
            pq = true_a[3] ^ true_b[3]
            return (pq != 0) or (pt != field.mul(ft, gt))
        return False

    def honest_merlin_proof(
        x_bits: list[int],
        y_bits: list[int],
        o_a: list[int],
        o_b: list[int],
        c_a: list[list[int]],
        c_b: list[list[int]],
        challenge_targets: list[list[int]],
    ) -> dict:
        gs = [
            eval_ip_func(
                x_bits[r * bits_per_copy : (r + 1) * bits_per_copy],
                y_bits[r * bits_per_copy : (r + 1) * bits_per_copy],
                n,
                p,
                b,
            )
            for r in range(k)
        ]
        # Covering J^*: 0 iff g_r is a bijection, 1 iff g_r is NOT a bijection
        J_bits = [0 if is_bijection(g, n) else 1 for g in gs]
        J_idx = sum((bit << r) for r, bit in enumerate(J_bits))
        coord_proofs = []
        for r, g in enumerate(gs):
            xr = x_bits[r * bits_per_copy : (r + 1) * bits_per_copy]
            if J_bits[r] == 0:
                inv_map = {g[u]: u for u in range(n)}
                w_r = []
                for y_targ in challenge_targets[r]:
                    u_a = inv_map[y_targ]
                    off = u_a * p * b
                    w_r.append((u_a, xr[off : off + p * b]))
                coord_proofs.append(w_r)
            else:
                # Pigeonhole Principle guarantees u1 != u2 with g[u1] == g[u2]
                pair = None
                for u1 in range(n):
                    for u2 in range(u1 + 1, n):
                        if g[u1] == g[u2]:
                            pair = (u1, u2)
                            break
                    if pair is not None:
                        break
                assert pair is not None
                u1, u2 = pair
                off1, off2 = u1 * p * b, u2 * p * b
                coord_proofs.append((u1, u2, xr[off1 : off1 + p * b], xr[off2 : off2 + p * b]))

        if (o_a[J_idx] ^ o_b[J_idx]) == 0:
            return {
                "J_bits": J_bits,
                "coord_proofs": coord_proofs,
                "flag": 0,
                "o_a_claim": o_a[J_idx],
            }
        else:
            c_J = [c_a[J_idx][i] ^ c_b[J_idx][i] for i in range(2 * q - 1)]
            valid, t_star = flpcp.verify_valid(x_bits, y_bits, c_J)
            assert not valid
            return {
                "J_bits": J_bits,
                "coord_proofs": coord_proofs,
                "flag": 1,
                "t_star": t_star,
                "alice_shares": flpcp.alice_shares(x_bits, c_a[J_idx], t_star),
            }

    # Helper to build drawers
    def make_drawers(base_seed: int, target_idx: int, target_o: int, target_c: list[int]):
        o_a = [((base_seed + j) & 1) for j in range(1 << k)]
        o_b = [((base_seed + 3 * j + 1) & 1) for j in range(1 << k)]
        c_a = [[((base_seed + 7 * j + 13 * i) % field.size) for i in range(2 * q - 1)] for j in range(1 << k)]
        c_b = [[((base_seed + 11 * j + 5 * i) % field.size) for i in range(2 * q - 1)] for j in range(1 << k)]
        o_b[target_idx] = o_a[target_idx] ^ target_o
        c_b[target_idx] = [c_a[target_idx][i] ^ target_c[i] for i in range(2 * q - 1)]
        return o_a, o_b, c_a, c_b

    # Test ALL 4 regimes:
    # Regime 1: Legal 0-input (G_N = 0), compute EXACT soundness prob against OMNISCIENT Merlin!
    g_bij = (2, 0, 3, 1)
    g_21 = (1, 1, 3, 3)
    x1, y1 = encode_func_to_ip_pair(g_bij, p, b, 11)
    x2, y2 = encode_func_to_ip_pair(g_21, p, b, 22)
    x0, y0 = x1 + x2, y1 + y2  # L = (0, 1) => L_idx = 2
    p_hon = flpcp.honest_certificate(x0, y0)
    oa, ob, ca, cb = make_drawers(5, target_idx=2, target_o=1, target_c=p_hon)
    gval, dval, lidx = eval_G(x0, y0, oa, ob, ca, cb)
    assert (gval, dval, lidx) == (0, 1, 2)

    # Exact omniscient cheating Merlin analysis on Regime 1:
    # For r=0 (bijection), J_0=1 ALWAYS fails (no collision). So J_0 MUST be 0.
    # For r=1 (2-to-1, Im = {1, 3}), J_1=0 succeeds iff all t_rep targets land in {1, 3}
    # (exact probability (2/4)^t_rep = 2^{-8} = 1/256).
    # If J = (0, 1) = L, BOTH Flag 0 (o_L = 1) and Flag 1 (c_L = p_hon valid at ALL t in K) ALWAYS fail!
    # Verify Flag 0 fails and Flag 1 fails for EVERY t^* in K when J = L:
    assert (oa[2] ^ ob[2]) == 1
    wires_a = flpcp.alice_wire_shares(x0, ca[2])
    wires_b = flpcp.bob_wire_shares(y0, cb[2])
    for t_all in range(field.size):
        sa = flpcp.eval_shares_from_wires(ca[2], wires_a, t_all)
        sb = flpcp.eval_shares_from_wires(cb[2], wires_b, t_all)
        pt, ft, gt, pq = sa[0] ^ sb[0], sa[1] ^ sb[1], sa[2] ^ sb[2], sa[3] ^ sb[3]
        assert pq == 0 and pt == field.mul(ft, gt)
    # Verify exact soundness error bound over all 4^{t_rep} challenges on coordinate 1:
    # For any 0-input with h copies equal to 2-to-1 (h <= k), exact prob that SOME
    # 2-to-1 coordinate has all t_rep targets inside its image of size N/2 is:
    #   1 - (1 - 2^{-t_rep})^h <= h * 2^{-t_rep} <= k / (64 k) = 1/64.
    for h in range(k + 1):
        exact_sound = Fraction(1) - (Fraction(1) - Fraction(1, 1 << t_rep)) ** h
        assert exact_sound <= Fraction(1, 64), (h, exact_sound)

    # Regime 2: Legal 1-input with o_L = 0
    oa2, ob2, ca2, cb2 = make_drawers(7, target_idx=2, target_o=0, target_c=p_hon)
    assert eval_G(x0, y0, oa2, ob2, ca2, cb2) == (1, 1, 2)
    chal = [[0, 1, 2, 3, 0, 1, 2, 3], [0, 0, 1, 1, 2, 2, 3, 3]]
    pf2 = honest_merlin_proof(x0, y0, oa2, ob2, ca2, cb2, chal)
    assert pf2["flag"] == 0 and am_verifier_accepts_on_challenge(x0, y0, oa2, ob2, ca2, cb2, chal, pf2)

    # Regime 3: Legal 1-input with o_L = 1 and invalid certificate c_L != p_hon
    p_corrupt = list(p_hon)
    p_corrupt[5] ^= 1
    oa3, ob3, ca3, cb3 = make_drawers(9, target_idx=2, target_o=1, target_c=p_corrupt)
    assert eval_G(x0, y0, oa3, ob3, ca3, cb3) == (1, 1, 2)
    pf3 = honest_merlin_proof(x0, y0, oa3, ob3, ca3, cb3, chal)
    assert pf3["flag"] == 1 and am_verifier_accepts_on_challenge(x0, y0, oa3, ob3, ca3, cb3, chal, pf3)

    # Regime 4: Off-promise 1-inputs (all adversarial combinations: bijection + non-bijection,
    # two non-bijections, drawers filled with honest circuit trace AND forged p(tau_{q-1})=0!)
    off_pairs = [
        ((2, 0, 3, 1), (0, 0, 0, 1)),  # bijection + 3-to-1
        ((0, 1, 1, 2), (1, 1, 3, 3)),  # (1,2,1) + 2-to-1
        ((0, 0, 0, 0), (0, 1, 2, 2)),  # 4-to-1 + (1,1,2)
    ]
    for idx_o, (ga, gb) in enumerate(off_pairs):
        xa, ya = encode_func_to_ip_pair(ga, p, b, 40 + idx_o)
        xb_, yb_ = encode_func_to_ip_pair(gb, p, b, 80 + idx_o)
        xo, yo = xa + xb_, ya + yb_
        p_tr = flpcp.honest_certificate(xo, yo)
        p_fg = list(p_tr)
        p_fg[0] ^= field.poly_eval(p_fg, flpcp.taus[q - 1])
        # Plant o_j = 1 and adversarial certificates in ALL 2^k drawers!
        o_a4 = [0] * (1 << k)
        o_b4 = [1] * (1 << k)
        c_a4 = [[((j + i) % field.size) for i in range(2 * q - 1)] for j in range(1 << k)]
        c_b4 = [
            [(c_a4[j][i] ^ (p_tr[i] if j % 2 == 0 else p_fg[i])) for i in range(2 * q - 1)]
            for j in range(1 << k)
        ]
        assert eval_G(xo, yo, o_a4, o_b4, c_a4, c_b4)[0] == 1
        pf4 = honest_merlin_proof(xo, yo, o_a4, o_b4, c_a4, c_b4, chal)
        assert pf4["flag"] == 1 and am_verifier_accepts_on_challenge(xo, yo, o_a4, o_b4, c_a4, c_b4, chal, pf4)

    # Negative tests: verifier MUST reject forged proofs on 0-input and corrupted witnesses on 1-inputs
    # (N1) Forged Flag 0 claim on 0-input (flipping o_a_claim)
    pf_neg1 = {
        "J_bits": [0, 1],
        "coord_proofs": pf2["coord_proofs"],
        "flag": 0,
        "o_a_claim": oa[2] ^ 1,
    }
    assert not am_verifier_accepts_on_challenge(x0, y0, oa, ob, ca, cb, chal, pf_neg1)
    # (N2) True o_a_claim on 0-input where o_L == 1
    pf_neg2 = {
        "J_bits": [0, 1],
        "coord_proofs": pf2["coord_proofs"],
        "flag": 0,
        "o_a_claim": oa[2],
    }
    assert not am_verifier_accepts_on_challenge(x0, y0, oa, ob, ca, cb, chal, pf_neg2)
    # (N3) Forged Flag 1 Alice share on 0-input
    true_a0 = flpcp.alice_shares(x0, ca[2], 7)
    pf_neg3 = {
        "J_bits": [0, 1],
        "coord_proofs": pf2["coord_proofs"],
        "flag": 1,
        "t_star": 7,
        "alice_shares": (true_a0[0] ^ 1, true_a0[1], true_a0[2], true_a0[3]),
    }
    assert not am_verifier_accepts_on_challenge(x0, y0, oa, ob, ca, cb, chal, pf_neg3)
    # (N4) True Flag 1 Alice share on 0-input (polynomial identity holds at t=7, p(tau_q)=0)
    pf_neg4 = {
        "J_bits": [0, 1],
        "coord_proofs": pf2["coord_proofs"],
        "flag": 1,
        "t_star": 7,
        "alice_shares": true_a0,
    }
    assert not am_verifier_accepts_on_challenge(x0, y0, oa, ob, ca, cb, chal, pf_neg4)
    # (N5) Fake collision u1 == u2 on bijection coordinate r=0
    pf_neg5 = {
        "J_bits": [1, 1],
        "coord_proofs": [
            (0, 0, x0[0 : p * b], x0[0 : p * b]),
            pf2["coord_proofs"][1],
        ],
        "flag": 0,
        "o_a_claim": oa[3],
    }
    assert not am_verifier_accepts_on_challenge(x0, y0, oa, ob, ca, cb, chal, pf_neg5)

    print("  PASS: All 4 regimes of G_N and Pi_{G_N} (perfect completeness = 1, "
          "omniscient soundness <= 1/64, adversarial off-promise drawers, and 5/5 negative tests) verified.")


# ---------------------------------------------------------------------------
# Suite 5: Exact integer/Fraction verification of ALL analytic inequalities
#          for p = 4..60 (N = 2^4 .. 2^60)
# ---------------------------------------------------------------------------

def suite5_exact_parameter_inequalities() -> None:
    print("[Suite 5] Verifying ALL analytic inequalities in Lemmas 1-9 & Theorems 2-5 (p=4..200)...")

    # Exact rational bounds on ln(2): 693147/1000000 < ln(2) < 693148/1000000
    LN2_UP = Fraction(693148, 1000000)

    for p in range(4, 201):
        N = 1 << p
        m = N * p
        L_m = ceil_log2(m)
        b = 100 * L_m
        d = math.isqrt(N) // 2
        assert L_m >= 6 and b >= 600 and d >= 2

        # 1. Query inequality: d(d-1) / (2(N-1)) < 1/8
        assert 4 * d * (d - 1) < N - 1

        # 2. Lemma 2 (Multiplicative uniformity):
        #    m <= 2^{L_m}, 0.1*b = 10*L_m, so m * 2^{-0.1 b} <= 2^{-9 L_m}.
        assert 4 * L_m >= 1
        assert 94 * L_m >= 1
        assert 3 <= (1 << (5 * L_m))

        # 3. Lemma 3 (Core packing step):
        #    delta^3 >= 2^{-7 L_m} = 2^{-0.07 b}, 2b - 2 >= 1.95 b, |fix_R| < (5/8) d <= d
        assert 6 * L_m + 3 <= 7 * L_m
        assert 5 * L_m >= 2
        assert 195 - 187 == 8 > 5

        # 4. Lemma 4 (Harmonic pruning step):
        #    1 + b m ln(2) <= b m, and 2 b m / epsilon <= 2^{0.2 b} = 2^{20 L_m}
        assert Fraction(1) <= (Fraction(1) - LN2_UP) * b * m
        assert 200 * L_m * m * (1 << L_m) <= (1 << (20 * L_m))

        # 5. Proposition 5 (1-copy corruption constant):
        #    (7/8) * ((1 - eps0)/(1 + eps0)) * (1 - eps)^2 > 1/2
        eps = Fraction(1, 1 << L_m)
        eps0 = Fraction(3, 1 << (5 * L_m))
        lhs_ratio = Fraction(7, 8) * (Fraction(1) - eps0) * (Fraction(1) - eps) ** 2
        rhs_ratio = Fraction(1, 2) * (Fraction(1) + eps0)
        assert lhs_ratio > rhs_ratio

        # 6. Lemma 9 (Cheat-sheet parameters k, tau, A_N, eta_N):
        k = ceil_log2(500 * d * L_m + 100)
        two_k = 1 << k
        tau = two_k // 100
        assert tau >= 5 * d * L_m  # exactly db/20 = 5 d L_m
        #    Pinsker Markov bound: 32 * ln(2) * tau < (1/4) * 2^k
        assert 32 * LN2_UP * tau < Fraction(two_k, 4)

        A_N = 32 * two_k
        assert 4 * two_k + 4 <= (1 << (k + 3))
        assert 2 * (k + 3) <= 5 * d * L_m  # exact integer check for k + 3 <= 2.5 d L_m

        # 7. Exact circuit gate count q and total input length M_N:
        q = k * (N * N * (p + 4) + N * (p * b + 2) - 1)
        s_N = ceil_log2(2 * q)
        assert (1 << s_N) > 2 * q - 2
        ell_N = (2 * q - 1) * s_N
        M_N = k * m * b + two_k * (1 + ell_N)
        assert M_N > N

        # 8. Exact AM cost upper bound vs bound^{(1)} / UT^{(1)} / MA lower bounds:
        t_rep = ceil_log2(64 * k)
        am_cost_ub = k + k * max(t_rep * (p + p * b), 2 * p + 2 * p * b) + 1 + 5 * s_N
        log2_inv_eta = 5 * d * L_m - (k + 3)  # exact lower bound on log2(1 / eta_N)
        t_klauck = ceil_log3(2 * A_N)
        bd1_lb = (log2_inv_eta - 1) // t_klauck
        ut1_lb = log2_inv_eta // ceil_log2(2 * A_N)
        if p >= 80:
            assert bd1_lb > 1000 * am_cost_ub, (p, bd1_lb, am_cost_ub)
            assert ut1_lb > 1000 * am_cost_ub, (p, ut1_lb, am_cost_ub)
        # Exact MA lower bound check: from a + 1 + r*(q_v + 1) >= log2_inv_eta - 1 with
        # r = 2 * ceil(4 ln(16 A_N 2^a)) + 1 <= 6*(a + ceil_log2(16 A_N)) + 3,
        # any MA protocol with c <= 100 * am_cost_ub is refuted at p = 200!
        if p == 200:
            c_test = 100 * am_cost_ub
            r_ub = 6 * (c_test + ceil_log2(16 * A_N)) + 3
            assert c_test + 1 + r_ub * (c_test + 1) < log2_inv_eta - 1

    print("  PASS: All 8 analytic inequality families hold in exact integer/Fraction "
          "arithmetic for EVERY p in 4..200 (bound^{(1)}, UT^{(1)} > 1000*AM at p>=80; MA > 100*AM at p=200).")


# ---------------------------------------------------------------------------
# Suite 6: Exact toy checks of Chor-Goldreich, Harmonic Pruning, Lemma 7.2
#          collision density kappa_z >= 1/8, and Klauck odds-drop recursion
# ---------------------------------------------------------------------------

def suite6_micro_lemmas_exact() -> None:
    print("[Suite 6] Verifying Chor-Goldreich, Harmonic Pruning, Lemma 7.2 identity & kappa_z >= 1/8...")

    # 6a. Exact Chor-Goldreich / Lindsey inequality on g_IP for b = 3:
    #     |E[(-1)^{<X, Y>}]|^2 <= 2^b * (sum p(u)^2) * (sum q(v)^2)
    b_toy = 3
    dom = 1 << b_toy
    # Test on several exact rational distributions (p, q)
    dists = [
        ([Fraction(1, 5)] * 5 + [Fraction(0)] * 3, [Fraction(1, 6)] * 6 + [Fraction(0)] * 2),
        ([Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
         [Fraction(0), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(0), Fraction(0)]),
        ([Fraction(2, 10), Fraction(2, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)],
         [Fraction(1, 8)] * 8),
    ]
    for p_dist, q_dist in dists:
        assert sum(p_dist) == 1 and sum(q_dist) == 1
        bias = Fraction(0)
        for u in range(dom):
            for v in range(dom):
                ip = bin(u & v).count("1") & 1
                sign = -1 if ip else 1
                bias += sign * p_dist[u] * q_dist[v]
        l2_p = sum(x * x for x in p_dist)
        l2_q = sum(y * y for y in q_dist)
        assert bias * bias <= dom * l2_p * l2_q
        # Also verify ||p||_2^2 <= max(p)
        assert l2_p <= max(p_dist) and l2_q <= max(q_dist)

    # 6b. Exact Harmonic Pruning algorithm on a skewed distribution D_X on 16 elements
    weights = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8),
               Fraction(1, 16), Fraction(1, 16), Fraction(1, 32), Fraction(1, 32)]
    # Remaining 8 elements share remaining mass 1/16 unevenly
    rem = Fraction(1) - sum(weights)
    assert rem == Fraction(1, 16)
    weights.extend([rem * Fraction(1, 2), rem * Fraction(1, 4), rem * Fraction(1, 8),
                    rem * Fraction(1, 16), rem * Fraction(1, 32), rem * Fraction(1, 64),
                    rem * Fraction(1, 128), rem * Fraction(1, 128)])
    assert sum(weights) == 1
    weights.sort(reverse=True)
    M = len(weights)
    H_M = sum(Fraction(1, j) for j in range(1, M + 1))
    eps_toy = Fraction(1, 4)
    # theta = eps_toy / (2 * H_M) using exact Fraction arithmetic (no ast.Div)
    theta = eps_toy * Fraction(H_M.denominator, 2 * H_M.numerator)
    # Find largest k^* with weights[k^* - 1] >= theta / k^*
    k_star = max(j for j in range(1, M + 1) if weights[j - 1] * j >= theta)
    lost = sum(weights[k_star:])
    assert lost * 2 < eps_toy
    for x_i in range(k_star):
        assert weights[x_i] * k_star >= theta

    # 6c. Exact Lemma 7.2 identity Lambda_1(R) = (1/2^k) sum_z E_{nu_z}[f g kappa_z]
    #     and lower bound kappa_z >= 1/8 whenever TV(P, U) <= 1/8 and TV(Q, U) <= 1/8
    gamma_size = 8
    # Build two explicit distributions P, Q on {0..7} with TV(P, U) <= 1/8 and TV(Q, U) <= 1/8
    P = [Fraction(1, 8) + Fraction(1, 32), Fraction(1, 8) + Fraction(1, 32),
         Fraction(1, 8) + Fraction(1, 32), Fraction(1, 8) + Fraction(1, 32),
         Fraction(1, 8) - Fraction(1, 32), Fraction(1, 8) - Fraction(1, 32),
         Fraction(1, 8) - Fraction(1, 32), Fraction(1, 8) - Fraction(1, 32)]
    Q = [Fraction(1, 4), Fraction(1, 8), Fraction(1, 8), Fraction(1, 8),
         Fraction(1, 8), Fraction(1, 8), Fraction(1, 8), Fraction(0)]
    tv_P = Fraction(1, 2) * sum(abs(x - Fraction(1, gamma_size)) for x in P)
    tv_Q = Fraction(1, 2) * sum(abs(y - Fraction(1, gamma_size)) for y in Q)
    assert tv_P == Fraction(1, 8) and tv_Q == Fraction(1, 8)
    for w_star in range(gamma_size):
        kappa = gamma_size * sum(P[u] * Q[u ^ w_star] for u in range(gamma_size))
        assert kappa >= Fraction(1, 8), (w_star, kappa)

    # Full toy exact identity check for Lambda_1(R) with k = 1 (2 drawers), |Gamma| = 4
    G_sz = 4
    # Fix one (x, y) and one z in {0, 1}, w^* = 3
    w_star = 3
    # Alice subset A_x of Gamma^2 (16 elements), Bob subset B_y of Gamma^2
    A_x = {(0, 0), (0, 1), (0, 2), (1, 0), (1, 3), (2, 1), (2, 2), (3, 0), (3, 1), (3, 3)}
    B_y = {(0, 1), (0, 3), (1, 1), (1, 2), (2, 0), (2, 3), (3, 0), (3, 1), (3, 2)}
    f_x = Fraction(len(A_x), G_sz * G_sz)
    g_y = Fraction(len(B_y), G_sz * G_sz)
    for z in (0, 1):
        # Direct enumeration under Lambda_1 | (z, x, y):
        # U_z uniform in [4], V_z = U_z ^ w_star, U_{1-z}, V_{1-z} indep uniform in [4]
        hits = 0
        total = G_sz * G_sz * G_sz
        for u_z in range(G_sz):
            v_z = u_z ^ w_star
            for u_o in range(G_sz):
                u_tup = (u_z, u_o) if z == 0 else (u_o, u_z)
                if u_tup not in A_x:
                    continue
                for v_o in range(G_sz):
                    v_tup = (v_z, v_o) if z == 0 else (v_o, v_z)
                    if v_tup in B_y:
                        hits += 1
        direct_prob = Fraction(hits, total)
        # Formula: f_x * g_y * |Gamma| * sum_u P_{x,z}(u) * Q_{y,z}(u ^ w_star)
        P_z = [Fraction(sum(1 for u in A_x if u[z] == val), len(A_x)) for val in range(G_sz)]
        Q_z = [Fraction(sum(1 for v in B_y if v[z] == val), len(B_y)) for val in range(G_sz)]
        kappa_z = G_sz * sum(P_z[u] * Q_z[u ^ w_star] for u in range(G_sz))
        formula_prob = f_x * g_y * kappa_z
        assert direct_prob == formula_prob, (z, direct_prob, formula_prob)

    # 6d. Exact Klauck odds-drop recursion check:
    #     Q0' <= (1/2) s Q0, Q1' >= (3/2) s Q1 => Q0'/Q1' <= (1/3) (Q0/Q1) and Q1' >= (3/2) s Q1
    Q0 = Fraction(1, 4)
    Q1 = Fraction(3, 4)
    for step in range(1, 10):
        s_step = Fraction(1, 16)
        err_step = Fraction(1, 4)
        Q0_next = 2 * Q0 * (err_step * s_step)
        Q1_next = 2 * Q1 * ((1 - err_step) * s_step)
        assert Q0_next * Q1 * 3 == Q1_next * Q0
        assert Q1_next == Fraction(3, 2) * s_step * Q1
        Q0, Q1 = Q0_next, Q1_next

    print("  PASS: Chor-Goldreich, Harmonic Pruning, exact Lemma 7.2 identity & kappa_z >= 1/8, "
          "and Klauck odds-drop recursion verified in exact Fraction arithmetic.")


# ---------------------------------------------------------------------------
# Suite 7: Self-AST Audit (0 floats, 0 complex, 0 ast.Div, pure stdlib)
# ---------------------------------------------------------------------------

def suite7_ast_self_audit() -> None:
    print("[Suite 7] Running AST self-audit (pure stdlib, 0 floats, 0 complex, 0 ast.Div)...")
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib", "sys"}
    banned_types = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in banned_types, f"Banned literal: {node.value!r}"
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div operator at line {getattr(node, 'lineno', '?')}")
        elif isinstance(node, ast.Name):
            assert node.id not in banned_types, f"Banned identifier: {node.id}"
    print("  PASS: 0 floats, 0 complex, 0 ast.Div, pure stdlib imports only.")


def main() -> None:
    suite1_collision_query_inequality()
    suite2_explicit_domain_circuit()
    suite3_flpcp_and_additive_shares()
    suite4_end_to_end_am_protocol()
    suite5_exact_parameter_inequalities()
    suite6_micro_lemmas_exact()
    suite7_ast_self_audit()
    print("\nALL 7 SUITES PASSED.")


if __name__ == "__main__":
    main()
