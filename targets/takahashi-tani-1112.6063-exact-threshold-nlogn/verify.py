#!/usr/bin/env python3
"""Strict zero-float exact unitary & gate-level circuit verifier for
Takahashi-Tani (arXiv:1112.6063v2 / CCC 2013 / Comput. Complex. 2016)
Open Problem 2: exact O(1)-depth O(n log n)-size QNC^0_f circuits for
TH_n^t and CO_n.

Uses ONLY exact SymPy algebraic numbers (sp.Integer, sp.Rational, sp.sqrt,
sp.exp(sp.I*sp.pi*...)) embedded canonically in Q(zeta_240) via SymPy's
cyclotomic polynomial Phi_240, with ZERO floating-point operations.

Every quantum circuit is executed solely via elementary TT11 §2.1 gates:
  - 1-qubit U(2)
  - CNOT
  - unbounded FANOUT: |y> tensor_j |x_j> |-> |y> tensor_j |x_j xor y>
"""

from __future__ import annotations

import math
import time
import sympy as sp


# ---------------------------------------------------------------------------
# Exact integer helpers (zero float)
# ---------------------------------------------------------------------------

def ceil_log2(x: int) -> int:
    assert x >= 1
    return (x - 1).bit_length()


def primes_up_to(limit: int) -> list[int]:
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    return [i for i, ok in enumerate(sieve) if ok]


# ---------------------------------------------------------------------------
# Exact canonical cyclotomic field Q(zeta_N) using SymPy Phi_N + sp.Rational
# ---------------------------------------------------------------------------

