#!/usr/bin/env python3
"""Independent pure-stdlib exact verifier for targets/shpilka-2010-sum-rof-reconstruction/PROOF.md.

Zero floats, zero complex numbers, zero floating-point division (`ast.Div`), zero `ast.Pow`,
zero third-party packages. Uses exact modular arithmetic over F_p (p = 10^9 + 7), exact finite-field
arithmetic over GF(2^8) and GF(2^16) = F_2[z] / (z^16 + z^5 + z^3 + z^2 + 1) for characteristic-2
tests, and exact integer / Fraction arithmetic for Proposition 6.2 recurrence verification.

Verifies all components of Theorem 1.1 across 8 self-contained suites:
  Suite 0: AST Purity Self-Audit (pure stdlib, 0 float/complex, 0 ast.Div, 0 ast.Pow)
  Suite 1: Lemma 2.2 (Exact 3-variable ROP criterion M_a, M_b, M_c & non-ROP witnesses)
  Suite 2: Proposition 3.1 (Exact Line Lifting in char != 2 over F_p, char == 2 over GF(2^8),
           AND end-to-end F_2 Sigma^2-ROF black-box lifting triggering BOTH char-2 Case 3a &
           Case 3b + Telescopic Peeling over GF(2^16))
  Suite 3: Propositions 3.2 & 3.3 (Zero-Hypersurface Recovery + Telescopic Peeling on reducible
           and irreducible nonlinear subformulas)
  Suite 4: Lemma 4.2 & Proposition 6.1 (Shifted-rank-1 minors split Z^+ cup Z^x, Branch A x-split
           + Strassen division elimination over F_p, AND nested-division x-Branch A over GF(2^16)
           followed by Strassen elimination + Prop 6.1(2) projection back to pure F_2 {+,*} circuit)
  Suite 5: Lemma 5.1 & Theorem 5.2 (Combinatorial Completeness on 121 NO-MID-CHILD tree pairs
           plus explicit Case 2 giant-child exposure witness)
  Suite 6: Theorem 1.1 & Lemma 2.4 (Zippel sparse interpolation + end-to-end reconstruction of
           adversarial Sigma^2-ROF benchmarks)
  Suite 7: Proposition 6.2 (Exact integer & Fraction verification of the Bug-1 log conversion,
           Bug-2 weighted coeff-10 recurrence T_real(n,q) <= q * T_tilde(n), coeff-5 circuit size
           recurrence S(n), induction inequalities, and global union bound at C_1 = 2K + 4)
"""

import ast
from fractions import Fraction
from itertools import combinations
import random
import sys

P = 1000000007  # prime with P % 4 == 3


# =========================================================================
# Exact Modular Arithmetic over F_p (p = 10^9 + 7)
# =========================================================================
def inv(a):
    a %= P
    if a == 0:
        raise ZeroDivisionError("inverse of 0 mod P")
    return pow(a, P - 2, P)


def sqrt_mod(a):
    a %= P
    if a == 0:
        return 0
    if pow(a, (P - 1) // 2, P) != 1:
        return None
    r = pow(a, (P + 1) // 4, P)
    assert (r * r) % P == a
    return r


def rand_pt(n, rng):
    return [rng.randrange(2, P - 1) for _ in range(n)]


def rand_distinct_pair(rng):
    r0 = rng.randrange(2, P - 1)
    r1 = rng.randrange(2, P - 1)
    while r1 == r0:
        r1 = rng.randrange(2, P - 1)
    return r0, r1


# =========================================================================
# Exact Finite-Field Arithmetic over GF(2^8) = F_2[z]/(z^8 + z^4 + z^3 + z + 1)
# =========================================================================
GF256_MOD = 0x11B  # x^8 + x^4 + x^3 + x + 1 (AES irreducible polynomial)


def gf2_mul(a, b):
    res = 0
    for _ in range(8):
        if b & 1:
            res ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= (GF256_MOD & 0xFF)
        b >>= 1
    return res


def gf2_pow(a, e):
    res = 1
    base = a
    while e > 0:
        if e & 1:
            res = gf2_mul(res, base)
        base = gf2_mul(base, base)
        e >>= 1
    return res


def gf2_inv(a):
    if a == 0:
        raise ZeroDivisionError("inverse of 0 in GF(2^8)")
    return gf2_pow(a, 254)


def gf2_sqrt(a):
    # In GF(2^8), Frobenius inverse is a^(2^7) = a^128 (7 squarings)
    r = a
    for _ in range(7):
        r = gf2_mul(r, r)
    assert gf2_mul(r, r) == a
    return r


def gf2_solve_quad(v0, c0):
    """Solve s^2 + v0*s + c0 == 0 in GF(2^8) (exhaustive over 256 elements -> exact)."""
    return [s for s in range(256) if (gf2_mul(s, s) ^ gf2_mul(v0, s) ^ c0) == 0]


# =========================================================================
# Exact Finite-Field Arithmetic over GF(2^16) = F_2[z]/(z^16 + z^5 + z^3 + z^2 + 1)
# =========================================================================
GF16_DEG = 16
GF16_MOD = 0x1002D  # z^16 + z^5 + z^3 + z^2 + 1 (primitive & irreducible over F_2)


def gf16_mul(a, b):
    res = 0
    for _ in range(16):
        if b & 1:
            res ^= a
        hi = a & 0x8000
        a = (a << 1) & 0xFFFF
        if hi:
            a ^= (GF16_MOD & 0xFFFF)
        b >>= 1
    return res


def gf16_pow(a, e):
    res = 1
    base = a
    while e > 0:
        if e & 1:
            res = gf16_mul(res, base)
        base = gf16_mul(base, base)
        e >>= 1
    return res


def gf16_inv(a):
    if a == 0:
        raise ZeroDivisionError("inverse of 0 in GF(2^16)")
    r = gf16_pow(a, 65534)
    assert gf16_mul(a, r) == 1
    return r


def gf16_sqrt(a):
    """Exact Frobenius inverse x -> x^(2^15) in GF(2^16) via 15 field squarings."""
    r = a
    for _ in range(15):
        r = gf16_mul(r, r)
    assert gf16_mul(r, r) == a
    return r


def gf16_solve_artin_schreier(v0, c0):
    """Solve s^2 + v0*s + c0 = 0 in GF(2^16) in O(16^3) F_2 ops via linear algebra."""
    if v0 == 0:
        return [gf16_sqrt(c0)]
    # Substitute s = v0 * y -> y^2 + y = c0 / v0^2
    rhs = gf16_mul(c0, gf16_inv(gf16_mul(v0, v0)))
    # Columns of the 16x16 F_2 matrix L(e_j) = e_j^2 + e_j
    cols = []
    for j in range(16):
        ej = 1 << j
        cols.append(gf16_mul(ej, ej) ^ ej)
    # Build 16 rows [row_bits | rhs_bit]
    rows = []
    for i in range(16):
        r_mask = 0
        for j in range(16):
            if (cols[j] >> i) & 1:
                r_mask |= (1 << j)
        rhs_bit = (rhs >> i) & 1
        rows.append([r_mask, rhs_bit])
    # Gaussian elimination over F_2
    pivs = []
    cur = 0
    for col in range(16):
        piv = None
        for r in range(cur, 16):
            if (rows[r][0] >> col) & 1:
                piv = r
                break
        if piv is None:
            continue
        rows[cur], rows[piv] = rows[piv], rows[cur]
        for r in range(16):
            if r != cur and ((rows[r][0] >> col) & 1):
                rows[r][0] ^= rows[cur][0]
                rows[r][1] ^= rows[cur][1]
        pivs.append((cur, col))
        cur += 1
    for r in range(cur, 16):
        if rows[r][1] != 0:
            return []  # No solution in GF(2^16)
    y0 = 0
    for r, col in pivs:
        if rows[r][1]:
            y0 |= (1 << col)
    s0 = gf16_mul(v0, y0)
    s1 = s0 ^ v0
    assert (gf16_mul(s0, s0) ^ gf16_mul(v0, s0) ^ c0) == 0
    assert (gf16_mul(s1, s1) ^ gf16_mul(v0, s1) ^ c0) == 0
    return [s0, s1]


def gf16_poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            res[i + j] ^= gf16_mul(ai, bj)
    return res


def gf16_poly_eval(a, x):
    acc = 0
    for c in reversed(a):
        acc = gf16_mul(acc, x) ^ c
    return acc


def gf16_lagrange(xs, ys):
    k = len(xs)
    res = [0] * k
    for i in range(k):
        basis = [1]
        denom = 1
        xi = xs[i]
        for j in range(k):
            if i == j:
                continue
            xj = xs[j]
            denom = gf16_mul(denom, xi ^ xj)
            nxt = [0] * (len(basis) + 1)
            for idx, c in enumerate(basis):
                nxt[idx] ^= gf16_mul(c, xj)
                nxt[idx + 1] ^= c
            basis = nxt
        scale = gf16_mul(ys[i], gf16_inv(denom))
        for idx, c in enumerate(basis):
            res[idx] ^= gf16_mul(c, scale)
    return res


class CircuitGF16:
    """Arithmetic circuit over GF(2^16) (with optional div gates before Strassen)."""
    def __init__(self, n):
        self.n = n
        self.gates = []
        self._c0 = self.const(0)
        self._c1 = self.const(1)

    def const(self, c):
        c &= 0xFFFF
        if c == 0 and len(self.gates) > 0:
            return self._c0
        if c == 1 and len(self.gates) > 1:
            return self._c1
        gid = len(self.gates)
        self.gates.append(("const", c))
        return gid

    def var(self, i):
        gid = len(self.gates)
        self.gates.append(("var", i))
        return gid

    def add(self, a, b):
        if a == self._c0:
            return b
        if b == self._c0:
            return a
        if a == b:
            return self._c0
        ga, gb = self.gates[a], self.gates[b]
        if ga[0] == "const" and gb[0] == "const":
            return self.const(ga[1] ^ gb[1])
        gid = len(self.gates)
        self.gates.append(("+", a, b))
        return gid

    def sub(self, a, b):
        return self.add(a, b)  # char 2

    def mul(self, a, b):
        if a == self._c0 or b == self._c0:
            return self._c0
        if a == self._c1:
            return b
        if b == self._c1:
            return a
        ga, gb = self.gates[a], self.gates[b]
        if ga[0] == "const" and gb[0] == "const":
            return self.const(gf16_mul(ga[1], gb[1]))
        gid = len(self.gates)
        self.gates.append(("*", a, b))
        return gid

    def div(self, a, b):
        gid = len(self.gates)
        self.gates.append(("div", a, b))
        return gid

    def has_div(self):
        return any(g[0] == "div" for g in self.gates)

    def eval(self, pt, out_id):
        vals = [0] * len(self.gates)
        for gid, g in enumerate(self.gates):
            op = g[0]
            if op == "const":
                vals[gid] = g[1]
            elif op == "var":
                vals[gid] = pt[g[1]] & 0xFFFF
            elif op == "+":
                vals[gid] = vals[g[1]] ^ vals[g[2]]
            elif op == "*":
                vals[gid] = gf16_mul(vals[g[1]], vals[g[2]])
            elif op == "div":
                vals[gid] = gf16_mul(vals[g[1]], gf16_inv(vals[g[2]]))
            if gid == out_id:
                return vals[gid]
        return vals[out_id]


def strassen_eliminate_divisions_gf16(circ, out_id, deg, shift_pt):
    """Proposition 6.1(1): Exact Strassen division elimination over GF(2^16)."""
    n = circ.n
    df = CircuitGF16(n)
    y_ids = [df.add(df.var(i), df.const(shift_pt[i])) for i in range(n)]
    zero_id = df.const(0)
    hom = []
    val0 = []
    for gid, g in enumerate(circ.gates):
        op = g[0]
        if op == "const":
            c = g[1]
            h = [df.const(c)] + [zero_id] * deg
            v0 = c
        elif op == "var":
            i = g[1]
            c = shift_pt[i] & 0xFFFF
            h = [df.const(c)] + ([y_ids[i]] if deg >= 1 else []) + [zero_id] * max(0, deg - 1)
            v0 = c
        elif op == "+":
            ha, hb = hom[g[1]], hom[g[2]]
            h = [df.add(ha[k], hb[k]) for k in range(deg + 1)]
            v0 = val0[g[1]] ^ val0[g[2]]
        elif op == "*":
            ha, hb = hom[g[1]], hom[g[2]]
            h = []
            for k in range(deg + 1):
                acc = None
                for j in range(k + 1):
                    term = df.mul(ha[j], hb[k - j])
                    acc = term if acc is None else df.add(acc, term)
                h.append(acc)
            v0 = gf16_mul(val0[g[1]], val0[g[2]])
        elif op == "div":
            ha, hb = hom[g[1]], hom[g[2]]
            w0 = val0[g[2]]
            if w0 == 0:
                raise ZeroDivisionError("shift_pt hits denominator in GF(2^16)")
            inv_w0 = gf16_inv(w0)
            inv_w0_g = df.const(inv_w0)
            h = [df.mul(inv_w0_g, ha[0])]
            for k in range(1, deg + 1):
                acc = ha[k]
                for j in range(1, k + 1):
                    acc = df.add(acc, df.mul(hb[j], h[k - j]))
                h.append(df.mul(inv_w0_g, acc))
            v0 = gf16_mul(val0[g[1]], inv_w0)
        hom.append(h)
        val0.append(v0)
        if gid == out_id:
            break
    res = hom[out_id][0]
    for k in range(1, deg + 1):
        res = df.add(res, hom[out_id][k])
    assert not df.has_div()
    return df, res


class CircuitF2:
    """Pure division-free {+, *} arithmetic circuit over F_2 (constants strictly in {0, 1})."""
    def __init__(self, n):
        self.n = n
        self.gates = []
        self._c0 = self.const(0)
        self._c1 = self.const(1)

    def const(self, c):
        assert c in (0, 1), f"Non-F_2 constant {c}"
        gid = len(self.gates)
        self.gates.append(("const", c))
        return gid

    def var(self, i):
        gid = len(self.gates)
        self.gates.append(("var", i))
        return gid

    def add(self, a, b):
        if a == self._c0:
            return b
        if b == self._c0:
            return a
        if a == b:
            return self._c0
        gid = len(self.gates)
        self.gates.append(("+", a, b))
        return gid

    def mul(self, a, b):
        if a == self._c0 or b == self._c0:
            return self._c0
        if a == self._c1:
            return b
        if b == self._c1:
            return a
        gid = len(self.gates)
        self.gates.append(("*", a, b))
        return gid

    def eval_f2_all_boolean(self, out_ids):
        """Bit-sliced exact evaluation on ALL 2^n Boolean inputs in one pass."""
        n_pts = 1 << self.n
        all_ones = (1 << n_pts) - 1
        var_masks = [0] * self.n
        for mask in range(n_pts):
            for k in range(self.n):
                if (mask >> k) & 1:
                    var_masks[k] |= (1 << mask)
        vals = [0] * len(self.gates)
        for gid, g in enumerate(self.gates):
            op = g[0]
            if op == "const":
                vals[gid] = all_ones if g[1] else 0
            elif op == "var":
                vals[gid] = var_masks[g[1]]
            elif op == "+":
                vals[gid] = vals[g[1]] ^ vals[g[2]]
            elif op == "*":
                vals[gid] = vals[g[1]] & vals[g[2]]
        return [vals[oid] for oid in out_ids]

    def eval_in_gf16(self, pt_gf16, out_ids):
        """Evaluate this pure F_2 circuit inside GF(2^16) (tests formal identity in F_2[x]!)."""
        vals = [0] * len(self.gates)
        for gid, g in enumerate(self.gates):
            op = g[0]
            if op == "const":
                vals[gid] = g[1]
            elif op == "var":
                vals[gid] = pt_gf16[g[1]] & 0xFFFF
            elif op == "+":
                vals[gid] = vals[g[1]] ^ vals[g[2]]
            elif op == "*":
                vals[gid] = gf16_mul(vals[g[1]], vals[g[2]])
        return [vals[oid] for oid in out_ids]


def project_gf16_circuit_to_f2(df_circ, out_id):
    """Proposition 6.1(2): Project division-free GF(2^16) circuit to pure F_2 {+,*} circuit."""
    assert not df_circ.has_div()
    f2 = CircuitF2(df_circ.n)
    c0, c1 = f2._c0, f2._c1
    var_ids = [f2.var(i) for i in range(df_circ.n)]
    # Precompute reduction table: z^k mod (z^16 + z^5 + z^3 + z^2 + 1) for k = 0..30
    z_red = [0] * 31
    cur = 1
    for k in range(31):
        z_red[k] = cur
        hi = cur & 0x8000
        cur = (cur << 1) & 0xFFFF
        if hi:
            cur ^= (GF16_MOD & 0xFFFF)

    coords = []
    for gid, g in enumerate(df_circ.gates):
        op = g[0]
        if op == "const":
            c = g[1]
            vec = [c1 if ((c >> k) & 1) else c0 for k in range(16)]
        elif op == "var":
            vec = [var_ids[g[1]]] + [c0] * 15
        elif op == "+":
            va, vb = coords[g[1]], coords[g[2]]
            vec = [f2.add(va[k], vb[k]) for k in range(16)]
        elif op == "*":
            va, vb = coords[g[1]], coords[g[2]]
            # Raw polynomial product of degree <= 30, then reduce mod E(z)
            prod = [c0] * 31
            for i in range(16):
                if va[i] == c0:
                    continue
                for j in range(16):
                    if vb[j] == c0:
                        continue
                    prod[i + j] = f2.add(prod[i + j], f2.mul(va[i], vb[j]))
            vec = [c0] * 16
            for d in range(31):
                if prod[d] == c0:
                    continue
                mask = z_red[d]
                for k in range(16):
                    if (mask >> k) & 1:
                        vec[k] = f2.add(vec[k], prod[d])
        else:
            raise ValueError(f"Unexpected gate {op} in division-free circuit")
        coords.append(vec)
        if gid == out_id:
            break
    return f2, coords[out_id]


# =========================================================================
# Arithmetic Circuit + Strassen (1973) Division Elimination
# =========================================================================
class Circuit:
    def __init__(self, n):
        self.n = n
        self.gates = []

    def const(self, c):
        gid = len(self.gates)
        self.gates.append(("const", c % P))
        return gid

    def var(self, i):
        gid = len(self.gates)
        self.gates.append(("var", i))
        return gid

    def add(self, a, b):
        gid = len(self.gates)
        self.gates.append(("+", a, b))
        return gid

    def sub(self, a, b):
        gid = len(self.gates)
        self.gates.append(("-", a, b))
        return gid

    def mul(self, a, b):
        gid = len(self.gates)
        self.gates.append(("*", a, b))
        return gid

    def div(self, a, b):
        gid = len(self.gates)
        self.gates.append(("div", a, b))
        return gid

    def has_div(self):
        return any(g[0] == "div" for g in self.gates)

    def eval(self, pt, out_id):
        vals = [0] * len(self.gates)
        for gid, g in enumerate(self.gates):
            op = g[0]
            if op == "const":
                vals[gid] = g[1]
            elif op == "var":
                vals[gid] = pt[g[1]] % P
            elif op == "+":
                vals[gid] = (vals[g[1]] + vals[g[2]]) % P
            elif op == "-":
                vals[gid] = (vals[g[1]] - vals[g[2]]) % P
            elif op == "*":
                vals[gid] = (vals[g[1]] * vals[g[2]]) % P
            elif op == "div":
                vals[gid] = (vals[g[1]] * inv(vals[g[2]])) % P
            if gid == out_id:
                return vals[gid]
        return vals[out_id]


def strassen_eliminate_divisions(circ, out_id, deg, shift_pt):
    n = circ.n
    df = Circuit(n)
    y_ids = [df.sub(df.var(i), df.const(shift_pt[i])) for i in range(n)]
    zero_id = df.const(0)
    hom = []
    val0 = []
    for gid, g in enumerate(circ.gates):
        op = g[0]
        if op == "const":
            c = g[1]
            h = [df.const(c)] + [zero_id] * deg
            v0 = c
        elif op == "var":
            i = g[1]
            c = shift_pt[i] % P
            h = [df.const(c)] + ([y_ids[i]] if deg >= 1 else []) + [zero_id] * max(0, deg - 1)
            v0 = c
        elif op == "+":
            ha, hb = hom[g[1]], hom[g[2]]
            h = [df.add(ha[k], hb[k]) for k in range(deg + 1)]
            v0 = (val0[g[1]] + val0[g[2]]) % P
        elif op == "-":
            ha, hb = hom[g[1]], hom[g[2]]
            h = [df.sub(ha[k], hb[k]) for k in range(deg + 1)]
            v0 = (val0[g[1]] - val0[g[2]]) % P
        elif op == "*":
            ha, hb = hom[g[1]], hom[g[2]]
            h = []
            for k in range(deg + 1):
                acc = None
                for j in range(k + 1):
                    term = df.mul(ha[j], hb[k - j])
                    acc = term if acc is None else df.add(acc, term)
                h.append(acc)
            v0 = (val0[g[1]] * val0[g[2]]) % P
        elif op == "div":
            ha, hb = hom[g[1]], hom[g[2]]
            w0 = val0[g[2]]
            if w0 == 0:
                raise ZeroDivisionError("shift_pt hits denominator")
            inv_w0 = inv(w0)
            inv_w0_g = df.const(inv_w0)
            h = [df.mul(inv_w0_g, ha[0])]
            for k in range(1, deg + 1):
                acc = ha[k]
                for j in range(1, k + 1):
                    acc = df.sub(acc, df.mul(hb[j], h[k - j]))
                h.append(df.mul(inv_w0_g, acc))
            v0 = (val0[g[1]] * inv_w0) % P
        hom.append(h)
        val0.append(v0)
        if gid == out_id:
            break
    res = hom[out_id][0]
    for k in range(1, deg + 1):
        res = df.add(res, hom[out_id][k])
    assert not df.has_div()
    return df, res


# =========================================================================
# ROF AST & BlackBox Helpers
# =========================================================================
def eval_rof(node, pt):
    kind = node[0]
    if kind == "const":
        return node[1] % P
    if kind == "var":
        _, i, a, b = node
        return (a * pt[i] + b) % P
    if kind == "+":
        _, c, ch = node
        s = c % P
        for u in ch:
            s = (s + eval_rof(u, pt)) % P
        return s
    if kind == "*":
        _, lam, c, ch = node
        p = lam % P
        for u in ch:
            p = (p * eval_rof(u, pt)) % P
        return (p + c) % P
    raise ValueError(kind)


def emit_rof(circ, node):
    kind = node[0]
    if kind == "const":
        return circ.const(node[1])
    if kind == "var":
        _, i, a, b = node
        g = circ.var(i)
        if a % P != 1:
            g = circ.mul(circ.const(a), g)
        if b % P != 0:
            g = circ.add(g, circ.const(b))
        return g
    if kind == "+":
        _, c, ch = node
        acc = circ.const(c)
        for u in ch:
            acc = circ.add(acc, emit_rof(circ, u))
        return acc
    if kind == "*":
        _, lam, c, ch = node
        acc = circ.const(lam)
        for u in ch:
            acc = circ.mul(acc, emit_rof(circ, u))
        if c % P != 0:
            acc = circ.add(acc, circ.const(c))
        return acc
    raise ValueError(kind)


def vars_of_rof(node):
    if node[0] == "const":
        return set()
    if node[0] == "var":
        return {node[1]}
    res = set()
    for u in node[-1]:
        res |= vars_of_rof(u)
    return res


def top_factors_rof(node):
    if node[0] == "*" and node[2] % P == 0:
        out = []
        for u in node[3]:
            out.extend(top_factors_rof(u))
        return out
    return [node]


class BlackBox:
    def __init__(self, n, fn, rng=None):
        self.n = n
        self.fn = fn
        self._rng = rng if rng is not None else random.Random(99991)

    def eval(self, pt):
        return self.fn(pt) % P

    def d1(self, i, pt, r0=None, r1=None, rng=None):
        if r0 is None or r1 is None:
            r0, r1 = rand_distinct_pair(rng if rng is not None else self._rng)
        p0 = list(pt); p0[i] = r0
        p1 = list(pt); p1[i] = r1
        return ((self.fn(p1) - self.fn(p0)) * inv(r1 - r0)) % P

    def d2(self, i, j, pt, r0=None, r1=None, s0=None, s1=None, rng=None):
        if i == j:
            return 0
        src = rng if rng is not None else self._rng
        if r0 is None or r1 is None:
            r0, r1 = rand_distinct_pair(src)
        if s0 is None or s1 is None:
            s0, s1 = rand_distinct_pair(src)
        p00 = list(pt); p00[i] = r0; p00[j] = s0
        p10 = list(pt); p10[i] = r1; p10[j] = s0
        p01 = list(pt); p01[i] = r0; p01[j] = s1
        p11 = list(pt); p11[i] = r1; p11[j] = s1
        num = (self.fn(p11) - self.fn(p10) - self.fn(p01) + self.fn(p00)) % P
        return (num * inv((r1 - r0) * (s1 - s0))) % P


# =========================================================================
# 3-Variable ROP Criterion, Univariate Polynomials, Line Lifting
# =========================================================================
def get_3var_coeffs_fixed_grid(bb, base_pt, a, b, c, ga, gb, gc):
    ra0, ra1 = ga
    rb0, rb1 = gb
    rc0, rc1 = gc
    vals = {}
    pt = list(base_pt)
    for ia, va in enumerate((ra0, ra1)):
        pt[a] = va
        for ib, vb in enumerate((rb0, rb1)):
            pt[b] = vb
            for ic, vc in enumerate((rc0, rc1)):
                pt[c] = vc
                vals[(ia, ib, ic)] = bb.eval(pt)

    def solve_1d(v0, v1, r0, r1):
        u1 = ((v1 - v0) * inv(r1 - r0)) % P
        u0 = (v0 - u1 * r0) % P
        return u0, u1

    t1 = {}
    for ia in (0, 1):
        for ib in (0, 1):
            t1[(ia, ib, 0)], t1[(ia, ib, 1)] = solve_1d(vals[(ia, ib, 0)], vals[(ia, ib, 1)], rc0, rc1)
    t2 = {}
    for ia in (0, 1):
        for jc in (0, 1):
            t2[(ia, 0, jc)], t2[(ia, 1, jc)] = solve_1d(t1[(ia, 0, jc)], t1[(ia, 1, jc)], rb0, rb1)
    t3 = {}
    for jb in (0, 1):
        for jc in (0, 1):
            t3[(0, jb, jc)], t3[(1, jb, jc)] = solve_1d(t2[(0, jb, jc)], t2[(1, jb, jc)], ra0, ra1)
    return (
        t3[(0, 0, 0)], t3[(1, 0, 0)], t3[(0, 1, 0)], t3[(0, 0, 1)],
        t3[(1, 1, 0)], t3[(1, 0, 1)], t3[(0, 1, 1)], t3[(1, 1, 1)],
    )


def get_3var_coeffs_nondeg(bb, base_pt, a, b, c, rng):
    def pair():
        x = rng.randrange(2, P - 1)
        y = rng.randrange(2, P - 1)
        while y == x:
            y = rng.randrange(2, P - 1)
        return (x, y)
    return get_3var_coeffs_fixed_grid(bb, base_pt, a, b, c, pair(), pair(), pair())


def check_3var_rop(coeffs):
    c0, ca, cb, cc, cab, cac, cbc, cabc = coeffs
    def r1(u, v):
        return (
            (u[0] * v[1] - u[1] * v[0]) % P == 0
            and (u[0] * v[2] - u[2] * v[0]) % P == 0
            and (u[1] * v[2] - u[2] * v[1]) % P == 0
        )
    return (
        r1((cabc, cab, cac), (cbc, cb, cc))
        or r1((cabc, cab, cbc), (cac, ca, cc))
        or r1((cabc, cac, cbc), (cab, ca, cb))
    )


def poly_trim(a):
    while len(a) > 1 and a[-1] % P == 0:
        a.pop()
    return a


def poly_sub(a, b):
    m = max(len(a), len(b))
    return poly_trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % P for i in range(m)])


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            res[i + j] = (res[i + j] + ai * bj) % P
    return poly_trim(res)