class CyclotomicField:
    """Canonical exact arithmetic in Q(zeta_N), zeta_N = exp(2*pi*i/N).

    Coefficients are stored as sparse dicts {degree: sp.Rational} for speed,
    with canonical reduction modulo SymPy's sp.cyclotomic_poly(N).
    """

    def __init__(self, N: int) -> None:
        self.N = N
        t = sp.Symbol("t")
        poly = sp.Poly(sp.cyclotomic_poly(N, t), t, domain=sp.QQ)
        self.deg = poly.degree()
        assert poly.LC() == 1
        # Store t^deg = -sum_{k<deg} c_k t^k
        self.t_pow: list[dict[int, sp.Rational]] = []
        base = {}
        for (e,), c in poly.terms():
            if e < self.deg and c != 0:
                base[e] = sp.Rational(-int(c.numerator), int(c.denominator))
        # Precompute t^k mod Phi_N for 0 <= k < 2*N
        cur: dict[int, sp.Rational] = {0: sp.Integer(1)}
        for k in range(2 * N):
            self.t_pow.append(cur)
            nxt: dict[int, sp.Rational] = {}
            for e, c in cur.items():
                if e + 1 < self.deg:
                    nxt[e + 1] = nxt.get(e + 1, sp.Integer(0)) + c
                else:
                    for be, bc in base.items():
                        nxt[be] = nxt.get(be, sp.Integer(0)) + c * bc
            cur = {e: c for e, c in nxt.items() if c != 0}
        self.zeta_sym = sp.exp(sp.pi * sp.I * sp.Rational(2, N))
        # Integer-denominator form for super-fast inner loops:
        # We store elements as (dict[int, int], int_denom) reduced by gcd.
        self.t_pow_int: list[list[tuple[int, int]]] = []
        for d in self.t_pow:
            items = [(e, int(c)) for e, c in d.items()]
            self.t_pow_int.append(items)
        self.zero: tuple[tuple[tuple[int, int], ...], int] = ((), 1)
        self.one: tuple[tuple[tuple[int, int], ...], int] = (((0, 1),), 1)

    def _norm(self, terms: dict[int, int], den: int):
        if den < 0:
            den = -den
            terms = {e: -v for e, v in terms.items()}
        nz = [(e, v) for e, v in terms.items() if v != 0]
        if not nz:
            return self.zero
        nz.sort()
        g = den
        for _, v in nz:
            g = math.gcd(g, abs(v))
            if g == 1:
                break
        if g > 1:
            nz = [(e, v // g) for e, v in nz]
            den //= g
        return (tuple(nz), den)

    def from_terms(self, terms: dict[int, int], den: int = 1):
        red: dict[int, int] = {}
        for k, v in terms.items():
            if v == 0:
                continue
            km = k % self.N
            for e, rv in self.t_pow_int[km]:
                red[e] = red.get(e, 0) + v * rv
        return self._norm(red, den)

    def is_zero(self, a) -> bool:
        return len(a[0]) == 0

    def is_one(self, a) -> bool:
        return a == self.one

    def neg(self, a):
        if not a[0]:
            return self.zero
        return (tuple((e, -v) for e, v in a[0]), a[1])

    def conj(self, a):
        if not a[0]:
            return self.zero
        red: dict[int, int] = {}
        for e, v in a[0]:
            km = (-e) % self.N
            for re, rv in self.t_pow_int[km]:
                red[re] = red.get(re, 0) + v * rv
        return self._norm(red, a[1])

    def add(self, a, b):
        if not a[0]:
            return b
        if not b[0]:
            return a
        da, db = a[1], b[1]
        if da == db:
            d: dict[int, int] = dict(a[0])
            for e, v in b[0]:
                d[e] = d.get(e, 0) + v
            return self._norm(d, da)
        g = math.gcd(da, db)
        ma = db // g
        mb = da // g
        den = da * ma
        d = {e: v * ma for e, v in a[0]}
        for e, v in b[0]:
            d[e] = d.get(e, 0) + v * mb
        return self._norm(d, den)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        if not a[0] or not b[0]:
            return self.zero
        if a == self.one:
            return b
        if b == self.one:
            return a
        red: dict[int, int] = {}
        for ea, va in a[0]:
            for eb, vb in b[0]:
                vv = va * vb
                for e, rv in self.t_pow_int[ea + eb]:
                    red[e] = red.get(e, 0) + vv * rv
        return self._norm(red, a[1] * b[1])

    def scale_pow(self, a, k: int):
        """Multiply by zeta_N^k (exact)."""
        if not a[0]:
            return self.zero
        km = k % self.N
        if km == 0:
            return a
        red: dict[int, int] = {}
        for e, v in a[0]:
            for re, rv in self.t_pow_int[e + km]:
                red[re] = red.get(re, 0) + v * rv
        return self._norm(red, a[1])

    def zeta_pow(self, k: int):
        return self.from_terms({k % self.N: 1}, 1)

    def exp_i_pi(self, frac: sp.Rational):
        """Return exact exp(i * pi * frac), requiring 2*frac*N/2 = frac*N to be even integer?
        Actually exp(i * pi * num / den) = exp(2*pi*i * num / (2*den)) = zeta_N^(num*N/(2*den)).
        """
        r = sp.Rational(frac)
        prod = r * self.N
        assert prod.q == 1 and int(prod.p) % 2 == 0, f"exp(i*pi*{r}) not in Q(zeta_{self.N})"
        k = (int(prod.p) // 2) % self.N
        return self.zeta_pow(k)

    def to_sympy(self, a) -> sp.Expr:
        if not a[0]:
            return sp.Integer(0)
        return sum(sp.Rational(v, a[1]) * self.zeta_sym**e for e, v in a[0])

    def assert_matches_raw(self, a, raw_terms: dict[int, int], raw_den: int = 1) -> None:
        """Exact algebraic check that canonical element `a` equals sum (v/raw_den)*zeta^k mod Phi_N."""
        assert a == self.from_terms(raw_terms, raw_den)


def sym_eq_zero(expr: sp.Expr) -> bool:
    return sp.simplify(sp.expand(expr.rewrite(sp.cos).expand(trig=True))) == 0


def build_field_240():
    F = CyclotomicField(240)
    # zeta = exp(i * pi / 120)
    z = F.zeta_sym
    assert sym_eq_zero((z**30 - z**90) - sp.sqrt(2))
    assert sym_eq_zero((z**20 - z**100) - sp.sqrt(3))
    assert sym_eq_zero((1 + 2 * z**48 - 2 * z**72) - sp.sqrt(5))
    # Confirm zeta is a primitive 240th root of unity in SymPy
    assert sp.simplify(z**240 - 1) == 0
    for d in (120, 80, 48):
        assert sp.simplify(z**d - 1) != 0
    s2 = F.from_terms({30: 1, 90: -1}, 1)      # e^{i pi/4} - e^{3i pi/4} = sqrt(2)
    s3 = F.from_terms({20: 1, 100: -1}, 1)     # e^{i pi/6} - e^{5i pi/6} = sqrt(3)
    s5 = F.from_terms({0: 1, 48: 2, 72: -2}, 1)  # 1 + 2*(e^{2i pi/5} + e^{-2i pi/5}) = sqrt(5)
    inv_s2 = F.from_terms({30: 1, 90: -1}, 2)
    inv_s3 = F.from_terms({20: 1, 100: -1}, 3)
    inv_s5 = F.from_terms({0: 1, 48: 2, 72: -2}, 5)
    # Exact field-level verification of squares and inverses!
    assert F.mul(s2, s2) == F.from_terms({0: 2}, 1)
    assert F.mul(s3, s3) == F.from_terms({0: 3}, 1)
    assert F.mul(s5, s5) == F.from_terms({0: 5}, 1)
    assert F.mul(s2, inv_s2) == F.one
    assert F.mul(s3, inv_s3) == F.one
    assert F.mul(s5, inv_s5) == F.one
    gens = {
        "s2": s2, "s3": s3, "s5": s5,
        "inv_s2": inv_s2, "inv_s3": inv_s3, "inv_s5": inv_s5,
    }
    # Common 1-qubit gates
    gates = {
        "H": ((inv_s2, inv_s2), (inv_s2, F.neg(inv_s2))),
        "X": ((F.zero, F.one), (F.one, F.zero)),
        "Z": ((F.one, F.zero), (F.zero, F.neg(F.one))),
    }
    # Exact SymPy verification of H entry 1/sqrt(2)
    assert sym_eq_zero((z**30 - z**90) * sp.Rational(1, 2) - sp.sqrt(sp.Rational(1, 2)))
    return F, gens, gates


# ---------------------------------------------------------------------------
# Elementary gate simulator (ONLY 1-qubit U(2), CNOT, unbounded FANOUT)
# ---------------------------------------------------------------------------

class CircuitSim:
    """Sparse exact statevector simulator restricted to TT11 §2.1 elementary gates.

    Also tracks exact layer depth and exact TT11 §2.1 gate size on the fly!
    """

    def __init__(self, F: CyclotomicField, sv: dict[int, tuple]):
        self.F = F
        self.sv = {k: v for k, v in sv.items() if not F.is_zero(v)}
        self.qdepth: dict[int, int] = {}
        self.size = 0
        self.gate_counts = {"1q": 0, "cnot": 0, "fanout": 0}

    def max_depth(self) -> int:
        return max(self.qdepth.values(), default=0)

    def _bump(self, qubits: list[int], kind: str) -> None:
        d = max((self.qdepth.get(q, 0) for q in qubits), default=0) + 1
        for q in qubits:
            self.qdepth[q] = d
        self.size += len(qubits)
        self.gate_counts[kind] += 1

    def g1(self, q: int, U) -> None:
        """Apply 1-qubit U(2) gate ((u00, u01), (u10, u11)) to qubit q."""
        self._bump([q], "1q")
        F = self.F
        u00, u01 = U[0]
        u10, u11 = U[1]
        # Fast path for Z(theta) diagonal gates
        if F.is_zero(u01) and F.is_zero(u10):
            if F.is_one(u00) and F.is_one(u11):
                return
            bit = 1 << q
            memo0: dict = {}
            memo1: dict = {}
            new_sv: dict[int, tuple] = {}
            u00_is_one = F.is_one(u00)
            for s, a in self.sv.items():
                if s & bit:
                    na = memo1.get(a)
                    if na is None:
                        na = F.mul(u11, a)
                        memo1[a] = na
                elif u00_is_one:
                    na = a
                else:
                    na = memo0.get(a)
                    if na is None:
                        na = F.mul(u00, a)
                        memo0[a] = na
                if not F.is_zero(na):
                    new_sv[s] = na
            self.sv = new_sv
            return
        # Fast path for X
        if F.is_zero(u00) and F.is_zero(u11) and F.is_one(u01) and F.is_one(u10):
            bit = 1 << q
            self.sv = {s ^ bit: a for s, a in self.sv.items()}
            return
        bit = 1 << q
        zero = F.zero
        paired: dict[int, list] = {}
        for s, a in self.sv.items():
            s0 = s & ~bit
            entry = paired.get(s0)
            if entry is None:
                entry = [zero, zero]
                paired[s0] = entry
            if s & bit:
                entry[1] = a
            else:
                entry[0] = a
        new_sv = {}
        pair_memo: dict[tuple, tuple] = {}
        for s0, (a0, a1) in paired.items():
            key = (a0, a1)
            res = pair_memo.get(key)
            if res is None:
                na0 = F.add(F.mul(u00, a0), F.mul(u01, a1))
                na1 = F.add(F.mul(u10, a0), F.mul(u11, a1))
                res = (na0, na1)
                pair_memo[key] = res
            else:
                na0, na1 = res
            if not F.is_zero(na0):
                new_sv[s0] = na0
            if not F.is_zero(na1):
                new_sv[s0 | bit] = na1
        self.sv = new_sv

    def cnot(self, ctrl: int, tgt: int) -> None:
        assert ctrl != tgt
        self._bump([ctrl, tgt], "cnot")
        cbit = 1 << ctrl
        tbit = 1 << tgt
        self.sv = {(s ^ tbit if (s & cbit) else s): a for s, a in self.sv.items()}

    def fanout(self, ctrl: int, tgts: list[int]) -> None:
        assert len(tgts) >= 1
        assert ctrl not in tgts
        assert len(set(tgts)) == len(tgts)
        if len(tgts) == 1:
            self.cnot(ctrl, tgts[0])
            return
        self._bump([ctrl] + tgts, "fanout")
        cbit = 1 << ctrl
        tmask = 0
        for t in tgts:
            tmask |= 1 << t
        self.sv = {(s ^ tmask if (s & cbit) else s): a for s, a in self.sv.items()}

    def z_rot(self, q: int, pi_frac: sp.Rational) -> None:
        self._bump([q], "1q")
        r = sp.Rational(pi_frac)
        prod = r * self.F.N
        assert prod.q == 1 and int(prod.p) % 2 == 0
        k = (int(prod.p) // 2) % self.F.N
        if k == 0:
            return
        bit = 1 << q
        F = self.F
        memo: dict = {}
        new_sv: dict[int, tuple] = {}
        for s, a in self.sv.items():
            if s & bit:
                na = memo.get(a)
                if na is None:
                    na = F.scale_pow(a, k)
                    memo[a] = na
                new_sv[s] = na
            else:
                new_sv[s] = a
        self.sv = new_sv

    def cp_pi(self, q0: int, q1: int, pi_frac: sp.Rational) -> None:
        """Controlled-Z(pi * pi_frac) explicitly decomposed into 2 CNOTs + 3 Z gates:
        CNOT(q0, q1), (Z(t/2) otimes Z(-t/2)), CNOT(q0, q1), (I otimes Z(t/2)).
        Equivalent to (Z(t/2) otimes I), CNOT, (I otimes Z(-t/2)), CNOT, (I otimes Z(t/2))
        since Z(t/2) commutes with the control of CNOT; depth 4, size 7.
        """
        half = sp.Rational(pi_frac) * sp.Rational(1, 2)
        self.cnot(q0, q1)
        self.z_rot(q0, half)
        self.z_rot(q1, -half)
        self.cnot(q0, q1)
        self.z_rot(q1, half)

    def assert_eq(self, target: dict[int, tuple], label: str) -> None:
        F = self.F
        keys = set(self.sv.keys()) | set(target.keys())
        for k in keys:
            a = self.sv.get(k, F.zero)
            b = target.get(k, F.zero)
            if not F.is_zero(F.sub(a, b)):
                raise AssertionError(
                    f"{label}: mismatch at |{k:b}>: got {F.to_sympy(a)}, expected {F.to_sympy(b)}"
                )


def basis_sv(F: CyclotomicField, bits: dict[int, int]) -> dict[int, tuple]:
    s = 0
    for q, b in bits.items():
        if b:
            s |= 1 << q
    return {s: F.one}


def equal_superpos_sv(F: CyclotomicField, inv_s2, qubits: list[int]) -> dict[int, tuple]:
    amp = F.one
    for _ in qubits:
        amp = F.mul(amp, inv_s2)
    sv = {}
    for mask in range(1 << len(qubits)):
        s = 0
        for i, q in enumerate(qubits):
            if (mask >> i) & 1:
                s |= 1 << q
        sv[s] = amp
    return sv


# ---------------------------------------------------------------------------
# Gate-level subroutines (strictly elementary gates, clean ancillas!)
# ---------------------------------------------------------------------------

def apply_pa(sim: CircuitSim, gates, ctrls: list[int], tgt: int) -> None:
    """Exact PA_k: |x_0..x_{k-1}, z> |-> |x_0..x_{k-1}, z xor XOR_j x_j>."""
    assert len(ctrls) >= 1
    H = gates["H"]
    for q in ctrls:
        sim.g1(q, H)
    sim.g1(tgt, H)
    sim.fanout(tgt, ctrls)
    for q in ctrls:
        sim.g1(q, H)
    sim.g1(tgt, H)


def alloc_range(next_q: list[int], count: int) -> list[int]:
    qs = list(range(next_q[0], next_q[0] + count))
    next_q[0] += count
    return qs


def apply_or_lemma2_core(sim: CircuitSim, gates, x: list[int], alloc: list[int], sign: int = 1):
    """TT11 Lemma 2 dirty core for OR_k on k = len(x) >= 1 qubits.
    Returns (out_qubit, undo_fn) where out_qubit is T[0].
    Note: for k=1, no ancillas needed; out_qubit = x[0].
    sign = +1 computes forward; sign = -1 applies adjoint phase (for clean uncompute).
    """
    k = len(x)
    assert k >= 1
    H = gates["H"]
    if k == 1:
        return x[0], (lambda: None)
    R = [alloc_range(alloc, (1 << (k - 1)) - 1) for _ in range(k)]
    subsets = [a for a in range(1 << k) if a.bit_count() >= 2]
    S = alloc_range(alloc, len(subsets))
    T = alloc_range(alloc, (1 << k) - 1)

    def step1_fwd():
        for j in range(k):
            sim.fanout(x[j], R[j])
        # Apply each PA_a (they act on pairwise disjoint qubits in S and R!)
        used_r = [0] * k
        pa_specs = []
        for idx, a in enumerate(subsets):
            ctrls = []
            for j in range(k):
                if (a >> j) & 1:
                    ctrls.append(R[j][used_r[j]])
                    used_r[j] += 1
            pa_specs.append((ctrls, S[idx]))
        assert all(u == len(R[j]) for j, u in enumerate(used_r))
        for ctrls, tgt in pa_specs:
            apply_pa(sim, gates, ctrls, tgt)
        return pa_specs

    def step1_rev(pa_specs):
        for ctrls, tgt in reversed(pa_specs):
            apply_pa(sim, gates, ctrls, tgt)
        for j in range(k):
            sim.fanout(x[j], R[j])

    pa_specs = step1_fwd()
    # Step 2: prepare GHZ on T
    sim.g1(T[0], H)
    sim.fanout(T[0], T[1:])
    # Step 3: CP(sign * pi / 2^{k-1}) between each (x[j] or S[idx]) and T[t]
    angle = sp.Rational(sign, 1 << (k - 1))
    for j in range(k):
        sim.cp_pi(x[j], T[j], angle)
    for idx in range(len(subsets)):
        sim.cp_pi(S[idx], T[k + idx], angle)
    # Step 4: disentangle T and apply H to T[0]
    sim.fanout(T[0], T[1:])
    sim.g1(T[0], H)

    def undo():
        sim.g1(T[0], H)
        sim.fanout(T[0], T[1:])
        for idx in reversed(range(len(subsets))):
            sim.cp_pi(S[idx], T[k + idx], -angle)
        for j in reversed(range(k)):
            sim.cp_pi(x[j], T[j], -angle)
        sim.fanout(T[0], T[1:])
        sim.g1(T[0], H)
        step1_rev(pa_specs)

    return T[0], undo


def apply_or_lemma2_clean(sim: CircuitSim, gates, x: list[int], out: int, alloc: list[int]) -> None:
    """Clean OR_k (Lemma 2): |x>|out>|0..0> |-> |x>|out xor OR_k(x)>|0..0>."""
    t0, undo = apply_or_lemma2_core(sim, gates, x, alloc, sign=1)
    sim.cnot(t0, out)
    undo()


def apply_or_thm1_clean(sim: CircuitSim, gates, x: list[int], out: int, alloc: list[int]) -> None:
    """Clean OR_n (Theorem 1: Hoyer-Spalek reduction + Lemma 2 on m = ceil_log2(n+1))."""
    n = len(x)
    assert n >= 1
    if n == 1:
        sim.cnot(x[0], out)
        return
    H = gates["H"]
    m = ceil_log2(n + 1)
    # Fan out each x[j] to m copies (keep x[j] untouched as copy 0, m-1 fresh copies)
    x_copies: list[list[int]] = []
    extra_per_j: list[list[int]] = []
    for j in range(n):
        ext = alloc_range(alloc, m - 1) if m > 1 else []
        if ext:
            sim.fanout(x[j], ext)
        extra_per_j.append(ext)
        x_copies.append([x[j]] + ext)

    y = alloc_range(alloc, m)
    r_copies: list[list[int]] = []
    for k in range(m):
        sim.g1(y[k], H)
        rc = alloc_range(alloc, n)
        sim.fanout(y[k], rc)
        r_copies.append(rc)
        angle = sp.Rational(1, 1 << k)
        for j in range(n):
            sim.cp_pi(x_copies[j][k], rc[j], angle)
        sim.fanout(y[k], rc)
        sim.g1(y[k], H)

    # Apply clean OR_m (Lemma 2) on y -> out
    apply_or_lemma2_clean(sim, gates, y, out, alloc)

    # Reverse preparation of y
    for k in reversed(range(m)):
        rc = r_copies[k]
        sim.g1(y[k], H)
        sim.fanout(y[k], rc)
        angle = sp.Rational(-1, 1 << k)
        for j in reversed(range(n)):
            sim.cp_pi(x_copies[j][k], rc[j], angle)
        sim.fanout(y[k], rc)
        sim.g1(y[k], H)

    for j in reversed(range(n)):
        if extra_per_j[j]:
            sim.fanout(x[j], extra_per_j[j])


def apply_and_clean(sim: CircuitSim, gates, ctrls: list[int], out: int, alloc: list[int], use_thm1: bool = False) -> None:
    """Clean AND_k via De Morgan from clean OR_k."""
    X = gates["X"]
    if len(ctrls) == 1:
        sim.cnot(ctrls[0], out)
        return
    for q in ctrls:
        sim.g1(q, X)
    if use_thm1:
        apply_or_thm1_clean(sim, gates, ctrls, out, alloc)
    else:
        apply_or_lemma2_clean(sim, gates, ctrls, out, alloc)
    sim.g1(out, X)
    for q in ctrls:
        sim.g1(q, X)


def apply_nor_clean(sim: CircuitSim, gates, ctrls: list[int], out: int, alloc: list[int], use_thm1: bool = False) -> None:
    """Clean NOR_k = [ctrls == 0^k]."""
    X = gates["X"]
    if use_thm1:
        apply_or_thm1_clean(sim, gates, ctrls, out, alloc)
    else:
        apply_or_lemma2_clean(sim, gates, ctrls, out, alloc)
    sim.g1(out, X)


def apply_co_lemma4_clean(
    sim: CircuitSim,
    gates,
    x: list[int],
    out: list[int],
    alloc: list[int],
    check_entanglement_hook=None,
) -> None:
    """Clean measurement-free CO_B (coherent TT11 Lemma 4) for B = 2, 3 (m = 2).
    out has length m = ceil_log2(B+1).
    """
    B = len(x)
    m = ceil_log2(B + 1)
    assert m == 2 and len(out) == 2
    H = gates["H"]
    X = gates["X"]

    # Register R: r0 (|phi_0>), r10 (|phi_1>), r11 (|phi_1>) -> 3 qubits total
    # We need 3 copies of each x[j] to prepare r0, r10, r11 in parallel
    R = alloc_range(alloc, 3)
    r0, r10, r11 = R
    x_ext = [alloc_range(alloc, 2) for _ in range(B)]
    for j in range(B):
        sim.fanout(x[j], x_ext[j])
    x_grid = [[x[j], x_ext[j][0], x_ext[j][1]] for j in range(B)]

    r_copies = [alloc_range(alloc, B) for _ in range(3)]
    angles = [sp.Rational(1, 1), sp.Rational(1, 2), sp.Rational(1, 2)]
    for idx in range(3):
        sim.g1(R[idx], H)
        sim.fanout(R[idx], r_copies[idx])
        for j in range(B):
            sim.cp_pi(x_grid[j][idx], r_copies[idx][j], angles[idx])
        sim.fanout(R[idx], r_copies[idx])

    # Coherent A(theta)-measurements:
    # r0: A(0) -> H
    # r10: A(0) -> H
    # r11: A(pi/2) -> Z(-pi/2), H
    sim.g1(r0, H)
    sim.g1(r10, H)
    sim.z_rot(r11, sp.Rational(-1, 2))
    sim.g1(r11, H)

    # Copy r0 into S0 (2 extra copies for t_1(0), t_1(1); keep r0 for out[0])
    s0_copies = alloc_range(alloc, 2)
    sim.fanout(r0, s0_copies)
    t_bits = alloc_range(alloc, 2)  # t_1(0), t_1(1)

    # y = 0: t_1(0) = (1 xor s0) AND s1^0
    sim.g1(s0_copies[0], X)
    apply_and_clean(sim, gates, [s0_copies[0], r10], t_bits[0], alloc, use_thm1=False)
    sim.g1(s0_copies[0], X)

    # y = 1: t_1(1) = s0 AND s1^1
    apply_and_clean(sim, gates, [s0_copies[1], r11], t_bits[1], alloc, use_thm1=False)

    # Output s0 = r0, s1 = t_1(0) xor t_1(1)
    sim.cnot(r0, out[0])
    sim.cnot(t_bits[0], out[1])
    sim.cnot(t_bits[1], out[1])

    if check_entanglement_hook is not None:
        check_entanglement_hook(sim, R, out, t_bits, s0_copies)

    # Full reverse uncomputation of t_bits, s0_copies, coherent measurement, and R
    apply_and_clean(sim, gates, [s0_copies[1], r11], t_bits[1], alloc, use_thm1=False)
    sim.g1(s0_copies[0], X)
    apply_and_clean(sim, gates, [s0_copies[0], r10], t_bits[0], alloc, use_thm1=False)
    sim.g1(s0_copies[0], X)
    sim.fanout(r0, s0_copies)

    sim.g1(r11, H)
    sim.z_rot(r11, sp.Rational(1, 2))
    sim.g1(r10, H)
    sim.g1(r0, H)

    for idx in reversed(range(3)):
        sim.fanout(R[idx], r_copies[idx])
        for j in reversed(range(B)):
            sim.cp_pi(x_grid[j][idx], r_copies[idx][j], -angles[idx])
        sim.fanout(R[idx], r_copies[idx])
        sim.g1(R[idx], H)
    for j in reversed(range(B)):
        sim.fanout(x[j], x_ext[j])


# ---------------------------------------------------------------------------
# 1-step exact Grover unitary U_p (elementary gates ONLY, clean ancillas!)
# ---------------------------------------------------------------------------

def make_ry_2alpha(F: CyclotomicField, gens, p: int):
    """Exact Ry(2*alpha_p) with sin^2(alpha_p) = M_p / (4p)."""
    c = ceil_log2(p)
    M = 1 << c
    assert p <= M < 2 * p
    if p == 2:
        # sin^2 = 2/8 = 1/4, sin = 1/2, cos = sqrt(3)/2
        sa = F.from_terms({0: 1}, 2)
        ca = F.mul(gens["s3"], sa)
        sa_sym, ca_sym = sp.Rational(1, 2), sp.sqrt(3) * sp.Rational(1, 2)
    elif p == 3:
        # sin^2 = 4/12 = 1/3, sin = 1/sqrt(3), cos = sqrt(2)/sqrt(3)
        sa = gens["inv_s3"]
        ca = F.mul(gens["s2"], gens["inv_s3"])
        sa_sym, ca_sym = sp.sqrt(sp.Rational(1, 3)), sp.sqrt(sp.Rational(2, 3))
    elif p == 5:
        # sin^2 = 8/20 = 2/5, sin = sqrt(2)/sqrt(5), cos = sqrt(3)/sqrt(5)
        sa = F.mul(gens["s2"], gens["inv_s5"])
        ca = F.mul(gens["s3"], gens["inv_s5"])
        sa_sym, ca_sym = sp.sqrt(sp.Rational(2, 5)), sp.sqrt(sp.Rational(3, 5))
    else:
        raise ValueError(f"Unsupported p={p}")
    assert F.is_one(F.add(F.mul(sa, sa), F.mul(ca, ca)))
    assert F.mul(sa, sa) == F.from_terms({0: M}, 4 * p)
    assert sp.simplify(sa_sym - sp.sqrt(sp.Rational(M, 4 * p))) == 0
    assert sp.simplify(ca_sym - sp.sqrt(1 - sp.Rational(M, 4 * p))) == 0
    # Note: sign & identity of gens["s2"], gens["s3"], gens["s5"] verified in build_field_120()
    if p == 2:
        assert sa == F.from_terms({0: 1}, 2) and ca == F.mul(gens["s3"], F.from_terms({0: 1}, 2))
    elif p == 3:
        assert sa == gens["inv_s3"] and ca == F.mul(gens["s2"], gens["inv_s3"])
    elif p == 5:
        assert sa == F.mul(gens["s2"], gens["inv_s5"]) and ca == F.mul(gens["s3"], gens["inv_s5"])
    U = ((ca, F.neg(sa)), (sa, ca))
    U_dag = ((ca, sa), (F.neg(sa), ca))
    return U, U_dag


def apply_s_good(sim: CircuitSim, gates, j_qubits: list[int], b_qubit: int, p: int, alloc: list[int]) -> None:
    """Exact phase oracle S_good: flip sign iff (j < p) and (b == 1),
    implemented via mutually exclusive E_r(j) = (AND_{u>r} [j_u==p_u]) AND [j_r==0].
    """
    c = len(j_qubits)
    M = 1 << c
    X = gates["X"]
    Z = gates["Z"]
    if p == M:
        # Every c-bit j satisfies j < p; S_good is simply Z on b!
        sim.g1(b_qubit, Z)
        return
    # Mutually exclusive terms E_r(j) for each r with p_r == 1
    terms = []
    for r in range(c - 1, -1, -1):
        if (p >> r) & 1:
            # Conditions: for u in r+1..c-1, j_u == p_u; and j_r == 0
            spec = [(u, (p >> u) & 1) for u in range(r + 1, c)] + [(r, 0)]
            terms.append(spec)
    # Prepare disjoint copies of j_qubits and b_qubit for all terms in parallel
    j_copies = [[j_qubits[u]] + (alloc_range(alloc, len(terms) - 1) if len(terms) > 1 else []) for u in range(c)]
    for u in range(c):
        if len(j_copies[u]) > 1:
            sim.fanout(j_qubits[u], j_copies[u][1:])
    b_copies = [b_qubit] + (alloc_range(alloc, len(terms) - 1) if len(terms) > 1 else [])
    if len(b_copies) > 1:
        sim.fanout(b_qubit, b_copies[1:])
    e_anc = alloc_range(alloc, len(terms))

    for t_idx, spec in enumerate(terms):
        ctrls = []
        flip_back = []
        for u, want in spec:
            q = j_copies[u][t_idx]
            if want == 0:
                sim.g1(q, X)
                flip_back.append(q)
            ctrls.append(q)
        ctrls.append(b_copies[t_idx])
        use_t1 = len(ctrls) >= 4
        apply_and_clean(sim, gates, ctrls, e_anc[t_idx], alloc, use_thm1=use_t1)
        sim.g1(e_anc[t_idx], Z)
        apply_and_clean(sim, gates, ctrls, e_anc[t_idx], alloc, use_thm1=use_t1)
        for q in flip_back:
            sim.g1(q, X)

    if len(b_copies) > 1:
        sim.fanout(b_qubit, b_copies[1:])
    for u in reversed(range(c)):
        if len(j_copies[u]) > 1:
            sim.fanout(j_qubits[u], j_copies[u][1:])


def apply_neg_s0(sim: CircuitSim, gates, qubits: list[int], alloc: list[int]) -> None:
    """Exact reflection -S_0 = 2|0^k><0^k| - I using clean OR_k (Theorem 1 for k>=4, Lemma 2 for k<=3)."""
    anc = alloc_range(alloc, 1)[0]
    Z = gates["Z"]
    use_t1 = len(qubits) >= 4
    if use_t1:
        apply_or_thm1_clean(sim, gates, qubits, anc, alloc)
    else:
        apply_or_lemma2_clean(sim, gates, qubits, anc, alloc)
    # OR_k == 0 on |0^k> (+1), OR_k == 1 elsewhere (-1) => Z on anc implements 2|0^k><0^k| - I!
    sim.g1(anc, Z)
    if use_t1:
        apply_or_thm1_clean(sim, gates, qubits, anc, alloc)
    else:
        apply_or_lemma2_clean(sim, gates, qubits, anc, alloc)


def apply_Up(sim: CircuitSim, F: CyclotomicField, gens, gates, j_qubits: list[int], b_qubit: int, p: int, alloc: list[int]) -> None:
    """Exact 1-step Grover U_p: |0^{c+1}> |-> |+_p, 0> using elementary gates ONLY."""
    H = gates["H"]
    X = gates["X"]
    Ry, Ry_dag = make_ry_2alpha(F, gens, p)
    all_q = j_qubits + [b_qubit]

    # A
    for q in j_qubits:
        sim.g1(q, H)
    sim.g1(b_qubit, Ry)
    # S_good
    apply_s_good(sim, gates, j_qubits, b_qubit, p, alloc)
    # A^dag
    for q in j_qubits:
        sim.g1(q, H)
    sim.g1(b_qubit, Ry_dag)
    # -S_0 = 2|0><0| - I
    apply_neg_s0(sim, gates, all_q, alloc)
    # A
    for q in j_qubits:
        sim.g1(q, H)
    sim.g1(b_qubit, Ry)
    # Flip ancilla b: |1> -> |0>
    sim.g1(b_qubit, X)


def apply_Up_dag(sim: CircuitSim, F: CyclotomicField, gens, gates, j_qubits: list[int], b_qubit: int, p: int, alloc: list[int]) -> None:
    """Exact adjoint U_p^dag (self-adjoint pieces reversed; Ry <-> Ry_dag)."""
    H = gates["H"]
    X = gates["X"]
    Ry, Ry_dag = make_ry_2alpha(F, gens, p)
    all_q = j_qubits + [b_qubit]

    sim.g1(b_qubit, X)
    for q in j_qubits:
        sim.g1(q, H)
    sim.g1(b_qubit, Ry_dag)
    apply_neg_s0(sim, gates, all_q, alloc)
    for q in j_qubits:
        sim.g1(q, H)
    sim.g1(b_qubit, Ry)
    apply_s_good(sim, gates, j_qubits, b_qubit, p, alloc)
    for q in j_qubits:
        sim.g1(q, H)
    sim.g1(b_qubit, Ry_dag)


def apply_step2_residue(
    sim: CircuitSim,
    F: CyclotomicField,
    gens,
    gates,
    z_qubits: list[int],
    exps: list[int],
    p: int,
    s_val: int,
    b_out: int,
    alloc: list[int],
) -> None:
    """Exact gate-level Step 2 residue circuit:
      |z>|b_out>|0..0> |-> |z>|b_out xor 1[sum_q 2^{e_q} z_q == s mod p]>|0..0>
    """
    c = ceil_log2(p)
    M = len(z_qubits)
    R_j = alloc_range(alloc, c)
    R_b = alloc_range(alloc, 1)[0]
    R_all = R_j + [R_b]
    z_copies = [alloc_range(alloc, c) for _ in range(M)]
    j_copies = [alloc_range(alloc, M) for _ in range(c)]

    def apply_phase_block(sign: int):
        for q in range(M):
            sim.fanout(z_qubits[q], z_copies[q])
        for u in range(c):
            sim.fanout(R_j[u], j_copies[u])
        for q in range(M):
            for u in range(c):
                # 2*pi * 2^{u + e_q} / p = pi * (2^{u + e_q + 1} / p)
                num = sign * ((1 << (u + exps[q] + 1)) % (2 * p))
                sim.cp_pi(z_copies[q][u], j_copies[u][q], sp.Rational(num, p))
        for u in range(c):
            # -2*pi * 2^u * s / p = pi * (-2^{u+1} * s / p)
            num = -sign * (((1 << (u + 1)) * s_val) % (2 * p))
            sim.z_rot(R_j[u], sp.Rational(num, p))
        for u in reversed(range(c)):
            sim.fanout(R_j[u], j_copies[u])
        for q in reversed(range(M)):
            sim.fanout(z_qubits[q], z_copies[q])

    # Forward: U_p -> phase -> U_p^dag -> NOR_{c+1} -> b_out
    apply_Up(sim, F, gens, gates, R_j, R_b, p, alloc)
    apply_phase_block(sign=1)
    apply_Up_dag(sim, F, gens, gates, R_j, R_b, p, alloc)
    apply_nor_clean(sim, gates, R_all, b_out, alloc, use_thm1=(c + 1 >= 4))
    # Reverse uncomputation: U_p -> phase^-1 -> U_p^dag (leaves R_all in |0^{c+1}>!)
    apply_Up(sim, F, gens, gates, R_j, R_b, p, alloc)
    apply_phase_block(sign=-1)
    apply_Up_dag(sim, F, gens, gates, R_j, R_b, p, alloc)


# ---------------------------------------------------------------------------
# Verification routines (a) - (d)
# ---------------------------------------------------------------------------

def verify_part_a(F, gens, gates):
    print("[a] Verifying exact PA_k, clean OR_k (Lemma 2 & Theorem 1) for k=2,3...")
    inv_s2 = gens["inv_s2"]
    for k in (2, 3):
        x = list(range(k))
        out = k
        # PA_k on all 2^k basis inputs x (and z=0,1)
        for mask in range(1 << k):
            for z in (0, 1):
                bits = {x[j]: (mask >> j) & 1 for j in range(k)}
                bits[out] = z
                sim = CircuitSim(F, basis_sv(F, bits))
                apply_pa(sim, gates, x, out)
                want = dict(bits)
                want[out] = z ^ (mask.bit_count() & 1)
                sim.assert_eq(basis_sv(F, want), f"PA_{k} x={mask:0{k}b} z={z}")
        # PA_k on equal superposition
        sv_in = equal_superpos_sv(F, inv_s2, x + [out])
        sim = CircuitSim(F, sv_in)
        apply_pa(sim, gates, x, out)
        want_sv = {}
        for s, a in sv_in.items():
            pbit = ((s & ((1 << k) - 1)).bit_count()) & 1
            ns = s ^ (pbit << out)
            want_sv[ns] = a
        sim.assert_eq(want_sv, f"PA_{k} equal_superpos")

        # Clean OR_k (Lemma 2 & Theorem 1) on all 2^k basis inputs AND equal superposition
        for name, fn in [("OR_L2", apply_or_lemma2_clean), ("OR_T1", apply_or_thm1_clean)]:
            for mask in range(1 << k):
                for z in (0, 1):
                    bits = {x[j]: (mask >> j) & 1 for j in range(k)}
                    bits[out] = z
                    sim = CircuitSim(F, basis_sv(F, bits))
                    alloc = [k + 1]
                    fn(sim, gates, x, out, alloc)
                    want = dict(bits)
                    want[out] = z ^ (1 if mask > 0 else 0)
                    sim.assert_eq(basis_sv(F, want), f"{name}_{k} x={mask:0{k}b} z={z}")
            # Equal superposition over x (and z = 0)
            sv_in = equal_superpos_sv(F, inv_s2, x)
            sim = CircuitSim(F, sv_in)
            alloc = [k + 1]
            fn(sim, gates, x, out, alloc)
            want_sv = {}
            for s, a in sv_in.items():
                obit = 1 if (s & ((1 << k) - 1)) > 0 else 0
                want_sv[s ^ (obit << out)] = a
            sim.assert_eq(want_sv, f"{name}_{k} equal_superpos")
            print(f"    PASS {name}_{k}: all {1 << k}x2 basis + superpos, clean ancillas (depth={sim.max_depth()}, size={sim.size})")


def check_product_state(F: CyclotomicField, sv: dict[int, tuple], mask_A: int, mask_B: int, label: str) -> None:
    """Verify sv on subsystems A, B (disjoint) has rank 1 (zero entanglement between A and B):
    for all a1, a2, b1, b2: M[a1, b1]*M[a2, b2] == M[a1, b2]*M[a2, b1].
    """
    M: dict[tuple[int, int], tuple] = {}
    as_set, bs_set = set(), set()
    for s, amp in sv.items():
        if F.is_zero(amp):
            continue
        ka = s & mask_A
        kb = s & mask_B
        as_set.add(ka)
        bs_set.add(kb)
        M[(ka, kb)] = F.add(M.get((ka, kb), F.zero), amp)
    if len(as_set) <= 1 or len(bs_set) <= 1:
        return
    a0 = next(iter(as_set))
    b0 = next(iter(bs_set))
    # Pick nonzero pivot
    piv = None
    for a in as_set:
        for b in bs_set:
            if not F.is_zero(M.get((a, b), F.zero)):
                piv = (a, b)
                break
        if piv is not None:
            break
    a0, b0 = piv
    m00 = M[(a0, b0)]
    for a in as_set:
        for b in bs_set:
            lhs = F.mul(M.get((a, b), F.zero), m00)
            rhs = F.mul(M.get((a, b0), F.zero), M.get((a0, b), F.zero))
            if not F.is_zero(F.sub(lhs, rhs)):
                raise AssertionError(f"{label}: ENTANGLED between A and B!")


def verify_part_b(F, gens, gates):
    print("[b] Verifying exact clean measurement-free CO_B (coherent TT11 Lemma 4) for B=2,3...")
    inv_s2 = gens["inv_s2"]
    for B in (2, 3):
        x = list(range(B))
        out = [B, B + 1]
        for mask in range(1 << B):
            bits = {x[j]: (mask >> j) & 1 for j in range(B)}
            sim = CircuitSim(F, basis_sv(F, bits))
            alloc = [B + 2]

            def hook(sim_obj, R, out_q, t_bits, s0_copies, _mask=mask):
                mask_R = sum(1 << q for q in R)
                mask_out = sum(1 << q for q in out_q)
                # Confirm wrong-prefix superposition exists in R!
                s0 = _mask.bit_count() & 1
                wrong_q = R[2] if s0 == 0 else R[1]
                has0 = any(((s >> wrong_q) & 1) == 0 for s in sim_obj.sv)
                has1 = any(((s >> wrong_q) & 1) == 1 for s in sim_obj.sv)
                assert has0 and has1, f"CO_{B} x={_mask:0{B}b}: expected wrong-prefix superposition on R!"
                # Confirm ZERO entanglement between R (incl. wrong-prefix!) and output out_q
                check_product_state(F, sim_obj.sv, mask_R, mask_out, f"CO_{B} x={_mask:0{B}b} R vs out")
                # Also confirm R is unentangled with t_bits and s0_copies
                mask_ts = sum(1 << q for q in (t_bits + s0_copies))
                check_product_state(F, sim_obj.sv, mask_R, mask_ts, f"CO_{B} x={_mask:0{B}b} R vs t/s0")

            apply_co_lemma4_clean(sim, gates, x, out, alloc, check_entanglement_hook=hook)
            w = mask.bit_count()
            want = dict(bits)
            want[out[0]] = w & 1
            want[out[1]] = (w >> 1) & 1
            sim.assert_eq(basis_sv(F, want), f"CO_{B} x={mask:0{B}b}")

        # Superposition over all 2^B inputs (must produce exact entangled |x>|CO_B(x)>|0...0>)
        sv_in = equal_superpos_sv(F, inv_s2, x)
        sim = CircuitSim(F, sv_in)
        alloc = [B + 2]
        apply_co_lemma4_clean(sim, gates, x, out, alloc)
        want_sv = {}
        for s, a in sv_in.items():
            w = (s & ((1 << B) - 1)).bit_count()
            ns = s | ((w & 1) << out[0]) | (((w >> 1) & 1) << out[1])
            want_sv[ns] = a
        sim.assert_eq(want_sv, f"CO_{B} equal_superpos")
        print(f"    PASS CO_{B}: all {1 << B} basis (wrong-prefix zero-entanglement checked!) + superpos, clean ancillas (depth={sim.max_depth()}, size={sim.size})")


def verify_part_c(F, gens, gates):
    print("[c] Verifying exact gate-level 1-step Grover U_p for p=2,3,5...")
    for p in (2, 3, 5):
        c = ceil_log2(p)
        j_qubits = list(range(c))
        b_qubit = c
        alloc = [c + 1]
        sim = CircuitSim(F, basis_sv(F, {}))
        apply_Up(sim, F, gens, gates, j_qubits, b_qubit, p, alloc)
        amp = gens["inv_s2"] if p == 2 else (gens["inv_s3"] if p == 3 else gens["inv_s5"])
        want = {j: amp for j in range(p)}
        sim.assert_eq(want, f"U_{p}|0^{c+1}>")
        print(f"    PASS U_{p}: exact |+_{p}, 0> with clean ancillas (depth={sim.max_depth()}, size={sim.size})")


def verify_part_d(F, gens, gates):
    print("[d] Verifying exact gate-level Step 2 residue circuit for p=2,3,5 (weights 1,2,4)...")
    inv_s2 = gens["inv_s2"]
    exps = [0, 1, 2]  # weights 1, 2, 4 -> w in 0..7
    M = len(exps)
    z_qubits = list(range(M))
    b_out = M
    for p in (2, 3, 5):
        for s_val in range(p):
            for mask in range(1 << M):
                bits = {z_qubits[q]: (mask >> q) & 1 for q in range(M)}
                w = sum(((mask >> q) & 1) << exps[q] for q in range(M))
                sim = CircuitSim(F, basis_sv(F, bits))
                alloc = [M + 1]
                apply_step2_residue(sim, F, gens, gates, z_qubits, exps, p, s_val, b_out, alloc)
                want = dict(bits)
                want[b_out] = 1 if (w % p == s_val) else 0
                sim.assert_eq(basis_sv(F, want), f"Step2 p={p} s={s_val} z={mask:03b}")
            # Superposition input over all 8 weighted inputs!
            sv_in = equal_superpos_sv(F, inv_s2, z_qubits)
            sim = CircuitSim(F, sv_in)
            alloc = [M + 1]
            apply_step2_residue(sim, F, gens, gates, z_qubits, exps, p, s_val, b_out, alloc)
            want_sv = {}
            for s, a in sv_in.items():
                w = sum(((s >> z_qubits[q]) & 1) << exps[q] for q in range(M))
                ns = s | ((1 if w % p == s_val else 0) << b_out)
                want_sv[ns] = a
            sim.assert_eq(want_sv, f"Step2 p={p} s={s_val} equal_superpos")
        print(f"    PASS Step2 p={p}: all s=0..{p-1}, all 8 weighted basis inputs + superpos, clean ancillas (depth={sim.max_depth()}, size={sim.size})")


# ---------------------------------------------------------------------------
# (e) Exact self-contained CO-based block carry-lookahead adder + CRT end-to-end
# ---------------------------------------------------------------------------

def exact_co(bits: list[int]) -> list[int]:
    """Exact CO_m output bits (LSB first) on input bit list."""
    m = ceil_log2(len(bits) + 1)
    w = sum(bits)
    return [(w >> j) & 1 for j in range(m)]


def co_block_cla_add(vals: list[int], W: int, k: int) -> tuple[int, int, int]:
    """ZERO-lookup-table exact adder using bit-repetition + CO for each block,
    followed by 1-bit propagate/generate parallel prefix!
    Returns (sum_val, s_block, max_co_width).
    """
    assert len(vals) == k and k >= 1
    assert all(0 <= v < (1 << W) for v in vals)
    s = max(2, k.bit_length())  # 2^s >= max(4, k+1) > k
    assert (1 << s) >= k
    base = 1 << s
    T = (W + s - 1) // s

    # Repeat bit u of each summand 2^u times, call exact CO!
    q0 = []
    b = []
    max_co_w = 0
    for t in range(T):
        repeated = []
        for v in vals:
            for u in range(s):
                bit = (v >> (t * s + u)) & 1
                repeated.extend([bit] * (1 << u))
        max_co_w = max(max_co_w, len(repeated))
        co_bits = exact_co(repeated)
        Bt = sum(bit << idx for idx, bit in enumerate(co_bits))
        assert Bt == sum(((v >> (t * s + u)) & 1) << u for v in vals for u in range(s))
        q0.append(Bt >> s)
        b.append(Bt & (base - 1))
        assert 0 <= q0[t] <= k - 1

    # Compute r_t = b_t + q0_{t-1} via 2-summand bit-repetition + CO (ZERO lookup table!)
    r = []
    G = []
    P = []
    for t in range(T):
        qp = 0 if t == 0 else q0[t - 1]
        repeated = []
        for u in range(s):
            repeated.extend([(b[t] >> u) & 1] * (1 << u))
            repeated.extend([(qp >> u) & 1] * (1 << u))
        max_co_w = max(max_co_w, len(repeated))
        co_bits = exact_co(repeated)
        rt = sum(bit << idx for idx, bit in enumerate(co_bits))
        assert rt == b[t] + qp
        assert 0 <= rt <= base + k - 2 < 2 * base
        r.append(rt)
        G.append(1 if rt >= base else 0)
        P.append(1 if rt == base - 1 else 0)

    # Parallel prefix delta_t = OR_{i=0..t} (G_i AND AND_{j=i+1..t} P_j)
    delta = []
    for t in range(T):
        dt = 0
        for i in range(t + 1):
            if G[i] and all(P[j] for j in range(i + 1, t + 1)):
                dt = 1
                break
        delta.append(dt)

    # Block output v_t = (r_t + delta_{t-1}) mod 2^s via bit-repetition + CO_{2^s} (PROOF.md Lemma 4.2 Step 5)
    out = 0
    for t in range(T):
        dp = 0 if t == 0 else delta[t - 1]
        repeated_v = []
        for u in range(s):
            repeated_v.extend([(r[t] >> u) & 1] * (1 << u))
        repeated_v.append(dp)
        assert len(repeated_v) == base
        v_raw = sum(bit << idx for idx, bit in enumerate(exact_co(repeated_v)))
        v_t = v_raw & (base - 1)
        assert v_t == (r[t] + dp) % base
        assert (r[t] + dp) // base == delta[t]
        out |= v_t << (t * s)

    # Final carry c_final = q0_{T-1} + delta_{T-1} via bit-repetition + CO_{2^s}
    repeated_final = []
    for u in range(s):
        repeated_final.extend([(q0[T - 1] >> u) & 1] * (1 << u))
    repeated_final.append(delta[T - 1])
    assert len(repeated_final) == base
    c_final = sum(bit << idx for idx, bit in enumerate(exact_co(repeated_final)))
    assert c_final == q0[T - 1] + delta[T - 1]
    assert c_final < base
    out |= c_final << (T * s)
    assert out == sum(vals), f"CLA mismatch: {out} != {sum(vals)}"
    return out, s, max_co_w


def cla_2num_mod_add(A: int, B: int, w: int) -> int:
    """Exact Lemma 4.1 2-number carry-lookahead modular adder (A + B) mod 2^w."""
    assert w >= 1 and 0 <= A < (1 << w) and 0 <= B < (1 << w)
    g = [((A >> i) & 1) & ((B >> i) & 1) for i in range(w)]
    p = [((A >> i) & 1) ^ ((B >> i) & 1) for i in range(w)]
    delta = [0] * max(0, w - 1)
    for i in range(w - 1):
        di = 0
        for a in range(i + 1):
            if g[a] and all(p[b] for b in range(a + 1, i + 1)):
                di = 1
                break
        delta[i] = di
    out = 0
    for i in range(w):
        d_prev = 0 if i == 0 else delta[i - 1]
        out |= (p[i] ^ d_prev) << i
    assert out == (A + B) & ((1 << w) - 1)
    return out


def const_ge_lemma24(val: int, C: int, c: int) -> int:
    """Exact Lemma 2.4(1) constant comparator 1[val >= C] via mutually exclusive E_r."""
    assert c >= 1 and 0 <= val < (1 << c) and 0 <= C <= (1 << c)
    if C == 0:
        return 1
    if C == (1 << c):
        return 0
    lt = 0
    hits = 0
    for r in range(c):
        if (C >> r) & 1:
            e_r = 1 if (((val >> r) & 1) == 0 and all(((val >> u) & 1) == ((C >> u) & 1) for u in range(r + 1, c))) else 0
            hits += e_r
            lt ^= e_r
    assert hits <= 1
    ge = 1 ^ lt
    assert ge == (1 if val >= C else 0)
    return ge


def co_2s_complement_sub(A: int, B: int, W_S: int) -> tuple[int, int]:
    """Exact PROOF.md Step 3c: constant comparator GE_{W_S, B} + Lemma 4.1 (A + D_B) mod 2^{W_S}."""
    assert 0 <= A < (1 << W_S) and 0 <= B <= (1 << W_S)
    ge = const_ge_lemma24(A, B, W_S)
    D = ((1 << W_S) - B) & ((1 << W_S) - 1)
    diff = cla_2num_mod_add(A, D, W_S)
    assert ge == (1 if A >= B else 0)
    if ge and B < (1 << W_S):
        assert diff == A - B
    return diff, ge


def select_primes_gt(n: int) -> list[int]:
    limit = max(20, 4 * ceil_log2(n + 2) + 60)
    while True:
        ps = []
        prod = 1
        for p in primes_up_to(limit):
            ps.append(p)
            prod *= p
            if prod > n:
                return ps
        limit *= 2


def verify_part_e():
    print("[e] Verifying exact self-contained CO-based block CLA + 2's complement CRT end-to-end...")
    ns = [1, 2, 3, 4, 5, 7, 8, 15, 16, 31, 32, 63, 64, 65, 128, 257, 1024, 2048]
    for n in ns:
        if n <= 32:
            ws = list(range(n + 1))
        else:
            ws = sorted(set([0, 1, 2, 3, n // 5, n // 3, n // 2, (2 * n) // 3, n - 2, n - 1, n]))

        B1 = max(2, ceil_log2(n))
        B2 = max(2, ceil_log2(n))
        b1 = B1.bit_length()
        b2 = B2.bit_length()
        ps = select_primes_gt(n)
        M_crt = 1
        for p in ps:
            M_crt *= p
        L = len(ps)
        W = M_crt.bit_length()
        W_S = (L * M_crt).bit_length()
        C = []
        for p in ps:
            Mp = M_crt // p
            yp = pow(Mp, -1, p)
            C.append([(s * Mp * yp) % M_crt for s in range(p)])

        for w_true in ws:
            x = [1] * w_true + [0] * (n - w_true)
            # Step 1
            w_blocks = [sum(bit << j for j, bit in enumerate(exact_co(x[i:i + B1]))) for i in range(0, n, B1)]
            # Step 1.5
            weighted_bits = []
            r1 = len(w_blocks)
            for t in range(b1):
                plane = [(w >> t) & 1 for w in w_blocks]
                for j in range(0, r1, B2):
                    co_bits = exact_co(plane[j:j + B2])
                    for u, bit in enumerate(co_bits):
                        weighted_bits.append((bit, t + u))
            # Step 2
            a_list = []
            for ell, p in enumerate(ps):
                res = sum(bit * (1 << e) for bit, e in weighted_bits) % p
                b_bits = [1 if s == res else 0 for s in range(p)]
                a_ell = 0
                for s in range(p):
                    if b_bits[s]:
                        a_ell ^= C[ell][s]
                a_list.append(a_ell)
            # Step 3: 1-round column CO_L reduction -> L' numbers, then CO-based block CLA
            Lp = max(1, L.bit_length())
            u_vals = [0] * Lp
            for r_idx in range(W):
                col = [(a >> r_idx) & 1 for a in a_list]
                co_col = exact_co(col)
                for j, bit in enumerate(co_col):
                    u_vals[j] |= bit << (r_idx + j)
            S, s_blk, max_co_w = co_block_cla_add(u_vals, W + Lp - 1, Lp)
            assert S == sum(a_list)
            # 2's complement CRT comparisons S >= q * M_CRT and subtraction S + D_q mod 2^{W_S}
            ge_flags = []
            diffs = []
            for q in range(L + 1):
                diff_q, ge_q = co_2s_complement_sub(S, q * M_crt, W_S)
                ge_flags.append(ge_q)
                diffs.append(diff_q)
            assert ge_flags[0] == 1 and ge_flags[L] == 0
            match_qs = [q for q in range(L) if ge_flags[q] == 1 and ge_flags[q + 1] == 0]
            assert len(match_qs) == 1
            rec = diffs[match_qs[0]]
            assert rec == w_true
            # Threshold TH_n^t check on boundary values t in {1, max(1,w), min(n,w+1), n}
            for t_thr in set([1, max(1, w_true), min(n, w_true + 1), n]):
                _, th_bit = co_2s_complement_sub(rec, t_thr, W_S)
                assert th_bit == (1 if w_true >= t_thr else 0)
        print(f"    PASS n={n:4d} (checked {len(ws):2d} weights): L={L}, pmax={ps[-1]:2d}, W={W:2d}, W_S={W_S:2d}, s_blk={s_blk}, max_CO_w={max_co_w}")


# ---------------------------------------------------------------------------
# (f) Exact elementary Chebyshev check
# ---------------------------------------------------------------------------

def verify_part_f():
    print("[f] Verifying exact elementary Chebyshev prime-product inequalities...")
    lhs = 1 << 200
    rhs = 401 * (400 ** 20)
    assert lhs > rhs, f"Expected 2^200 > 401*400^20, got {lhs} <= {rhs}"
    assert (163 ** 6) > 401 * (60 ** 6) > 400 * (60 ** 6)
    print(f"    PASS: 2^200 > 401 * 400^20 (exact ratio >= {lhs // rhs}) and (163/60)^6 = {163**6}/{60**6} > 401 > 400")

    # Check exact k where 2^k > (2k+1)*(2k)^{isqrt(2k)} holds for all k >= k_cheb
    bad_cheb = [k for k in range(1, 501) if (1 << k) <= (2 * k + 1) * ((2 * k) ** math.isqrt(2 * k))]
    k_cheb = max(bad_cheb) + 1
    assert (1 << k_cheb) > (2 * k_cheb + 1) * ((2 * k_cheb) ** math.isqrt(2 * k_cheb))
    print(f"    PASS: Elementary bound 2^k > (2k+1)*(2k)^isqrt(2k) fails at k={k_cheb-1}, holds for all k in [{k_cheb}, 500]")

    # Check exact primorial prod_{p <= 2k} p > 2^k for k in [1, 200]
    ps = primes_up_to(400)
    prod = 1
    idx = 0
    fails = []
    for k in range(1, 201):
        while idx < len(ps) and ps[idx] <= 2 * k:
            prod *= ps[idx]
            idx += 1
        if prod <= (1 << k):
            fails.append(k)
    k1 = (max(fails) + 1) if fails else 1
    assert all(k < k1 for k in fails)
    print(f"    PASS: prod_{{p<=2k}} p > 2^k fails for k={fails} and holds for ALL k in [{k1}, 200] (and for all k >= {k_cheb} by Chebyshev!)")


# ---------------------------------------------------------------------------
# (g) Exact layer-depth & TT11 §2.1 gate-size simulator (calibrated to CircuitSim!)
# ---------------------------------------------------------------------------

def pa_cost(k: int) -> tuple[int, int]:
    """Exact (depth, size) of PA_k (PROOF.md Lemma 2.2(2))."""
    if k == 0:
        return (0, 0)
    if k == 1:
        return (1, 2)
    return (3, 3 * (k + 1))


def cp_cost() -> tuple[int, int]:
    """Exact (depth, size) of CP(theta) (PROOF.md Lemma 2.2(1)): depth 4, size 7."""
    return (4, 7)


def phase_prep_cost(d: int, R: int) -> tuple[int, int]:
    """Exact (depth, size) of PhasePrep(d, R) (PROOF.md Lemma 2.2(3))."""
    assert d >= 1 and R >= 1
    d1 = 1  # H on a_{r,0} in parallel with optional input fan-out FO_{R-1}
    s1 = R + (d * R if R >= 2 else 0)
    d2 = 1 if d >= 2 else 0
    s2 = R * d if d >= 2 else 0
    cp_d, cp_s = cp_cost()
    d3 = cp_d
    s3 = R * d * cp_s
    d4 = 1 if (d >= 2 or R >= 2) else 0
    s4 = (R * d if d >= 2 else 0) + (d * R if R >= 2 else 0)
    depth = d1 + d2 + d3 + d4
    size = s1 + s2 + s3 + s4
    assert depth <= 7 and size <= 11 * R * d + R
    return (depth, size)


def or_lemma2_cost(m: int, clean: bool = True) -> tuple[int, int]:
    """Exact (depth, size) of clean exponential-size OR_m (PROOF.md Lemma 2.3 Step A)."""
    if m == 1:
        return (1, 2) if clean else (0, 0)
    # Layer 1: m fanouts of size 2^{m-1} + H on T_0
    s1 = m * (1 << (m - 1)) + 1
    d1 = 1
    # Layers 2..4: PA_{|a|} for |a|>=2 (depth 3) in parallel with FO_{2^m-2} on T (depth 1)
    s2 = sum(pa_cost(a.bit_count())[1] for a in range(1 << m) if a.bit_count() >= 2) + ((1 << m) - 1)
    d2 = 3
    # Layers 5..8: (2^m - 1) parallel CP gates
    cp_d, cp_s = cp_cost()
    s3 = ((1 << m) - 1) * cp_s
    d3 = cp_d
    # Layers 9..10: FO_{2^m-2} on T + H on T_0
    s4 = ((1 << m) - 1) + 1
    d4 = 2
    d_fwd = d1 + d2 + d3 + d4
    s_fwd = s1 + s2 + s3 + s4
    assert d_fwd == 10
    if not clean:
        return (d_fwd, s_fwd)
    depth = 2 * d_fwd + 1
    size = 2 * s_fwd + 2
    assert depth <= 21 and size <= (4 * m + 24) * (1 << m) + 2
    return (depth, size)


def or_thm1_cost(d: int, clean: bool = True) -> tuple[int, int]:
    """Exact (depth, size) of clean OR_d (PROOF.md Lemma 2.3 Step B)."""
    if d == 1:
        return (1, 2)
    m = ceil_log2(d + 1)
    d_pp, s_pp = phase_prep_cost(d, m)
    d_red = d_pp + 1  # + H^{otimes m}
    s_red = s_pp + m
    d_or, s_or = or_lemma2_cost(m, clean=True)
    if not clean:
        return (d_red + d_or, s_red + s_or)
    depth = 2 * d_red + d_or
    size = 2 * s_red + s_or
    assert depth <= 37 and size <= 30 * d * m + 52 * d + 2
    return (depth, size)


def and_cost(d: int, use_thm1: bool = True) -> tuple[int, int]:
    if d == 1:
        return (1, 2)
    d_or, s_or = or_thm1_cost(d, True) if use_thm1 else or_lemma2_cost(d, True)
    depth = d_or + 2
    size = s_or + 2 * d + 1
    if use_thm1:
        m = ceil_log2(d + 1)
        assert depth <= 39 and size <= 30 * d * m + 54 * d + 3
    return (depth, size)


def nor_cost(d: int, use_thm1: bool = True) -> tuple[int, int]:
    d_or, s_or = or_thm1_cost(d, True) if use_thm1 else or_lemma2_cost(d, True)
    depth = d_or + 1
    size = s_or + 1
    if use_thm1:
        m = ceil_log2(d + 1)
        assert depth <= 38 and size <= 30 * d * m + 52 * d + 3
    return (depth, size)


def co_lemma4_cost(B: int, clean: bool = True) -> tuple[int, int]:
    """Exact (depth, size) of clean coherent CO_B (PROOF.md Lemma 2.5)."""
    if B == 1:
        return (1, 2)
    m = ceil_log2(B + 1)
    num_r = (1 << m) - 1
    # Step 1: PhasePrep(B, 2^m - 1)
    d1, s1 = phase_prep_cost(B, num_r)
    # Step 2: coherent basis rotations H Z(-theta)
    d2 = 2
    s2 = 2 * num_r
    # Step 3: fan-out R into S_k^y
    d3 = 1
    s3 = sum((1 << k) * (1 << (m - k)) for k in range(m))
    # Step 4: CNOT into T_0 + parallel X-wrapped AND_{k+1} into T_{k,y}
    d4_and_max = 0
    s4 = 2  # CNOT S_0^eps -> T_0
    for k in range(1, m):
        dk, sk = and_cost(k + 1, use_thm1=True)
        d4_and_max = max(d4_and_max, dk)
        s4 += (1 << k) * (2 * k + sk)
    d4 = 2 + d4_and_max
    # Step 5: CNOT T_0 -> o_0 + parallel PA_{2^k}
    d5 = max(pa_cost(1 << k)[0] for k in range(1, m))
    s5 = 2 + sum(pa_cost(1 << k)[1] for k in range(1, m))
    d_fwd = d1 + d2 + d3 + d4 + d5
    s_fwd = s1 + s2 + s3 + s4 + s5
    if not clean:
        return (d_fwd, s_fwd)
    depth = 2 * d_fwd + 1
    size = 2 * s_fwd + 2 * m
    bound = 44 * B * B + 120 * B * m * ceil_log2(m + 1) + 228 * B * m + 40 * B + 4
    assert depth <= 109, f"CO_{B} depth {depth} > 109"
    assert size <= bound, f"CO_{B} size {size} > {bound}"
    return (depth, size)


def cmp_ge_const_cost(c: int) -> tuple[int, int]:
    """Worst-case exact (depth, size) of clean GE_{c, C} (PROOF.md Lemma 2.4(1))."""
    assert c >= 1
    # Worst case |I_C| = c: fan-out j_u to <= c-1 copies, compute E_r via X + AND_{c-r} + X, PA_c, reverse, + X
    d_fan = 1 if c >= 2 else 0
    s_fan = c * c if c >= 2 else 0
    d_and_max = 0
    s_and = 0
    for r in range(c):
        w = c - r
        dw, sw = and_cost(w, use_thm1=True)
        d_and_max = max(d_and_max, dw)
        s_and += 2 * w + sw
    d_fwd = d_fan + 2 + d_and_max
    s_fwd = s_fan + s_and
    d_pa, s_pa = pa_cost(c)
    depth = 2 * d_fwd + d_pa + 1
    size = 2 * s_fwd + s_pa + 1
    bound = 60 * c * c * ceil_log2(c + 1) + 114 * c * c + 9 * c + 4
    assert depth <= 88, f"GE_{c} depth {depth} > 88"
    assert size <= bound, f"GE_{c} size {size} > {bound}"
    return (depth, size)


def cmp_const_cost(c: int, p: int) -> tuple[int, int]:
    """Exact (depth, size) of clean S_good (PROOF.md Lemma 2.4(2))."""
    M = 1 << c
    if p == M:
        return (1, 1)
    terms = [(c - r) + 1 for r in range(c - 1, -1, -1) if (p >> r) & 1]
    nt = len(terms)
    d_fan = 1 if nt > 1 else 0
    s_fan = (c + 1) * nt if nt > 1 else 0
    d_and_max = 0
    s_and = 0
    for w in terms:
        dw, sw = and_cost(w, use_thm1=True)
        d_and_max = max(d_and_max, dw)
        s_and += 2 * w + sw
    depth = 2 * (d_fan + 2 + d_and_max) + 1
    size = 2 * (s_fan + s_and) + nt
    assert depth <= 85, f"S_good({c},{p}) depth {depth} > 85"
    return (depth, size)


def up_cost(p: int) -> tuple[int, int]:
    """Exact (depth, size) of 1-step exact Grover U_p (PROOF.md Lemma 3.2)."""
    c = ceil_log2(p)
    d_A, s_A = (1, c + 1)
    d_sg, s_sg = cmp_const_cost(c, p)
    d_or, s_or = or_thm1_cost(c + 1, True)
    d_s0, s_s0 = (2 * d_or + 1, 2 * s_or + 1)
    depth = 3 * d_A + d_sg + d_s0 + 1
    size = 3 * s_A + s_sg + s_s0 + 1
    assert depth <= 164, f"U_{p} depth {depth} > 164"
    return (depth, size)


def cla_2num_mod_add_cost(w: int) -> tuple[int, int]:
    """Exact (depth, size) of clean 2-number modular adder (PROOF.md Lemma 4.1)."""
    assert w >= 1
    if w == 1:
        return (5, 10)
    # Step 1: fanout A_i, B_i (depth 1, size 4w) + parallel AND_2 & 2 CNOTs + un-fanout
    d_a2, s_a2 = and_cost(2, use_thm1=True)
    d1 = 1 + d_a2 + 1
    s1 = 8 * w + w * (s_a2 + 4)
    # Step 2: fanout g_a (w-1-a copies) & p_b (at most w^2 copies + 1 for Step 3)
    d2_fan = 1
    s2_fan = sum(max(0, w - 1 - a) + 1 for a in range(w - 1)) + sum((b * (w - 1 - b) + 2) for b in range(1, w - 1))
    d2_and = 0
    s2_and = 0
    d2_or = 0
    s2_or = 0
    for i in range(w - 1):
        for a in range(i + 1):
            dw, sw = and_cost(i - a + 1, use_thm1=True)
            d2_and = max(d2_and, dw)
            s2_and += sw
        do, so = or_thm1_cost(i + 1, True)
        d2_or = max(d2_or, do)
        s2_or += so
    d2 = d2_fan + d2_and + d2_or
    s2 = s2_fan + s2_and + s2_or
    # Step 3: y_i = p_i XOR delta_{i-1}
    d3 = 2
    s3 = 4 * w
    d_fwd = d1 + d2 + d3
    s_fwd = s1 + s2 + s3
    depth = 2 * d_fwd + 1
    size = 2 * s_fwd + 2 * w
    assert depth <= 241, f"CLA2({w}) depth {depth} > 241"
    return (depth, size)


def co_block_cla_cost(W: int, k: int) -> tuple[int, int]:
    """Exact (depth, size) of self-contained CO-based block CLA adder (PROOF.md Lemma 4.2)."""
    s = max(2, k.bit_length())
    base = 1 << s
    T = (W + s - 1) // s
    # Step 1: unary repeat (1) + CO_{k*(2^s-1)} (<=109) + un-repeat (1)
    co_in_1 = k * (base - 1)
    d_co1, s_co1 = co_lemma4_cost(co_in_1, clean=True)
    d1 = 1 + d_co1 + 1
    s1 = T * (2 * k * sum(1 << u for u in range(1, s)) + s_co1)
    # Step 2: r_t = b_t + q0_{t-1} via unary repeat + CO_{2*(2^s-1)} + un-repeat
    co_in_2 = 2 * (base - 1)
    d_co2, s_co2 = co_lemma4_cost(co_in_2, clean=True)
    d2 = 1 + d_co2 + 1
    s2 = T * (4 * sum(1 << u for u in range(1, s)) + s_co2)
    # Step 3: P_t = (not r_{t,s}) AND AND_s(r_{t,0..s-1}) = X + AND_{s+1} + X
    d_p, s_p = and_cost(s + 1, use_thm1=True)
    d3 = 2 + d_p
    s3 = T * (2 + s_p)
    # Step 4: parallel prefix delta_t = OR_{i=0..t}(G_i AND AND_{j=i+1..t} P_j)
    # Fanout G_i to (T - i) copies and P_j to j*(T - j) copies (<= T^2)
    s4_fan = sum((T - i) for i in range(T)) + sum(j * (T - j) + 1 for j in range(1, T))
    d4_and = 0
    s4_and = 0
    d4_or = 0
    s4_or = 0
    for t in range(T):
        for i in range(t + 1):
            dw, sw = and_cost(t - i + 1, use_thm1=True)
            d4_and = max(d4_and, dw)
            s4_and += sw
        do, so = or_thm1_cost(t + 1, True)
        d4_or = max(d4_or, do)
        s4_or += so
    d4 = 1 + d4_and + d4_or
    s4 = s4_fan + s4_and + s4_or
    # Step 5: v_t and c_final in parallel via unary repeat + CO_{2^s} + un-repeat
    d_co5, s_co5 = co_lemma4_cost(base, clean=True)
    d5 = 1 + d_co5 + 1
    s5 = (T + 1) * (2 * sum(1 << u for u in range(1, s)) + s_co5)
    d_fwd = d1 + d2 + d3 + d4 + d5
    s_fwd = s1 + s2 + s3 + s4 + s5
    out_bits = (T + 1) * s
    depth = 2 * d_fwd + 1
    size = 2 * s_fwd + 2 * out_bits
    assert depth <= 903, f"BlockCLA({W},{k}) depth {depth} > 903"
    return (depth, size)


def full_co_and_th_cost(exp: int) -> tuple[int, int, int, int, int, int]:
    """Exact (D_CO, S_CO, D_TH, S_TH, L, p_max) matching PROOF.md §5.2–5.3 1-to-1 at n = 2^exp."""
    n = 1 << exp
    assert n >= 64
    B1 = exp
    B2 = exp
    r1 = (n + B1 - 1) // B1
    b1 = B1.bit_length()
    r2 = (r1 + B2 - 1) // B2
    b2 = B2.bit_length()
    M = b1 * r2 * b2

    ps = select_primes_gt(n)
    L = len(ps)
    M_crt = 1
    for p in ps:
        M_crt *= p
    W = M_crt.bit_length()
    W_S = ceil_log2(L * M_crt)
    m_out = ceil_log2(n + 1)
    K = sum(p * ceil_log2(p) for p in ps)

    # Step 1: r1 parallel clean CO_{B1}
    d1, s1_one = co_lemma4_cost(B1, clean=True)
    s1 = r1 * s1_one

    # Step 1.5: b1 * r2 parallel clean CO_{B2}
    d15, s15_one = co_lemma4_cost(B2, clean=True)
    s15 = b1 * r2 * s15_one

    # Step 2: CRT residues via U_p, parallel double fanout, CP+Z, un-fanout, U_p^dag, NOR, reverse
    cp_d, cp_s = cp_cost()
    d2_up_max = 0
    d2_nor_max = 0
    s2 = 4 * M * (K + 1)  # z_q fanout + un-fanout forward & reverse
    for p in ps:
        c = ceil_log2(p)
        du, su = up_cost(p)
        dn, sn = nor_cost(c + 1, use_thm1=True)
        d2_up_max = max(d2_up_max, du)
        d2_nor_max = max(d2_nor_max, dn)
        per_s = 4 * su + 4 * c * (M + 1) + 2 * M * c * cp_s + 2 * c + sn
        s2 += p * per_s
    d2 = 2 * (d2_up_max + 1 + cp_d + 1 + d2_up_max) + d2_nor_max
    assert d2 <= 706, f"Step 2 depth {d2} > 706"

    # Step 3a: a_ell = XOR_s b_{ell,s} C_{ell,s}
    d3a = 1 + 3 + 1
    s3a = 2 * sum(p * (W + 1) for p in ps) + L * W * pa_cost(ps[-1])[1]

    # Step 3b: column CO_L + self-contained block CLA (Lemma 4.2)
    Lp = ceil_log2(L + 1)
    d3b_co, s3b_co_one = co_lemma4_cost(L, clean=True)
    d3b_cla, s3b_cla = co_block_cla_cost(W + Lp - 1, Lp)
    d3b = d3b_co + d3b_cla
    s3b = W * s3b_co_one + s3b_cla
    assert d3b <= 1012, f"Step 3b depth {d3b} > 1012"

    # Step 3c: L+1 parallel GE_{W_S, q*M_CRT} + h_q + D + Lemma 4.1 (S + D) mod 2^{W_S}
    d3c_ge, s3c_ge_one = cmp_ge_const_cost(W_S)
    d_and2, s_and2 = and_cost(2, use_thm1=True)
    d3c_h = 1 + (2 + d_and2) + 1
    s3c_h = 2 * (L + 1) * 2 + L * (2 + s_and2)
    d3c_D = 1 + 3 + 1
    s3c_D = 2 * L * (W_S + 1) + W_S * pa_cost(L)[1]
    d3c_add, s3c_add = cla_2num_mod_add_cost(W_S)
    d3c = (1 + d3c_ge + 1) + d3c_h + d3c_D + d3c_add
    s3c = 2 * W_S * (L + 1) + (L + 1) * s3c_ge_one + s3c_h + s3c_D + s3c_add
    assert d3c <= 379, f"Step 3c depth {d3c} > 379"

    d_fwd = d1 + d15 + d2 + d3a + d3b + d3c
    s_fwd = s1 + s15 + s2 + s3a + s3b + s3c
    assert d_fwd <= 2320, f"Forward depth {d_fwd} > 2320"

    # Step 3d + Step 4 (full reverse uncompute):
    D_CO = 2 * d_fwd + 1
    S_CO = 2 * s_fwd + 2 * m_out
    d_th_cmp, s_th_cmp = cmp_ge_const_cost(m_out)
    D_TH = 2 * d_fwd + d_th_cmp
    S_TH = 2 * s_fwd + s_th_cmp
    assert D_CO <= 4641 and D_TH <= 4728
    return (D_CO, S_CO, D_TH, S_TH, L, ps[-1])


def verify_part_g(F, gens, gates):
    print("[g] Cross-calibrating PROOF.md depth/size formulas against gate-level CircuitSim...")
    for k in (2, 3):
        sim = CircuitSim(F, basis_sv(F, {}))
        apply_pa(sim, gates, list(range(k)), k)
        d, s = pa_cost(k)
        assert (sim.max_depth(), sim.size) == (d, s), f"PA_{k}: {(sim.max_depth(), sim.size)} != {(d, s)}"
    sim = CircuitSim(F, basis_sv(F, {}))
    sim.cp_pi(0, 1, sp.Rational(1, 2))
    assert (sim.max_depth(), sim.size) == cp_cost(), f"CP: {(sim.max_depth(), sim.size)} != {cp_cost()}"
    for k in (2, 3):
        sim = CircuitSim(F, basis_sv(F, {}))
        apply_or_lemma2_clean(sim, gates, list(range(k)), k, [k + 1])
        d_l2, s_l2 = or_lemma2_cost(k, True)
        assert sim.size == s_l2, f"OR_L2_{k} size: {sim.size} != {s_l2}"
        assert sim.max_depth() <= d_l2
    print("    PASS calibration: PA_{2,3}, CP (d=4, s=7), OR_L2_{2,3} exact size & depth bounds match CircuitSim!")

    print("    Exact PROOF.md §5.2–5.3 layer depth D(n) and size ratio S(n)/(n log2 n) for n = 2^e:")
    for e in (6, 10, 20, 40, 80, 100):
        D_CO, S_CO, D_TH, S_TH, L, pmax = full_co_and_th_cost(e)
        denom = (1 << e) * e
        r_th = sp.Rational(S_TH, denom)
        whole = r_th.p // r_th.q
        frac4 = ((r_th.p % r_th.q) * 10000) // r_th.q
        print(f"      e={e:3d} (n=2^{e:<3d}): D_CO={D_CO:4d} (<=4641), D_TH={D_TH:4d} (<=4728), L={L:2d}, pmax={pmax:3d}, S_TH/(n e)={whole}.{frac4:04d}")


def main():
    t0_ms = time.monotonic_ns() // 1_000_000
    F, gens, gates = build_field_240()
    t1_ms = time.monotonic_ns() // 1_000_000
    print(f"Initialized exact CyclotomicField(240) (deg={F.deg}) with SymPy-verified generators in {t1_ms - t0_ms}ms")
    verify_part_a(F, gens, gates)
    verify_part_b(F, gens, gates)
    verify_part_c(F, gens, gates)
    verify_part_d(F, gens, gates)
    verify_part_e()
    verify_part_f()
    verify_part_g(F, gens, gates)
    t2_ms = time.monotonic_ns() // 1_000_000
    print(f"Total elapsed: {t2_ms - t0_ms}ms")
    print("PASS")


if __name__ == "__main__":
    main()