def poly_eval(a, x):
    acc = 0
    for c in reversed(a):
        acc = (acc * x + c) % P
    return acc


_LAG_BASIS_CACHE = {}


def lagrange_interpolate(xs, ys):
    k = len(xs)
    key = tuple(xs)
    bases = _LAG_BASIS_CACHE.get(key)
    if bases is None:
        bases = []
        for i in range(k):
            basis = [1]
            denom = 1
            xi = xs[i]
            for j in range(k):
                if i == j:
                    continue
                xj = xs[j]
                denom = (denom * (xi - xj)) % P
                nxt = [0] * (len(basis) + 1)
                for idx, c in enumerate(basis):
                    nxt[idx] = (nxt[idx] - c * xj) % P
                    nxt[idx + 1] = (nxt[idx + 1] + c) % P
                basis = nxt
            idn = inv(denom)
            bases.append([(c * idn) % P for c in basis])
        _LAG_BASIS_CACHE[key] = bases
    res = [0] * k
    for yi, bi in zip(ys, bases):
        if yi == 0:
            continue
        for idx, c in enumerate(bi):
            res[idx] = (res[idx] + c * yi) % P
    return poly_trim(res)


def poly_sqrt_with_init(delta, s0):
    delta = poly_trim(list(delta))
    if len(delta) == 1:
        return [s0] if (s0 * s0) % P == delta[0] else None
    deg_d = len(delta) - 1
    if deg_d % 2 == 1:
        return None
    d = deg_d // 2
    if s0 == 0 or (s0 * s0) % P != delta[0]:
        return None
    inv2a0 = inv(2 * s0)
    a = [0] * (d + 1)
    a[0] = s0
    for k in range(1, d + 1):
        conv = 0
        for j in range(1, k):
            conv = (conv + a[j] * a[k - j]) % P
        dk = delta[k] if k < len(delta) else 0
        a[k] = ((dk - conv) * inv2a0) % P
    if poly_mul(a, a) != delta:
        return None
    return a


class LineLifter:
    def __init__(self, deg_y, get_uvw_at_y, y0):
        self.deg_y = deg_y
        self.get_uvw_at_y = get_uvw_at_y
        self.y0 = list(y0)
        self.u0, self.v0, self.w0 = get_uvw_at_y(self.y0)
        self.branches = []
        if self.u0 == 0:
            if self.v0 != 0:
                self.branches = [("linear", 0)]
        else:
            disc0 = (self.v0 * self.v0 - 4 * self.u0 * self.w0) % P
            if disc0 == 0:
                self.branches = [("double", 0)]
            else:
                s0 = sqrt_mod(disc0)
                if s0 is not None:
                    self.branches = [("sqrt", s0), ("sqrt", (-s0) % P)]

    def eval_branch(self, branch, y1):
        kind, s0 = branch
        if kind == "linear":
            u1, v1, w1 = self.get_uvw_at_y(y1)
            return None if v1 == 0 else ((-w1) * inv(v1)) % P
        if kind == "double":
            u1, v1, w1 = self.get_uvw_at_y(y1)
            return None if u1 == 0 else ((-v1) * inv(2 * u1)) % P
        m = 2 * self.deg_y + 1
        ts = list(range(m))
        us, vs, ws = [], [], []
        for t in ts:
            yt = [((1 - t) * a + t * b) % P for a, b in zip(self.y0, y1)]
            u, v, w = self.get_uvw_at_y(yt)
            us.append(u); vs.append(v); ws.append(w)
        u_poly = lagrange_interpolate(ts, us)
        v_poly = lagrange_interpolate(ts, vs)
        w_poly = lagrange_interpolate(ts, ws)
        delta = poly_sub(poly_mul(v_poly, v_poly), [(4 * c) % P for c in poly_mul(u_poly, w_poly)])
        s_poly = poly_sqrt_with_init(delta, s0)
        if s_poly is None:
            return None
        u1 = poly_eval(u_poly, 1)
        if u1 == 0:
            return None
        return (((-poly_eval(v_poly, 1) + poly_eval(s_poly, 1)) % P) * inv(2 * u1)) % P


def build_3var_minor_lifters(deg_y, get_lin8_at_y, y0, rng):
    lin0 = get_lin8_at_y(y0)
    z_test = rng.randrange(2, P - 1)

    def minor_quad(p, q, r, s):
        w = (p[0] * s[0] - q[0] * r[0]) % P
        v = (p[0] * s[1] + p[1] * s[0] - q[0] * r[1] - q[1] * r[0]) % P
        u = (p[1] * s[1] - q[1] * r[1]) % P
        return u, v, w

    def get_mat_rows(lin):
        c0, ca, cb, cc, cab, cac, cbc, cabc = lin
        return [
            ((cabc, cab, cac), (cbc, cb, cc)),
            ((cabc, cab, cbc), (cac, ca, cc)),
            ((cabc, cac, cbc), (cab, ca, cb)),
        ]

    lifters = []
    mats0 = get_mat_rows(lin0)
    for m_idx in range(3):
        r1_0, r2_0 = mats0[m_idx]
        chosen_mp = None
        for mp in ((0, 1), (0, 2), (1, 2)):
            u, v, w = minor_quad(r1_0[mp[0]], r1_0[mp[1]], r2_0[mp[0]], r2_0[mp[1]])
            if (u * z_test * z_test + v * z_test + w) % P != 0:
                chosen_mp = mp
                break
        if chosen_mp is None:
            continue
        def make_uvw(mi, mp):
            def fn(y_vec):
                r1, r2 = get_mat_rows(get_lin8_at_y(y_vec))[mi]
                return minor_quad(r1[mp[0]], r1[mp[1]], r2[mp[0]], r2[mp[1]])
            return fn
        lf = LineLifter(deg_y, make_uvw(m_idx, chosen_mp), y0)
        for br in lf.branches:
            lifters.append((lf, br))
    return lifters


# =========================================================================
# Single-ROF Reconstruction, Linear Algebra, Zippel Sparse Interpolation
# =========================================================================
def verify_rof_bb(bb, rof, rng, trials=4):
    for _ in range(trials):
        pt = rand_pt(bb.n, rng)
        if bb.eval(pt) != eval_rof(rof, pt):
            return False
    return True


def reconstruct_single_rof(bb, var_list, rng, verify_trials=4):
    pts = [rand_pt(bb.n, rng) for _ in range(2)]
    active = [v for v in var_list if any(bb.d1(v, pt, rng=rng) != 0 for pt in pts)]
    if len(active) == 0:
        rof = ("const", bb.eval(pts[0]))
        return rof if verify_rof_bb(bb, rof, rng, verify_trials) else None
    if len(active) == 1:
        v = active[0]
        pt = list(pts[0])
        a = bb.d1(v, pt, rng=rng)
        b = (bb.eval(pt) - a * pt[v]) % P
        rof = ("var", v, a, b)
        return rof if verify_rof_bb(bb, rof, rng, verify_trials) else None
    if len(active) == 2:
        u, v = active
        pt = list(pts[0])
        ru0, ru1 = rand_distinct_pair(rng)
        rv0, rv1 = rand_distinct_pair(rng)
        q = list(pt)
        q[u] = ru0; q[v] = rv0; v00 = bb.eval(q)
        q[u] = ru1; q[v] = rv0; v10 = bb.eval(q)
        q[u] = ru0; q[v] = rv1; v01 = bb.eval(q)
        q[u] = ru1; q[v] = rv1; v11 = bb.eval(q)
        du_v0 = ((v10 - v00) * inv(ru1 - ru0)) % P
        du_v1 = ((v11 - v01) * inv(ru1 - ru0)) % P
        c0_v0 = (v00 - du_v0 * ru0) % P
        c0_v1 = (v01 - du_v1 * ru0) % P
        cuv = ((du_v1 - du_v0) * inv(rv1 - rv0)) % P
        cu = (du_v0 - cuv * rv0) % P
        cv = ((c0_v1 - c0_v0) * inv(rv1 - rv0)) % P
        c0 = (c0_v0 - cv * rv0) % P
        if cuv == 0:
            rof = ("+", c0, [("var", u, cu, 0), ("var", v, cv, 0)])
        else:
            ic = inv(cuv)
            rof = ("*", cuv, (c0 - cu * cv * ic) % P,
                   [("var", u, 1, (cv * ic) % P), ("var", v, 1, (cu * ic) % P)])
        return rof if verify_rof_bb(bb, rof, rng, verify_trials) else None

    base_chk = rand_pt(bb.n, rng)
    for _ in range(min(5, len(active))):
        a, b, c = rng.sample(active, 3)
        if not check_3var_rop(get_3var_coeffs_nondeg(bb, base_chk, a, b, c, rng)):
            return None

    adj = {v: set() for v in active}
    for i in range(len(active)):
        u = active[i]
        for j in range(i + 1, len(active)):
            v = active[j]
            if any(bb.d2(u, v, pt) != 0 for pt in pts):
                adj[u].add(v); adj[v].add(u)
    comps, seen = [], set()
    for v in active:
        if v not in seen:
            comp, st = [], [v]; seen.add(v)
            while st:
                x = st.pop(); comp.append(x)
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y); st.append(y)
            comps.append(comp)
    if len(comps) > 1:
        base = rand_pt(bb.n, rng)
        total_const = bb.eval(base)
        children = []
        for comp in comps:
            cset = set(comp)
            def make_sub(cs):
                def fn(pt):
                    q = list(base)
                    for x in cs:
                        q[x] = pt[x]
                    return bb.eval(q)
                return fn
            sub_rof = reconstruct_single_rof(BlackBox(bb.n, make_sub(cset)), comp, rng, verify_trials=2)
            if sub_rof is None:
                return None
            total_const = (total_const - eval_rof(sub_rof, base)) % P
            children.append(sub_rof)
        rof = ("+", total_const, children)
        return rof if verify_rof_bb(bb, rof, rng, verify_trials) else None

    pt1, pt2, pt3 = rand_pt(bb.n, rng), rand_pt(bb.n, rng), rand_pt(bb.n, rng)
    f1, f2, f3 = bb.eval(pt1), bb.eval(pt2), bb.eval(pt3)
    d1_1 = {v: bb.d1(v, pt1) for v in active}
    d1_2 = {v: bb.d1(v, pt2) for v in active}
    d1_3 = {v: bb.d1(v, pt3) for v in active}
    diff_adj = {v: set() for v in active}
    top_c = None
    for i in range(len(active)):
        u = active[i]
        for j in range(i + 1, len(active)):
            v = active[j]
            if v not in adj[u]:
                continue
            d2_1, d2_2, d2_3 = bb.d2(u, v, pt1), bb.d2(u, v, pt2), bb.d2(u, v, pt3)
            if d2_1 == 0 or d2_2 == 0 or d2_3 == 0:
                continue
            c1 = (f1 - d1_1[u] * d1_1[v] * inv(d2_1)) % P
            c2 = (f2 - d1_2[u] * d1_2[v] * inv(d2_2)) % P
            c3 = (f3 - d1_3[u] * d1_3[v] * inv(d2_3)) % P
            if c1 == c2 == c3:
                diff_adj[u].add(v); diff_adj[v].add(u)
                if top_c is None:
                    top_c = c1
    if top_c is None:
        return None
    factors, rem = [], set(active)
    while rem:
        st = [next(iter(rem))]
        rem.remove(st[0])
        comp = []
        while st:
            x = st.pop(); comp.append(x)
            nxt = [y for y in rem if y not in diff_adj[x]]
            for y in nxt:
                rem.remove(y); st.append(y)
        factors.append(comp)
    if len(factors) < 2:
        return None
    base = rand_pt(bb.n, rng)
    vbmc = (bb.eval(base) - top_c) % P
    if vbmc == 0:
        return None
    inv_vbmc = inv(vbmc)
    children = []
    for fac in factors:
        fset = set(fac)
        def make_fsub(fs):
            def fn(pt):
                q = list(base)
                for x in fs:
                    q[x] = pt[x]
                return ((bb.eval(q) - top_c) * inv_vbmc) % P
            return fn
        sub_rof = reconstruct_single_rof(BlackBox(bb.n, make_fsub(fset)), fac, rng, verify_trials=2)
        if sub_rof is None:
            return None
        children.append(sub_rof)
    rof = ("*", vbmc, top_c, children)
    return rof if verify_rof_bb(bb, rof, rng, verify_trials) else None


def solve_linear_system(rows, rhs):
    """Exact Gaussian elimination solving A x = b over F_p (square nonsingular)."""
    m = len(rows)
    aug = [list(rows[i]) + [rhs[i] % P] for i in range(m)]
    for c in range(m):
        piv = None
        for i in range(c, m):
            if aug[i][c] % P != 0:
                piv = i
                break
        if piv is None:
            return None
        aug[c], aug[piv] = aug[piv], aug[c]
        iv = inv(aug[c][c])
        for j in range(c, m + 1):
            aug[c][j] = (aug[c][j] * iv) % P
        for i in range(m):
            if i != c and aug[i][c] != 0:
                f = aug[i][c]
                for j in range(c, m + 1):
                    aug[i][j] = (aug[i][j] - f * aug[c][j]) % P
    return [aug[i][m] for i in range(m)]


def nullspace_basis(rows, ncols):
    mat = [list(r) for r in rows]
    m = len(mat)
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, m):
            if mat[i][c] % P != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        iv = inv(mat[r][c])
        for j in range(c, ncols):
            mat[r][j] = (mat[r][j] * iv) % P
        for i in range(m):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                for j in range(c, ncols):
                    mat[i][j] = (mat[i][j] - f * mat[r][j]) % P
        piv_cols.append((r, c))
        r += 1
        if r == m:
            break
    piv_set = {c for _, c in piv_cols}
    basis = []
    for fc in range(ncols):
        if fc not in piv_set:
            vec = [0] * ncols
            vec[fc] = 1
            for row_idx, pc in piv_cols:
                vec[pc] = (-mat[row_idx][fc]) % P
            basis.append(vec)
    return basis


def zippel_sparse_interpolate(bb, active, B, rng):
    """Lemma 2.4: Zippel multilinear sparse interpolation up to sparsity B."""
    n = bb.n
    anchor = rand_pt(n, rng)
    f0 = bb.eval(anchor)
    mons = {frozenset(): f0} if f0 != 0 else {}
    for k_idx, var_k in enumerate(active):
        if not mons:
            # Check if newly introduced var_k appears at random point
            q = list(anchor); q[var_k] = (anchor[var_k] + 1) % P
            val = bb.eval(q)
            if val != 0:
                mons = {frozenset(): 1}
            else:
                continue
        mlist = list(mons.keys())
        s = len(mlist)
        # Sample s random points on active[:k_idx]
        pts_u = []
        mat = []
        rhs0, rhs1 = [], []
        for _ in range(s):
            u = list(anchor)
            for v in active[:k_idx]:
                u[v] = rng.randrange(2, P - 1)
            pts_u.append(u)
            row = []
            for mon in mlist:
                prod = 1
                for v in mon:
                    prod = (prod * u[v]) % P
                row.append(prod)
            mat.append(row)
            u0 = list(u); u0[var_k] = 0
            u1 = list(u); u1[var_k] = 1
            v0 = bb.eval(u0)
            v1 = bb.eval(u1)
            rhs0.append(v0)
            rhs1.append((v1 - v0) % P)
        a_sol = solve_linear_system(mat, rhs0)
        b_sol = solve_linear_system(mat, rhs1)
        if a_sol is None or b_sol is None:
            return None
        nxt_mons = {}
        for mon, ca, cb in zip(mlist, a_sol, b_sol):
            if ca != 0:
                nxt_mons[mon] = ca
            if cb != 0:
                nxt_mons[mon | frozenset([var_k])] = cb
        if len(nxt_mons) > B:
            return None
        mons = nxt_mons
    # PIT verify
    for _ in range(5):
        pt = rand_pt(n, rng)
        val = 0
        for mon, c in mons.items():
            prod = c
            for v in mon:
                prod = (prod * pt[v]) % P
            val = (val + prod) % P
        if val != bb.eval(pt):
            return None
    return mons


# =========================================================================
# Core Subroutines: Zero-Hypersurface Recovery & Telescopic Peeling
# =========================================================================
def find_nonrop_triple(bb, vars_subset, base_pt, rng):
    m = len(vars_subset)
    for i in range(m):
        for j in range(i + 1, m):
            for k in range(j + 1, m):
                a, b, c = vars_subset[i], vars_subset[j], vars_subset[k]
                if not check_3var_rop(get_3var_coeffs_nondeg(bb, base_pt, a, b, c, rng)):
                    return a, b, c
    return None


def find_root_of_rof(H, S, n, rng):
    h_vars = sorted(vars_of_rof(H))
    if not h_vars:
        return None
    x0 = h_vars[0]
    for _ in range(20):
        pt = rand_pt(n, rng)
        pt0 = list(pt); pt0[x0] = 0
        pt1 = list(pt); pt1[x0] = 1
        h0, h1 = eval_rof(H, pt0), eval_rof(H, pt1)
        slope = (h1 - h0) % P
        if slope != 0:
            alpha = {v: pt[v] for v in S}
            alpha[x0] = ((-h0) * inv(slope)) % P
            return alpha
    return None


def try_pencil_and_telescope(bb, active, H, S, rng):
    n = bb.n
    S_set = set(S)
    S_bar = [v for v in active if v not in S_set]
    if len(S) < 3:
        return None
    b0_full = rand_pt(n, rng)
    trip = find_nonrop_triple(bb, S, b0_full, rng)
    if trip is None:
        return None
    a, b, c = trip
    ga, gb, gc = rand_distinct_pair(rng), rand_distinct_pair(rng), rand_distinct_pair(rng)
    gamma_full = list(b0_full)
    H_bb = BlackBox(n, lambda pt: eval_rof(H, pt), rng=rng)
    vh = get_3var_coeffs_fixed_grid(H_bb, gamma_full, a, b, c, ga, gb, gc)

    def get_lin8_at_y(y_vec):
        pt = list(gamma_full)
        for idx, v in enumerate(S_bar):
            pt[v] = y_vec[idx]
        vf = get_3var_coeffs_fixed_grid(bb, pt, a, b, c, ga, gb, gc)
        return [(vf[t], (-vh[t]) % P) for t in range(8)]

    y0 = [b0_full[v] for v in S_bar]
    lifters = build_3var_minor_lifters(len(S_bar), get_lin8_at_y, y0, rng)
    for lf, br in lifters:
        cache = {}
        def A_fn(pt, _lf=lf, _br=br, _cache=cache):
            key = tuple(pt[v] for v in S_bar)
            if key not in _cache:
                val = _lf.eval_branch(_br, list(key))
                if val is None:
                    raise RuntimeError("lift failed")
                _cache[key] = val
            return _cache[key]
        try:
            A_rof = reconstruct_single_rof(BlackBox(n, A_fn, rng=rng), S_bar, rng, verify_trials=2)
        except RuntimeError:
            continue
        if A_rof is None or (A_rof[0] == "const" and A_rof[1] == 0):
            continue
        alpha = find_root_of_rof(H, S, n, rng)
        if alpha is None:
            continue
        g_bb = BlackBox(n, lambda pt, _A=A_rof: (bb.eval(pt) - eval_rof(_A, pt) * eval_rof(H, pt)) % P, rng=rng)
        D_rofs = []
        ok = True
        for idx_t, xi in enumerate(S):
            fixed = {S[k]: alpha[S[k]] for k in range(idx_t)}
            rem = [v for v in active if v not in fixed and v != xi]
            def make_dt(v_i, fix_map):
                def fn(pt):
                    q = list(pt)
                    for k, val in fix_map.items():
                        q[k] = val
                    return g_bb.d1(v_i, q, rng=rng)
                return fn
            D_t = reconstruct_single_rof(BlackBox(n, make_dt(xi, fixed), rng=rng), rem, rng, verify_trials=2)
            if D_t is None:
                ok = False
                break
            D_rofs.append(D_t)
        if ok:
            return A_rof, alpha, D_rofs
    return None


def zero_hypersurface_recover_factors(d_bb, R, S, n, rng):
    if len(R) < 3:
        return []
    base_full = rand_pt(n, rng)
    trip = find_nonrop_triple(d_bb, R, base_full, rng)
    if trip is None:
        return []
    a, b, c = trip
    ga, gb, gc = rand_distinct_pair(rng), rand_distinct_pair(rng), rand_distinct_pair(rng)
    factors_by_xstar = {}
    for xstar in S:
        S_other = [v for v in S if v != xstar]
        def make_lin8(xs, so):
            def get_lin8(y_vec):
                pt = list(base_full)
                for idx, v in enumerate(so):
                    pt[v] = y_vec[idx]
                pt0 = list(pt); pt0[xs] = 0
                pt1 = list(pt); pt1[xs] = 1
                v0 = get_3var_coeffs_fixed_grid(d_bb, pt0, a, b, c, ga, gb, gc)
                v1 = get_3var_coeffs_fixed_grid(d_bb, pt1, a, b, c, ga, gb, gc)
                return [(v0[t], (v1[t] - v0[t]) % P) for t in range(8)]
            return get_lin8
        y0 = [base_full[v] for v in S_other]
        lifters = build_3var_minor_lifters(len(S_other), make_lin8(xstar, S_other), y0, rng)
        found = []
        for lf, br in lifters:
            y_ref = [rng.randrange(2, P - 1) for _ in S_other]
            b_ref = lf.eval_branch(br, y_ref)
            if b_ref is None:
                continue
            dep = []
            ok_dep = True
            for idx, v in enumerate(S_other):
                y_pert = list(y_ref)
                y_new = rng.randrange(2, P - 1)
                while y_new == y_ref[idx]:
                    y_new = rng.randrange(2, P - 1)
                y_pert[idx] = y_new
                b_pert = lf.eval_branch(br, y_pert)
                if b_pert is None:
                    ok_dep = False; break
                if b_pert != b_ref:
                    dep.append((idx, v))
            if not ok_dep:
                continue
            d = len(dep)
            if d == 0:
                found.append((frozenset([xstar]), ("var", xstar, 1, (-b_ref) % P)))
                continue
            n_mon = 1 << d
            ncols = 2 * n_mon
            rows = []
            y_fixed = [rng.randrange(2, P - 1) for _ in S_other]
            ok_samp = True
            for _ in range(ncols + 3):
                y_s = list(y_fixed)
                vals_dep = [rng.randrange(2, P - 1) for _ in range(d)]
                for k_i, (orig_idx, _) in enumerate(dep):
                    y_s[orig_idx] = vals_dep[k_i]
                b_val = lf.eval_branch(br, y_s)
                if b_val is None:
                    ok_samp = False; break
                mons = [1] * n_mon
                for mask in range(1, n_mon):
                    lsb = mask & -mask
                    mons[mask] = (mons[mask ^ lsb] * vals_dep[lsb.bit_length() - 1]) % P
                rows.append(mons + [(b_val * m) % P for m in mons])
            if not ok_samp:
                continue
            ker = nullspace_basis(rows, ncols)
            if len(ker) != 1:
                continue
            vec = ker[0]
            c0_vec, c1_vec = vec[:n_mon], vec[n_mon:]
            dep_vars = [v for _, v in dep]
            def make_F_eval(dv, c0v, c1v, xs):
                def fn(pt):
                    mons = [1] * (1 << len(dv))
                    for mask in range(1, len(mons)):
                        lsb = mask & -mask
                        mons[mask] = (mons[mask ^ lsb] * pt[dv[lsb.bit_length() - 1]]) % P
                    v0 = sum(c0v[m] * mons[m] for m in range(len(mons))) % P
                    v1 = sum(c1v[m] * mons[m] for m in range(len(mons))) % P
                    return (v0 + pt[xs] * v1) % P
                return fn
            F_vars = [xstar] + dep_vars
            F_rof = reconstruct_single_rof(BlackBox(n, make_F_eval(dep_vars, c0_vec, c1_vec, xstar)),
                                           F_vars, rng, verify_trials=2)
            if F_rof is not None:
                found.append((frozenset(F_vars), F_rof))
        factors_by_xstar[xstar] = found

    results = []
    def assemble(rem_vars, chosen):
        if not rem_vars:
            results.append(chosen[0] if len(chosen) == 1 else ("*", 1, 0, list(chosen)))
            return
        x0 = rem_vars[0]
        rem_set = set(rem_vars)
        for fvars, frof in factors_by_xstar.get(x0, []):
            if fvars.issubset(rem_set):
                assemble([v for v in rem_vars if v not in fvars], chosen + [frof])
    assemble(list(S), [])
    return results


# =========================================================================
# SUITE 0: AST Purity Self-Audit (Pure Stdlib, Zero Float/Complex/Div/Pow)
# =========================================================================
def suite_0_ast_purity():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "fractions", "itertools", "random", "sys"}
    banned_types = ("float", "complex")
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden ast.Div at line {getattr(node, 'lineno', '?')}"
        assert not isinstance(node, ast.Pow), f"Forbidden ast.Pow at line {getattr(node, 'lineno', '?')}"
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in banned_types, f"Forbidden {tname} literal at line {node.lineno}"
        elif isinstance(node, ast.Name):
            assert node.id not in banned_types, f"Forbidden identifier {node.id} at line {node.lineno}"
        elif isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden from-import {node.module}"
    # Verify GF(2^16) modulus 0x1002D is primitive & irreducible over F_2 (exact check)
    def poly_mod_f2(a, b):
        db = b.bit_length() - 1
        while a.bit_length() - 1 >= db:
            a ^= b << ((a.bit_length() - 1) - db)
        return a
    for d in range(1, 9):
        for g in range(1 << d, 1 << (d + 1)):
            if (g & 1) and poly_mod_f2(GF16_MOD, g) == 0:
                raise AssertionError(f"GF16_MOD divisible by {hex(g)}")
    assert gf16_pow(2, 65535) == 1
    for fac in (3, 5, 17, 257):
        assert gf16_pow(2, 65535 // fac) != 1
    print("[PASS] Suite 0: AST purity self-audit (pure stdlib, 0 float/complex, 0 ast.Div, 0 ast.Pow, GF(2^16) primitive)")


# =========================================================================
# SUITE 1: Lemma 2.2 (Exact 3-Variable ROP Criterion & Non-ROP Witnesses)
# =========================================================================
def suite_1_3var_rop():
    rng = random.Random(101)
    # 1. All 3-variable ROF templates MUST pass check_3var_rop
    templates = [
        ("+", 5, [("var", 0, 2, 1), ("var", 1, 3, 2), ("var", 2, 4, 3)]),
        ("*", 3, 7, [("var", 0, 1, 2), ("var", 1, 1, 5), ("var", 2, 1, 9)]),
        ("*", 2, 11, [("var", 0, 3, 4), ("+", 1, [("var", 1, 2, 0), ("var", 2, 5, 0)])]),
        ("+", 13, [("var", 2, 7, 0), ("*", 4, 3, [("var", 0, 1, 2), ("var", 1, 1, 6)])]),
        ("*", 5, 0, [("var", 1, 2, 0), ("*", 3, 8, [("var", 0, 1, 4), ("var", 2, 1, 1)])]),
    ]
    for rof in templates:
        bb = BlackBox(3, lambda pt, r=rof: eval_rof(r, pt), rng=rng)
        assert check_3var_rop(get_3var_coeffs_nondeg(bb, [0, 0, 0], 0, 1, 2, rng))

    # 2. Adversarial 3-variable non-ROPs MUST fail check_3var_rop
    non_rops_3 = [
        lambda pt: (pt[0]*pt[1] + pt[0]*pt[2] + pt[1]*pt[2]) % P,                         # e_2(3)
        lambda pt: (pt[0]*pt[1]*pt[2] + pt[0] + pt[1] + pt[2]) % P,                       # x0x1x2 + x0 + x1 + x2
        lambda pt: (pt[0]*pt[1] + pt[1]*pt[2] + 5*pt[2]) % P,                             # P_4|_{x4=5}
        lambda pt: (pt[0]*pt[1] + pt[1]*pt[2] + 7*pt[2] + 14*pt[0]) % P,                  # weighted C_4|_{x4=7}
    ]
    for fn in non_rops_3:
        bb = BlackBox(3, fn, rng=rng)
        assert not check_3var_rop(get_3var_coeffs_nondeg(bb, [0, 0, 0], 0, 1, 2, rng))

    # 3. Adversarial 4-variable non-ROPs MUST have a witnessing non-ROP 3-var restriction at generic point
    non_rops_4 = [
        lambda pt: (pt[0]*pt[1] + pt[1]*pt[2] + pt[2]*pt[3]) % P,                         # P_4
        lambda pt: (pt[0]*pt[1] + pt[1]*pt[2] + pt[2]*pt[3] + 2*pt[3]*pt[0]) % P,         # rank-2 weighted C_4
        lambda pt: (pt[0]*pt[1]*pt[2]*pt[3] + pt[0]*pt[1] + pt[1]*pt[2]) % P,             # K_4 non-ROP
        lambda pt: (pt[0]*pt[1] + pt[0]*pt[2] + pt[0]*pt[3] + pt[1]*pt[2] + pt[1]*pt[3] + pt[2]*pt[3]) % P,  # e_2(4)
    ]
    for fn in non_rops_4:
        bb = BlackBox(4, fn, rng=rng)
        trip = find_nonrop_triple(bb, [0, 1, 2, 3], rand_pt(4, rng), rng)
        assert trip is not None, "4-var non-ROP missed by 3-var local test!"
    print("[PASS] Suite 1: Lemma 2.2 (3-variable ROP criterion & local witnesses)")


# =========================================================================
# SUITE 2: Proposition 3.1 (Exact Line Lifting in char != 2 AND char == 2)
# =========================================================================
def suite_2_line_lifting():
    rng = random.Random(202)
    # Part A: char != 2 (F_p) — lift a degree-3 rational root theta(y) = P(y)/Q(y) of u(y) z^2 + v(y) z + w(y) = 0
    # Construct (Q(y) z - P(y))(R(y) z - S(y)) = u(y) z^2 + v(y) z + w(y) on 4 vars y=(y0,y1,y2,y3)
    def eval_PQRS(y):
        y0, y1, y2, y3 = y
        P_v = (3*y0*y1 + 5*y2*y3 + 7*y0 + 11) % P
        Q_v = (2*y0*y2 + 4*y1 + 9*y3 + 13) % P
        R_v = (6*y1*y3 + 8*y0 + 1) % P
        S_v = (9*y0*y3 + 2*y1*y2 + 17) % P
        return P_v, Q_v, R_v, S_v

    def get_uvw(y):
        P_v, Q_v, R_v, S_v = eval_PQRS(y)
        u = (Q_v * R_v) % P
        v = (-(Q_v * S_v + P_v * R_v)) % P
        w = (P_v * S_v) % P
        return u, v, w

    y0 = rand_pt(4, rng)
    lf = LineLifter(deg_y=2, get_uvw_at_y=get_uvw, y0=y0)
    assert len(lf.branches) == 2
    # Check both rational roots P/Q and S/R are recovered exactly across 10 random targets!
    matched = [0, 0]
    for _ in range(10):
        y1 = rand_pt(4, rng)
        P_v, Q_v, R_v, S_v = eval_PQRS(y1)
        t1 = (P_v * inv(Q_v)) % P
        t2 = (S_v * inv(R_v)) % P
        vals = [lf.eval_branch(br, y1) for br in lf.branches]
        assert set(vals) == {t1, t2}
        if vals[0] == t1:
            matched[0] += 1
        if vals[1] == t1:
            matched[1] += 1
    assert matched[0] == 10 or matched[1] == 10  # consistent single branch across all targets!

    # Part B: char == 2 over GF(2^8) — exact recurrence a_k = v0^{-1}(e_k + sum_{j=1}^k v_j a_{k-j} + 1_{2|k} a_{k/2}^2)
    def gf2_poly_mul(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                res[i + j] ^= gf2_mul(ai, bj)
        return res

    # Test Case 3a (v != 0) over GF(2^8): S(t) = u(t) * theta(t) satisfies S^2 + v*S + u*w == 0
    P_p = [0x13, 0x27, 0x45]
    Q_p = [0x09, 0x31, 0x11]
    R_p = [0x52, 0x19, 0x07]
    T_p = [0x2A, 0x61, 0x33]
    u_p = gf2_poly_mul(Q_p, R_p)
    v_p = [a ^ b for a, b in zip(gf2_poly_mul(Q_p, T_p), gf2_poly_mul(P_p, R_p))]
    w_p = gf2_poly_mul(P_p, T_p)
    uw_p = gf2_poly_mul(u_p, w_p)
    S1_true = gf2_poly_mul(R_p, P_p)
    S2_true = gf2_poly_mul(Q_p, T_p)
    assert v_p[0] != 0
    roots0 = gf2_solve_quad(v_p[0], uw_p[0])
    assert len(roots0) == 2
    inv_v0 = gf2_inv(v_p[0])
    recovered = []
    deg_S = 4
    for s0 in roots0:
        a = [0] * (deg_S + 1)
        a[0] = s0
        for k in range(1, deg_S + 1):
            rhs = uw_p[k] if k < len(uw_p) else 0
            for j in range(1, k + 1):
                vj = v_p[j] if j < len(v_p) else 0
                rhs ^= gf2_mul(vj, a[k - j])
            if k % 2 == 0:
                rhs ^= gf2_mul(a[k // 2], a[k // 2])
            a[k] = gf2_mul(rhs, inv_v0)
        recovered.append(a)
    assert S1_true in recovered and S2_true in recovered

    # Test Case 3b (v == 0, Frobenius sqrt) over GF(2^8): S(t)^2 = u(t) w(t)
    S_frob = [0x71, 0x22, 0x9A, 0x0D]
    uw_frob = gf2_poly_mul(S_frob, S_frob)
    assert all(uw_frob[2*k + 1] == 0 for k in range(len(S_frob) - 1))
    S_rec = [gf2_sqrt(uw_frob[2*k]) for k in range(len(S_frob))]
    assert S_rec == S_frob

    # Part C: End-to-End F_2 Sigma^2-ROF Black-Box Lifting over GF(2^16) triggering BOTH Case 3a & Case 3b!
    # Genuine F_2 Sigma^2-ROF on n = 7 vars (b0,b1,b2,b3, a,b,c):
    #   f(b_vec, a, b, c) = A_1(b_vec) * (a + 1)(b + c) + A_2(b_vec) * (a*b + c)
    # where A_1 = (b0*b1 + 1)(b2 + b3) + 1 and A_2 = (b0 + b2 + 1)(b1*b3 + 1) + 1 are nonlinear F_2 ROFs!
    def eval_A1_gf16(bvec):
        b0, b1, b2, b3 = bvec
        return gf16_mul(gf16_mul(b0, b1) ^ 1, b2 ^ b3) ^ 1

    def eval_A2_gf16(bvec):
        b0, b1, b2, b3 = bvec
        return gf16_mul(b0 ^ b2 ^ 1, gf16_mul(b1, b3) ^ 1) ^ 1

    def eval_H_gf16(a_v, b_v, c_v):
        return gf16_mul(a_v ^ 1, b_v ^ c_v)

    def bb_f2_gf16(pt7):
        bvec = pt7[:4]
        a_v, b_v, c_v = pt7[4], pt7[5], pt7[6]
        t1 = gf16_mul(eval_A1_gf16(bvec), eval_H_gf16(a_v, b_v, c_v))
        t2 = gf16_mul(eval_A2_gf16(bvec), gf16_mul(a_v, b_v) ^ c_v)
        return t1 ^ t2

    def gf16_rand_pair():
        x0 = rng.randrange(2, 65535)
        x1 = rng.randrange(2, 65535)
        while x1 == x0:
            x1 = rng.randrange(2, 65535)
        return x0, x1

    def gf16_get_3var_coeffs(eval_abc, ga, gb, gc):
        ra0, ra1 = ga
        rb0, rb1 = gb
        rc0, rc1 = gc
        vals = {}
        for ia, va in enumerate((ra0, ra1)):
            for ib, vb in enumerate((rb0, rb1)):
                for ic, vc in enumerate((rc0, rc1)):
                    vals[(ia, ib, ic)] = eval_abc(va, vb, vc)

        def s1(v0, v1, r0, r1):
            u1 = gf16_mul(v1 ^ v0, gf16_inv(r1 ^ r0))
            u0 = v0 ^ gf16_mul(u1, r0)
            return u0, u1

        t1 = {}
        for ia in (0, 1):
            for ib in (0, 1):
                t1[(ia, ib, 0)], t1[(ia, ib, 1)] = s1(vals[(ia, ib, 0)], vals[(ia, ib, 1)], rc0, rc1)
        t2 = {}
        for ia in (0, 1):
            for jc in (0, 1):
                t2[(ia, 0, jc)], t2[(ia, 1, jc)] = s1(t1[(ia, 0, jc)], t1[(ia, 1, jc)], rb0, rb1)
        t3 = {}
        for jb in (0, 1):
            for jc in (0, 1):
                t3[(0, jb, jc)], t3[(1, jb, jc)] = s1(t2[(0, jb, jc)], t2[(1, jb, jc)], ra0, ra1)
        return (
            t3[(0, 0, 0)], t3[(1, 0, 0)], t3[(0, 1, 0)], t3[(0, 0, 1)],
            t3[(1, 1, 0)], t3[(1, 0, 1)], t3[(0, 1, 1)], t3[(1, 1, 1)],
        )

    ga16, gb16, gc16 = gf16_rand_pair(), gf16_rand_pair(), gf16_rand_pair()
    vh16 = gf16_get_3var_coeffs(eval_H_gf16, ga16, gb16, gc16)

    def get_lin8_gf16(bvec):
        vf = gf16_get_3var_coeffs(lambda av, bv, cv: bb_f2_gf16(list(bvec) + [av, bv, cv]), ga16, gb16, gc16)
        return [(vf[idx], vh16[idx]) for idx in range(8)]

    def minor_quad_gf16(p, q, r, s):
        w = gf16_mul(p[0], s[0]) ^ gf16_mul(q[0], r[0])
        v = gf16_mul(p[0], s[1]) ^ gf16_mul(p[1], s[0]) ^ gf16_mul(q[0], r[1]) ^ gf16_mul(q[1], r[0])
        u = gf16_mul(p[1], s[1]) ^ gf16_mul(q[1], r[1])
        return u, v, w

    def mc_minor_uvw(bvec, mp):
        c0, ca, cb, cc, cab, cac, cbc, cabc = get_lin8_gf16(bvec)
        r1 = (cabc, cac, cbc)
        r2 = (cab, ca, cb)
        return minor_quad_gf16(r1[mp[0]], r1[mp[1]], r2[mp[0]], r2[mp[1]])

    # Confirm at a random b_test that M_c is the UNIQUE rank-<=1 matrix at z = A_1(b_test)
    b_chk = [rng.randrange(2, 65535) for _ in range(4)]
    z_true = eval_A1_gf16(b_chk)
    lin_chk = get_lin8_gf16(b_chk)
    q_chk = [lin_chk[idx][0] ^ gf16_mul(lin_chk[idx][1], z_true) for idx in range(8)]
    c0, ca, cb, cc, cab, cac, cbc, cabc = q_chk
    def r1_gf16(r1, r2):
        return (
            (gf16_mul(r1[0], r2[1]) ^ gf16_mul(r1[1], r2[0])) == 0
            and (gf16_mul(r1[0], r2[2]) ^ gf16_mul(r1[2], r2[0])) == 0
            and (gf16_mul(r1[1], r2[2]) ^ gf16_mul(r1[2], r2[1])) == 0
        )
    assert not r1_gf16((cabc, cab, cac), (cbc, cb, cc))  # rank(M_a) == 2
    assert not r1_gf16((cabc, cab, cbc), (cac, ca, cc))  # rank(M_b) == 2
    assert r1_gf16((cabc, cac, cbc), (cab, ca, cb))      # rank(M_c) == 1 (UNIQUE!)

    # Case 3a on Minor (0, 1) of M_c: u == 1, v == A_2(b) != 0 -> Artin-Schreier + causal recurrence!
    y0_16 = [rng.randrange(2, 65535) for _ in range(4)]
    u0_3a, v0_3a, w0_3a = mc_minor_uvw(y0_16, (0, 1))
    assert u0_3a != 0 and v0_3a != 0
    roots_3a = gf16_solve_artin_schreier(v0_3a, gf16_mul(u0_3a, w0_3a))
    assert len(roots_3a) == 2
    deg_b = 4
    m_pts = 2 * deg_b + 1
    ts16 = list(range(m_pts))  # distinct elements 0..8 in GF(2^16)
    inv_v0_3a = gf16_inv(v0_3a)
    branch_hits = [0, 0]
    for _ in range(20):
        y1_16 = [rng.randrange(2, 65535) for _ in range(4)]
        us16, vs16, ws16 = [], [], []
        for t in ts16:
            yt = [gf16_mul(1 ^ t, a0) ^ gf16_mul(t, a1) for a0, a1 in zip(y0_16, y1_16)]
            ut, vt, wt = mc_minor_uvw(yt, (0, 1))
            us16.append(ut); vs16.append(vt); ws16.append(wt)
        up = gf16_lagrange(ts16, us16)
        vp = gf16_lagrange(ts16, vs16)
        wp = gf16_lagrange(ts16, ws16)
        uwp = gf16_poly_mul(up, wp)
        u1 = gf16_poly_eval(up, 1)
        assert u1 != 0
        inv_u1 = gf16_inv(u1)
        true_val = eval_A1_gf16(y1_16)
        for bi, s0 in enumerate(roots_3a):
            a_coef = [0] * (2 * deg_b + 1)
            a_coef[0] = s0
            for k in range(1, 2 * deg_b + 1):
                rhs = uwp[k] if k < len(uwp) else 0
                for j in range(1, k + 1):
                    vj = vp[j] if j < len(vp) else 0
                    rhs ^= gf16_mul(vj, a_coef[k - j])
                if k % 2 == 0:
                    rhs ^= gf16_mul(a_coef[k // 2], a_coef[k // 2])
                a_coef[k] = gf16_mul(rhs, inv_v0_3a)
            theta_val = gf16_mul(gf16_poly_eval(a_coef, 1), inv_u1)
            if theta_val == true_val:
                branch_hits[bi] += 1
    assert branch_hits[0] == 20 or branch_hits[1] == 20  # consistent Case 3a branch!

    # Case 3b on Minor (1, 2) of M_c: u == 1, v == 0 identically -> direct 1-query, 1-Frobenius-sqrt formula!
    u0_3b, v0_3b, w0_3b = mc_minor_uvw(y0_16, (1, 2))
    assert u0_3b != 0 and v0_3b == 0  # triggers Case 3b!
    def oracle_case3b(bvec):
        u1, v1, w1 = mc_minor_uvw(bvec, (1, 2))
        assert v1 == 0 and u1 != 0
        return gf16_sqrt(gf16_mul(w1, gf16_inv(u1)))

    for _ in range(20):
        y1_16 = [rng.randrange(2, 65535) for _ in range(4)]
        assert oracle_case3b(y1_16) == eval_A1_gf16(y1_16)

    # End-to-end Telescopic Peeling identity (Eq. 3.1) over GF(2^16) using Case 3b lifted oracle!
    # Pick exact root (alpha_a, alpha_b, alpha_c) of H(a,b,c) = (a+1)(b+c) = 0 with random alpha_b, alpha_c
    alpha_b = rng.randrange(2, 65535)
    alpha_c = rng.randrange(2, 65535)
    while alpha_b == alpha_c:
        alpha_c = rng.randrange(2, 65535)
    # d_a H(alpha_b, alpha_c) = alpha_b ^ alpha_c != 0 -> alpha_a = H(0, alpha_b, alpha_c) / d_a H = 1
    h0_root = eval_H_gf16(0, alpha_b, alpha_c)
    h1_root = eval_H_gf16(1, alpha_b, alpha_c)
    alpha_a = gf16_mul(h0_root, gf16_inv(h1_root ^ h0_root))
    assert eval_H_gf16(alpha_a, alpha_b, alpha_c) == 0

    def g_gf16(pt7):
        return bb_f2_gf16(pt7) ^ gf16_mul(oracle_case3b(pt7[:4]), eval_H_gf16(pt7[4], pt7[5], pt7[6]))

    def d1_gf16(fn, idx, pt7):
        r0, r1 = gf16_rand_pair()
        p0 = list(pt7); p0[idx] = r0
        p1 = list(pt7); p1[idx] = r1
        return gf16_mul(fn(p1) ^ fn(p0), gf16_inv(r1 ^ r0))

    for _ in range(20):
        pt7 = [rng.randrange(2, 65535) for _ in range(7)]
        bvec = pt7[:4]
        av, bv, cv = pt7[4], pt7[5], pt7[6]
        # Verify each telescopic slice D_a, D_b, D_c equals the single ROF partial derivative of Phi_2 = A_2*(a*b + c)
        Da = d1_gf16(g_gf16, 4, pt7)
        Db = d1_gf16(g_gf16, 5, bvec + [alpha_a, bv, cv])
        Dc = d1_gf16(g_gf16, 6, bvec + [alpha_a, alpha_b, cv])
        A2v = eval_A2_gf16(bvec)
        assert Da == gf16_mul(A2v, bv)
        assert Db == gf16_mul(A2v, alpha_a)
        assert Dc == A2v
        # Verify exact Eq. (3.1): f(x) = A(b)*H(a,b,c) + (a+alpha_a)*Da + (b+alpha_b)*Db + (c+alpha_c)*Dc + f(b, alpha)
        rhs = gf16_mul(oracle_case3b(bvec), eval_H_gf16(av, bv, cv))
        rhs ^= gf16_mul(av ^ alpha_a, Da)
        rhs ^= gf16_mul(bv ^ alpha_b, Db)
        rhs ^= gf16_mul(cv ^ alpha_c, Dc)
        rhs ^= bb_f2_gf16(bvec + [alpha_a, alpha_b, alpha_c])
        assert rhs == bb_f2_gf16(pt7)
    print("[PASS] Suite 2: Proposition 3.1 (F_p + GF(2^8) + end-to-end F_2 Sigma^2-ROF GF(2^16) Case 3a & 3b + Telescope)")


# =========================================================================
# SUITE 3: Propositions 3.2 & 3.3 (Zero-Hypersurface Recovery + Telescopic)
# =========================================================================
def suite_3_zero_hypersurface():
    rng = random.Random(303)
    # Test A: Reducible H1 = (x2 + x3)(x4 + x5) inside Boss Monster 13 (n=10, zero 1-annihilators!)
    n = 10
    bm13_1 = ("*", 1, 0, [("+", 0, [("var", 2*a, 1, 0), ("var", 2*a+1, 1, 0)]) for a in range(5)])
    bm13_2 = ("*", 1, 0, [("+", 1, [("var", 2*a, 1, 0), ("var", 2*a+1, 2, 0)]) for a in range(5)])
    bb = BlackBox(n, lambda pt: (eval_rof(bm13_1, pt) + eval_rof(bm13_2, pt)) % P)
    d_bb = BlackBox(n, lambda pt: bb.d1(0, pt))
    S, R = [2, 3, 4, 5], [1, 6, 7, 8, 9]
    H_cands = zero_hypersurface_recover_factors(d_bb, R, S, n, rng)
    ok_a = False
    for H in H_cands:
        res = try_pencil_and_telescope(bb, list(range(n)), H, S, rng)
        if res is not None:
            A_rof, alpha, D_rofs = res
            for _ in range(10):
                pt = rand_pt(n, rng)
                rhs = (eval_rof(A_rof, pt) * eval_rof(H, pt)) % P
                for xi, D_t in zip(S, D_rofs):
                    rhs = (rhs + (pt[xi] - alpha[xi]) * eval_rof(D_t, pt)) % P
                q = [alpha[k] if k in alpha else pt[k] for k in range(n)]
                assert bb.eval(pt) == (rhs + bb.eval(q)) % P
            ok_a = True
            break
    assert ok_a, "Suite 3A (reducible Zero-Hypersurface Recovery) failed!"

    # Test B: Irreducible nonlinear H1 = (x1*x2 + 3)*(x3 + 5) + 7 inside deep n=8 Sigma^2-ROF
    n2 = 8
    H_true = ("*", 1, 7, [("*", 1, 3, [("var", 1, 1, 0), ("var", 2, 1, 0)]), ("var", 3, 1, 5)])
    phi1 = ("*", 1, 11, [H_true,
                         ("*", 1, 2, [("var", 0, 1, 1), ("*", 1, 4, [("var", 4, 1, 1), ("var", 5, 1, 2)])]),
                         ("*", 1, 3, [("var", 6, 1, 1), ("var", 7, 1, 2)])])
    phi2 = ("*", 1, 13, [("*", 1, 5, [("var", 0, 1, 2), ("var", 1, 1, 3)]),
                         ("*", 1, 6, [("var", 2, 1, 1), ("var", 4, 1, 4)]),
                         ("*", 1, 8, [("var", 3, 1, 2), ("var", 6, 1, 3)]),
                         ("*", 1, 9, [("var", 5, 1, 1), ("var", 7, 1, 5)])])
    bb2 = BlackBox(n2, lambda pt: (eval_rof(phi1, pt) + eval_rof(phi2, pt)) % P)
    d_bb2 = BlackBox(n2, lambda pt: bb2.d1(0, pt))
    S2, R2 = [1, 2, 3], [4, 5, 6, 7]
    H_cands2 = zero_hypersurface_recover_factors(d_bb2, R2, S2, n2, rng)
    ok_b = False
    for H in H_cands2:
        res = try_pencil_and_telescope(bb2, list(range(n2)), H, S2, rng)
        if res is not None:
            A_rof, alpha, D_rofs = res
            for _ in range(10):
                pt = rand_pt(n2, rng)
                rhs = (eval_rof(A_rof, pt) * eval_rof(H, pt)) % P
                for xi, D_t in zip(S2, D_rofs):
                    rhs = (rhs + (pt[xi] - alpha[xi]) * eval_rof(D_t, pt)) % P
                q = [alpha[k] if k in alpha else pt[k] for k in range(n2)]
                assert bb2.eval(pt) == (rhs + bb2.eval(q)) % P
            ok_b = True
            break
    assert ok_b, "Suite 3B (irreducible nonlinear Zero-Hypersurface Recovery) failed!"
    print("[PASS] Suite 3: Propositions 3.2 & 3.3 (Zero-Hypersurface Recovery + Telescopic Certificate)")


# =========================================================================
# SUITE 4: Lemma 4.2 & Proposition 6.1 (Branch A x-Split + Strassen Elimination)
# =========================================================================
def suite_4_branchA_strassen():
    rng = random.Random(404)
    # Complete-graph Sigma^2-ROF where S={0,1,2} is a *-ROF for all b with non-constant c(b)
    ba_1 = ("*", 1, 1, [
        ("+", 0, [("*", 1, 0, [("*", 1, 1, [("var", 0, 1, 0), ("var", 3, 1, 0)]),
                               ("*", 1, 1, [("var", 1, 1, 0), ("var", 2, 1, 0)])]),
                  ("var", 4, 1, 0)]),
        ("*", 1, 1, [("var", 5, 1, 0), ("var", 6, 1, 0)])
    ])
    ba_2 = ("*", 1, 1, [
        ("+", 0, [("*", 1, 0, [("*", 1, 2, [("var", 0, 1, 0), ("var", 5, 1, 0)]),
                               ("*", 1, 1, [("var", 1, 1, 0), ("var", 2, 1, 0)])]),
                  ("var", 6, 1, 0)]),
        ("*", 1, 1, [("var", 3, 1, 0), ("var", 4, 1, 0)])
    ])
    n = 7
    bb = BlackBox(n, lambda pt: (eval_rof(ba_1, pt) + eval_rof(ba_2, pt)) % P)
    circ = Circuit(n)

    def emit_exact_sub(sub_bb, vars_list):
        """Emit exact circuit for a small subproblem (single ROF or sparse)."""
        r = reconstruct_single_rof(sub_bb, vars_list, rng, verify_trials=3)
        if r is not None:
            return emit_rof(circ, r)
        mons = zippel_sparse_interpolate(sub_bb, vars_list, 64, rng)
        assert mons is not None
        acc = circ.const(0)
        for mon, c in mons.items():
            term = circ.const(c)
            for v in mon:
                term = circ.mul(term, circ.var(v))
            acc = circ.add(acc, term)
        return acc

    A_set, B_set, S_set = {1, 2}, {0}, {0, 1, 2}
    S_bar = [3, 4, 5, 6]
    xi, xj = 1, 0
    alpha_pt = rand_pt(n, rng)
    bbA = BlackBox(n, lambda pt: bb.eval([alpha_pt[k] if k in B_set else pt[k] for k in range(n)]))
    bbB = BlackBox(n, lambda pt: bb.eval([alpha_pt[k] if k in A_set else pt[k] for k in range(n)]))
    bb0 = BlackBox(n, lambda pt: bb.eval([alpha_pt[k] if k in S_set else pt[k] for k in range(n)]))
    bb_di = BlackBox(n, lambda pt: bb.d1(xi, [alpha_pt[k] if k in S_set else pt[k] for k in range(n)]))
    bb_dj = BlackBox(n, lambda pt: bb.d1(xj, [alpha_pt[k] if k in S_set else pt[k] for k in range(n)]))
    bb_dij = BlackBox(n, lambda pt: bb.d2(xi, xj, [alpha_pt[k] if k in S_set else pt[k] for k in range(n)]))

    idA = emit_exact_sub(bbA, [1, 2, 3, 4, 5, 6])
    idB = emit_exact_sub(bbB, [0, 3, 4, 5, 6])
    id0 = emit_exact_sub(bb0, S_bar)
    id_di = emit_exact_sub(bb_di, S_bar)
    id_dj = emit_exact_sub(bb_dj, S_bar)
    id_dij = emit_exact_sub(bb_dij, S_bar)

    prod_didj = circ.mul(id_di, id_dj)
    c_id = circ.sub(id0, circ.div(prod_didj, id_dij))
    num = circ.mul(id_dij, circ.mul(circ.sub(idA, c_id), circ.sub(idB, c_id)))
    out_id = circ.add(c_id, circ.div(num, prod_didj))
    assert circ.has_div()

    # Confirm rational circuit divides by 0 at x3=0, x5=0
    zero_denom_pt = [5, 7, 11, 0, 13, 0, 17]
    assert bb_dij.eval(zero_denom_pt) == 0 and bb_dj.eval(zero_denom_pt) == 0

    # Strassen division elimination -> division-free circuit
    shift = rand_pt(n, rng)
    df_circ, df_out = strassen_eliminate_divisions(circ, out_id, n, shift)
    assert not df_circ.has_div()
    for _ in range(15):
        pt = rand_pt(n, rng)
        assert df_circ.eval(pt, df_out) == bb.eval(pt)
    # Exact match EVEN at zero-denominator points!
    assert df_circ.eval(zero_denom_pt, df_out) == bb.eval(zero_denom_pt)
    assert df_circ.eval([0] * n, df_out) == bb.eval([0] * n)

    # Part B: Lemma 4.2 (Bug 4) — verify Z_{A,B}^{minors} = Z_{A,B}^+ cup Z_{A,B}^x split!
    # Additive counterexample F = x0 + x1 + x2 + x3 on A={0,1}, B={2,3}:
    # Monomial matrix M_{A,B} (rows [1, x0, x1, x0x1], cols [1, x2, x3, x2x3]) has N = 0!
    M_add = [
        [0, 1, 1, 0],
        [1, 0, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 0, 0],
    ]
    # Check EVERY 2x2 minor avoiding (0, 0) vanishes, even though F is purely additive (N == 0)!
    for r1 in range(4):
        for r2 in range(r1 + 1, 4):
            for c1 in range(4):
                for c2 in range(c1 + 1, 4):
                    if r1 == 0 and c1 == 0:
                        continue  # uses (emptyset, emptyset)
                    det = (M_add[r1][c1] * M_add[r2][c2] - M_add[r1][c2] * M_add[r2][c1]) % P
                    assert det == 0
    assert all(M_add[r][c] == 0 for r in range(1, 4) for c in range(1, 4))  # N == 0 -> +-Branch A!

    # Multiplicative example F = (3 + 2 x0 + 5 x1 + 7 x0 x1)(11 + 13 x2 + 17 x3 + 19 x2 x3) + 23:
    p_vec = [3, 2, 5, 7]
    q_vec = [11, 13, 17, 19]
    M_mul = [[(p_vec[r] * q_vec[c] + (23 if r == 0 and c == 0 else 0)) % P for c in range(4)] for r in range(4)]
    for r1 in range(4):
        for r2 in range(r1 + 1, 4):
            for c1 in range(4):
                for c2 in range(c1 + 1, 4):
                    if r1 == 0 and c1 == 0:
                        continue
                    det = (M_mul[r1][c1] * M_mul[r2][c2] - M_mul[r1][c2] * M_mul[r2][c1]) % P
                    assert det == 0
    # N != 0 -> rank-1 decomposition N = p_sub * q_sub^T uniquely recovers p0, q0, and c!
    # Pick pivot (1, 1) in N (nonzero): p_sub = col 1 of N, q_sub = row 1 of N / N[1][1]
    piv = M_mul[1][1]
    assert piv != 0
    p_sub = [M_mul[r][1] for r in range(1, 4)]
    q_sub = [(M_mul[1][c] * inv(piv)) % P for c in range(1, 4)]
    p0_rec = (M_mul[0][1] * inv(q_sub[0])) % P
    q0_rec = (M_mul[1][0] * inv(p_sub[0])) % P
    c_rec = (M_mul[0][0] - p0_rec * q0_rec) % P
    assert c_rec == 23
    # Verify exact reconstruction of entire matrix M_mul
    p_full = [p0_rec] + p_sub
    q_full = [q0_rec] + q_sub
    for r in range(4):
        for c in range(4):
            val = (p_full[r] * q_full[c] + (c_rec if r == 0 and c == 0 else 0)) % P
            assert val == M_mul[r][c]

    # Part C: Proposition 6.1(1)-(2) — Nested-division x-Branch A over GF(2^16) -> Strassen -> F_2 Projection!
    # Genuine F_2 Sigma^2-ROF on n = 7 vars (x0..x6):
    #   f = ((x0*x3 + 1)*(x1*x2 + 1) + x4)*(x5*x6 + 1) + ((x0*x5 + 1)*(x1*x2 + 1) + x6)*(x3*x4 + 1)
    # On S = {0, 1, 2} with A = {1, 2}, B = {0}: f = (x1*x2 + 1) * Q(x0, b) + c(b).
    # Moreover, d_i = d_{x1} f|_{S=(alpha,beta)} itself splits via an INNER x-Branch A on {3} u {4},
    # placing a division gate INSIDE the denominator d_i * d_j of the OUTER x-Branch A division gate!
    def eval_f2_target_gf16(pt):
        x0, x1, x2, x3, x4, x5, x6 = pt
        x12 = gf16_mul(x1, x2) ^ 1
        x56 = gf16_mul(x5, x6) ^ 1
        x34 = gf16_mul(x3, x4) ^ 1
        phi1 = gf16_mul(gf16_mul(gf16_mul(x0, x3) ^ 1, x12) ^ x4, x56)
        phi2 = gf16_mul(gf16_mul(gf16_mul(x0, x5) ^ 1, x12) ^ x6, x34)
        return phi1 ^ phi2

    c16 = CircuitGF16(7)
    # Random evaluation constants in GF(2^16) \ F_2 for outer & inner x-Branch A
    a1 = rng.randrange(2, 65535)
    a2 = rng.randrange(2, 65535)
    b0 = rng.randrange(2, 65535)
    ap3 = rng.randrange(2, 65535)
    bp4 = rng.randrange(2, 65535)

    def g_const(v):
        return c16.const(v)

    def g_var(i):
        return c16.var(i)

    def emit_f_sub_gf16(vals_map):
        """Emit exact division-free subcircuit for f with coordinates in vals_map substituted by GF(2^16) constants."""
        xs = [g_const(vals_map[k]) if k in vals_map else g_var(k) for k in range(7)]
        one = g_const(1)
        x12 = c16.add(c16.mul(xs[1], xs[2]), one)
        x56 = c16.add(c16.mul(xs[5], xs[6]), one)
        x34 = c16.add(c16.mul(xs[3], xs[4]), one)
        p1 = c16.mul(c16.add(c16.mul(c16.add(c16.mul(xs[0], xs[3]), one), x12), xs[4]), x56)
        p2 = c16.mul(c16.add(c16.mul(c16.add(c16.mul(xs[0], xs[5]), one), x12), xs[6]), x34)
        return c16.add(p1, p2)

    def emit_di_exact_sub(vals_map):
        """d_{x1} f|_{S=(a1,a2,b0)} = a2 * ((b0*x3 + 1)*(x5*x6 + 1) + (b0*x5 + 1)*(x3*x4 + 1))."""
        xs = [g_const(vals_map[k]) if k in vals_map else g_var(k) for k in range(7)]
        one = g_const(1)
        cb0 = g_const(b0)
        x56 = c16.add(c16.mul(xs[5], xs[6]), one)
        x34 = c16.add(c16.mul(xs[3], xs[4]), one)
        t1 = c16.mul(c16.add(c16.mul(cb0, xs[3]), one), x56)
        t2 = c16.mul(c16.add(c16.mul(cb0, xs[5]), one), x34)
        return c16.mul(g_const(a2), c16.add(t1, t2))

    # Build INNER x-Branch A rational circuit for d_i on A'={3}, B'={4} at (x3=ap3, x4=bp4):
    #   d_i(x3,x4,x5,x6) = c_in + d34 * (d_i(x3,bp4) + c_in) * (d_i(ap3,x4) + c_in) / (d3 * d4)
    in_fA = emit_di_exact_sub({4: bp4})
    in_fB = emit_di_exact_sub({3: ap3})
    in_f0 = emit_di_exact_sub({3: ap3, 4: bp4})
    # Exact partial derivatives of d_i w.r.t. x3, x4 at (ap3, bp4)
    in_d3 = c16.add(emit_di_exact_sub({3: 1, 4: bp4}), emit_di_exact_sub({3: 0, 4: bp4}))
    in_d4 = c16.add(emit_di_exact_sub({3: ap3, 4: 1}), emit_di_exact_sub({3: ap3, 4: 0}))
    in_d34 = c16.add(
        c16.add(emit_di_exact_sub({3: 1, 4: 1}), emit_di_exact_sub({3: 1, 4: 0})),
        c16.add(emit_di_exact_sub({3: 0, 4: 1}), emit_di_exact_sub({3: 0, 4: 0})),
    )
    in_prod = c16.mul(in_d3, in_d4)
    in_c = c16.add(in_f0, c16.div(in_prod, in_d34))
    in_num = c16.mul(in_d34, c16.mul(c16.add(in_fA, in_c), c16.add(in_fB, in_c)))
    id_di_nested = c16.add(in_c, c16.div(in_num, in_prod))  # CONTAINS DIVISIONS!

    # Now build OUTER x-Branch A rational circuit on A={1,2}, B={0} with id_di_nested in the DENOMINATOR!
    idA_16 = emit_f_sub_gf16({0: b0})
    idB_16 = emit_f_sub_gf16({1: a1, 2: a2})
    id0_16 = emit_f_sub_gf16({0: b0, 1: a1, 2: a2})
    id_dj_16 = c16.add(emit_f_sub_gf16({0: 1, 1: a1, 2: a2}), emit_f_sub_gf16({0: 0, 1: a1, 2: a2}))
    id_dij_16 = c16.add(
        c16.add(emit_f_sub_gf16({0: 1, 1: 1, 2: a2}), emit_f_sub_gf16({0: 1, 1: 0, 2: a2})),
        c16.add(emit_f_sub_gf16({0: 0, 1: 1, 2: a2}), emit_f_sub_gf16({0: 0, 1: 0, 2: a2})),
    )
    prod16 = c16.mul(id_di_nested, id_dj_16)  # Nested division inside outer denominator!
    c_out16 = c16.add(id0_16, c16.div(prod16, id_dij_16))
    num16 = c16.mul(id_dij_16, c16.mul(c16.add(idA_16, c_out16), c16.add(idB_16, c_out16)))
    out16 = c16.add(c_out16, c16.div(num16, prod16))
    assert c16.has_div()

    # Verify rational circuit raises ZeroDivisionError at zero-denominator point (x3=0, x5=0)
    zpt16 = [3, 5, 7, 0, 11, 0, 13]
    div_zero_hit = False
    try:
        c16.eval(zpt16, out16)
    except ZeroDivisionError:
        div_zero_hit = True
    assert div_zero_hit, "Expected ZeroDivisionError at zero-denominator point!"

    # Step 1: Strassen division elimination over GF(2^16) at a random shift_pt
    shift16 = [rng.randrange(2, 65535) for _ in range(7)]
    df16, df16_out = strassen_eliminate_divisions_gf16(c16, out16, 7, shift16)
    assert not df16.has_div()

    # Step 2: Proposition 6.1(2) Base-Field Projection GF(2^16) -> pure F_2 {+, *} circuit!
    f2_circ, f2_outs = project_gf16_circuit_to_f2(df16, df16_out)
    assert len(f2_outs) == 16
    assert all(g[0] in ("const", "var", "+", "*") for g in f2_circ.gates)
    assert all(g[1] in (0, 1) for g in f2_circ.gates if g[0] == "const")

    # Exhaustive bit-sliced verification on ALL 2^7 = 128 Boolean inputs in F_2^7
    bool_masks = f2_circ.eval_f2_all_boolean(f2_outs)
    expected_mask = 0
    for mask in range(128):
        bpt = [(mask >> k) & 1 for k in range(7)]
        if eval_f2_target_gf16(bpt):
            expected_mask |= (1 << mask)
    assert bool_masks[0] == expected_mask
    assert all(bool_masks[k] == 0 for k in range(1, 16))

    # Formal polynomial identity verification over GF(2^16)^7 (including zero-denominator points!)
    test_pts_16 = [zpt16, [0] * 7] + [[rng.randrange(2, 65535) for _ in range(7)] for _ in range(10)]
    for pt16 in test_pts_16:
        coords = f2_circ.eval_in_gf16(pt16, f2_outs)
        assert coords[0] == eval_f2_target_gf16(pt16), "Prop 6.1(2) z^0 coordinate mismatch!"
        assert all(coords[k] == 0 for k in range(1, 16)), "Prop 6.1(2) higher coordinate non-zero!"

    print(
        f"[PASS] Suite 4: Lemma 4.2 (Z^+ cup Z^x) & Prop 6.1 (F_p Strassen: {len(circ.gates)}->{len(df_circ.gates)}; "
        f"GF(2^16) nested-div Strassen + F_2 projection: {len(c16.gates)}->{len(df16.gates)}->{len(f2_circ.gates)} F_2 gates)"
    )


# =========================================================================
# SUITE 5: Lemma 5.1 & Theorem 5.2 (Combinatorial Completeness Verification)
# =========================================================================
def annotate_tree(node):
    nodes = []
    def rec(u, parent, depth):
        nid = len(nodes)
        e = {"id": nid, "op": u[0], "parent": parent, "depth": depth, "children": []}
        nodes.append(e)
        if u[0] == "leaf":
            e["var"] = u[1]; e["size"] = 1
        else:
            sz = 0
            for ch in u[1]:
                cid = rec(ch, nid, depth + 1)
                e["children"].append(cid); sz += nodes[cid]["size"]
            e["size"] = sz
        return nid
    rec(node, None, 0)
    v2l = {e["var"]: e["id"] for e in nodes if e["op"] == "leaf"}
    return nodes, v2l


def lca_op_tree(nodes, v2l, x, y):
    anc = set()
    cur = v2l[x]
    while cur is not None:
        anc.add(cur); cur = nodes[cur]["parent"]
    cur = v2l[y]
    while cur not in anc:
        cur = nodes[cur]["parent"]
    return cur, nodes[cur]["op"]


def has_mid_child_tree(nodes, lo, hi):
    for nd in nodes:
        if nd["op"] != "*":
            continue
        cap = min(hi, nd["size"] - 1)
        if cap < lo:
            continue
        dp = 1
        mask = (1 << (cap + 1)) - 1
        for cid in nd["children"]:
            sz = nodes[cid]["size"]
            if sz <= cap:
                dp = (dp | (dp << sz)) & mask
        for s in range(lo, cap + 1):
            if (dp >> s) & 1:
                return True
    return False


def d2_exposed_max(nodes, v2l, x, y):
    _, op = lca_op_tree(nodes, v2l, x, y)
    if op == "+":
        return 0
    path = set()
    for start in (v2l[x], v2l[y]):
        cur = start
        while cur is not None:
            path.add(cur); cur = nodes[cur]["parent"]
    best = 0
    for pid in path:
        if nodes[pid]["op"] == "*":
            for cid in nodes[pid]["children"]:
                if cid not in path and nodes[cid]["size"] > best:
                    best = nodes[cid]["size"]
    return best


def suite_5_combinatorial_completeness():
    rng = random.Random(505)
    t, lo, hi = 4, 2, 40  # 10*t = 40

    def check_pair(T1, T2, n):
        n1, v1 = annotate_tree(T1)
        n2, v2 = annotate_tree(T2)
        assert not has_mid_child_tree(n1, lo, hi)
        assert not has_mid_child_tree(n2, lo, hi)
        # Verify Lemma 5.1(1) Huge-Gap Property on both trees!
        for nd in n1 + n2:
            assert not (t <= nd["size"] <= hi), f"Huge-Gap violated: size={nd['size']}"
        non_deg = [0] * n
        best_ex = 0
        for i in range(n):
            for j in range(i + 1, n):
                _, o1 = lca_op_tree(n1, v1, i, j)
                _, o2 = lca_op_tree(n2, v2, i, j)
                if o1 == "+" and o2 == "+":
                    non_deg[i] += 1; non_deg[j] += 1
                elif o1 == "+" and o2 == "*":
                    best_ex = max(best_ex, d2_exposed_max(n2, v2, i, j))
                elif o2 == "+" and o1 == "*":
                    best_ex = max(best_ex, d2_exposed_max(n1, v1, i, j))
        if max(non_deg) >= lo:
            return "STEP1"
        assert best_ex > hi, f"Theorem 5.2 violated: best_ex={best_ex} <= {hi}!"
        return "STEP4"

    # Explicit Case 1 Witness: T1 = prod of 3 giant +-gates (size 42 each = 126 vars),
    # T2 = prod of 3 giant +-gates with 3x3 orthogonal grid alignment so max non_deg < lo = 2!
    # Wait: in 3x3 blocks of 14 each, two vertices in same cell are non-edges in both -> use 3 giant +-gates
    # where each child of a giant +-gate in T1 is a single leaf (size 1) and in T2 each giant +-gate has 14
    # children of size 3 (each size-3 child is a *-gate? No, lo=2 forbids *-gate of size 3; use size-2 *-gates -> 21 children of size 2!).
    # Construct Explicit Case 1: n = 126, T1 = P1 * P2 * P3 (each P_a is + of 42 leaves),
    # T2 = Q1 * Q2 * Q3 (each Q_b is + of 42 leaves) — wait: for P_a cap Q_b of size 14, any two in P_a cap Q_b
    # are non-edges in both! Instead make T1's children be size-2 *-gates (pairs) and use t=6 (lo=3, hi=60)!
    # Even cleaner: construct EXPLICIT Case 2 witness (max non_deg == 0 < lo!!):
    # n = 84 (t=4, lo=2, hi=40):
    #   T1 = caterpillar: giant +-gate C1 on {0..41} (42 leaves) * x42 * x43 * ... * x83
    #   T2 = caterpillar: giant +-gate C2 on {42..83} (42 leaves) * x0 * x1 * ... * x41
    # Check:
    #   - Every pair in {0..41} is +-related in T1 and *-related in T2!
    #   - Every pair in {42..83} is *-related in T1 and +-related in T2!
    #   - Every cross pair is *-related in BOTH!
    #   - THEREFORE max(non_deg) == 0 < lo (Step 1 CANNOT fire!!)!
    #   - NO-MID-CHILD holds on BOTH T1 and T2 (Step 3 CANNOT fire!!)!
    #   - C1 cap M2 = C1 (size 42 > 4t = 16 -> PURE CASE 2!!), and Step 4 exposes C2 (size 42 > 40)!!
    def make_cat_leaves(bot_vars, spine_vars):
        cur = ("+", [("leaf", v) for v in bot_vars])
        for v in spine_vars:
            cur = ("*", [cur, ("leaf", v)])
        return cur

    counts = {"STEP1": 0, "STEP4": 0}
    T1_case2 = make_cat_leaves(list(range(42)), list(range(42, 84)))
    T2_case2 = make_cat_leaves(list(range(42, 84)), list(range(42)))
    assert check_pair(T1_case2, T2_case2, 84) == "STEP4"
    counts["STEP4"] += 1

    # Test 120 randomized NO-MID-CHILD tree pairs (caterpillars, partial overlaps, multi-giants):
    for trial in range(120):
        n = 90
        p1 = list(range(n))
        if trial < 40:
            # Disjoint giant +-gates -> pure STEP4!
            p2 = list(reversed(range(n)))
            T1 = make_cat_leaves(p1[:42], p1[42:])
            T2 = make_cat_leaves(p2[:42], p2[42:])
        elif trial < 80:
            # Partial overlap (1..40 vars) between C1 and C2
            ov = (trial - 40)
            p2 = p1[:ov] + p1[42:42 + (42 - ov)] + p1[ov:42] + p1[42 + (42 - ov):]
            T1 = make_cat_leaves(p1[:42], p1[42:])
            T2 = make_cat_leaves(p2[:42], p2[42:])
        else:
            # Multi-giant product of 2 giant +-gates + caterpillar
            p2 = list(range(n)); rng.shuffle(p2)
            T1 = ("*", [make_cat_leaves(p1[:42], p1[42:45]), make_cat_leaves(p1[45:87], p1[87:])])
            T2 = ("*", [make_cat_leaves(p2[:42], p2[42:45]), make_cat_leaves(p2[45:87], p2[87:])])
        res = check_pair(T1, T2, n)
        counts[res] += 1
    assert counts["STEP4"] >= 40
    print(f"[PASS] Suite 5: Lemma 5.1 & Theorem 5.2 (121 NO-MID-CHILD checks, 0 counterexamples: {counts})")


# =========================================================================
# SUITE 6: Theorem 1.1 & Lemma 2.4 (Zippel + End-to-End Adversarial Benchmarks)
# =========================================================================
def reconstruct_end_to_end(bb, active, circ, rng, t_param=3):
    n = bb.n
    pts = [rand_pt(n, rng) for _ in range(2)]
    active = [v for v in active if any(bb.d1(v, pt) != 0 for pt in pts)]
    m = len(active)
    if m == 0:
        return circ.const(bb.eval(pts[0]))
    single = reconstruct_single_rof(bb, active, rng, verify_trials=3)
    if single is not None:
        return emit_rof(circ, single)
    if m <= 5:
        mons = zippel_sparse_interpolate(bb, active, 32, rng)
        assert mons is not None
        acc = circ.const(0)
        for mon, c in mons.items():
            term = circ.const(c)
            for v in mon:
                term = circ.mul(term, circ.var(v))
            acc = circ.add(acc, term)
        return acc
    # Step 0d: d1_i f in ROF
    for xi in active:
        rem = [v for v in active if v != xi]
        D = reconstruct_single_rof(BlackBox(n, lambda pt, v=xi: bb.d1(v, pt)), rem, rng, verify_trials=2)
        if D is not None:
            g_bb = BlackBox(n, lambda pt, v=xi: bb.eval([0 if idx == v else pt[idx] for idx in range(n)]))
            g_id = reconstruct_end_to_end(g_bb, rem, circ, rng, t_param)
            return circ.add(circ.mul(circ.var(xi), emit_rof(circ, D)), g_id)
    # Step 1: Non-Neighbor Splitting
    adj = {v: set() for v in active}
    for i in range(m):
        u = active[i]
        for j in range(i + 1, m):
            v = active[j]
            if any(bb.d2(u, v, pt) != 0 for pt in pts):
                adj[u].add(v); adj[v].add(u)
    best_xi, best_S2 = None, []
    for xi in active:
        S2 = [v for v in active if v != xi and v not in adj[xi]]
        if len(S2) > len(best_S2):
            best_xi, best_S2 = xi, S2
    if len(best_S2) >= t_param:
        xi, S2 = best_xi, best_S2
        S2_set = set(S2)
        bb1 = BlackBox(n, lambda pt, v=xi: bb.eval([0 if idx == v else pt[idx] for idx in range(n)]))
        bb2 = BlackBox(n, lambda pt, s=S2_set: bb.eval([0 if idx in s else pt[idx] for idx in range(n)]))
        bb3 = BlackBox(n, lambda pt, v=xi, s=S2_set: bb.eval([0 if (idx == v or idx in s) else pt[idx] for idx in range(n)]))
        id1 = reconstruct_end_to_end(bb1, [v for v in active if v != xi], circ, rng, t_param)
        id2 = reconstruct_end_to_end(bb2, [v for v in active if v not in S2_set], circ, rng, t_param)
        id3 = reconstruct_end_to_end(bb3, [v for v in active if v != xi and v not in S2_set], circ, rng, t_param)
        return circ.sub(circ.add(id1, id2), id3)
    # Step 4 (fast poly-time d2 factor extraction)
    for i in range(m):
        u = active[i]
        for j in range(i + 1, m):
            v = active[j]
            rem = [w for w in active if w != u and w != v]
            R = reconstruct_single_rof(BlackBox(n, lambda pt, uu=u, vv=v: bb.d2(uu, vv, pt)), rem, rng, verify_trials=2)
            if R is None or R[0] == "const":
                continue
            for cand_H in [R] + top_factors_rof(R):
                S = sorted(vars_of_rof(cand_H))
                if len(S) < 3 or len(S) >= m:
                    continue
                res = try_pencil_and_telescope(bb, active, cand_H, S, rng)
                if res is not None:
                    A_rof, alpha, D_rofs = res
                    acc = circ.mul(emit_rof(circ, A_rof), emit_rof(circ, cand_H))
                    for xi, D_t in zip(S, D_rofs):
                        acc = circ.add(acc, circ.mul(circ.sub(circ.var(xi), circ.const(alpha[xi])), emit_rof(circ, D_t)))
                    sub_bb = BlackBox(n, lambda pt, _al=alpha: bb.eval([_al[k] if k in _al else pt[k] for k in range(n)]))
                    rem_id = reconstruct_end_to_end(sub_bb, [w for w in active if w not in alpha], circ, rng, t_param)
                    return circ.add(acc, rem_id)
    # Step 0e: top-level leaf factor (f|_{x_i = beta} in ROF)
    for xi in active:
        rem = [v for v in active if v != xi]
        base_full = rand_pt(n, rng)
        trip = find_nonrop_triple(bb, rem, base_full, rng)
        if trip is None:
            continue
        a, b, c = trip
        ga, gb, gc = rand_distinct_pair(rng), rand_distinct_pair(rng), rand_distinct_pair(rng)
        pt0 = list(base_full); pt0[xi] = 0
        pt1 = list(base_full); pt1[xi] = 1
        v0 = get_3var_coeffs_fixed_grid(bb, pt0, a, b, c, ga, gb, gc)
        v1 = get_3var_coeffs_fixed_grid(bb, pt1, a, b, c, ga, gb, gc)
        lin = [(v0[t], (v1[t] - v0[t]) % P) for t in range(8)]
        c0, ca, cb, cc, cab, cac, cbc, cabc = lin
        mats = [((cabc, cab, cac), (cbc, cb, cc)), ((cabc, cab, cbc), (cac, ca, cc)), ((cabc, cac, cbc), (cab, ca, cb))]
        cand_betas = set()
        for r1, r2 in mats:
            for pi, qi in ((0, 1), (0, 2), (1, 2)):
                p, q, r, s_ = r1[pi], r1[qi], r2[pi], r2[qi]
                w = (p[0]*s_[0] - q[0]*r[0]) % P
                v = (p[0]*s_[1] + p[1]*s_[0] - q[0]*r[1] - q[1]*r[0]) % P
                u = (p[1]*s_[1] - q[1]*r[1]) % P
                if u == 0:
                    if v != 0:
                        cand_betas.add(((-w) * inv(v)) % P)
                else:
                    sq = sqrt_mod((v*v - 4*u*w) % P)
                    if sq is not None:
                        i2u = inv(2*u)
                        cand_betas.add((((-v + sq) % P) * i2u) % P)
                        cand_betas.add((((-v - sq) % P) * i2u) % P)
        for beta in cand_betas:
            R = reconstruct_single_rof(BlackBox(n, lambda pt, _i=xi, _b=beta: bb.eval([_b if k == _i else pt[k] for k in range(n)]), rng=rng), rem, rng, verify_trials=2)
            if R is not None:
                d_id = reconstruct_end_to_end(BlackBox(n, lambda pt, _i=xi: bb.d1(_i, pt, rng=rng), rng=rng), rem, circ, rng, t_param)
                return circ.add(circ.mul(circ.sub(circ.var(xi), circ.const(beta)), d_id), emit_rof(circ, R))
    # Step 3: Zero-Hypersurface Recovery (s >= 3 and |R| >= 3)
    s_size = max(3, min(t_param, m - 4))
    for xi in active:
        others = [v for v in active if v != xi]
        d_bb = BlackBox(n, lambda pt, _i=xi: bb.d1(_i, pt, rng=rng), rng=rng)
        for S_tup in combinations(others, s_size):
            S = list(S_tup)
            R_vars = [v for v in others if v not in S]
            if len(R_vars) < 3:
                continue
            for H in zero_hypersurface_recover_factors(d_bb, R_vars, S, n, rng):
                res = try_pencil_and_telescope(bb, active, H, S, rng)
                if res is not None:
                    A_rof, alpha, D_rofs = res
                    acc = circ.mul(emit_rof(circ, A_rof), emit_rof(circ, H))
                    for xk, D_t in zip(S, D_rofs):
                        acc = circ.add(acc, circ.mul(circ.sub(circ.var(xk), circ.const(alpha[xk])), emit_rof(circ, D_t)))
                    sub_bb = BlackBox(n, lambda pt, _al=alpha: bb.eval([_al[k] if k in _al else pt[k] for k in range(n)]), rng=rng)
                    rem_id = reconstruct_end_to_end(sub_bb, [w for w in active if w not in alpha], circ, rng, t_param)
                    return circ.add(acc, rem_id)
    raise RuntimeError(f"Failed at m={m}")


def suite_6_end_to_end():
    rng = random.Random(606)
    # 1. Zippel sparse interpolation (Lemma 2.4) on a sparse n=12 degree-4 Sigma^2-ROF
    n_sp = 12
    sp1 = ("+", 5, [("*", 2, 0, [("var", 0, 1, 1), ("var", 1, 1, 2), ("var", 2, 1, 3)]),
                    ("*", 3, 0, [("var", 3, 1, 1), ("var", 4, 1, 1), ("var", 5, 1, 2)]),
                    ("*", 7, 0, [("var", 6, 1, 2), ("var", 7, 1, 1), ("var", 8, 1, 1), ("var", 9, 1, 3)]),
                    ("*", 4, 0, [("var", 10, 1, 1), ("var", 11, 1, 2)])])
    sp2 = ("+", 9, [("*", 5, 0, [("var", 0, 1, 2), ("var", 3, 1, 1), ("var", 6, 1, 1)]),
                    ("*", 2, 0, [("var", 1, 1, 1), ("var", 4, 1, 2), ("var", 7, 1, 1)]),
                    ("*", 6, 0, [("var", 2, 1, 1), ("var", 5, 1, 1), ("var", 8, 1, 2), ("var", 10, 1, 1)]),
                    ("*", 3, 0, [("var", 9, 1, 2), ("var", 11, 1, 1)])])
    bb_sp = BlackBox(n_sp, lambda pt: (eval_rof(sp1, pt) + eval_rof(sp2, pt)) % P, rng=rng)
    mons = zippel_sparse_interpolate(bb_sp, list(range(n_sp)), 200, rng)
    assert mons is not None and len(mons) > 20

    # 2. Adversarial end-to-end benchmarks covering Steps 0, 1, 3, and 4
    benchmarks = []
    # Boss5: Cycle product of size-2 sums (n=10, homogeneous, Step 4)
    b5_1 = ("*", 1, 0, [("+", 0, [("var", 2*a, 1, 0), ("var", 2*a+1, 1, 0)]) for a in range(5)])
    b5_2 = ("*", 1, 0, [("+", 0, [("var", (2*a+1)%10, 1, 0), ("var", (2*a+2)%10, 1, 0)]) for a in range(5)])
    benchmarks.append(("Boss5_CycleProd_10", 10, b5_1, b5_2, 3))

    # Scout-4 F_3 (n=12, K_12 complete co-occurrence graph, Step 4)
    f1 = ("*", 1, 0, [("+", 0, [("*", 1, 0, [("var", 4*a, 1, 0), ("var", 4*a+1, 1, 0)]),
                                ("*", 1, 0, [("var", 4*a+2, 1, 0), ("var", 4*a+3, 1, 0)])]) for a in range(3)])
    f2 = ("*", 1, 0, [("*", 1, 0, [("+", 0, [("var", 4*a, 1, 0), ("var", 4*a+1, 1, 0)]),
                                  ("+", 0, [("var", 4*a+2, 1, 0), ("var", 4*a+3, 1, 0)])]) for a in range(3)])
    benchmarks.append(("Scout4_F3_Kn_12", 12, f1, f2, 3))

    # Volkovich P_6^{sqrt(2)} (n=6, Step 0 leaf factor via quadratic solve)
    sq2 = sqrt_mod(2)
    benchmarks.append(("Volkovich_P6_sqrt2", 6,
                       ("*", 1, 0, [("var", i, 1, sq2) for i in range(6)]),
                       ("*", 1, 0, [("var", i, 1, (-sq2) % P) for i in range(6)]), 3))

    # Step 1 Non-Neighbor Splitting benchmark (n=10: x0 has 5 non-neighbors in G(f))
    nn1 = ("+", 0, [("*", 1, 1, [("var", 0, 1, 1), ("var", 1, 1, 2), ("var", 2, 1, 3), ("var", 3, 1, 4)]),
                    ("*", 1, 2, [("var", 4, 1, 1), ("var", 5, 1, 2), ("var", 6, 1, 3),
                                 ("var", 7, 1, 4), ("var", 8, 1, 5), ("var", 9, 1, 6)])])
    nn2 = ("+", 0, [("*", 1, 3, [("var", 0, 1, 2), ("var", 2, 1, 1), ("var", 4, 1, 5)]),
                    ("*", 1, 4, [("var", 1, 1, 3), ("var", 3, 1, 2), ("var", 5, 1, 1),
                                 ("var", 6, 1, 2), ("var", 7, 1, 3), ("var", 8, 1, 4), ("var", 9, 1, 1)])])
    benchmarks.append(("Step1_NonNeighbor_10", 10, nn1, nn2, 3))

    # Boss1: Deep balanced all-* with +c on n=7 (has exact size-3 child -> Step 3 Zero-Hypersurface Recovery!)
    def make_bal(vs):
        if len(vs) == 1:
            return ("var", vs[0], rng.randrange(1, 15), rng.randrange(1, 15))
        mid = len(vs) // 2
        return ("*", 1, rng.randrange(1, 15), [make_bal(vs[:mid]), make_bal(vs[mid:])])
    p1 = [4, 5, 6, 0, 1, 2, 3]; p2 = list(range(7)); rng.shuffle(p2)
    benchmarks.append(("Boss1_BalMulPlus1_7", 7, make_bal(p1), make_bal(p2), 3))

    for name, n, phi1, phi2, tp in benchmarks:
        bb = BlackBox(n, lambda pt, a=phi1, b=phi2: (eval_rof(a, pt) + eval_rof(b, pt)) % P, rng=rng)
        circ = Circuit(n)
        out_id = reconstruct_end_to_end(bb, list(range(n)), circ, rng, t_param=tp)
        assert not circ.has_div()
        for _ in range(15):
            pt = rand_pt(n, rng)
            assert circ.eval(pt, out_id) == bb.eval(pt), f"{name} mismatch!"
    print(f"[PASS] Suite 6: Lemma 2.4 (Zippel, {len(mons)} mons) + Theorem 1.1 ({len(benchmarks)} adversarial end-to-end benchmarks)")


# =========================================================================
# SUITE 7: Proposition 6.2 (Exact Integer & Fraction Recurrence Verification)
# =========================================================================
def suite_7_prop62_recurrence():
    def frac_div(a, b):
        fa = a if isinstance(a, Fraction) else Fraction(a)
        fb = b if isinstance(b, Fraction) else Fraction(b)
        return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)

    def frac_pow(f, k):
        res = Fraction(1)
        base = f if isinstance(f, Fraction) else Fraction(f)
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res

    def int_isqrt(m):
        if m == 0:
            return 0
        x = 1 << ((m.bit_length() + 1) // 2)
        while True:
            nx = (x + m // x) // 2
            if nx >= x:
                break
            x = nx
        assert x * x <= m < (x + 1) * (x + 1)
        return x

    def ceil_sqrt(m):
        r = int_isqrt(m)
        return r if r * r == m else r + 1

    SCALE = pow(10, 12)

    def sqrt_bounds(m):
        r = int_isqrt(m * SCALE * SCALE)
        return Fraction(r, SCALE), Fraction(r + 1, SCALE)

    def ln_series_bounds(y, terms=18):
        # For y in [1, 2], t = (y - 1) / (y + 1) in [0, 1/3], ln(y) = 2 * sum_{j>=0} t^(2j+1) / (2j+1)
        t = frac_div(y - 1, y + 1)
        t2 = t * t
        cur = t
        s = Fraction(0)
        for j in range(terms):
            s = s + frac_div(2 * cur, 2 * j + 1)
            cur = cur * t2
        # Tail <= 2 * t^(2*terms + 1) / ((2*terms + 1) * (1 - t^2))
        tail = frac_div(2 * cur, (2 * terms + 1) * (Fraction(1) - t2))
        return s, s + tail

    ln2_lo, ln2_hi = ln_series_bounds(Fraction(2), terms=22)

    def ln_bounds(m):
        assert m >= 1
        if m == 1:
            return Fraction(0), Fraction(0)
        a = m.bit_length() - 1
        y = Fraction(m, 1 << a)
        sy_lo, sy_hi = ln_series_bounds(y, terms=18)
        return a * ln2_lo + sy_lo, a * ln2_hi + sy_hi

    def exp_neg_upper(u_lo, terms=24):
        # For u >= u_lo > 0: e^u > sum_{k=0}^{terms} u_lo^k / k! => e^(-u) < 1 / partial_sum
        assert u_lo > 0
        acc = Fraction(1)
        term = Fraction(1)
        for k in range(1, terms + 1):
            term = frac_div(term * u_lo, k)
            acc = acc + term
        return frac_div(1, acc)

    # 1. Exact Bug-1 verification: 2^(C0 * sqrt(n) * log2(n)) == n^(C0 * sqrt(n))
    for k in (1, 2, 3, 4, 5):
        n_sq = 1 << (2 * k)
        sq = 1 << k
        log2_n = 2 * k
        for C0 in (1, 3, 7):
            assert (1 << (C0 * sq * log2_n)) == pow(n_sq, C0 * sq)
    # Confirm old buggy K_bug = max(C0 * ln 2 + 2, 24) fails at C0 = 50:
    K_bug_hi = 50 * ln2_hi + 2
    assert K_bug_hi < Fraction(37) < Fraction(50)  # C0 - K_bug > 13 > 0!

    # 2. Certified Fraction verification of the fixed Prop. 6.2 induction step for K = max(C0 + 2, 24), C1 = 2K + 4
    checked_pairs = 0
    for C0 in (10, 22, 50, 100):
        K = max(C0 + 2, 24)
        C1 = 2 * K + 4
        for n in (401, 402, 500, 1000, 10000, 1000000):
            sn_lo, sn_hi = sqrt_bounds(n)
            ln_lo, ln_hi = ln_bounds(n)
            # d = 1 bound: g(n) - g(n-1) > K * ln(n) / (2 * sqrt(n))
            s1_lo, s1_hi = sqrt_bounds(n - 1)
            l1_lo, l1_hi = ln_bounds(n - 1)
            dg1_lo = K * (sn_lo * ln_lo - s1_hi * l1_hi)
            u1_lo = frac_div(K * ln_lo, 2 * sn_hi)
            assert dg1_lo > u1_lo > 0

            # d = ceil(sqrt(n) / 6) bound: g(n) - g(n - d) > K * d * ln(n) / (2 * sqrt(n)) >= K * ln(n) / 12
            d6 = (ceil_sqrt(n) + 5) // 6
            assert 6 * d6 >= sn_hi
            sd_lo, sd_hi = sqrt_bounds(n - d6)
            ld_lo, ld_hi = ln_bounds(n - d6)
            dgd_lo = K * (sn_lo * ln_lo - sd_hi * ld_hi)
            ud_lo = frac_div(K * ln_lo, 12)
            assert dgd_lo > ud_lo > 0

            # Certified upper bounds on the three ratios in the coeff-10 induction step (A = 1):
            r1_hi = exp_neg_upper(dg1_lo, terms=28)
            # Since dgd_lo > (K/12)*ln(n) >= 2*ln(n), 10 * exp(-dgd) < 10 / n^2
            r2_hi = Fraction(10, n * n)
            assert dgd_lo > 2 * ln_hi  # certifies exp(-dgd) < exp(-2*ln(n)) = 1/n^2!
            # Additive work ratio: exp((C0 - K) * sqrt(n) * ln(n)) <= exp(-2 * sqrt(n) * ln(n)) < 1 / n^2
            assert (K - C0) * sn_lo * ln_lo > 2 * ln_hi
            r3_hi = Fraction(1, n * n)

            # Verify analytic closing inequality: 11 / n^2 < min(K * ln(n) / (4 * sqrt(n)), 1/2)
            margin_lo = min(frac_div(K * ln_lo, 4 * sn_hi), Fraction(1, 2))
            assert Fraction(11, n * n) < margin_lo
            # Verify certified sum of exact ratio upper bounds is strictly < 1!
            assert r1_hi + r2_hi + r3_hi < Fraction(1)

            # Verify Global Union Bound exponent at C1 = 2K + 4:
            # Need (K + 4) * sqrt(n) * ln(n) > K * sqrt(n) * ln(n) + 5 * ln(n) + 10 * ceil(sqrt(n)) * ln(2) + ln(A)
            # Equivalently 4 * sqrt(n) * ln(n) > 5 * ln(n) + 10 * ceil(sqrt(n)) * ln(2) + 10 (for A <= e^10)
            lhs_ub = 4 * sn_lo * ln_lo
            rhs_ub = 5 * ln_hi + 10 * ceil_sqrt(n) * ln2_hi + 10
            assert lhs_ub > rhs_ub
            checked_pairs += 1

    # 3. Exact integer DP for n = 1..600 verifying S(n), T_tilde(n), and exact nested T_real(n, q) <= q * T_tilde(n)!
    N0 = 400
    N_MAX = 600
    K_dp = 24
    A_dp = 100
    S_dp = [0] * (N_MAX + 1)
    T_tilde = [0] * (N_MAX + 1)
    T_naive = [0] * (N_MAX + 1)
    # Exact memoized worst-case x-Branch A time tracking true derivative multipliers (1, 1, 1, 2, 2, 4)
    memo_real = {}

    def work_int(m):
        return pow(m, ceil_sqrt(m))  # >= 2^(sqrt(m) * log2(m)) (C0 = 1)

    for m in range(1, N0 + 1):
        base = 16 * m * (1 << m)
        S_dp[m] = base
        T_tilde[m] = base
        T_naive[m] = base

    def get_T_real(m, q):
        if m <= N0:
            return q * T_tilde[m]
        key = (m, q)
        val = memo_real.get(key)
        if val is not None:
            return val
        t = ceil_sqrt(m)
        ell = (t + 1) // 2
        d3 = (ell + 2) // 3
        val = (
            get_T_real(m - 1, q)
            + get_T_real(m - d3, q)
            + get_T_real(m - ell, q)
            + 2 * get_T_real(m - ell, 2 * q)
            + get_T_real(m - ell, 4 * q)
            + q * work_int(m)
        )
        memo_real[key] = val
        return val

    for m in range(N0 + 1, N_MAX + 1):
        t = ceil_sqrt(m)
        ell = (t + 1) // 2
        d3 = (ell + 2) // 3
        d6 = (t + 5) // 6
        assert d3 >= d6 and ell >= d6
        wm = work_int(m)
        S_dp[m] = S_dp[m - 1] + 5 * S_dp[m - d6] + wm
        T_tilde[m] = T_tilde[m - 1] + 10 * T_tilde[m - d6] + wm
        T_naive[m] = T_naive[m - 1] + T_naive[m - d3] + 4 * T_naive[m - ell] + wm

    for m in range(1, N_MAX + 1):
        # Exact integer lower bound on F(m) = A_dp * m^(24 * sqrt(m)): floor(24*sqrt(m)) = int_isqrt(576 * m)
        e_lo = int_isqrt(K_dp * K_dp * m)
        F_lo = A_dp * pow(m, e_lo)
        tr1 = get_T_real(m, 1)
        tr4 = get_T_real(m, 4)
        assert tr4 == 4 * tr1
        assert tr1 <= T_tilde[m] <= F_lo
        assert S_dp[m] <= T_tilde[m] <= F_lo
        if m > N0:
            # Confirm nested derivative multipliers strictly exceed naive unit-cost x-Branch A!
            assert tr1 > T_naive[m]

    print(
        f"[PASS] Suite 7: Proposition 6.2 (Exact integer/Fraction: {checked_pairs} (C0,n) induction checks + "
        f"DP n=1..{N_MAX} verifying T_real(n,q) <= q*T_tilde(n) <= F(n))"
    )


def main():
    suite_0_ast_purity()
    suite_1_3var_rop()
    suite_2_line_lifting()
    suite_3_zero_hypersurface()
    suite_4_branchA_strassen()
    suite_5_combinatorial_completeness()
    suite_6_end_to_end()
    suite_7_prop62_recurrence()
    print("ALL 8 SUITES PASSED 100%!")


if __name__ == "__main__":
    main()
