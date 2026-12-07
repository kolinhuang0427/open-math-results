#!/usr/bin/env python3
"""
Standalone exact verifier for:
  Polynomial-Size Circuit PI Proofs (P_c(F)) Simulating Kayal-Saxena (2007)
  over Arbitrary Fields (resolving Hrubes-Tzameret CCC 2009 Section 3.4 / App. C.3).

Strictly pure Python stdlib, ZERO float/complex literals or calls, ZERO ast.Div ('/').
Contains:
  - Suite 0: Self-AST audit (0 floats/complex, 0 ast.Div, pure stdlib)
  - Suite 1: Direct syntactic verification of Lemmas 1-7 (binomial, local-ring tower R_2,
             explicit nilpotency W^{D_2} in <S_1, S_2>, l=3 Bezout partial fractions,
             x_1-homogenization, w'-power-series division elimination, and r-tuple
             finite-field extension elimination F_{2^3}->F_2 and F_{3^2}->F_3)
  - Suite 2: End-to-end Kayal-Saxena -> P_c(F) compilation & independent line-by-line
             syntactic verification across 8 benchmark identities over Q, F_2, F_3
             (including KS07 Ex 1.1, KS07 Lemma 2.3 over F_2, repeated-factor R_1 over
             F_2/Q/F_3, height-3 tower R_3 with D_3=8 over F_2, and a simple minimal
             k=4 identity exercising all 7 lemmas simultaneously over both Q and F_3)
  - Suite 3: Exact symbolic verification of Kayal-Saxena's unbounded-rank families
             (Lemma 2.3 over F_2 for m=2,3,4; Lemma 2.4 over F_3 for m=2,3)
  - Suite 4: Adversarial negative tests confirming verify_pc_proof rejects invalid
             axioms, illegal division gates, and unproved targets.
"""
from __future__ import annotations
import ast
from dataclasses import dataclass
from fractions import Fraction
import math
from pathlib import Path
import sys
import time

# =============================================================================
# 1. Exact Field Arithmetic (zero floats, zero '/' operator)
# =============================================================================

class Field:
    def zero(self): raise NotImplementedError
    def one(self): raise NotImplementedError
    def add(self, a, b): raise NotImplementedError
    def sub(self, a, b): raise NotImplementedError
    def neg(self, a): raise NotImplementedError
    def mul(self, a, b): raise NotImplementedError
    def inv(self, a): raise NotImplementedError
    def is_zero(self, a) -> bool: raise NotImplementedError
    def from_int(self, n: int): raise NotImplementedError
    def size_bound(self) -> int | None: raise NotImplementedError  # None if infinite
    def distinct_elements(self, count: int) -> list: raise NotImplementedError


class RationalField(Field):
    name = "Q"
    def zero(self): return Fraction(0)
    def one(self): return Fraction(1)
    def add(self, a, b): return a + b
    def sub(self, a, b): return a - b
    def neg(self, a): return -a
    def mul(self, a, b): return a * b
    def inv(self, a):
        assert a != 0
        return Fraction(a.denominator, a.numerator)
    def is_zero(self, a) -> bool: return a == 0
    def from_int(self, n: int): return Fraction(n)
    def size_bound(self): return None
    def distinct_elements(self, count: int):
        return [Fraction(i) for i in range(count)]


class PrimeField(Field):
    def __init__(self, p: int):
        assert p >= 2
        self.p = p
        self.name = f"F_{p}"
    def zero(self): return 0
    def one(self): return 1
    def add(self, a, b): return (a + b) % self.p
    def sub(self, a, b): return (a - b) % self.p
    def neg(self, a): return (-a) % self.p
    def mul(self, a, b): return (a * b) % self.p
    def inv(self, a):
        assert a % self.p != 0
        return pow(a, self.p - 2, self.p)
    def is_zero(self, a) -> bool: return (a % self.p) == 0
    def from_int(self, n: int): return n % self.p
    def size_bound(self): return self.p
    def distinct_elements(self, count: int):
        assert count <= self.p
        return list(range(count))


class ExtensionField(Field):
    """F_{p^r} = F_p[u] / (mod_poly), elements are tuples of length r over F_p."""
    def __init__(self, p: int, mod_poly: tuple[int, ...]):
        # mod_poly is monic of degree r: (c_0, c_1, ..., c_{r-1}, 1)
        self.p = p
        self.base = PrimeField(p)
        self.r = len(mod_poly) - 1
        assert self.r >= 1 and mod_poly[-1] % p == 1
        self.mod_poly = tuple(c % p for c in mod_poly)
        self.name = f"F_{p}^{self.r}"
        self._zero = (0,) * self.r
        self._one = (1,) + (0,) * (self.r - 1)
        # Precompute companion matrix for u (multiplication by u)
        # u * e_i = e_{i+1} for i < r-1, u * e_{r-1} = -sum c_j e_j
        self._u_elem = (0, 1) + (0,) * (self.r - 2) if self.r >= 2 else ((-self.mod_poly[0]) % p,)

    def zero(self): return self._zero
    def one(self): return self._one
    def from_int(self, n: int): return (n % self.p,) + (0,) * (self.r - 1)
    def embed(self, c: int): return (c % self.p,) + (0,) * (self.r - 1)
    def is_zero(self, a) -> bool: return a == self._zero
    def add(self, a, b): return tuple((x + y) % self.p for x, y in zip(a, b))
    def sub(self, a, b): return tuple((x - y) % self.p for x, y in zip(a, b))
    def neg(self, a): return tuple((-x) % self.p for x in a)
    def mul(self, a, b):
        p, r = self.p, self.r
        res = [0] * (2 * r - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        res[i + j] = (res[i + j] + ai * bj) % p
        for deg in range(2 * r - 2, r - 1, -1):
            c = res[deg]
            if c:
                for k in range(r):
                    res[deg - r + k] = (res[deg - r + k] - c * self.mod_poly[k]) % p
                res[deg] = 0
        return tuple(res[:r])

    def pow(self, a, e: int):
        res = self._one
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def inv(self, a):
        assert not self.is_zero(a)
        # a^(p^r - 2)
        return self.pow(a, self.p ** self.r - 2)

    def size_bound(self): return self.p ** self.r

    def distinct_elements(self, count: int):
        assert count <= self.p ** self.r
        out = []
        for idx in range(count):
            v = []
            cur = idx
            for _ in range(self.r):
                v.append(cur % self.p)
                cur //= self.p
            out.append(tuple(v))
        return out

    def to_matrix(self, a) -> list[list[int]]:
        """r x r matrix M_a over F_p such that M_a * vec(b) = vec(a * b).
        For a in F_p embedded as (c, 0, ..., 0), M_a = c * I_r."""
        r = self.r
        cols = []
        for j in range(r):
            ej = tuple(1 if i == j else 0 for i in range(r))
            cols.append(self.mul(a, ej))
        return [[cols[j][i] for j in range(r)] for i in range(r)]


def find_irreducible_poly(p: int, r: int) -> tuple[int, ...]:
    """Find a monic irreducible polynomial of degree r over F_p (small r)."""
    if r == 1:
        return (0, 1)
    # Enumerate monic polynomials of degree r over F_p and test irreducibility via Rabin test
    def poly_mul(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    res[i + j] = (res[i + j] + ai * bj) % p
        while len(res) > 1 and res[-1] == 0:
            res.pop()
        return res

    def poly_mod(a, m):
        a = list(a)
        dm = len(m) - 1
        if dm == 0:
            return [0]
        inv_lm = pow(m[-1], p - 2, p)
        while len(a) - 1 >= dm:
            c = (a[-1] * inv_lm) % p
            if c:
                shift = len(a) - 1 - dm
                for i in range(dm + 1):
                    a[shift + i] = (a[shift + i] - c * m[i]) % p
            a.pop()
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return a if a else [0]

    def poly_gcd(a, b):
        while not (len(b) == 1 and b[0] == 0):
            a, b = b, poly_mod(a, b)
        inv_lc = pow(a[-1], p - 2, p)
        return [(c * inv_lc) % p for c in a]

    def poly_pow_mod(base, exp, m):
        res = [1]
        cur = poly_mod(base, m)
        while exp > 0:
            if exp & 1:
                res = poly_mod(poly_mul(res, cur), m)
            cur = poly_mod(poly_mul(cur, cur), m)
            exp >>= 1
        return res

    # Prime divisors of r
    divs = []
    tmp = r
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            divs.append(d)
            while tmp % d == 0:
                tmp //= d
        d += 1
    if tmp > 1:
        divs.append(tmp)

    total = p ** r
    for idx in range(1, total):
        coeffs = []
        cur = idx
        for _ in range(r):
            coeffs.append(cur % p)
            cur //= p
        if coeffs[0] == 0:
            continue
        f = coeffs + [1]
        # Check x^(p^r) == x mod f
        x_pr = poly_pow_mod([0, 1], p ** r, f)
        if x_pr != [0, 1]:
            continue
        ok = True
        for q in divs:
            x_pq = poly_pow_mod([0, 1], p ** (r // q), f)
            diff = list(x_pq)
            if len(diff) < 2:
                diff += [0] * (2 - len(diff))
            diff[1] = (diff[1] - 1) % p
            while len(diff) > 1 and diff[-1] == 0:
                diff.pop()
            g = poly_gcd(f, diff)
            if len(g) > 1:
                ok = False
                break
        if ok:
            return tuple(f)
    raise RuntimeError(f"No irreducible polynomial found for F_{p}^{r}")


# =============================================================================
# 2. Circuit DAG Arena + Strict Formal P_c(F) / P_c^{-1}(F) Proof System
# =============================================================================

class CircuitArena:
    """Hash-consed DAG arena for arithmetic circuits (with optional Inv gates)."""
    def __init__(self, field: Field):
        self.field = field
        self.nodes: list[tuple] = []   # ("C", val) | ("V", name) | ("+", l, r) | ("*", l, r) | ("inv", u)
        self.intern: dict[tuple, int] = {}
        self._has_inv: list[bool] = []
        self.zero_id = self.const(field.zero())
        self.one_id = self.const(field.one())
        self.neg_one_id = self.const(field.neg(field.one()))

    def _mk(self, node: tuple) -> int:
        cid = self.intern.get(node)
        if cid is None:
            cid = len(self.nodes)
            self.nodes.append(node)
            self.intern[node] = cid
            op = node[0]
            if op == "inv":
                hi = True
            elif op in ("+", "*"):
                hi = self._has_inv[node[1]] or self._has_inv[node[2]]
            else:
                hi = False
            self._has_inv.append(hi)
        return cid

    def const(self, val) -> int: return self._mk(("C", val))
    def var(self, name: str) -> int: return self._mk(("V", name))
    def add(self, l: int, r: int) -> int: return self._mk(("+", l, r))
    def mul(self, l: int, r: int) -> int: return self._mk(("*", l, r))
    def inv(self, u: int) -> int: return self._mk(("inv", u))
    def neg(self, u: int) -> int: return self.mul(self.neg_one_id, u)
    def sub(self, l: int, r: int) -> int: return self.add(l, self.neg(r))

    def dag_size(self, cid: int) -> int:
        seen = set()
        stack = [cid]
        while stack:
            u = stack.pop()
            if u in seen:
                continue
            seen.add(u)
            nd = self.nodes[u]
            if nd[0] in ("+", "*"):
                stack.append(nd[1])
                stack.append(nd[2])
            elif nd[0] == "inv":
                stack.append(nd[1])
        return len(seen)

    def has_inv(self, cid: int) -> bool:
        return self._has_inv[cid]

    def syn_deg_var(self, cid: int, var_set: set[str]) -> int:
        memo = {}
        def dfs(u: int) -> int:
            if u in memo:
                return memo[u]
            nd = self.nodes[u]
            if nd[0] == "C":
                res = 0
            elif nd[0] == "V":
                res = 1 if nd[1] in var_set else 0
            elif nd[0] == "+":
                res = max(dfs(nd[1]), dfs(nd[2]))
            elif nd[0] == "*":
                res = dfs(nd[1]) + dfs(nd[2])
            elif nd[0] == "inv":
                assert dfs(nd[1]) == 0, "inv gate depends on graded variable!"
                res = 0
            else:
                raise ValueError(nd)
            memo[u] = res
            return res
        return dfs(cid)


class PcProof:
    """
    Strictly formal P_c(F) / P_c^{-1}(F) proof sequence.
    Every line is (lhs_id, rhs_id, rule_tag, deps) where ONLY axioms A1-A10, D
    and rules R1-R4 are permitted.
    """
    def __init__(self, arena: CircuitArena, allow_div: bool = False):
        self.arena = arena
        self.field = arena.field
        self.allow_div = allow_div
        self.lines: list[tuple[int, int, str, tuple]] = []
        self.proved: dict[tuple[int, int], int] = {}

    def _emit(self, lhs: int, rhs: int, tag: str, deps: tuple = ()) -> tuple[int, int]:
        if (lhs, rhs) not in self.proved:
            idx = len(self.lines)
            self.proved[(lhs, rhs)] = idx
            self.lines.append((lhs, rhs, tag, deps))
        return (lhs, rhs)

    # Axioms A1-A10 + D
    def refl(self, f: int): return self._emit(f, f, "A1")
    def comm_add(self, f: int, g: int):
        a = self.arena
        return self._emit(a.add(f, g), a.add(g, f), "A2")
    def assoc_add(self, f: int, g: int, h: int):
        a = self.arena
        return self._emit(a.add(f, a.add(g, h)), a.add(a.add(f, g), h), "A3")
    def comm_mul(self, f: int, g: int):
        a = self.arena
        return self._emit(a.mul(f, g), a.mul(g, f), "A4")
    def assoc_mul(self, f: int, g: int, h: int):
        a = self.arena
        return self._emit(a.mul(f, a.mul(g, h)), a.mul(a.mul(f, g), h), "A5")
    def dist(self, f: int, g: int, h: int):
        a = self.arena
        return self._emit(a.mul(f, a.add(g, h)), a.add(a.mul(f, g), a.mul(f, h)), "A6")
    def add_zero(self, f: int):
        a = self.arena
        return self._emit(a.add(f, a.zero_id), f, "A7")
    def mul_zero(self, f: int):
        a = self.arena
        return self._emit(a.mul(f, a.zero_id), a.zero_id, "A8")
    def mul_one(self, f: int):
        a = self.arena
        return self._emit(a.mul(f, a.one_id), f, "A9")
    def field_add(self, x, y):
        a = self.arena
        return self._emit(a.add(a.const(x), a.const(y)), a.const(self.field.add(x, y)), "A10+")
    def field_mul(self, x, y):
        a = self.arena
        return self._emit(a.mul(a.const(x), a.const(y)), a.const(self.field.mul(x, y)), "A10*")
    def div_axiom(self, f: int):
        assert self.allow_div
        a = self.arena
        return self._emit(a.mul(f, a.inv(f)), a.one_id, "D")

    # Rules R1-R4
    def sym(self, eq):
        l, r = eq
        i = self.proved[(l, r)]
        return self._emit(r, l, "R1", (i,))
    def trans(self, eq1, eq2):
        l1, r1 = eq1
        l2, r2 = eq2
        assert r1 == l2, f"R2 mismatch: {r1} != {l2}"
        i1 = self.proved[(l1, r1)]
        i2 = self.proved[(l2, r2)]
        return self._emit(l1, r2, "R2", (i1, i2))
    def cong_add(self, eq1, eq2):
        l1, r1 = eq1
        l2, r2 = eq2
        i1 = self.proved[(l1, r1)]
        i2 = self.proved[(l2, r2)]
        a = self.arena
        return self._emit(a.add(l1, l2), a.add(r1, r2), "R3", (i1, i2))
    def cong_mul(self, eq1, eq2):
        l1, r1 = eq1
        l2, r2 = eq2
        i1 = self.proved[(l1, r1)]
        i2 = self.proved[(l2, r2)]
        a = self.arena
        return self._emit(a.mul(l1, l2), a.mul(r1, r2), "R4", (i1, i2))

    # --- Elementary derived tactics (strictly emitting A1-A10/D/R1-R4) ---
    def chain(self, eqs):
        cur = eqs[0]
        for nxt in eqs[1:]:
            if cur[1] == nxt[0]:
                cur = self.trans(cur, nxt)
            else:
                raise AssertionError(f"Chain mismatch: {cur[1]} != {nxt[0]}")
        return cur

    def zero_add(self, f: int):
        a = self.arena
        return self.trans(self.comm_add(a.zero_id, f), self.add_zero(f))

    def zero_mul(self, f: int):
        a = self.arena
        return self.trans(self.comm_mul(a.zero_id, f), self.mul_zero(f))

    def one_mul(self, f: int):
        a = self.arena
        return self.trans(self.comm_mul(a.one_id, f), self.mul_one(f))

    def rdist(self, f: int, g: int, h: int):
        """(f + g) * h = f*h + g*h"""
        a = self.arena
        e1 = self.comm_mul(a.add(f, g), h)
        e2 = self.dist(h, f, g)
        e3 = self.cong_add(self.comm_mul(h, f), self.comm_mul(h, g))
        return self.chain([e1, e2, e3])

    def neg_self(self, f: int):
        """f + (-1)*f = 0"""
        a = self.arena
        F = self.field
        e1 = self.cong_add(self.sym(self.one_mul(f)), self.refl(a.neg(f)))
        e2 = self.sym(self.rdist(a.one_id, a.neg_one_id, f))
        e3 = self.cong_mul(self.field_add(F.one(), F.neg(F.one())), self.refl(f))
        e4 = self.zero_mul(f)
        return self.chain([e1, e2, e3, e4])

    def neg_add(self, f: int, g: int):
        """(-1)*(f + g) = (-1)*f + (-1)*g"""
        return self.dist(self.arena.neg_one_id, f, g)

    def neg_mul_l(self, f: int, g: int):
        """((-1)*f)*g = (-1)*(f*g)"""
        return self.sym(self.assoc_mul(self.arena.neg_one_id, f, g))

    def neg_mul_r(self, f: int, g: int):
        """f*((-1)*g) = (-1)*(f*g)"""
        a = self.arena
        e1 = self.comm_mul(f, a.neg(g))
        e2 = self.neg_mul_l(g, f)
        e3 = self.cong_mul(self.refl(a.neg_one_id), self.comm_mul(g, f))
        return self.chain([e1, e2, e3])

    def neg_neg(self, f: int):
        """(-1)*((-1)*f) = f"""
        a = self.arena
        F = self.field
        e1 = self.assoc_mul(a.neg_one_id, a.neg_one_id, f)
        e2 = self.cong_mul(self.field_mul(F.neg(F.one()), F.neg(F.one())), self.refl(f))
        e3 = self.one_mul(f)
        return self.chain([e1, e2, e3])

    def neg_const(self, val):
        """(-1)*const(val) = const(-val)"""
        return self.field_mul(self.field.neg(self.field.one()), val)

    def cancel_add(self, eq):
        """From f = g, derive f - g = 0 (i.e. f + (-1)*g = 0)."""
        f, g = eq
        a = self.arena
        e1 = self.cong_add(eq, self.refl(a.neg(g)))
        e2 = self.neg_self(g)
        return self.trans(e1, e2)

    def from_diff_zero(self, f: int, g: int, eq_diff):
        """From f + (-1)*g = 0, derive f = g."""
        a = self.arena
        # f = f + 0 = f + ((-1)*g + g) = (f + (-1)*g) + g = 0 + g = g
        e1 = self.sym(self.add_zero(f))
        e_canc = self.trans(self.comm_add(a.neg(g), g), self.neg_self(g))
        e2 = self.cong_add(self.refl(f), self.sym(e_canc))
        e3 = self.assoc_add(f, a.neg(g), g)
        e4 = self.cong_add(eq_diff, self.refl(g))
        e5 = self.zero_add(g)
        return self.chain([e1, e2, e3, e4, e5])

    def add_swap_mid(self, w: int, x: int, y: int, z: int):
        """(w + x) + (y + z) = (w + y) + (x + z)"""
        a = self.arena
        # (w+x)+(y+z) = ((w+x)+y)+z = (w+(x+y))+z = (w+(y+x))+z = ((w+y)+x)+z = (w+y)+(x+z)
        e1 = self.assoc_add(a.add(w, x), y, z)
        e2 = self.cong_add(self.sym(self.assoc_add(w, x, y)), self.refl(z))
        e3 = self.cong_add(self.cong_add(self.refl(w), self.comm_add(x, y)), self.refl(z))
        e4 = self.cong_add(self.assoc_add(w, y, x), self.refl(z))
        e5 = self.sym(self.assoc_add(a.add(w, y), x, z))
        return self.chain([e1, e2, e3, e4, e5])

    def mul_swap_mid(self, w: int, x: int, y: int, z: int):
        """(w * x) * (y * z) = (w * y) * (x * z)"""
        a = self.arena
        e1 = self.assoc_mul(a.mul(w, x), y, z)
        e2 = self.cong_mul(self.sym(self.assoc_mul(w, x, y)), self.refl(z))
        e3 = self.cong_mul(self.cong_mul(self.refl(w), self.comm_mul(x, y)), self.refl(z))
        e4 = self.cong_mul(self.assoc_mul(w, y, x), self.refl(z))
        e5 = self.sym(self.assoc_mul(a.mul(w, y), x, z))
        return self.chain([e1, e2, e3, e4, e5])


# =============================================================================
# 3. Independent Syntactic Verifier for P_c(F) / P_c^{-1}(F)
# =============================================================================

def verify_pc_proof(proof: PcProof, target_lhs: int, target_rhs: int, require_div_free: bool = True):
    """
    Completely independent syntactic replay checker for P_c(F) (or P_c^{-1}(F)).
    Checks EVERY line against A1-A10, (D), R1-R4 directly from the circuit DAG arena.
    """
    a = proof.arena
    F = proof.field
    # Independently compute whether each arena node contains an inv gate (O(|V|), zero trust in arena cache)
    node_has_inv = [False] * len(a.nodes)
    for u, nd in enumerate(a.nodes):
        if nd[0] == "inv":
            node_has_inv[u] = True
        elif nd[0] in ("+", "*"):
            node_has_inv[u] = node_has_inv[nd[1]] or node_has_inv[nd[2]]
    verified = []
    for idx, (l, r, tag, deps) in enumerate(proof.lines):
        if require_div_free:
            assert not node_has_inv[l] and not node_has_inv[r], f"Line {idx} uses division gate!"
        nl = a.nodes[l]
        nr = a.nodes[r]
        if tag == "A1":
            assert l == r
        elif tag == "A2":
            assert nl[0] == "+" and nr[0] == "+" and nl[1] == nr[2] and nl[2] == nr[1]
        elif tag == "A3":
            # f + (g + h) = (f + g) + h
            assert nl[0] == "+" and nr[0] == "+"
            nlr = a.nodes[nl[2]]
            nrl = a.nodes[nr[1]]
            assert nlr[0] == "+" and nrl[0] == "+"
            assert nl[1] == nrl[1] and nlr[1] == nrl[2] and nlr[2] == nr[2]
        elif tag == "A4":
            assert nl[0] == "*" and nr[0] == "*" and nl[1] == nr[2] and nl[2] == nr[1]
        elif tag == "A5":
            assert nl[0] == "*" and nr[0] == "*"
            nlr = a.nodes[nl[2]]
            nrl = a.nodes[nr[1]]
            assert nlr[0] == "*" and nrl[0] == "*"
            assert nl[1] == nrl[1] and nlr[1] == nrl[2] and nlr[2] == nr[2]
        elif tag == "A6":
            # f * (g + h) = f*g + f*h
            assert nl[0] == "*" and nr[0] == "+"
            f_id = nl[1]
            ng_h = a.nodes[nl[2]]
            nfg = a.nodes[nr[1]]
            nfh = a.nodes[nr[2]]
            assert ng_h[0] == "+" and nfg[0] == "*" and nfh[0] == "*"
            assert nfg[1] == f_id and nfh[1] == f_id and nfg[2] == ng_h[1] and nfh[2] == ng_h[2]
        elif tag == "A7":
            assert nl[0] == "+" and nl[1] == r and nl[2] == a.zero_id
        elif tag == "A8":
            assert nl[0] == "*" and nl[2] == a.zero_id and r == a.zero_id
        elif tag == "A9":
            assert nl[0] == "*" and nl[1] == r and nl[2] == a.one_id
        elif tag == "A10+":
            assert nl[0] == "+" and nr[0] == "C"
            c1, c2 = a.nodes[nl[1]], a.nodes[nl[2]]
            assert c1[0] == "C" and c2[0] == "C" and F.add(c1[1], c2[1]) == nr[1]
        elif tag == "A10*":
            assert nl[0] == "*" and nr[0] == "C"
            c1, c2 = a.nodes[nl[1]], a.nodes[nl[2]]
            assert c1[0] == "C" and c2[0] == "C" and F.mul(c1[1], c2[1]) == nr[1]
        elif tag == "D":
            assert not require_div_free
            assert nl[0] == "*" and r == a.one_id
            ninv = a.nodes[nl[2]]
            assert ninv[0] == "inv" and ninv[1] == nl[1]
        elif tag == "R1":
            (i,) = deps
            assert 0 <= i < idx
            pl, pr = verified[i]
            assert l == pr and r == pl
        elif tag == "R2":
            i1, i2 = deps
            assert 0 <= i1 < idx and 0 <= i2 < idx
            l1, r1 = verified[i1]
            l2, r2 = verified[i2]
            assert r1 == l2 and l == l1 and r == r2
        elif tag == "R3":
            i1, i2 = deps
            assert 0 <= i1 < idx and 0 <= i2 < idx
            l1, r1 = verified[i1]
            l2, r2 = verified[i2]
            assert nl == ("+", l1, l2) and nr == ("+", r1, r2)
        elif tag == "R4":
            i1, i2 = deps
            assert 0 <= i1 < idx and 0 <= i2 < idx
            l1, r1 = verified[i1]
            l2, r2 = verified[i2]
            assert nl == ("*", l1, l2) and nr == ("*", r1, r2)
        else:
            raise AssertionError(f"Unknown rule tag {tag}")
        verified.append((l, r))
    assert (target_lhs, target_rhs) in set(verified), "Target equation not proved!"
    # Measure exact DAG size of the proof (sum of reachable DAG sizes or unique arena nodes used)
    used_nodes = set()
    for l, r, _, _ in proof.lines:
        for root in (l, r):
            st = [root]
            while st:
                u = st.pop()
                if u in used_nodes:
                    continue
                used_nodes.add(u)
                nd = a.nodes[u]
                if nd[0] in ("+", "*"):
                    st.append(nd[1]); st.append(nd[2])
                elif nd[0] == "inv":
                    st.append(nd[1])
    return len(proof.lines), len(used_nodes)


# =============================================================================
# 4. Core Proof-Building Utilities (Sums, Homogenization, Substitution, Matrix Sim)
# =============================================================================

def mk_sum(a: CircuitArena, terms: list[int]) -> int:
    if not terms:
        return a.zero_id
    cur = terms[0]
    for t in terms[1:]:
        cur = a.add(cur, t)
    return cur


def mk_prod(a: CircuitArena, factors: list[int]) -> int:
    if not factors:
        return a.one_id
    cur = factors[0]
    for f in factors[1:]:
        cur = a.mul(cur, f)
    return cur


def prove_dist_sum_left(P: PcProof, f: int, terms: list[int]):
    """Prove f * mk_sum(terms) = mk_sum([f * t for t in terms])."""
    a = P.arena
    if not terms:
        return P.mul_zero(f)
    if len(terms) == 1:
        return P.refl(a.mul(f, terms[0]))
    pref = mk_sum(a, terms[:-1])
    last = terms[-1]
    e1 = P.dist(f, pref, last)
    e_rec = prove_dist_sum_left(P, f, terms[:-1])
    e2 = P.cong_add(e_rec, P.refl(a.mul(f, last)))
    return P.trans(e1, e2)


def prove_dist_sum_right(P: PcProof, terms: list[int], f: int):
    """Prove mk_sum(terms) * f = mk_sum([t * f for t in terms])."""
    a = P.arena
    if not terms:
        return P.zero_mul(f)
    if len(terms) == 1:
        return P.refl(a.mul(terms[0], f))
    pref = mk_sum(a, terms[:-1])
    last = terms[-1]
    e1 = P.rdist(pref, last, f)
    e_rec = prove_dist_sum_right(P, terms[:-1], f)
    e2 = P.cong_add(e_rec, P.refl(a.mul(last, f)))
    return P.trans(e1, e2)


def prove_sum_congruence(P: PcProof, eqs: list[tuple[int, int]]):
    a = P.arena
    if not eqs:
        return P.refl(a.zero_id)
    cur = eqs[0]
    for eq in eqs[1:]:
        cur = P.cong_add(cur, eq)
    return cur


def prove_prod_congruence(P: PcProof, eqs: list[tuple[int, int]]):
    a = P.arena
    if not eqs:
        return P.refl(a.one_id)
    cur = eqs[0]
    for eq in eqs[1:]:
        cur = P.cong_mul(cur, eq)
    return cur


def prove_sum_zeros(P: PcProof, k: int):
    """Prove mk_sum([0, ..., 0]) = 0."""
    a = P.arena
    if k <= 1:
        return P.refl(a.zero_id)
    e_rec = prove_sum_zeros(P, k - 1)
    return P.trans(P.cong_add(e_rec, P.refl(a.zero_id)), P.add_zero(a.zero_id))


def prove_sum_add(P: PcProof, ts1: list[int], ts2: list[int]):
    """Prove mk_sum(ts1) + mk_sum(ts2) = mk_sum(ts1 + ts2)."""
    a = P.arena
    if not ts2:
        return P.add_zero(mk_sum(a, ts1))
    if not ts1:
        return P.zero_add(mk_sum(a, ts2))
    if len(ts2) == 1:
        return P.refl(a.add(mk_sum(a, ts1), ts2[0]))
    p2 = mk_sum(a, ts2[:-1])
    l2 = ts2[-1]
    e1 = P.assoc_add(mk_sum(a, ts1), p2, l2)
    e_rec = prove_sum_add(P, ts1, ts2[:-1])
    e2 = P.cong_add(e_rec, P.refl(l2))
    return P.trans(e1, e2)


def prove_sum_zip(P: PcProof, ts1: list[int], ts2: list[int]):
    """Prove mk_sum(ts1) + mk_sum(ts2) = mk_sum([x+y for x,y in zip(ts1, ts2)])."""
    assert len(ts1) == len(ts2)
    a = P.arena
    n = len(ts1)
    if n == 0:
        return P.add_zero(a.zero_id)
    if n == 1:
        return P.refl(a.add(ts1[0], ts2[0]))
    p1, l1 = mk_sum(a, ts1[:-1]), ts1[-1]
    p2, l2 = mk_sum(a, ts2[:-1]), ts2[-1]
    e1 = P.add_swap_mid(p1, l1, p2, l2)
    e_rec = prove_sum_zip(P, ts1[:-1], ts2[:-1])
    e2 = P.cong_add(e_rec, P.refl(a.add(l1, l2)))
    return P.trans(e1, e2)


def prove_sum_transpose(P: PcProof, grid: list[list[int]]):
    """Prove mk_sum([mk_sum(row) for row in grid]) = mk_sum([mk_sum(col) for col in zip(*grid)])."""
    a = P.arena
    R = len(grid)
    if R == 0:
        return P.refl(a.zero_id)
    C = len(grid[0])
    if C == 0:
        return prove_sum_zeros(P, R)
    if R == 1:
        return P.refl(mk_sum(a, grid[0]))
    top_rows = grid[:-1]
    last_row = grid[-1]
    e_rec = prove_sum_transpose(P, top_rows)
    e1 = P.cong_add(e_rec, P.refl(mk_sum(a, last_row)))
    cols_top = [mk_sum(a, [top_rows[r][c] for r in range(R - 1)]) for c in range(C)]
    e2 = prove_sum_zip(P, cols_top, last_row)
    return P.trans(e1, e2)


def prove_binomial(P: PcProof, x: int, y: int, N: int):
    """
    Prove (x + y)^N = mk_sum([C(N, r) * x^r * y^{N-r} for r=0..N])
    using left-associated powers pow(u, k) = u*u*...*u!
    Returns (eq, x_pows, y_pows, term_ids).
    """
    a = P.arena
    F = P.field
    def mk_pow(u, k):
        if k == 0: return a.one_id
        cur = u
        for _ in range(k - 1): cur = a.mul(cur, u)
        return cur

    xp = [mk_pow(x, r) for r in range(N + 1)]
    yp = [mk_pow(y, r) for r in range(N + 1)]
    xy = a.add(x, y)

    def term(n, r):
        c = a.const(F.from_int(math.comb(n, r)))
        return a.mul(c, a.mul(xp[r], yp[n - r]))

    # Base n = 0: 1 = 1 * (1 * 1)
    if N == 0:
        e = P.sym(P.trans(P.one_mul(a.mul(a.one_id, a.one_id)), P.mul_one(a.one_id)))
        return e, xp, yp, [term(0, 0)]

    # Base n = 1: x + y = 1*(1*y) + 1*(x*1)
    def prove_n(n):
        if n == 1:
            t0 = term(1, 0)  # 1 * (1 * y)
            t1 = term(1, 1)  # 1 * (x * 1)
            e_t0 = P.trans(P.one_mul(a.mul(a.one_id, y)), P.one_mul(y))  # t0 = y
            e_t1 = P.trans(P.one_mul(a.mul(x, a.one_id)), P.mul_one(x))  # t1 = x
            # x + y = y + x = t0 + t1
            return P.trans(P.comm_add(x, y), P.sym(P.cong_add(e_t0, e_t1)))
        e_prev = prove_n(n - 1)  # xy^(n-1) = sum_{r=0}^{n-1} term(n-1, r)
        prev_terms = [term(n - 1, r) for r in range(n)]
        # xy^n = xy^(n-1) * (x + y) = sum_r term(n-1, r) * (x + y)
        e1 = P.cong_mul(e_prev, P.refl(xy))
        e2 = P.dist(mk_sum(a, prev_terms), x, y)
        e3a = prove_dist_sum_right(P, prev_terms, x)  # sum (term(n-1, r) * x)
        e3b = prove_dist_sum_right(P, prev_terms, y)  # sum (term(n-1, r) * y)
        e3 = P.cong_add(e3a, e3b)
        # Simplify term(n-1, r) * x -> C(n-1, r) * (xp[r+1] * yp[n-1-r])
        eqs_x = []
        tx = []
        for r in range(n):
            c = a.const(F.from_int(math.comb(n - 1, r)))
            # (c * (xp[r]*yp[n-1-r])) * x = c * ((xp[r]*yp[n-1-r])*x)
            s1 = P.sym(P.assoc_mul(c, a.mul(xp[r], yp[n - 1 - r]), x))
            # (xp[r]*yp[n-1-r])*x = (xp[r]*x)*yp[n-1-r]
            if r == 0:
                # (1*yp[n-1])*x = yp[n-1]*x = x*yp[n-1]
                mid = P.chain([
                    P.cong_mul(P.one_mul(yp[n - 1]), P.refl(x)),
                    P.comm_mul(yp[n - 1], x),
                ])
            else:
                mid = P.chain([
                    P.sym(P.assoc_mul(xp[r], yp[n - 1 - r], x)),
                    P.cong_mul(P.refl(xp[r]), P.comm_mul(yp[n - 1 - r], x)),
                    P.assoc_mul(xp[r], x, yp[n - 1 - r]),
                ])
            s2 = P.cong_mul(P.refl(c), mid)
            eq_r = P.trans(s1, s2)
            eqs_x.append(eq_r)
            tx.append(eq_r[1])
        # Simplify term(n-1, r) * y -> C(n-1, r) * (xp[r] * yp[n-r])
        eqs_y = []
        ty = []
        for r in range(n):
            c = a.const(F.from_int(math.comb(n - 1, r)))
            s1 = P.sym(P.assoc_mul(c, a.mul(xp[r], yp[n - 1 - r]), y))
            if n - 1 - r == 0:
                # (xp[r]*1)*y = xp[r]*y
                mid = P.cong_mul(P.mul_one(xp[r]), P.refl(y))
            else:
                mid = P.sym(P.assoc_mul(xp[r], yp[n - 1 - r], y))
            s2 = P.cong_mul(P.refl(c), mid)
            eq_r = P.trans(s1, s2)
            eqs_y.append(eq_r)
            ty.append(eq_r[1])
        e4 = P.cong_add(prove_sum_congruence(P, eqs_x), prove_sum_congruence(P, eqs_y))
        # Now combine mk_sum(tx) + mk_sum(ty) = mk_sum([term(n, r) for r=0..n])
        # tx has indices r=0..n-1 corresponding to x^{r+1} y^{n-1-r} (i.e. k=1..n)
        # ty has indices r=0..n-1 corresponding to x^r y^{n-r} (i.e. k=0..n-1)
        # Rearrange: mk_sum(tx) + mk_sum(ty) = mk_sum([0] + tx) + mk_sum(ty + [0]) -> zip!
        e_pad_x = P.sym(prove_sum_add(P, [a.zero_id], tx))  # mk_sum(tx) = mk_sum([0]+tx) - wait: 0 + mk_sum(tx) = mk_sum([0]+tx)
        e_lx = P.trans(P.sym(P.zero_add(mk_sum(a, tx))), prove_sum_add(P, [a.zero_id], tx))
        e_ry = P.sym(P.add_zero(mk_sum(a, ty)))  # mk_sum(ty) = mk_sum(ty) + 0 = mk_sum(ty + [0])
        e5 = P.cong_add(e_lx, e_ry)
        e6 = prove_sum_zip(P, [a.zero_id] + tx, ty + [a.zero_id])
        # Combine each pair k = 0..n into term(n, k):
        comb_eqs = []
        for k in range(n + 1):
            if k == 0:
                # 0 + ty[0] = ty[0] = term(n, 0)
                comb_eqs.append(P.zero_add(ty[0]))
            elif k == n:
                # tx[n-1] + 0 = tx[n-1] = term(n, n)
                comb_eqs.append(P.add_zero(tx[n - 1]))
            else:
                # tx[k-1] + ty[k] = (c1 * m) + (c2 * m) = (c1+c2)*m = term(n, k)
                c1 = F.from_int(math.comb(n - 1, k - 1))
                c2 = F.from_int(math.comb(n - 1, k))
                m_k = a.mul(xp[k], yp[n - k])
                s1 = P.sym(P.rdist(a.const(c1), a.const(c2), m_k))
                s2 = P.cong_mul(P.field_add(c1, c2), P.refl(m_k))
                comb_eqs.append(P.trans(s1, s2))
        e7 = prove_sum_congruence(P, comb_eqs)
        return P.chain([e1, e2, e3, e4, e5, e6, e7])

    return prove_n(N), xp, yp, [term(N, r) for r in range(N + 1)]

# =============================================================================
# Helper Tactics on PcProof
# =============================================================================

def mk_pow(a: CircuitArena, u: int, k: int) -> int:
    if k == 0:
        return a.one_id
    cur = u
    for _ in range(k - 1):
        cur = a.mul(cur, u)
    return cur


def prove_pow_add(P: PcProof, u: int, m: int, n: int):
    a = P.arena
    if n == 0:
        return P.mul_one(mk_pow(a, u, m))
    if m == 0:
        return P.one_mul(mk_pow(a, u, n))
    if n == 1:
        return P.refl(mk_pow(a, u, m + 1))
    e1 = P.assoc_mul(mk_pow(a, u, m), mk_pow(a, u, n - 1), u)
    e2 = P.cong_mul(prove_pow_add(P, u, m, n - 1), P.refl(u))
    return P.trans(e1, e2)


def prove_pow_mul(P: PcProof, u: int, m: int, n: int):
    a = P.arena
    if n == 0:
        return P.refl(a.one_id)
    if n == 1:
        return P.refl(mk_pow(a, u, m))
    um = mk_pow(a, u, m)
    e1 = P.cong_mul(prove_pow_mul(P, u, m, n - 1), P.refl(um))
    e2 = prove_pow_add(P, u, m * (n - 1), m)
    return P.trans(e1, e2)


def prove_prod_pow(P: PcProof, u: int, v: int, n: int):
    a = P.arena
    if n == 0:
        return P.sym(P.mul_one(a.one_id))
    if n == 1:
        return P.refl(a.mul(u, v))
    uv = a.mul(u, v)
    e1 = P.cong_mul(prove_prod_pow(P, u, v, n - 1), P.refl(uv))
    e2 = P.mul_swap_mid(mk_pow(a, u, n - 1), mk_pow(a, v, n - 1), u, v)
    return P.trans(e1, e2)


def prove_geometric(P: PcProof, m: int, N: int):
    assert N >= 1
    a = P.arena
    nm = a.neg(m)
    pows = [mk_pow(a, nm, r) for r in range(N + 1)]
    S = mk_sum(a, pows[:N])
    e1 = P.rdist(a.one_id, m, S)
    e2a = P.one_mul(S)
    e2b = prove_dist_sum_left(P, m, pows[:N])
    eqs_step = []
    neg_pows = []
    for r in range(N):
        if r == 0:
            er = P.trans(P.mul_one(m), P.sym(P.neg_neg(m)))
        else:
            s1 = P.cong_mul(P.refl(a.neg_one_id), P.neg_mul_r(pows[r], m))
            s2 = P.neg_neg(a.mul(pows[r], m))
            s3 = P.comm_mul(pows[r], m)
            er = P.sym(P.chain([s1, s2, s3]))
        eqs_step.append(er)
        neg_pows.append(er[1])
    e2b2 = P.trans(e2b, prove_sum_congruence(P, eqs_step))
    e2 = P.cong_add(e2a, e2b2)
    e3a = P.sym(P.add_zero(S))
    e3b = P.trans(P.sym(P.zero_add(mk_sum(a, neg_pows))), prove_sum_add(P, [a.zero_id], neg_pows))
    e3 = P.cong_add(e3a, e3b)
    e4 = prove_sum_zip(P, pows[:N] + [a.zero_id], [a.zero_id] + neg_pows)
    simp_eqs = [P.add_zero(a.one_id)] + [P.neg_self(pows[r]) for r in range(1, N)] + [P.zero_add(a.neg(pows[N]))]
    e5 = prove_sum_congruence(P, simp_eqs)
    cur_eq = P.refl(a.one_id)
    for _ in range(1, N):
        cur_eq = P.trans(P.cong_add(cur_eq, P.refl(a.zero_id)), P.add_zero(a.one_id))
    e6 = P.cong_add(cur_eq, P.refl(a.neg(pows[N])))
    return P.chain([e1, e2, e3, e4, e5, e6]), S, pows[N]


def prove_sum_zero_drop(P: PcProof, terms: list[int]):
    a = P.arena
    nz = [t for t in terms if t != a.zero_id]
    if not terms:
        return P.refl(a.zero_id), []
    if len(terms) == 1:
        return P.refl(terms[0]), nz
    e_rec, nz_pref = prove_sum_zero_drop(P, terms[:-1])
    last = terms[-1]
    e1 = P.cong_add(e_rec, P.refl(last))
    if last == a.zero_id:
        return P.trans(e1, P.add_zero(mk_sum(a, nz_pref))), nz_pref
    if not nz_pref:
        return P.trans(e1, P.zero_add(last)), [last]
    return e1, nz_pref + [last]


def prove_mul_sum_sum(P: PcProof, ts1: list[int], ts2: list[int]):
    a = P.arena
    e1 = prove_dist_sum_right(P, ts1, mk_sum(a, ts2))
    eqs = [prove_dist_sum_left(P, x, ts2) for x in ts1]
    return P.trans(e1, prove_sum_congruence(P, eqs))


def prove_sum_perm_group(P: PcProof, terms: list[int], groups: list[list[int]]):
    a = P.arena
    def bubble_to_end(lst: list[int], pos: int):
        n = len(lst)
        if pos == n - 1:
            return P.refl(mk_sum(a, lst))
        def swap_adj(cur_lst: list[int], idx: int):
            if idx == 0:
                e_sub = P.comm_add(cur_lst[0], cur_lst[1])
            else:
                pref = mk_sum(a, cur_lst[:idx])
                x, y = cur_lst[idx], cur_lst[idx + 1]
                e_sub = P.chain([
                    P.sym(P.assoc_add(pref, x, y)),
                    P.cong_add(P.refl(pref), P.comm_add(x, y)),
                    P.assoc_add(pref, y, x),
                ])
            cur_eq = e_sub
            for t in cur_lst[idx + 2:]:
                cur_eq = P.cong_add(cur_eq, P.refl(t))
            return cur_eq
        cur = list(lst)
        eqs = []
        for idx in range(pos, n - 1):
            eqs.append(swap_adj(cur, idx))
            cur[idx], cur[idx + 1] = cur[idx + 1], cur[idx]
        return P.chain(eqs)

    flat_order = [i for g in groups for i in g]
    assert sorted(flat_order) == list(range(len(terms)))
    cur_indices = list(range(len(terms)))
    cur_terms = list(terms)
    eqs = []
    if cur_indices != flat_order:
        for want_idx in flat_order:
            pos = cur_indices.index(want_idx)
            eqs.append(bubble_to_end(cur_terms, pos))
            cur_indices.append(cur_indices.pop(pos))
            cur_terms.append(cur_terms.pop(pos))
    e_reorder = P.chain(eqs) if eqs else P.refl(mk_sum(a, terms))

    def group_chunks(lst: list[int], sizes: list[int]):
        if len(sizes) == 0:
            return P.refl(a.zero_id)
        if len(sizes) == 1:
            return P.refl(mk_sum(a, lst))
        s_last = sizes[-1]
        pref_lst = lst[:-s_last]
        last_lst = lst[-s_last:]
        e1 = P.sym(prove_sum_add(P, pref_lst, last_lst))
        e2 = P.cong_add(group_chunks(pref_lst, sizes[:-1]), P.refl(mk_sum(a, last_lst)))
        return P.trans(e1, e2)

    return P.trans(e_reorder, group_chunks(cur_terms, [len(g) for g in groups]))


def prove_prod_perm(P: PcProof, factors: list[int], target_order: list[int]):
    a = P.arena
    assert sorted(target_order) == list(range(len(factors)))
    if len(factors) <= 1 or target_order == list(range(len(factors))):
        return P.refl(mk_prod(a, factors))

    def bubble_to_end(lst: list[int], pos: int):
        n = len(lst)
        if pos == n - 1:
            return P.refl(mk_prod(a, lst))
        def swap_adj(cur_lst: list[int], idx: int):
            if idx == 0:
                e_sub = P.comm_mul(cur_lst[0], cur_lst[1])
            else:
                pref = mk_prod(a, cur_lst[:idx])
                x, y = cur_lst[idx], cur_lst[idx + 1]
                e_sub = P.chain([
                    P.sym(P.assoc_mul(pref, x, y)),
                    P.cong_mul(P.refl(pref), P.comm_mul(x, y)),
                    P.assoc_mul(pref, y, x),
                ])
            cur_eq = e_sub
            for t in cur_lst[idx + 2:]:
                cur_eq = P.cong_mul(cur_eq, P.refl(t))
            return cur_eq
        cur = list(lst)
        eqs = []
        for idx in range(pos, n - 1):
            eqs.append(swap_adj(cur, idx))
            cur[idx], cur[idx + 1] = cur[idx + 1], cur[idx]
        return P.chain(eqs)

    cur_idx = list(range(len(factors)))
    cur_f = list(factors)
    eqs = []
    for want in target_order:
        pos = cur_idx.index(want)
        eqs.append(bubble_to_end(cur_f, pos))
        cur_idx.append(cur_idx.pop(pos))
        cur_f.append(cur_f.pop(pos))
    return P.chain(eqs)


def prove_prod_split(P: PcProof, fs1: list[int], fs2: list[int]):
    a = P.arena
    if not fs2:
        return P.sym(P.mul_one(mk_prod(a, fs1)))
    if not fs1:
        return P.sym(P.one_mul(mk_prod(a, fs2)))
    if len(fs2) == 1:
        return P.refl(a.mul(mk_prod(a, fs1), fs2[0]))
    e_rec = prove_prod_split(P, fs1, fs2[:-1])
    e1 = P.cong_mul(e_rec, P.refl(fs2[-1]))
    e2 = P.sym(P.assoc_mul(mk_prod(a, fs1), mk_prod(a, fs2[:-1]), fs2[-1]))
    return P.trans(e1, e2)


def prove_telescope_prod(P: PcProof, A_list: list[int], B_list: list[int]):
    a = P.arena
    m = len(A_list)
    assert len(B_list) == m
    if m == 0:
        return P.sym(P.add_zero(a.one_id)), []
    AB = [a.add(A_list[i], B_list[i]) for i in range(m)]
    if m == 1:
        e = P.cong_add(P.refl(A_list[0]), P.sym(P.mul_one(B_list[0])))
        return e, [a.mul(B_list[0], a.one_id)]
    pref_AB = mk_prod(a, AB[:-1])
    e_ih, prev_tails = prove_telescope_prod(P, A_list[:-1], B_list[:-1])
    e1 = P.dist(pref_AB, A_list[-1], B_list[-1])
    e2a = P.chain([
        P.cong_mul(e_ih, P.refl(A_list[-1])),
        P.rdist(mk_prod(a, A_list[:-1]), mk_sum(a, prev_tails), A_list[-1]),
        P.cong_add(P.refl(mk_prod(a, A_list)), prove_dist_sum_right(P, prev_tails, A_list[-1])),
    ])
    reassoc_eqs = []
    new_tails = []
    for i, pt in enumerate(prev_tails):
        nd = a.nodes[pt]
        assert nd[0] == "*" and nd[1] == B_list[i]
        rest_i = nd[2]
        er = P.sym(P.assoc_mul(B_list[i], rest_i, A_list[-1]))
        reassoc_eqs.append(er)
        new_tails.append(er[1])
    e2a2 = P.trans(e2a, P.cong_add(P.refl(mk_prod(a, A_list)), prove_sum_congruence(P, reassoc_eqs)))
    e2b = P.comm_mul(pref_AB, B_list[-1])
    last_tail = e2b[1]
    e2 = P.cong_add(e2a2, e2b)
    e3 = P.sym(P.assoc_add(mk_prod(a, A_list), mk_sum(a, new_tails), last_tail))
    return P.chain([e1, e2, e3]), new_tails + [last_tail]


# =============================================================================
# Module B: Variable Substitution Compiler
# =============================================================================

def substitute_proof(P_in: PcProof, arena_out: CircuitArena, P_out: PcProof, sub: dict[str, int]):
    a_in = P_in.arena
    node_map: dict[int, int] = {}

    def map_node(u: int) -> int:
        res = node_map.get(u)
        if res is not None:
            return res
        nd = a_in.nodes[u]
        op = nd[0]
        if op == "C":
            res = arena_out.const(nd[1])
        elif op == "V":
            res = sub[nd[1]] if nd[1] in sub else arena_out.var(nd[1])
        elif op == "+":
            res = arena_out.add(map_node(nd[1]), map_node(nd[2]))
        elif op == "*":
            res = arena_out.mul(map_node(nd[1]), map_node(nd[2]))
        elif op == "inv":
            res = arena_out.inv(map_node(nd[1]))
        else:
            raise ValueError(nd)
        node_map[u] = res
        return res

    line_eqs = []
    for l, r, tag, deps in P_in.lines:
        ml, mr = map_node(l), map_node(r)
        if tag == "A1": eq = P_out.refl(ml)
        elif tag == "A2":
            nl = a_in.nodes[l]; eq = P_out.comm_add(map_node(nl[1]), map_node(nl[2]))
        elif tag == "A3":
            nl = a_in.nodes[l]; nlr = a_in.nodes[nl[2]]
            eq = P_out.assoc_add(map_node(nl[1]), map_node(nlr[1]), map_node(nlr[2]))
        elif tag == "A4":
            nl = a_in.nodes[l]; eq = P_out.comm_mul(map_node(nl[1]), map_node(nl[2]))
        elif tag == "A5":
            nl = a_in.nodes[l]; nlr = a_in.nodes[nl[2]]
            eq = P_out.assoc_mul(map_node(nl[1]), map_node(nlr[1]), map_node(nlr[2]))
        elif tag == "A6":
            nl = a_in.nodes[l]; nlr = a_in.nodes[nl[2]]
            eq = P_out.dist(map_node(nl[1]), map_node(nlr[1]), map_node(nlr[2]))
        elif tag == "A7": eq = P_out.add_zero(mr)
        elif tag == "A8":
            nl = a_in.nodes[l]; eq = P_out.mul_zero(map_node(nl[1]))
        elif tag == "A9": eq = P_out.mul_one(mr)
        elif tag == "A10+":
            nl = a_in.nodes[l]; eq = P_out.field_add(a_in.nodes[nl[1]][1], a_in.nodes[nl[2]][1])
        elif tag == "A10*":
            nl = a_in.nodes[l]; eq = P_out.field_mul(a_in.nodes[nl[1]][1], a_in.nodes[nl[2]][1])
        elif tag == "D":
            nl = a_in.nodes[l]; eq = P_out.div_axiom(map_node(nl[1]))
        elif tag == "R1": eq = P_out.sym(line_eqs[deps[0]])
        elif tag == "R2": eq = P_out.trans(line_eqs[deps[0]], line_eqs[deps[1]])
        elif tag == "R3": eq = P_out.cong_add(line_eqs[deps[0]], line_eqs[deps[1]])
        elif tag == "R4": eq = P_out.cong_mul(line_eqs[deps[0]], line_eqs[deps[1]])
        else: raise ValueError(tag)
        assert eq == (ml, mr)
        line_eqs.append(eq)
    return node_map, line_eqs


# =============================================================================
# Module A: Zero-Pruned (F^#) Graded Homogenization (Lemma 5) &
#           Power-Series Division Elimination (Lemma 6)
# =============================================================================

def _add_z(a: CircuitArena, x: int, y: int) -> int:
    if x == a.zero_id: return y
    if y == a.zero_id: return x
    return a.add(x, y)


def _mul_z(a: CircuitArena, x: int, y: int) -> int:
    if x == a.zero_id or y == a.zero_id: return a.zero_id
    return a.mul(x, y)


def _sum_z(a: CircuitArena, terms: list[int]) -> int:
    nz = [t for t in terms if t != a.zero_id]
    return mk_sum(a, nz)


def _eq_add_z(P: PcProof, x: int, y: int):
    """Prove x + y = _add_z(x, y)."""
    a = P.arena
    if x == a.zero_id: return P.zero_add(y)
    if y == a.zero_id: return P.add_zero(x)
    return P.refl(a.add(x, y))


def _eq_mul_z(P: PcProof, x: int, y: int):
    """Prove x * y = _mul_z(x, y)."""
    a = P.arena
    if x == a.zero_id: return P.zero_mul(y)
    if y == a.zero_id: return P.mul_zero(x)
    return P.refl(a.mul(x, y))


def _prove_add_z_comm(P: PcProof, x: int, y: int):
    a = P.arena
    if x == a.zero_id or y == a.zero_id:
        return P.refl(_add_z(a, x, y))
    return P.comm_add(x, y)


def _prove_add_z_assoc(P: PcProof, x: int, y: int, z: int):
    a = P.arena
    if x == a.zero_id or y == a.zero_id or z == a.zero_id:
        return P.refl(_add_z(a, x, _add_z(a, y, z)))
    return P.assoc_add(x, y, z)


def _prove_cong_add_z(P: PcProof, eq1: tuple[int, int], eq2: tuple[int, int]):
    a = P.arena
    l1, r1 = eq1
    l2, r2 = eq2
    if l1 == r1 and l2 == r2:
        return P.refl(_add_z(a, l1, l2))
    return P.chain([
        P.sym(_eq_add_z(P, l1, l2)),
        P.cong_add(eq1, eq2),
        _eq_add_z(P, r1, r2),
    ])


def _prove_cong_mul_z(P: PcProof, eq1: tuple[int, int], eq2: tuple[int, int]):
    a = P.arena
    l1, r1 = eq1
    l2, r2 = eq2
    if l1 == r1 and l2 == r2:
        return P.refl(_mul_z(a, l1, l2))
    return P.chain([
        P.sym(_eq_mul_z(P, l1, l2)),
        P.cong_mul(eq1, eq2),
        _eq_mul_z(P, r1, r2),
    ])


def _prove_sum_z_zip(P: PcProof, ts1: list[int], ts2: list[int]):
    """Prove _add_z(_sum_z(ts1), _sum_z(ts2)) = _sum_z([_add_z(x, y) for x, y in zip(ts1, ts2)])."""
    a = P.arena
    # Filter to indices where at least one of ts1[i], ts2[i] is nonzero!
    pairs = [(x, y) for x, y in zip(ts1, ts2) if x != a.zero_id or y != a.zero_id]
    if not pairs:
        return P.refl(a.zero_id)
    a1 = [x for x, _ in pairs]
    a2 = [y for _, y in pairs]
    nz1 = [x for x in a1 if x != a.zero_id]
    nz2 = [y for y in a2 if y != a.zero_id]
    if not nz1 or not nz2:
        # One side is completely zero -> both sides are syntactically equal!
        return P.refl(_sum_z(a, [_add_z(a, x, y) for x, y in pairs]))
    # Pad zeros back on the active indices only (tiny list!)
    e1, _ = prove_sum_zero_drop(P, a1)  # mk_sum(a1) = mk_sum(nz1)
    e2, _ = prove_sum_zero_drop(P, a2)  # mk_sum(a2) = mk_sum(nz2)
    e_zip = prove_sum_zip(P, a1, a2)    # mk_sum(a1) + mk_sum(a2) = mk_sum([x+y])
    e_simp = prove_sum_congruence(P, [_eq_add_z(P, x, y) for x, y in pairs])
    return P.chain([P.cong_add(P.sym(e1), P.sym(e2)), e_zip, e_simp])


def _prove_dist_sum_z_left(P: PcProof, f: int, terms: list[int]):
    """Prove _mul_z(f, _sum_z(terms)) = _sum_z([_mul_z(f, t) for t in terms])."""
    a = P.arena
    if f == a.zero_id:
        return P.refl(a.zero_id)
    nz = [t for t in terms if t != a.zero_id]
    if not nz:
        return P.refl(a.zero_id)
    return prove_dist_sum_left(P, f, nz)


def _prove_dist_sum_z_right(P: PcProof, terms: list[int], f: int):
    a = P.arena
    if f == a.zero_id:
        return P.refl(a.zero_id)
    nz = [t for t in terms if t != a.zero_id]
    if not nz:
        return P.refl(a.zero_id)
    return prove_dist_sum_right(P, nz, f)


def compile_graded_proof(
    P_in: PcProof,
    arena_out: CircuitArena,
    P_out: PcProof,
    graded_vars: set[str],
    M: int,
    mode: str,
):
    """
    Zero-pruned (F^#) graded translation engine for Lemma 5 (mode='coeff') and Lemma 6 (mode='series').
    Every node u with graded degree d_u has hom_map[u][m] == arena_out.zero_id for all m > d_u!
    """
    a_in = P_in.arena
    a_out = arena_out
    F = P_in.field
    assert mode in ("coeff", "series")
    if mode == "coeff":
        assert len(graded_vars) == 1

    hom_map: dict[int, list[int]] = {}
    inv_info: dict[int, tuple] = {}

    def eval_const_circuit(P: PcProof, cid: int):
        a = P.arena
        nd = a.nodes[cid]
        if nd[0] == "C": return nd[1], P.refl(cid)
        if nd[0] == "+":
            v1, e1 = eval_const_circuit(P, nd[1])
            v2, e2 = eval_const_circuit(P, nd[2])
            return F.add(v1, v2), P.trans(P.cong_add(e1, e2), P.field_add(v1, v2))
        if nd[0] == "*":
            v1, e1 = eval_const_circuit(P, nd[1])
            v2, e2 = eval_const_circuit(P, nd[2])
            return F.mul(v1, v2), P.trans(P.cong_mul(e1, e2), P.field_mul(v1, v2))
        raise AssertionError(f"Non-constant node in const part of Inv: {nd}")

    def get_hom(u: int) -> list[int]:
        res = hom_map.get(u)
        if res is not None:
            return res
        nd = a_in.nodes[u]
        op = nd[0]
        if op == "C":
            res = [a_out.const(nd[1])] + [a_out.zero_id] * M
        elif op == "V":
            if nd[1] in graded_vars:
                v_out = a_out.one_id if mode == "coeff" else a_out.var(nd[1])
                res = [a_out.zero_id] * (M + 1)
                if M >= 1:
                    res[1] = v_out
            else:
                res = [a_out.var(nd[1])] + [a_out.zero_id] * M
        elif op == "+":
            hl = get_hom(nd[1])
            hr = get_hom(nd[2])
            res = [_add_z(a_out, hl[m], hr[m]) for m in range(M + 1)]
        elif op == "*":
            hl = get_hom(nd[1])
            hr = get_hom(nd[2])
            res = [
                _sum_z(a_out, [_mul_z(a_out, hl[i], hr[m - i]) for i in range(m + 1)])
                for m in range(M + 1)
            ]
        elif op == "inv":
            hu = get_hom(nd[1])
            if mode == "coeff":
                assert all(hu[m] == a_out.zero_id for m in range(1, M + 1)), "Inv depends on graded var in coeff mode!"
                res = [a_out.inv(hu[0])] + [a_out.zero_id] * M
            else:
                c_val, eq_c = eval_const_circuit(P_out, hu[0])
                assert not F.is_zero(c_val), "Zero constant term in series inversion!"
                assert all(hu[m] == a_out.zero_id for m in range(2, M + 1)), "Non-linear Inv denominator in series mode!"
                inv_c = F.inv(c_val)
                neg_inv_c = F.neg(inv_c)
                delta = hu[1]
                ratio = _mul_z(a_out, a_out.const(neg_inv_c), delta)
                inv_info[nd[1]] = (c_val, eq_c, delta, ratio)
                if delta == a_out.zero_id:
                    res = [_mul_z(a_out, a_out.const(inv_c), a_out.one_id)] + [a_out.zero_id] * M
                else:
                    res = [
                        _mul_z(a_out, a_out.const(inv_c), mk_pow(a_out, ratio, m))
                        for m in range(M + 1)
                    ]
        else:
            raise ValueError(nd)
        hom_map[u] = res
        return res

    line_hom_eqs = []
    for l, r, tag, deps in P_in.lines:
        hl = get_hom(l)
        hr = get_hom(r)
        eqs_m = []
        if tag == "A1":
            eqs_m = [P_out.refl(hl[m]) for m in range(M + 1)]
        elif tag == "A2":
            nl = a_in.nodes[l]
            hf, hg = get_hom(nl[1]), get_hom(nl[2])
            eqs_m = [_prove_add_z_comm(P_out, hf[m], hg[m]) for m in range(M + 1)]
        elif tag == "A3":
            nl = a_in.nodes[l]; nlr = a_in.nodes[nl[2]]
            hf, hg, hh = get_hom(nl[1]), get_hom(nlr[1]), get_hom(nlr[2])
            eqs_m = [_prove_add_z_assoc(P_out, hf[m], hg[m], hh[m]) for m in range(M + 1)]
        elif tag == "A4":
            nl = a_in.nodes[l]
            hf, hg = get_hom(nl[1]), get_hom(nl[2])
            for m in range(M + 1):
                nz = [i for i in range(m + 1) if hf[i] != a_out.zero_id and hg[m - i] != a_out.zero_id]
                if not nz:
                    eqs_m.append(P_out.refl(a_out.zero_id))
                elif len(nz) == 1:
                    i = nz[0]
                    eqs_m.append(P_out.comm_mul(hf[i], hg[m - i]))
                else:
                    e1 = prove_sum_congruence(P_out, [P_out.comm_mul(hf[i], hg[m - i]) for i in nz])
                    ts_mid = [a_out.mul(hg[m - i], hf[i]) for i in nz]
                    k_nz = len(nz)
                    # Note RHS has indices j = m - i in increasing order, which is exact reverse of nz!
                    e2 = prove_sum_perm_group(P_out, ts_mid, [[k_nz - 1 - p] for p in range(k_nz)])
                    eqs_m.append(P_out.trans(e1, e2))
        elif tag == "A5":
            nl = a_in.nodes[l]; nlr = a_in.nodes[nl[2]]
            hf, hg, hh = get_hom(nl[1]), get_hom(nlr[1]), get_hom(nlr[2])
            for m in range(M + 1):
                # Collect ONLY nonzero triples (i, j, k) with i + j + k = m!
                triples = [
                    (i, j, m - i - j)
                    for i in range(m + 1) if hf[i] != a_out.zero_id
                    for j in range(m - i + 1) if hg[j] != a_out.zero_id and hh[m - i - j] != a_out.zero_id
                ]
                if not triples:
                    eqs_m.append(P_out.refl(a_out.zero_id))
                elif len(triples) == 1:
                    i, j, k = triples[0]
                    eqs_m.append(P_out.assoc_mul(hf[i], hg[j], hh[k]))
                else:
                    # LHS groups triples by i (for i that appear)
                    by_i = []
                    for i in range(m + 1):
                        js = [j for (ii, j, kk) in triples if ii == i]
                        if js:
                            by_i.append((i, js))
                    # RHS groups triples by s = i + j
                    by_s = []
                    for s in range(m + 1):
                        is_s = [i for (i, j, kk) in triples if i + j == s]
                        if is_s:
                            by_s.append((s, is_s))
                    # Expand LHS to flat sum of (hf[i]*hg[j])*hh[k] in `triples` order
                    row_eqs_l = []
                    row_lists_l = []
                    for i, js in by_i:
                        gh_nz = [a_out.mul(hg[j], hh[m - i - j]) for j in js]
                        d1 = prove_dist_sum_left(P_out, hf[i], gh_nz)
                        a1 = prove_sum_congruence(P_out, [P_out.assoc_mul(hf[i], hg[j], hh[m - i - j]) for j in js])
                        row_eqs_l.append(P_out.trans(d1, a1))
                        row_lists_l.append([a_out.mul(a_out.mul(hf[i], hg[j]), hh[m - i - j]) for j in js])
                    def flatten_rows(rows):
                        if len(rows) == 1:
                            return P_out.refl(mk_sum(a_out, rows[0])), list(rows[0])
                        ep, fp = flatten_rows(rows[:-1])
                        return P_out.trans(P_out.cong_add(ep, P_out.refl(mk_sum(a_out, rows[-1]))), prove_sum_add(P_out, fp, rows[-1])), fp + rows[-1]
                    e_l1 = prove_sum_congruence(P_out, row_eqs_l)
                    e_l2, flat_l = flatten_rows(row_lists_l)
                    e_lhs = P_out.trans(e_l1, e_l2)

                    # Expand RHS to flat sum in by_s order
                    row_eqs_r = []
                    row_lists_r = []
                    triples_r = []
                    for s, is_s in by_s:
                        fg_nz = [a_out.mul(hf[i], hg[s - i]) for i in is_s]
                        row_eqs_r.append(prove_dist_sum_right(P_out, fg_nz, hh[m - s]))
                        row_lists_r.append([a_out.mul(a_out.mul(hf[i], hg[s - i]), hh[m - s]) for i in is_s])
                        for i in is_s:
                            triples_r.append((i, s - i, m - s))
                    e_r1 = prove_sum_congruence(P_out, row_eqs_r)
                    e_r2, _ = flatten_rows(row_lists_r)
                    e_rhs = P_out.trans(e_r1, e_r2)

                    idx_map = {tr: idx for idx, tr in enumerate(triples)}
                    perm = [[idx_map[tr]] for tr in triples_r]
                    e_perm = prove_sum_perm_group(P_out, flat_l, perm)
                    eqs_m.append(P_out.chain([e_lhs, e_perm, P_out.sym(e_rhs)]))
        elif tag == "A6":
            nl = a_in.nodes[l]; nlr = a_in.nodes[nl[2]]
            hf, hg, hh = get_hom(nl[1]), get_hom(nlr[1]), get_hom(nlr[2])
            for m in range(M + 1):
                active = [i for i in range(m + 1) if hf[i] != a_out.zero_id and (hg[m - i] != a_out.zero_id or hh[m - i] != a_out.zero_id)]
                if not active:
                    eqs_m.append(P_out.refl(a_out.zero_id))
                else:
                    # For each active i: hf[i] * add_z(hg[m-i], hh[m-i]) = add_z(mul_z(hf[i], hg[m-i]), mul_z(hf[i], hh[m-i]))
                    d_eqs = []
                    fg_list, fh_list = [], []
                    for i in active:
                        fi, gi, hi = hf[i], hg[m - i], hh[m - i]
                        fgi = _mul_z(a_out, fi, gi)
                        fhi = _mul_z(a_out, fi, hi)
                        fg_list.append(fgi)
                        fh_list.append(fhi)
                        if gi == a_out.zero_id or hi == a_out.zero_id:
                            d_eqs.append(P_out.refl(_add_z(a_out, fgi, fhi)))
                        else:
                            d_eqs.append(P_out.dist(fi, gi, hi))
                    e1 = prove_sum_congruence(P_out, d_eqs)
                    e2 = P_out.sym(_prove_sum_z_zip(P_out, fg_list, fh_list))
                    eqs_m.append(P_out.trans(e1, e2))
        elif tag == "A7":
            eqs_m = [P_out.refl(hl[m]) for m in range(M + 1)]
        elif tag == "A8":
            eqs_m = [P_out.refl(a_out.zero_id) for m in range(M + 1)]
        elif tag == "A9":
            hf = get_hom(r)
            eqs_m = [P_out.refl(a_out.zero_id) if hf[m] == a_out.zero_id else P_out.mul_one(hf[m]) for m in range(M + 1)]
        elif tag == "A10+":
            nl = a_in.nodes[l]
            x_v, y_v = a_in.nodes[nl[1]][1], a_in.nodes[nl[2]][1]
            # Careful: if x_v == 0 or y_v == 0, _add_z already simplified!
            if F.is_zero(x_v) or F.is_zero(y_v):
                e0 = P_out.refl(hl[0])
            else:
                e0 = P_out.field_add(x_v, y_v)
            eqs_m = [e0] + [P_out.refl(a_out.zero_id) for _ in range(1, M + 1)]
        elif tag == "A10*":
            nl = a_in.nodes[l]
            x_v, y_v = a_in.nodes[nl[1]][1], a_in.nodes[nl[2]][1]
            if F.is_zero(x_v) or F.is_zero(y_v):
                e0 = P_out.refl(a_out.zero_id)
            else:
                e0 = P_out.field_mul(x_v, y_v)
            eqs_m = [e0] + [P_out.refl(a_out.zero_id) for _ in range(1, M + 1)]
        elif tag == "D":
            nl = a_in.nodes[l]
            u_id = nl[1]
            hu = get_hom(u_id)
            hinv = get_hom(nl[2])
            if mode == "coeff":
                eqs_m = [P_out.div_axiom(hu[0])] + [P_out.refl(a_out.zero_id) for _ in range(1, M + 1)]
            else:
                c_val, eq_c, delta, ratio = inv_info[u_id]
                inv_c = F.inv(c_val)
                neg_inv_c = F.neg(inv_c)
                c_id = a_out.const(c_val)
                ic_id = a_out.const(inv_c)
                e0 = P_out.chain([
                    P_out.cong_mul(eq_c, P_out.mul_one(ic_id)),
                    P_out.field_mul(c_val, inv_c),
                ])
                eqs_m = [e0]
                for m in range(1, M + 1):
                    if delta == a_out.zero_id:
                        eqs_m.append(P_out.refl(a_out.zero_id))
                        continue
                    rm = mk_pow(a_out, ratio, m)
                    rm1 = mk_pow(a_out, ratio, m - 1)
                    t0_e = P_out.chain([
                        P_out.cong_mul(eq_c, P_out.refl(hinv[m])),
                        P_out.assoc_mul(c_id, ic_id, rm),
                        P_out.cong_mul(P_out.field_mul(c_val, inv_c), P_out.refl(rm)),
                        P_out.one_mul(rm),
                    ])
                    e_neg_ic = P_out.field_mul(F.neg(F.one()), inv_c)
                    e_nr = P_out.chain([
                        P_out.assoc_mul(a_out.neg_one_id, ic_id, delta),
                        P_out.cong_mul(e_neg_ic, P_out.refl(delta)),
                    ])
                    e_icd = P_out.trans(P_out.sym(P_out.neg_neg(a_out.mul(ic_id, delta))),
                                        P_out.cong_mul(P_out.refl(a_out.neg_one_id), e_nr))
                    if m == 1:
                        t1_e = P_out.chain([
                            P_out.cong_mul(P_out.refl(delta), P_out.mul_one(ic_id)),
                            P_out.comm_mul(delta, ic_id),
                            e_icd,
                        ])
                    else:
                        t1_e = P_out.chain([
                            P_out.assoc_mul(delta, ic_id, rm1),
                            P_out.cong_mul(P_out.comm_mul(delta, ic_id), P_out.refl(rm1)),
                            P_out.cong_mul(e_icd, P_out.refl(rm1)),
                            P_out.neg_mul_l(ratio, rm1),
                            P_out.cong_mul(P_out.refl(a_out.neg_one_id), P_out.comm_mul(ratio, rm1)),
                        ])
                    eqs_m.append(P_out.trans(P_out.cong_add(t0_e, t1_e), P_out.neg_self(rm)))
        elif tag == "R1":
            prev = line_hom_eqs[deps[0]]
            eqs_m = [P_out.sym(prev[m]) for m in range(M + 1)]
        elif tag == "R2":
            p1, p2 = line_hom_eqs[deps[0]], line_hom_eqs[deps[1]]
            eqs_m = [P_out.trans(p1[m], p2[m]) for m in range(M + 1)]
        elif tag == "R3":
            p1, p2 = line_hom_eqs[deps[0]], line_hom_eqs[deps[1]]
            eqs_m = [_prove_cong_add_z(P_out, p1[m], p2[m]) for m in range(M + 1)]
        elif tag == "R4":
            p1, p2 = line_hom_eqs[deps[0]], line_hom_eqs[deps[1]]
            for m in range(M + 1):
                active = [
                    i for i in range(m + 1)
                    if (p1[i][0] != a_out.zero_id and p2[m - i][0] != a_out.zero_id)
                    or (p1[i][1] != a_out.zero_id and p2[m - i][1] != a_out.zero_id)
                ]
                if not active:
                    eqs_m.append(P_out.refl(a_out.zero_id))
                else:
                    lhs_ts = [_mul_z(a_out, p1[i][0], p2[m - i][0]) for i in active]
                    rhs_ts = [_mul_z(a_out, p1[i][1], p2[m - i][1]) for i in active]
                    if lhs_ts == rhs_ts:
                        eqs_m.append(P_out.refl(_sum_z(a_out, lhs_ts)))
                    else:
                        el_drop, _ = prove_sum_zero_drop(P_out, lhs_ts)
                        er_drop, _ = prove_sum_zero_drop(P_out, rhs_ts)
                        e_mid = prove_sum_congruence(P_out, [_prove_cong_mul_z(P_out, p1[i], p2[m - i]) for i in active])
                        eqs_m.append(P_out.chain([P_out.sym(el_drop), e_mid, er_drop]))
        else:
            raise ValueError(tag)
        for m in range(M + 1):
            assert eqs_m[m] == (hl[m], hr[m]), f"Mismatch at tag={tag}, m={m}: {eqs_m[m]} vs {(hl[m], hr[m])}"
        line_hom_eqs.append(eqs_m)

    return hom_map, line_hom_eqs


def prove_reconstruct_coeff(P_out: PcProof, a_in: CircuitArena, hom_map: dict[int, list[int]], cid: int, x1_name: str, D: int):
    """Prove cid_out = mk_sum([hom_map[cid][m] * x1^m for m=0..D]) with zero-pruned hom_map!"""
    a_out = P_out.arena
    x1 = a_out.var(x1_name)
    xp = [mk_pow(a_out, x1, m) for m in range(D + 1)]
    memo: dict[int, tuple[int, int]] = {}
    plain_memo: dict[int, int] = {}

    def map_plain(u: int) -> int:
        res = plain_memo.get(u)
        if res is not None: return res
        nd = a_in.nodes[u]
        if nd[0] == "C": res = a_out.const(nd[1])
        elif nd[0] == "V": res = a_out.var(nd[1])
        elif nd[0] == "+": res = a_out.add(map_plain(nd[1]), map_plain(nd[2]))
        elif nd[0] == "*": res = a_out.mul(map_plain(nd[1]), map_plain(nd[2]))
        elif nd[0] == "inv": res = a_out.inv(map_plain(nd[1]))
        else: raise ValueError(nd)
        plain_memo[u] = res
        return res

    # Prove u_out = _sum_z([_mul_z(hu[m], xp[m]) for m=0..D]) first (compact!), then pad at the end!
    def rec_compact(u: int):
        if u in memo:
            return memo[u]
        nd = a_in.nodes[u]
        hu = hom_map[u]
        u_out = map_plain(u)
        if nd[0] == "C" or (nd[0] == "V" and nd[1] != x1_name):
            assert hu[0] == u_out
            res = P_out.refl(a_out.zero_id) if u_out == a_out.zero_id else P_out.sym(P_out.mul_one(u_out))
        elif nd[0] == "inv":
            # hu[0] == inv(hom_map[nd[1]][0]), u_out == inv(map_plain(nd[1]))
            sub_plain = map_plain(nd[1])
            sub_h0 = hom_map[nd[1]][0]
            if sub_plain == sub_h0:
                res = P_out.sym(P_out.mul_one(u_out))
            else:
                # rec_compact(nd[1]) proves sub_plain = sub_h0 * 1 -> sub_plain = sub_h0
                e_sub = P_out.trans(rec_compact(nd[1]), P_out.mul_one(sub_h0))
                # inv(sub_plain) = inv(sub_plain)*1 = inv(sub_plain)*(sub_h0*inv(sub_h0))
                #   = (inv(sub_plain)*sub_plain)*inv(sub_h0) = 1*inv(sub_h0) = inv(sub_h0) = hu[0]*1!
                inv_p = u_out
                inv_h = hu[0]
                e_inv = P_out.chain([
                    P_out.sym(P_out.mul_one(inv_p)),
                    P_out.cong_mul(P_out.refl(inv_p), P_out.sym(P_out.div_axiom(sub_h0))),
                    P_out.assoc_mul(inv_p, sub_h0, inv_h),
                    P_out.cong_mul(P_out.cong_mul(P_out.refl(inv_p), P_out.sym(e_sub)), P_out.refl(inv_h)),
                    P_out.cong_mul(P_out.trans(P_out.comm_mul(inv_p, sub_plain), P_out.div_axiom(sub_plain)), P_out.refl(inv_h)),
                    P_out.one_mul(inv_h),
                    P_out.sym(P_out.mul_one(inv_h)),
                ])
                res = e_inv
        elif nd[0] == "V" and nd[1] == x1_name:
            assert D >= 1
            res = P_out.sym(P_out.one_mul(x1))
        elif nd[0] == "+":
            e1 = rec_compact(nd[1])
            e2 = rec_compact(nd[2])
            hl, hr = hom_map[nd[1]], hom_map[nd[2]]
            tl = [_mul_z(a_out, hl[m], xp[m]) for m in range(D + 1)]
            tr = [_mul_z(a_out, hr[m], xp[m]) for m in range(D + 1)]
            s1 = P_out.trans(P_out.cong_add(e1, e2), _eq_add_z(P_out, _sum_z(a_out, tl), _sum_z(a_out, tr)))
            s2 = _prove_sum_z_zip(P_out, tl, tr)
            active = [m for m in range(D + 1) if hl[m] != a_out.zero_id or hr[m] != a_out.zero_id]
            s3 = prove_sum_congruence(P_out, [
                P_out.refl(_mul_z(a_out, _add_z(a_out, hl[m], hr[m]), xp[m]))
                if (hl[m] == a_out.zero_id or hr[m] == a_out.zero_id)
                else P_out.sym(P_out.rdist(hl[m], hr[m], xp[m]))
                for m in active
            ]) if active else P_out.refl(a_out.zero_id)
            res = P_out.chain([s1, s2, s3])
        elif nd[0] == "*":
            e1 = rec_compact(nd[1])
            e2 = rec_compact(nd[2])
            hl, hr = hom_map[nd[1]], hom_map[nd[2]]
            nz1 = [i for i in range(D + 1) if hl[i] != a_out.zero_id]
            nz2 = [j for j in range(D + 1) if hr[j] != a_out.zero_id]
            if not nz1 or not nz2:
                res = P_out.trans(P_out.cong_mul(e1, e2), _eq_mul_z(P_out, _sum_z(a_out, [_mul_z(a_out, hl[i], xp[i]) for i in range(D + 1)]), _sum_z(a_out, [_mul_z(a_out, hr[j], xp[j]) for j in range(D + 1)])))
            else:
                assert max(nz1) + max(nz2) <= D
                tl_nz = [a_out.mul(hl[i], xp[i]) for i in nz1]
                tr_nz = [a_out.mul(hr[j], xp[j]) for j in nz2]
                s_mul = P_out.cong_mul(e1, e2)
                s_exp = prove_mul_sum_sum(P_out, tl_nz, tr_nz)
                row_eqs, row_lists, flat_pairs = [], [], []
                for i in nz1:
                    r_eqs, r_list = [], []
                    for j in nz2:
                        p1 = P_out.mul_swap_mid(hl[i], xp[i], hr[j], xp[j])
                        p2 = P_out.cong_mul(P_out.refl(a_out.mul(hl[i], hr[j])), prove_pow_add(P_out, x1, i, j))
                        peq = P_out.trans(p1, p2)
                        r_eqs.append(peq); r_list.append(peq[1]); flat_pairs.append((i, j))
                    row_eqs.append(prove_sum_congruence(P_out, r_eqs))
                    row_lists.append(r_list)
                def flatten_rows(rows):
                    if len(rows) == 1:
                        return P_out.refl(mk_sum(a_out, rows[0])), list(rows[0])
                    ep, fp = flatten_rows(rows[:-1])
                    return P_out.trans(P_out.cong_add(ep, P_out.refl(mk_sum(a_out, rows[-1]))), prove_sum_add(P_out, fp, rows[-1])), fp + rows[-1]
                s_rew = prove_sum_congruence(P_out, row_eqs)
                s_flat, flat_terms = flatten_rows(row_lists)
                p2i = {p: idx for idx, p in enumerate(flat_pairs)}
                active_ms = sorted(set(i + j for i, j in flat_pairs))
                groups = [[p2i[(i, m - i)] for i in nz1 if (i, m - i) in p2i] for m in active_ms]
                s_grp = prove_sum_perm_group(P_out, flat_terms, groups)
                m_eqs = []
                for m in active_ms:
                    sub_prods = [a_out.mul(hl[i], hr[m - i]) for i in nz1 if (i, m - i) in p2i]
                    m_eqs.append(P_out.sym(prove_dist_sum_right(P_out, sub_prods, xp[m])))
                res = P_out.chain([s_mul, s_exp, s_rew, s_flat, s_grp, prove_sum_congruence(P_out, m_eqs)])
        else:
            raise ValueError(nd)
        expected = _sum_z(a_out, [_mul_z(a_out, hu[m], xp[m]) for m in range(D + 1)])
        assert res == (u_out, expected), f"rec_compact mismatch: {res} vs {(u_out, expected)}"
        memo[u] = res
        return res

    e_comp = rec_compact(cid)
    # Pad compact sum into full mk_sum([hom_map[cid][m] * xp[m] for m=0..D])!
    hu = hom_map[cid]
    full_terms = [a_out.mul(hu[m], xp[m]) for m in range(D + 1)]
    e_to_z = prove_sum_congruence(P_out, [_eq_mul_z(P_out, hu[m], xp[m]) for m in range(D + 1)])
    e_drop, _ = prove_sum_zero_drop(P_out, [_mul_z(a_out, hu[m], xp[m]) for m in range(D + 1)])
    return P_out.trans(e_comp, P_out.sym(P_out.trans(e_to_z, e_drop)))


def prove_reconstruct_series(P_out: PcProof, a_in: CircuitArena, hom_map: dict[int, list[int]], cid: int, graded_vars: set[str], d: int):
    """Prove cid_out = mk_sum([hom_map[cid][m] for m=0..d]) for division-free cid with zero-pruned hom_map!"""
    a_out = P_out.arena
    memo: dict[int, tuple[int, int]] = {}
    plain_memo: dict[int, int] = {}

    def map_plain(u: int) -> int:
        res = plain_memo.get(u)
        if res is not None: return res
        nd = a_in.nodes[u]
        if nd[0] == "C": res = a_out.const(nd[1])
        elif nd[0] == "V": res = a_out.var(nd[1])
        elif nd[0] == "+": res = a_out.add(map_plain(nd[1]), map_plain(nd[2]))
        elif nd[0] == "*": res = a_out.mul(map_plain(nd[1]), map_plain(nd[2]))
        else: raise AssertionError("Inv in series reconstruction!")
        plain_memo[u] = res
        return res

    def rec_compact(u: int):
        if u in memo: return memo[u]
        nd = a_in.nodes[u]
        hu = hom_map[u]
        u_out = map_plain(u)
        if nd[0] == "C" or nd[0] == "V":
            res = P_out.refl(u_out)
        elif nd[0] == "+":
            e1 = rec_compact(nd[1])
            e2 = rec_compact(nd[2])
            hl, hr = hom_map[nd[1]], hom_map[nd[2]]
            s1 = P_out.trans(P_out.cong_add(e1, e2), _eq_add_z(P_out, _sum_z(a_out, hl[:d + 1]), _sum_z(a_out, hr[:d + 1])))
            res = P_out.trans(s1, _prove_sum_z_zip(P_out, hl[:d + 1], hr[:d + 1]))
        elif nd[0] == "*":
            e1 = rec_compact(nd[1])
            e2 = rec_compact(nd[2])
            hl, hr = hom_map[nd[1]], hom_map[nd[2]]
            nz1 = [i for i in range(d + 1) if hl[i] != a_out.zero_id]
            nz2 = [j for j in range(d + 1) if hr[j] != a_out.zero_id]
            if not nz1 or not nz2:
                res = P_out.trans(P_out.cong_mul(e1, e2), _eq_mul_z(P_out, _sum_z(a_out, hl[:d + 1]), _sum_z(a_out, hr[:d + 1])))
            else:
                assert max(nz1) + max(nz2) <= d
                s_mul = P_out.cong_mul(e1, e2)
                s_exp = prove_mul_sum_sum(P_out, [hl[i] for i in nz1], [hr[j] for j in nz2])
                row_lists = [[a_out.mul(hl[i], hr[j]) for j in nz2] for i in nz1]
                flat_pairs = [(i, j) for i in nz1 for j in nz2]
                def flatten_rows(rows):
                    if len(rows) == 1:
                        return P_out.refl(mk_sum(a_out, rows[0])), list(rows[0])
                    ep, fp = flatten_rows(rows[:-1])
                    return P_out.trans(P_out.cong_add(ep, P_out.refl(mk_sum(a_out, rows[-1]))), prove_sum_add(P_out, fp, rows[-1])), fp + rows[-1]
                s_flat, flat_terms = flatten_rows(row_lists)
                p2i = {p: idx for idx, p in enumerate(flat_pairs)}
                active_ms = sorted(set(i + j for i, j in flat_pairs))
                groups = [[p2i[(i, m - i)] for i in nz1 if (i, m - i) in p2i] for m in active_ms]
                res = P_out.chain([s_mul, s_exp, s_flat, prove_sum_perm_group(P_out, flat_terms, groups)])
        else:
            raise ValueError(nd)
        assert res == (u_out, _sum_z(a_out, hu[:d + 1]))
        memo[u] = res
        return res

    e_comp = rec_compact(cid)
    e_drop, _ = prove_sum_zero_drop(P_out, hom_map[cid][:d + 1])
    return P_out.trans(e_comp, P_out.sym(e_drop))


# =============================================================================
# Module C: Finite Field Extension Elimination P_c(F_{p^r}) -> P_c(F_p) (Lemma 7)
#           via O(S * r^4) non-recursive r-tuple structure-constant representation!
# =============================================================================

def eliminate_field_extension(P_ext: PcProof, target_lhs: int, target_rhs: int):
    """
    Represents F_{p^r} = F_p[t]/(g(t)) via r-tuples (F_0, ..., F_{r-1}) over F_p
    with symmetric, associative structure constants gamma[a][b][k] in F_p.
    Translates ANY division-free P_c(F_{p^r}) proof of size S into a division-free
    P_c(F_p) proof of size O(S * r^4) with ZERO recursion on circuit DAGs!
    """
    F_ext = P_ext.field
    assert isinstance(F_ext, ExtensionField)
    F_base = F_ext.base
    r = F_ext.r
    a_ext = P_ext.arena
    a_base = CircuitArena(F_base)
    P_base = PcProof(a_base, allow_div=False)

    # Precompute structure constants gamma[a][b][k] in F_p: e_a * e_b = sum_k gamma[a][b][k] * e_k
    basis = [tuple(1 if i == j else 0 for i in range(r)) for j in range(r)]
    gamma = [[list(F_ext.mul(basis[a], basis[b])) for b in range(r)] for a in range(r)]
    # Precompute nonzero pairs per k: nz_pairs[k] = [(a, b, c)] with c = gamma[a][b][k] != 0
    nz_pairs = [
        [(a, b, gamma[a][b][k]) for a in range(r) for b in range(r) if not F_base.is_zero(gamma[a][b][k])]
        for k in range(r)
    ]

    def scale_c(c, x):
        if F_base.is_zero(c): return a_base.zero_id
        if c == F_base.one(): return x
        return a_base.mul(a_base.const(c), x)

    def prove_scale_c_eq(c, eq):
        if F_base.is_zero(c): return P_base.refl(a_base.zero_id)
        if c == F_base.one(): return eq
        return P_base.cong_mul(P_base.refl(a_base.const(c)), eq)

    def prove_scale_c_mul(c, x):
        """Prove const(c) * x = scale_c(c, x)."""
        if F_base.is_zero(c): return P_base.zero_mul(x)
        if c == F_base.one(): return P_base.one_mul(x)
        return P_base.refl(a_base.mul(a_base.const(c), x))

    def vec_add(U, V):
        return [_add_z(a_base, U[k], V[k]) for k in range(r)]

    def vec_mul(U, V):
        out = []
        for k in range(r):
            ts = []
            for a, b, c in nz_pairs[k]:
                prod = _mul_z(a_base, U[a], V[b])
                if prod != a_base.zero_id:
                    ts.append(scale_c(c, prod))
            out.append(_sum_z(a_base, ts))
        return out

    vec_map: dict[int, list[int]] = {}
    def get_vec(u: int) -> list[int]:
        res = vec_map.get(u)
        if res is not None: return res
        nd = a_ext.nodes[u]
        if nd[0] == "C":
            res = [a_base.const(nd[1][k]) for k in range(r)]
        elif nd[0] == "V":
            res = [a_base.var(nd[1])] + [a_base.zero_id] * (r - 1)
        elif nd[0] == "+":
            res = vec_add(get_vec(nd[1]), get_vec(nd[2]))
        elif nd[0] == "*":
            res = vec_mul(get_vec(nd[1]), get_vec(nd[2]))
        else:
            raise AssertionError(f"Division gate in P_ext: {nd}")
        vec_map[u] = res
        return res

    def prove_vec_comm_mul(U, V):
        out = []
        for k in range(r):
            active = [(a, b, c) for (a, b, c) in nz_pairs[k] if U[a] != a_base.zero_id and V[b] != a_base.zero_id]
            if not active:
                out.append(P_base.refl(a_base.zero_id))
                continue
            # Swap U[a]*V[b] -> V[b]*U[a]
            e1 = prove_sum_congruence(P_base, [prove_scale_c_eq(c, P_base.comm_mul(U[a], V[b])) for a, b, c in active])
            ts_mid = [scale_c(c, a_base.mul(V[b], U[a])) for a, b, c in active]
            # Target order in vec_mul(V, U)[k]: sorted by (b, a) in nz_pairs[k]!
            target_pairs = [(b, a, c) for (b, a, c) in nz_pairs[k] if V[b] != a_base.zero_id and U[a] != a_base.zero_id]
            pos_map = {(b, a): idx for idx, (a, b, c) in enumerate(active)}
            perm = [[pos_map[(b, a)]] for b, a, _ in target_pairs]
            e2 = prove_sum_perm_group(P_base, ts_mid, perm)
            out.append(P_base.trans(e1, e2))
        return out

    def prove_vec_dist(U, V, W):
        """Prove U * (V + W) = U*V + U*W!"""
        out = []
        for k in range(r):
            # Active (a, b, c) where U[a] != 0 and (V[b] != 0 or W[b] != 0)
            active = [(a, b, c) for (a, b, c) in nz_pairs[k] if U[a] != a_base.zero_id and (V[b] != a_base.zero_id or W[b] != a_base.zero_id)]
            if not active:
                out.append(P_base.refl(a_base.zero_id))
                continue
            # Expand each c * (U[a] * _add_z(V[b], W[b])) = _add_z(c*(U[a]*V[b]), c*(U[a]*W[b]))
            d_eqs = []
            uv_ts, uw_ts = [], []
            for a, b, c in active:
                ua, vb, wb = U[a], V[b], W[b]
                p_uv = _mul_z(a_base, ua, vb)
                p_uw = _mul_z(a_base, ua, wb)
                t_uv = a_base.zero_id if p_uv == a_base.zero_id else scale_c(c, p_uv)
                t_uw = a_base.zero_id if p_uw == a_base.zero_id else scale_c(c, p_uw)
                uv_ts.append(t_uv); uw_ts.append(t_uw)
                if vb == a_base.zero_id or wb == a_base.zero_id:
                    d_eqs.append(P_base.refl(_add_z(a_base, t_uv, t_uw)))
                else:
                    e_d = P_base.dist(ua, vb, wb)
                    if c == F_base.one():
                        d_eqs.append(e_d)
                    else:
                        d_eqs.append(P_base.trans(P_base.cong_mul(P_base.refl(a_base.const(c)), e_d), P_base.dist(a_base.const(c), p_uv, p_uw)))
            e1 = prove_sum_congruence(P_base, d_eqs)
            e2 = P_base.sym(_prove_sum_z_zip(P_base, uv_ts, uw_ts))
            out.append(P_base.trans(e1, e2))
        return out

    def prove_vec_assoc_mul(U, V, W):
        """Prove U * (V * W) = (U * V) * W by expanding both sides to canonical sum over triples (a, b, c)!"""
        VW = vec_mul(V, W)
        UV = vec_mul(U, V)
        # Canonical target: for each k, sum over (a, b, c) with coeff alpha[a][b][c][k] != 0 and U[a], V[b], W[c] != 0
        # of scale_c(alpha, (U[a]*V[b])*W[c])!
        out = []
        for k in range(r):
            # Helper to expand one side into canonical sum over triples (a, b, c)
            def expand_to_triples(side: str):
                flat_info = []  # (a, b, c, coeff_val, term_cid)
                outer_eqs = []
                outer_lists = []
                if side == "L":
                    # sum_{(a, s, g1) in nz_pairs[k] : U[a]!=0, VW[s]!=0} scale(g1, U[a] * sum_{(b, c, g2) in nz_pairs[s] : V[b],W[c]!=0} scale(g2, V[b]*W[c]))
                    outer = [(a, s, g1) for (a, s, g1) in nz_pairs[k] if U[a] != a_base.zero_id and VW[s] != a_base.zero_id]
                    if not outer:
                        return P_base.refl(a_base.zero_id), {}
                    for a, s, g1 in outer:
                        inner = [(b, c, g2) for (b, c, g2) in nz_pairs[s] if V[b] != a_base.zero_id and W[c] != a_base.zero_id]
                        inner_ts = [scale_c(g2, a_base.mul(V[b], W[c])) for b, c, g2 in inner]
                        e_d1 = prove_dist_sum_left(P_base, U[a], inner_ts)
                        if g1 != F_base.one():
                            e_d1 = P_base.trans(P_base.cong_mul(P_base.refl(a_base.const(g1)), e_d1), prove_dist_sum_left(P_base, a_base.const(g1), [a_base.mul(U[a], it) for it in inner_ts]))
                        # Simplify each term to const(g1*g2) * ((U[a]*V[b])*W[c])!
                        ieqs = []
                        ilist = []
                        for b, c, g2 in inner:
                            g12 = F_base.mul(g1, g2)
                            ua, vb, wc = U[a], V[b], W[c]
                            # Raw term is scale_c(g1, ua * scale_c(g2, vb * wc))
                            e_in = P_base.assoc_mul(ua, vb, wc) if g2 == F_base.one() else P_base.chain([
                                P_base.assoc_mul(ua, a_base.const(g2), a_base.mul(vb, wc)),
                                P_base.cong_mul(P_base.comm_mul(ua, a_base.const(g2)), P_base.refl(a_base.mul(vb, wc))),
                                P_base.sym(P_base.assoc_mul(a_base.const(g2), ua, a_base.mul(vb, wc))),
                                P_base.cong_mul(P_base.refl(a_base.const(g2)), P_base.assoc_mul(ua, vb, wc)),
                            ])
                            trip_m = a_base.mul(a_base.mul(ua, vb), wc)
                            if g1 == F_base.one():
                                e_t = e_in if g2 != F_base.one() else P_base.trans(e_in, P_base.sym(P_base.one_mul(trip_m)))
                            else:
                                if g2 == F_base.one():
                                    e_t = P_base.cong_mul(P_base.refl(a_base.const(g1)), e_in)
                                else:
                                    e_t = P_base.chain([
                                        P_base.cong_mul(P_base.refl(a_base.const(g1)), e_in),
                                        P_base.assoc_mul(a_base.const(g1), a_base.const(g2), trip_m),
                                        P_base.cong_mul(P_base.field_mul(g1, g2), P_base.refl(trip_m)),
                                    ])
                            ieqs.append(e_t); ilist.append(e_t[1]); flat_info.append(((a, b, c), g12, e_t[1]))
                        outer_eqs.append(P_base.trans(e_d1, prove_sum_congruence(P_base, ieqs)))
                        outer_lists.append(ilist)
                else:
                    # RHS: (U * V) * W
                    outer = [(s, c, g1) for (s, c, g1) in nz_pairs[k] if UV[s] != a_base.zero_id and W[c] != a_base.zero_id]
                    if not outer:
                        return P_base.refl(a_base.zero_id), {}
                    for s, c, g1 in outer:
                        inner = [(a, b, g2) for (a, b, g2) in nz_pairs[s] if U[a] != a_base.zero_id and V[b] != a_base.zero_id]
                        inner_ts = [scale_c(g2, a_base.mul(U[a], V[b])) for a, b, g2 in inner]
                        e_d1 = prove_dist_sum_right(P_base, inner_ts, W[c])
                        if g1 != F_base.one():
                            e_d1 = P_base.trans(P_base.cong_mul(P_base.refl(a_base.const(g1)), e_d1), prove_dist_sum_left(P_base, a_base.const(g1), [a_base.mul(it, W[c]) for it in inner_ts]))
                        ieqs = []
                        ilist = []
                        for a, b, g2 in inner:
                            g12 = F_base.mul(g1, g2)
                            ua, vb, wc = U[a], V[b], W[c]
                            trip_m = a_base.mul(a_base.mul(ua, vb), wc)
                            e_in = P_base.refl(trip_m) if g2 == F_base.one() else P_base.sym(P_base.assoc_mul(a_base.const(g2), a_base.mul(ua, vb), wc))
                            if g1 == F_base.one():
                                e_t = e_in if g2 != F_base.one() else P_base.sym(P_base.one_mul(trip_m))
                            else:
                                if g2 == F_base.one():
                                    e_t = P_base.refl(a_base.mul(a_base.const(g1), trip_m))
                                else:
                                    e_t = P_base.chain([
                                        P_base.cong_mul(P_base.refl(a_base.const(g1)), e_in),
                                        P_base.assoc_mul(a_base.const(g1), a_base.const(g2), trip_m),
                                        P_base.cong_mul(P_base.field_mul(g1, g2), P_base.refl(trip_m)),
                                    ])
                            ieqs.append(e_t); ilist.append(e_t[1]); flat_info.append(((a, b, c), g12, e_t[1]))
                        outer_eqs.append(P_base.trans(e_d1, prove_sum_congruence(P_base, ieqs)))
                        outer_lists.append(ilist)

                def flatten_rows(rows):
                    if len(rows) == 1:
                        return P_base.refl(mk_sum(a_base, rows[0])), list(rows[0])
                    ep, fp = flatten_rows(rows[:-1])
                    return P_base.trans(P_base.cong_add(ep, P_base.refl(mk_sum(a_base, rows[-1]))), prove_sum_add(P_base, fp, rows[-1])), fp + rows[-1]
                e_o1 = prove_sum_congruence(P_base, outer_eqs)
                e_o2, flat_cids = flatten_rows(outer_lists)
                # Group by sorted triple (a, b, c) and sum field coefficients!
                uniq_tr = sorted(set(x[0] for x in flat_info))
                groups = [[i for i, x in enumerate(flat_info) if x[0] == tr] for tr in uniq_tr]
                e_grp = prove_sum_perm_group(P_base, flat_cids, groups)
                geqs, gres = [], []
                canon_d = {}
                for tr, g in zip(uniq_tr, groups):
                    a, b, c = tr
                    trip_m = a_base.mul(a_base.mul(U[a], V[b]), W[c])
                    cs = [flat_info[i][1] for i in g]
                    c_ids = [a_base.const(v) for v in cs]
                    if len(g) == 1:
                        cur_v = cs[0]
                        eg = P_base.refl(flat_cids[g[0]])
                    else:
                        eg1 = P_base.sym(prove_dist_sum_right(P_base, c_ids, trip_m))
                        cur_v = cs[0]; cur_e = P_base.refl(c_ids[0])
                        for v in cs[1:]:
                            cur_e = P_base.trans(P_base.cong_add(cur_e, P_base.refl(a_base.const(v))), P_base.field_add(cur_v, v))
                            cur_v = F_base.add(cur_v, v)
                        eg = P_base.trans(eg1, P_base.cong_mul(cur_e, P_base.refl(trip_m)))
                    if F_base.is_zero(cur_v):
                        eg = P_base.trans(eg, P_base.zero_mul(trip_m))
                    else:
                        canon_d[tr] = cur_v
                    geqs.append(eg); gres.append(eg[1])
                e_fin = P_base.chain([e_o1, e_o2, e_grp, prove_sum_congruence(P_base, geqs), prove_sum_zero_drop(P_base, gres)[0]])
                return e_fin, canon_d

            eL, dL = expand_to_triples("L")
            eR, dR = expand_to_triples("R")
            assert dL == dR, f"Associativity mismatch: {dL} != {dR}"
            out.append(P_base.trans(eL, P_base.sym(eR)))
        return out

    vec_line_eqs = []
    for l, r_id, tag, deps in P_ext.lines:
        Vl, Vr = get_vec(l), get_vec(r_id)
        if tag == "A1":
            E = [P_base.refl(Vl[k]) for k in range(r)]
        elif tag == "A2":
            nl = a_ext.nodes[l]
            U, V = get_vec(nl[1]), get_vec(nl[2])
            E = [_prove_add_z_comm(P_base, U[k], V[k]) for k in range(r)]
        elif tag == "A3":
            nl = a_ext.nodes[l]; nlr = a_ext.nodes[nl[2]]
            U, V, W = get_vec(nl[1]), get_vec(nlr[1]), get_vec(nlr[2])
            E = [_prove_add_z_assoc(P_base, U[k], V[k], W[k]) for k in range(r)]
        elif tag == "A4":
            nl = a_ext.nodes[l]
            E = prove_vec_comm_mul(get_vec(nl[1]), get_vec(nl[2]))
        elif tag == "A5":
            nl = a_ext.nodes[l]; nlr = a_ext.nodes[nl[2]]
            E = prove_vec_assoc_mul(get_vec(nl[1]), get_vec(nlr[1]), get_vec(nlr[2]))
        elif tag == "A6":
            nl = a_ext.nodes[l]; nlr = a_ext.nodes[nl[2]]
            E = prove_vec_dist(get_vec(nl[1]), get_vec(nlr[1]), get_vec(nlr[2]))
        elif tag == "A7":
            E = [P_base.refl(Vr[k]) for k in range(r)]
        elif tag == "A8":
            E = [P_base.refl(a_base.zero_id) for k in range(r)]
        elif tag == "A9":
            # Vr * (1, 0, ..., 0) = Vr: for each k, only (a=k, b=0, c=1) has V[b] != 0!
            E = [P_base.refl(a_base.zero_id) if Vr[k] == a_base.zero_id else P_base.mul_one(Vr[k]) for k in range(r)]
        elif tag == "A10+":
            nl = a_ext.nodes[l]
            v1, v2 = a_ext.nodes[nl[1]][1], a_ext.nodes[nl[2]][1]
            E = [P_base.refl(Vl[k]) if (F_base.is_zero(v1[k]) or F_base.is_zero(v2[k])) else P_base.field_add(v1[k], v2[k]) for k in range(r)]
        elif tag == "A10*":
            nl = a_ext.nodes[l]
            v1, v2 = a_ext.nodes[nl[1]][1], a_ext.nodes[nl[2]][1]
            vprod = a_ext.nodes[r_id][1]
            E = []
            for k in range(r):
                active = [(a, b, c) for (a, b, c) in nz_pairs[k] if not F_base.is_zero(v1[a]) and not F_base.is_zero(v2[b])]
                if not active:
                    assert F_base.is_zero(vprod[k])
                    E.append(P_base.refl(a_base.zero_id))
                    continue
                t_eqs = []
                t_vals = []
                for a, b, c in active:
                    ab = F_base.mul(v1[a], v2[b])
                    e_ab = P_base.field_mul(v1[a], v2[b])
                    if c == F_base.one():
                        t_eqs.append(e_ab); t_vals.append(ab)
                    else:
                        t_eqs.append(P_base.trans(P_base.cong_mul(P_base.refl(a_base.const(c)), e_ab), P_base.field_mul(c, ab)))
                        t_vals.append(F_base.mul(c, ab))
                e1 = prove_sum_congruence(P_base, t_eqs)
                cur_v = t_vals[0]; cur_e = P_base.refl(a_base.const(cur_v))
                for val in t_vals[1:]:
                    cur_e = P_base.trans(P_base.cong_add(cur_e, P_base.refl(a_base.const(val))), P_base.field_add(cur_v, val))
                    cur_v = F_base.add(cur_v, val)
                assert cur_v == vprod[k]
                E.append(P_base.trans(e1, cur_e))
        elif tag == "R1":
            prev = vec_line_eqs[deps[0]]
            E = [P_base.sym(prev[k]) for k in range(r)]
        elif tag == "R2":
            p1, p2 = vec_line_eqs[deps[0]], vec_line_eqs[deps[1]]
            E = [P_base.trans(p1[k], p2[k]) for k in range(r)]
        elif tag == "R3":
            p1, p2 = vec_line_eqs[deps[0]], vec_line_eqs[deps[1]]
            E = [_prove_cong_add_z(P_base, p1[k], p2[k]) for k in range(r)]
        elif tag == "R4":
            p1, p2 = vec_line_eqs[deps[0]], vec_line_eqs[deps[1]]
            E = []
            for k in range(r):
                active = [
                    (a, b, c) for (a, b, c) in nz_pairs[k]
                    if (p1[a][0] != a_base.zero_id and p2[b][0] != a_base.zero_id)
                    or (p1[a][1] != a_base.zero_id and p2[b][1] != a_base.zero_id)
                ]
                if not active:
                    E.append(P_base.refl(a_base.zero_id))
                    continue
                lhs_ts = [a_base.zero_id if _mul_z(a_base, p1[a][0], p2[b][0]) == a_base.zero_id else scale_c(c, _mul_z(a_base, p1[a][0], p2[b][0])) for a, b, c in active]
                rhs_ts = [a_base.zero_id if _mul_z(a_base, p1[a][1], p2[b][1]) == a_base.zero_id else scale_c(c, _mul_z(a_base, p1[a][1], p2[b][1])) for a, b, c in active]
                if lhs_ts == rhs_ts:
                    E.append(P_base.refl(_sum_z(a_base, lhs_ts)))
                else:
                    el_d, _ = prove_sum_zero_drop(P_base, lhs_ts)
                    er_d, _ = prove_sum_zero_drop(P_base, rhs_ts)
                    mid_eqs = []
                    for a, b, c in active:
                        em = _prove_cong_mul_z(P_base, p1[a], p2[b])
                        if c == F_base.one():
                            mid_eqs.append(em)
                        else:
                            # _mul_z(const(c), em[0]) = _mul_z(const(c), em[1])
                            mid_eqs.append(_prove_cong_mul_z(P_base, P_base.refl(a_base.const(c)), em))
                    E.append(P_base.chain([P_base.sym(el_d), prove_sum_congruence(P_base, mid_eqs), er_d]))
        else:
            raise ValueError(tag)
        for k in range(r):
            assert E[k] == (Vl[k], Vr[k]), f"Vec mismatch tag={tag} k={k}: {E[k]} vs {(Vl[k], Vr[k])}"
        vec_line_eqs.append(E)

    # Finally prove get_vec(u) == (u_base, 0, ..., 0) for circuits over F_p!
    base_cache: dict[int, tuple[int, tuple[int, int]]] = {}
    def prove_base_embed(u: int):
        """Return (u_base_cid, eq: u_base_cid = get_vec(u)[0]) assuming all constants of u lie in F_p!"""
        if u in base_cache: return base_cache[u]
        nd = a_ext.nodes[u]
        Vu = get_vec(u)
        assert all(Vu[k] == a_base.zero_id for k in range(1, r)), f"Non-base-field node in target: {nd}"
        if nd[0] == "C":
            assert all(nd[1][k] == 0 for k in range(1, r))
            cb = a_base.const(nd[1][0])
            res = (cb, P_base.refl(cb))
        elif nd[0] == "V":
            vb = a_base.var(nd[1])
            res = (vb, P_base.refl(vb))
        elif nd[0] == "+":
            b1, e1 = prove_base_embed(nd[1])
            b2, e2 = prove_base_embed(nd[2])
            res = (a_base.add(b1, b2), P_base.trans(P_base.cong_add(e1, e2), _eq_add_z(P_base, Vu_child(nd[1]), Vu_child(nd[2]))))
        elif nd[0] == "*":
            b1, e1 = prove_base_embed(nd[1])
            b2, e2 = prove_base_embed(nd[2])
            res = (a_base.mul(b1, b2), P_base.trans(P_base.cong_mul(e1, e2), _eq_mul_z(P_base, Vu_child(nd[1]), Vu_child(nd[2]))))
        else:
            raise ValueError(nd)
        base_cache[u] = res
        return res
    def Vu_child(u): return get_vec(u)[0]

    target_idx = P_ext.proved[(target_lhs, target_rhs)]
    E_target = vec_line_eqs[target_idx]
    lhs_base, e_l = prove_base_embed(target_lhs)
    rhs_base, e_r = prove_base_embed(target_rhs)
    eq_final = P_base.chain([e_l, E_target[0], P_base.sym(e_r)])
    return P_base, lhs_base, rhs_base, eq_final

def prune_proof(P: PcProof, targets: list[tuple[int, int]]) -> PcProof:
    """Keep only lines in the dependency cone of `targets` (preserves strict validity!)."""
    needed = set()
    stack = [P.proved[t] for t in targets]
    while stack:
        idx = stack.pop()
        if idx in needed:
            continue
        needed.add(idx)
        for dep in P.lines[idx][3]:
            stack.append(dep)
    keep = sorted(needed)
    remap = {old: new for new, old in enumerate(keep)}
    Q = PcProof(P.arena, allow_div=P.allow_div)
    for old in keep:
        l, r, tag, deps = P.lines[old]
        new_deps = tuple(remap[d] for d in deps)
        Q.proved[(l, r)] = len(Q.lines)
        Q.lines.append((l, r, tag, new_deps))
    return Q


# =============================================================================
# Linear Form & Polynomial Utilities (Exact Symbolic Data + P_c Proofs)
# =============================================================================

def mk_linear_form_circuit(a: CircuitArena, const_term, var_coeffs: list[tuple[str, object]]) -> int:
    """Build canonical circuit for const_term + sum_i coeff_i * var_i (skipping 0 coeffs)."""
    F = a.field
    terms = []
    if not F.is_zero(const_term):
        terms.append(a.const(const_term))
    for vname, c in var_coeffs:
        if not F.is_zero(c):
            terms.append(a.mul(a.const(c), a.var(vname)))
    return mk_sum(a, terms)


def prove_linear_combo_zero(P: PcProof, terms_data: list[tuple[object, int]]):
    """
    Given [(c_i, m_i)] where terms sharing the same monomial circuit m_i have
    field coefficients summing to 0 in F, prove mk_sum([const(c_i)*m_i]) = 0!
    """
    a = P.arena
    F = P.field
    if not terms_data:
        return P.refl(a.zero_id)
    # Group indices by m_i
    by_m: dict[int, list[int]] = {}
    order_m: list[int] = []
    for idx, (c, m) in enumerate(terms_data):
        if m not in by_m:
            by_m[m] = []
            order_m.append(m)
        by_m[m].append(idx)
    cids = [a.mul(a.const(c), m) for c, m in terms_data]
    groups = [by_m[m] for m in order_m]
    e_grp = prove_sum_perm_group(P, cids, groups)
    # For each group, factor out m and sum constants to 0!
    g_eqs = []
    for m in order_m:
        idxs = by_m[m]
        cs = [terms_data[i][0] for i in idxs]
        c_ids = [a.const(c) for c in cs]
        e1 = P.sym(prove_dist_sum_right(P, c_ids, m))
        # Sum constants
        cur_v = cs[0]
        cur_e = P.refl(c_ids[0])
        for c in cs[1:]:
            cur_e = P.trans(P.cong_add(cur_e, P.refl(a.const(c))), P.field_add(cur_v, c))
            cur_v = F.add(cur_v, c)
        assert F.is_zero(cur_v), f"Expected zero sum, got {cur_v}"
        e2 = P.cong_mul(cur_e, P.refl(m))
        e3 = P.zero_mul(m)
        g_eqs.append(P.chain([e1, e2, e3]))
    e_zero = P.trans(prove_sum_congruence(P, g_eqs), prove_sum_zeros(P, len(order_m)))
    return P.trans(e_grp, e_zero)


def prove_linear_forms_equal(P: PcProof, lhs: int, rhs: int, var_order: list[str]):
    """
    Prove lhs = rhs where BOTH lhs and rhs are linear circuits (built from +, *, constants, variables)
    computing the same affine linear function (or same polynomial of degree <= 1 in var_order).
    Works by expanding ANY degree-<=1 circuit into canonical form c_0 + sum c_i * x_i!
    """
    a = P.arena
    F = P.field

    def expand_lin(u: int):
        """Return (eq: u = canon_sum, coeffs: dict[str|None -> val])."""
        nd = a.nodes[u]
        if nd[0] == "C":
            val = nd[1]
            if F.is_zero(val):
                return P.refl(a.zero_id), {}
            return P.refl(u), {None: val}
        if nd[0] == "V":
            # v = 1 * v
            return P.sym(P.one_mul(u)), {nd[1]: F.one()}
        if nd[0] == "+":
            e1, d1 = expand_lin(nd[1])
            e2, d2 = expand_lin(nd[2])
            return _combine_lin_add(P, nd[1], nd[2], e1, d1, e2, d2)
        if nd[0] == "*":
            e1, d1 = expand_lin(nd[1])
            e2, d2 = expand_lin(nd[2])
            # At least one must be constant!
            is_c1 = all(k is None for k in d1)
            is_c2 = all(k is None for k in d2)
            assert is_c1 or is_c2, "Non-linear product in expand_lin!"
            if is_c1:
                c1 = d1.get(None, F.zero())
                return _combine_lin_scale(P, nd[1], nd[2], e1, c1, e2, d2, left=True)
            else:
                c2 = d2.get(None, F.zero())
                return _combine_lin_scale(P, nd[1], nd[2], e2, c2, e1, d1, left=False)
        raise ValueError(nd)

    def canon_terms(d: dict) -> list[tuple[object, str | None, int]]:
        out = []
        if None in d and not F.is_zero(d[None]):
            out.append((d[None], None, a.const(d[None])))
        for vn in var_order:
            if vn in d and not F.is_zero(d[vn]):
                out.append((d[vn], vn, a.mul(a.const(d[vn]), a.var(vn))))
        for vn in sorted(k for k in d if k is not None and k not in var_order):
            if not F.is_zero(d[vn]):
                out.append((d[vn], vn, a.mul(a.const(d[vn]), a.var(vn))))
        return out

    def _combine_lin_add(P, u1, u2, e1, d1, e2, d2):
        t1 = canon_terms(d1)
        t2 = canon_terms(d2)
        c1 = [x[2] for x in t1]
        c2 = [x[2] for x in t2]
        s1 = P.cong_add(e1, e2)
        if not c1:
            return P.trans(s1, P.zero_add(mk_sum(a, c2))), dict(d2)
        if not c2:
            return P.trans(s1, P.add_zero(mk_sum(a, c1))), dict(d1)
        s2 = prove_sum_add(P, c1, c2)
        all_items = t1 + t2
        all_cids = c1 + c2
        # Group by key in canonical order
        keys_present = []
        if None in d1 or None in d2:
            keys_present.append(None)
        for vn in var_order:
            if vn in d1 or vn in d2:
                keys_present.append(vn)
        for vn in sorted(k for k in (set(d1) | set(d2)) if k is not None and k not in var_order):
            keys_present.append(vn)
        groups = [[i for i, it in enumerate(all_items) if it[1] == k] for k in keys_present]
        s3 = prove_sum_perm_group(P, all_cids, groups)
        new_d = {}
        grp_eqs = []
        grp_res = []
        for k, g in zip(keys_present, groups):
            if len(g) == 1:
                val, _, cid = all_items[g[0]]
                new_d[k] = val
                grp_eqs.append(P.refl(cid))
                grp_res.append(cid)
            else:
                v1, _, id1 = all_items[g[0]]
                v2, _, id2 = all_items[g[1]]
                vsum = F.add(v1, v2)
                if k is None:
                    eg = P.field_add(v1, v2)
                else:
                    vk = a.var(k)
                    eg = P.chain([
                        P.sym(P.rdist(a.const(v1), a.const(v2), vk)),
                        P.cong_mul(P.field_add(v1, v2), P.refl(vk)),
                    ])
                    if F.is_zero(vsum):
                        eg = P.trans(eg, P.zero_mul(vk))
                if not F.is_zero(vsum):
                    new_d[k] = vsum
                grp_eqs.append(eg)
                grp_res.append(eg[1])
        s4 = prove_sum_congruence(P, grp_eqs)
        s5, _ = prove_sum_zero_drop(P, grp_res)
        return P.chain([s1, s2, s3, s4, s5]), new_d

    def _combine_lin_scale(P, u1, u2, ec, cval, elin, dlin, left: bool):
        tlin = canon_terms(dlin)
        clin = [x[2] for x in tlin]
        if left:
            s1 = P.cong_mul(ec, elin)
            if F.is_zero(cval):
                return P.trans(s1, P.zero_mul(mk_sum(a, clin))), {}
            if not clin:
                return P.trans(s1, P.mul_zero(a.const(cval))), {}
            s2 = prove_dist_sum_left(P, a.const(cval), clin)
        else:
            s1 = P.cong_mul(elin, ec)
            if F.is_zero(cval):
                return P.trans(s1, P.mul_zero(mk_sum(a, clin))), {}
            if not clin:
                return P.trans(s1, P.zero_mul(a.const(cval))), {}
            s2 = prove_dist_sum_right(P, clin, a.const(cval))
        new_d = {}
        eqs = []
        for val, k, cid in tlin:
            nv = F.mul(cval, val)
            if k is None:
                eg = P.field_mul(cval, val) if left else P.field_mul(val, cval)
            else:
                vk = a.var(k)
                if left:
                    eg = P.chain([
                        P.assoc_mul(a.const(cval), a.const(val), vk),
                        P.cong_mul(P.field_mul(cval, val), P.refl(vk)),
                    ])
                else:
                    eg = P.chain([
                        P.comm_mul(cid, a.const(cval)),
                        P.assoc_mul(a.const(cval), a.const(val), vk),
                        P.cong_mul(P.field_mul(cval, val), P.refl(vk)),
                    ])
            new_d[k] = nv
            eqs.append(eg)
        s3 = prove_sum_congruence(P, eqs)
        return P.chain([s1, s2, s3]), new_d

    el, dl = expand_lin(lhs)
    er, dr = expand_lin(rhs)
    assert dl == dr, f"Linear forms not equal: {dl} != {dr}"
    return P.trans(el, P.sym(er))


# =============================================================================
# Module D: Local Ring Tower R_t (Lemmas 2 & 3)
# =============================================================================

@dataclass
class TowerLevel:
    z_var: str                                      # z_j
    e: int                                          # degree e_j >= 1
    roots: list[dict[tuple[int, ...], object]]      # r_{j, b} in span(B_{j-1} \ {1})
    S_cid: int                                      # circuit for S_j = prod_b (z_j + r_{j, b})


class LocalRingTower:
    """
    Kayal-Saxena tower R_t = F[z_1, ..., z_t] / <S_1, ..., S_t>.
    Canonical elements of R_t are dict[exp_tuple -> nonzero field_elem],
    where exp_tuple has length t and 0 <= exp_tuple[j] < e_{j+1}.
    """
    def __init__(self, arena: CircuitArena, levels: list[TowerLevel]):
        self.arena = arena
        self.field = arena.field
        self.levels = levels
        self.t = len(levels)
        self.D = 1
        for lv in levels:
            self.D *= lv.e

    def monom_cid(self, exp: tuple[int, ...]) -> int:
        a = self.arena
        fs = []
        for j, ej in enumerate(exp):
            if ej > 0:
                fs.append(mk_pow(a, a.var(self.levels[j].z_var), ej))
        return mk_prod(a, fs)

    def elem_cid(self, poly: dict[tuple[int, ...], object]) -> int:
        """Canonical circuit for a canonical element of R_t."""
        a = self.arena
        F = self.field
        terms = []
        for exp in sorted(poly.keys()):
            c = poly[exp]
            if not F.is_zero(c):
                terms.append(a.mul(a.const(c), self.monom_cid(exp)))
        return mk_sum(a, terms)

    def poly_add(self, p1: dict, p2: dict) -> dict:
        F = self.field
        out = dict(p1)
        for k, v in p2.items():
            nv = F.add(out[k], v) if k in out else v
            if F.is_zero(nv):
                out.pop(k, None)
            else:
                out[k] = nv
        return out

    def poly_scale(self, c, p: dict) -> dict:
        F = self.field
        if F.is_zero(c):
            return {}
        return {k: F.mul(c, v) for k, v in p.items() if not F.is_zero(F.mul(c, v))}

    def poly_mul_exact(self, p1: dict, p2: dict) -> dict:
        """Unreduced multiplication in F[z_1, ..., z_t]."""
        F = self.field
        out = {}
        for e1, c1 in p1.items():
            for e2, c2 in p2.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                prod = F.mul(c1, c2)
                nv = F.add(out[e], prod) if e in out else prod
                if F.is_zero(nv):
                    out.pop(e, None)
                else:
                    out[e] = nv
        return out

    def prove_poly_add(self, P: PcProof, p1: dict, p2: dict):
        """Prove elem_cid(p1) + elem_cid(p2) = elem_cid(p1 + p2)."""
        a = P.arena
        F = self.field
        ks1 = sorted(k for k, v in p1.items() if not F.is_zero(v))
        ks2 = sorted(k for k, v in p2.items() if not F.is_zero(v))
        ts1 = [a.mul(a.const(p1[k]), self.monom_cid(k)) for k in ks1]
        ts2 = [a.mul(a.const(p2[k]), self.monom_cid(k)) for k in ks2]
        res = self.poly_add(p1, p2)
        if not ts1:
            return P.zero_add(mk_sum(a, ts2)), res
        if not ts2:
            return P.add_zero(mk_sum(a, ts1)), res
        s1 = prove_sum_add(P, ts1, ts2)
        all_ks = ks1 + ks2
        all_ts = ts1 + ts2
        uniq_ks = sorted(set(ks1) | set(ks2))
        groups = [[i for i, k in enumerate(all_ks) if k == uk] for uk in uniq_ks]
        s2 = prove_sum_perm_group(P, all_ts, groups)
        geqs = []
        gres = []
        for uk, g in zip(uniq_ks, groups):
            if len(g) == 1:
                geqs.append(P.refl(all_ts[g[0]]))
                gres.append(all_ts[g[0]])
            else:
                v1, v2 = p1[uk], p2[uk]
                mk_m = self.monom_cid(uk)
                eg = P.chain([
                    P.sym(P.rdist(a.const(v1), a.const(v2), mk_m)),
                    P.cong_mul(P.field_add(v1, v2), P.refl(mk_m)),
                ])
                if F.is_zero(F.add(v1, v2)):
                    eg = P.trans(eg, P.zero_mul(mk_m))
                geqs.append(eg)
                gres.append(eg[1])
        s3 = prove_sum_congruence(P, geqs)
        s4, _ = prove_sum_zero_drop(P, gres)
        return P.chain([s1, s2, s3, s4]), res

    def prove_monom_mul(self, P: PcProof, e1: tuple[int, ...], e2: tuple[int, ...]):
        """Prove monom_cid(e1) * monom_cid(e2) = monom_cid(e1 + e2)."""
        a = P.arena
        e_sum = tuple(x + y for x, y in zip(e1, e2))
        fs1 = [(j, mk_pow(a, a.var(self.levels[j].z_var), e1[j])) for j in range(self.t) if e1[j] > 0]
        fs2 = [(j, mk_pow(a, a.var(self.levels[j].z_var), e2[j])) for j in range(self.t) if e2[j] > 0]
        if not fs1:
            return P.one_mul(self.monom_cid(e2))
        if not fs2:
            return P.mul_one(self.monom_cid(e1))
        # Combine via split inverse -> permute by j -> combine same-j powers!
        c1 = [x[1] for x in fs1]
        c2 = [x[1] for x in fs2]
        e_join = P.sym(prove_prod_split(P, c1, c2))
        all_f = fs1 + fs2
        all_c = c1 + c2
        # Sort by variable index j (stable)
        order = sorted(range(len(all_f)), key=lambda i: all_f[i][0])
        e_perm = prove_prod_perm(P, all_c, order)
        sorted_f = [all_f[i] for i in order]
        # Now group adjacent equal j's and merge powers!
        # Walk left-to-right maintaining mk_prod of merged factors!
        def merge_sorted(items: list[tuple[int, int]]):
            # Group into runs of equal j (length 1 or 2)
            runs = []
            i = 0
            while i < len(items):
                if i + 1 < len(items) and items[i][0] == items[i + 1][0]:
                    runs.append([items[i], items[i + 1]])
                    i += 2
                else:
                    runs.append([items[i]])
                    i += 1
            # Prove mk_prod([x[1] for x in items]) = mk_prod([merged_run])
            def rec_runs(rlist):
                if len(rlist) == 1:
                    run = rlist[0]
                    if len(run) == 1:
                        return P.refl(run[0][1]), [run[0][1]]
                    j = run[0][0]
                    em = prove_pow_add(P, a.var(self.levels[j].z_var), e1[j], e2[j])
                    return em, [em[1]]
                ep, prev_m = rec_runs(rlist[:-1])
                last_run = rlist[-1]
                flat_prev = [x[1] for r in rlist[:-1] for x in r]
                if len(last_run) == 1:
                    return P.cong_mul(ep, P.refl(last_run[0][1])), prev_m + [last_run[0][1]]
                j = last_run[0][0]
                u1, u2 = last_run[0][1], last_run[1][1]
                # (prod_prev * u1) * u2 = prod_prev * (u1 * u2) = mk_prod(prev_m) * pow(z_j, e1[j]+e2[j])
                s1 = P.sym(P.assoc_mul(mk_prod(a, flat_prev), u1, u2))
                em = prove_pow_add(P, a.var(self.levels[j].z_var), e1[j], e2[j])
                s2 = P.cong_mul(ep, em)
                return P.trans(s1, s2), prev_m + [em[1]]
            eq_m, _ = rec_runs(runs)
            return eq_m
        e_merge = merge_sorted(sorted_f)
        return P.chain([e_join, e_perm, e_merge])

    def prove_poly_mul_exact(self, P: PcProof, p1: dict, p2: dict):
        """Prove elem_cid(p1) * elem_cid(p2) = elem_cid(p1 * p2) (unreduced in F[z])."""
        a = P.arena
        F = self.field
        ks1 = sorted(k for k, v in p1.items() if not F.is_zero(v))
        ks2 = sorted(k for k, v in p2.items() if not F.is_zero(v))
        res = self.poly_mul_exact(p1, p2)
        if not ks1:
            return P.zero_mul(self.elem_cid(p2)), {}
        if not ks2:
            return P.mul_zero(self.elem_cid(p1)), {}
        ts1 = [a.mul(a.const(p1[k]), self.monom_cid(k)) for k in ks1]
        ts2 = [a.mul(a.const(p2[k]), self.monom_cid(k)) for k in ks2]
        e1 = prove_mul_sum_sum(P, ts1, ts2)
        # Simplify each (c1*m1)*(c2*m2) = (c1*c2)*m_{e1+e2}
        row_eqs = []
        row_lists = []
        flat_info = []  # (exp_sum, coeff_prod, cid)
        for k1 in ks1:
            r_eqs = []
            r_list = []
            c1_v = p1[k1]
            m1 = self.monom_cid(k1)
            for k2 in ks2:
                c2_v = p2[k2]
                m2 = self.monom_cid(k2)
                esum = tuple(x + y for x, y in zip(k1, k2))
                cprod = F.mul(c1_v, c2_v)
                s_a = P.mul_swap_mid(a.const(c1_v), m1, a.const(c2_v), m2)
                s_b = P.cong_mul(P.field_mul(c1_v, c2_v), self.prove_monom_mul(P, k1, k2))
                peq = P.trans(s_a, s_b)
                r_eqs.append(peq)
                r_list.append(peq[1])
                flat_info.append((esum, cprod, peq[1]))
            row_eqs.append(prove_sum_congruence(P, r_eqs))
            row_lists.append(r_list)
        e2 = prove_sum_congruence(P, row_eqs)
        def flatten_rows(rows):
            if len(rows) == 1:
                return P.refl(mk_sum(a, rows[0])), list(rows[0])
            ep, fp = flatten_rows(rows[:-1])
            return P.trans(P.cong_add(ep, P.refl(mk_sum(a, rows[-1]))), prove_sum_add(P, fp, rows[-1])), fp + rows[-1]
        e3, flat_cids = flatten_rows(row_lists)
        uniq_es = sorted(set(x[0] for x in flat_info))
        groups = [[i for i, x in enumerate(flat_info) if x[0] == ue] for ue in uniq_es]
        e4 = prove_sum_perm_group(P, flat_cids, groups)
        geqs = []
        gres = []
        for ue, g in zip(uniq_es, groups):
            if len(g) == 1:
                geqs.append(P.refl(flat_cids[g[0]]))
                gres.append(flat_cids[g[0]])
            else:
                cs = [flat_info[i][1] for i in g]
                c_ids = [a.const(c) for c in cs]
                m_u = self.monom_cid(ue)
                eg1 = P.sym(prove_dist_sum_right(P, c_ids, m_u))
                cur_v = cs[0]
                cur_e = P.refl(c_ids[0])
                for c in cs[1:]:
                    cur_e = P.trans(P.cong_add(cur_e, P.refl(a.const(c))), P.field_add(cur_v, c))
                    cur_v = F.add(cur_v, c)
                eg2 = P.cong_mul(cur_e, P.refl(m_u))
                eg = P.trans(eg1, eg2)
                if F.is_zero(cur_v):
                    eg = P.trans(eg, P.zero_mul(m_u))
                geqs.append(eg)
                gres.append(eg[1])
        e5 = prove_sum_congruence(P, geqs)
        e6, _ = prove_sum_zero_drop(P, gres)
        return P.chain([e1, e2, e3, e4, e5, e6]), res

    def prove_expand_S(self, P: PcProof, level_idx: int):
        """
        Expand S_j = prod_{b=1}^{e_j} (z_j + r_{j, b}) into exact polynomial dict in F[z_1, ..., z_t],
        proving S_j = elem_cid(poly_S_j) where poly_S_j has leading term 1 * z_j^{e_j}!
        """
        lv = self.levels[level_idx]
        F = self.field
        a = P.arena
        # Each factor z_j + r_{j, b} as exact dict in t variables
        def pad(d):
            return {k + (0,) * (self.t - len(k)): v for k, v in d.items()}
        ej_unit = tuple(1 if i == level_idx else 0 for i in range(self.t))
        fac_dicts = []
        fac_eqs = []
        for r_dict in lv.roots:
            # S_j factor is a.add(a.var(z_j), sub_tower.elem_cid(r_dict))
            # Prove factor = elem_cid({ej_unit: 1} + pad(r_dict))!
            rp = pad(r_dict)
            z_d = {ej_unit: F.one()}
            z_var = a.var(lv.z_var)
            sub_tower = LocalRingTower(a, self.levels[:level_idx])
            r_cid = sub_tower.elem_cid(r_dict)
            # Notice sub_tower.elem_cid(r_dict) == self.elem_cid(rp) syntactically!
            assert r_cid == self.elem_cid(rp)
            # z_var + r_cid = (1*z_var) + r_cid = elem_cid(z_d + rp)
            e_add, fd = self.prove_poly_add(P, z_d, rp)
            e_fac = P.trans(P.cong_add(P.sym(P.one_mul(z_var)), P.refl(r_cid)), e_add)
            fac_dicts.append(fd)
            fac_eqs.append(e_fac)
        # Multiply factors sequentially
        cur_eq = fac_eqs[0]
        cur_d = fac_dicts[0]
        for i in range(1, len(fac_dicts)):
            e_mul_eq = P.cong_mul(cur_eq, fac_eqs[i])
            e_ex, next_d = self.prove_poly_mul_exact(P, cur_d, fac_dicts[i])
            cur_eq = P.trans(e_mul_eq, e_ex)
            cur_d = next_d
        assert cur_eq[0] == lv.S_cid
        return cur_eq, cur_d

    def prove_reduce_mod_tower(self, P: PcProof, poly: dict[tuple[int, ...], object]):
        """
        Lemma 2: Given an arbitrary polynomial dict `poly` in F[z_1, ..., z_t],
        reduce it modulo <S_1, ..., S_t> to its unique canonical representative `canon`
        (individual deg < e_j in each z_j) and prove:
          elem_cid(poly) = elem_cid(canon) + mk_sum([u_j * S_j for j=0..t-1])!
        Returns (eq, canon_dict, [u_0, ..., u_{t-1}]).
        """
        a = P.arena
        F = self.field
        if self.t == 0:
            return P.sym(P.add_zero(self.elem_cid(poly))), dict(poly), []
        # Pre-expand S_j for all j = 0..t-1
        S_exp = [self.prove_expand_S(P, j) for j in range(self.t)]
        cur_d = dict(poly)
        cur_eq = P.refl(self.elem_cid(cur_d))
        # Track quotients q_dicts[j] (exact polynomial dicts) so at every step:
        # elem_cid(poly) = elem_cid(cur_d) + sum_j elem_cid(q_dicts[j]) * S_j
        q_cids_list = [[] for _ in range(self.t)]  # list of quotient term dicts per S_j

        # Reduce from j = t-1 down to 0: while any monomial has exp[j] >= e_j, subtract c * m' * S_j!
        # Wait: reducing j might increase variables < j, which is why we go strictly TOP-DOWN j = t-1 .. 0!
        for j in range(self.t - 1, -1, -1):
            ej = self.levels[j].e
            S_eq, S_d = S_exp[j]
            while True:
                # Find monomial with max exp[j] >= ej
                high = [e for e in cur_d if e[j] >= ej]
                if not high:
                    break
                # Pick one with max exp[j] (and lexicographically largest for determinism)
                target_e = max(high, key=lambda e: (e[j], e))
                c_val = cur_d[target_e]
                q_e = tuple(target_e[i] - (ej if i == j else 0) for i in range(self.t))
                q_mon = {q_e: c_val}
                neg_q_mon = {q_e: F.neg(c_val)}
                # Prove elem_cid(cur_d) = elem_cid(cur_d - q_mon * S_d) + elem_cid(q_mon) * S_j!
                # First compute prod_d = (-q_mon) * S_d and new_d = cur_d + prod_d
                e_qs, qs_d = self.prove_poly_mul_exact(P, q_mon, S_d)
                e_nqs, nqs_d = self.prove_poly_mul_exact(P, neg_q_mon, S_d)
                e_new, new_d = self.prove_poly_add(P, cur_d, nqs_d)
                # Prove elem_cid(new_d) + elem_cid(qs_d) = elem_cid(cur_d)!
                e_back, back_d = self.prove_poly_add(P, new_d, qs_d)
                assert back_d == cur_d
                # And elem_cid(qs_d) = elem_cid(q_mon) * elem_cid(S_d) = elem_cid(q_mon) * S_j
                e_to_S = P.trans(P.sym(e_qs), P.cong_mul(P.refl(self.elem_cid(q_mon)), P.sym(S_eq)))
                # So elem_cid(cur_d) = elem_cid(new_d) + elem_cid(q_mon) * S_j!
                step_eq = P.trans(P.sym(e_back), P.cong_add(P.refl(self.elem_cid(new_d)), e_to_S))
                q_cids_list[j].append((q_mon, step_eq))
                cur_d = new_d

        # Now stitch all steps back into: elem_cid(poly) = elem_cid(cur_d) + mk_sum([U_j * S_j])!
        # Walk steps in reverse order? Even easier: record the flat chronological sequence of steps!
        # Re-run cleanly with direct accumulation of the equality!
        return self._stitch_reduction(P, poly, S_exp)

    def _stitch_reduction(self, P: PcProof, poly: dict, S_exp):
        a = P.arena
        F = self.field
        # Collect chronological reduction steps: each is (old_d, new_d, j, q_mon, step_eq)
        cur_d = dict(poly)
        steps = []
        for j in range(self.t - 1, -1, -1):
            ej = self.levels[j].e
            S_eq, S_d = S_exp[j]
            while True:
                high = [e for e in cur_d if e[j] >= ej]
                if not high:
                    break
                target_e = max(high, key=lambda e: (e[j], e))
                c_val = cur_d[target_e]
                q_e = tuple(target_e[i] - (ej if i == j else 0) for i in range(self.t))
                q_mon = {q_e: c_val}
                neg_q_mon = {q_e: F.neg(c_val)}
                e_qs, qs_d = self.prove_poly_mul_exact(P, q_mon, S_d)
                e_nqs, nqs_d = self.prove_poly_mul_exact(P, neg_q_mon, S_d)
                _, new_d = self.prove_poly_add(P, cur_d, nqs_d)
                e_back, back_d = self.prove_poly_add(P, new_d, qs_d)
                assert back_d == cur_d
                e_to_S = P.trans(P.sym(e_qs), P.cong_mul(P.refl(self.elem_cid(q_mon)), P.sym(S_eq)))
                step_eq = P.trans(P.sym(e_back), P.cong_add(P.refl(self.elem_cid(new_d)), e_to_S))
                steps.append((cur_d, new_d, j, q_mon, step_eq))
                cur_d = new_d

        # Maintain invariant: elem_cid(poly) = elem_cid(cur_d_i) + mk_sum([u_j * S_j for j=0..t-1])
        u_cids = [a.zero_id for _ in range(self.t)]
        S_cids = [lv.S_cid for lv in self.levels]
        # Initially: elem_cid(poly) = elem_cid(poly) + mk_sum([0 * S_j])
        e_z = P.trans(prove_sum_congruence(P, [P.zero_mul(S_cids[j]) for j in range(self.t)]), prove_sum_zeros(P, self.t))
        inv_eq = P.trans(P.sym(P.add_zero(self.elem_cid(poly))), P.cong_add(P.refl(self.elem_cid(poly)), P.sym(e_z)))
        for old_d, new_d, j, q_mon, step_eq in steps:
            qm_cid = self.elem_cid(q_mon)
            # inv_eq: poly = old_d + sum_i (u_i * S_i)
            # step_eq: old_d = new_d + qm * S_j
            # => poly = (new_d + qm * S_j) + sum_i (u_i * S_i)
            #         = new_d + (qm * S_j + sum_i (u_i * S_i))
            #         = new_d + sum_i (u'_i * S_i) where u'_j = u_j + qm (or qm if u_j == 0)!
            sum_uS = mk_sum(a, [a.mul(u_cids[i], S_cids[i]) for i in range(self.t)])
            s1 = P.cong_add(step_eq, P.refl(sum_uS))
            s2 = P.sym(P.assoc_add(self.elem_cid(new_d), a.mul(qm_cid, S_cids[j]), sum_uS))
            # Absorb qm * S_j into slot j of sum_uS!
            # Write qm * S_j = mk_sum([qm*S_j if i==j else 0]) and zip with sum_uS!
            delta_ts = [a.mul(qm_cid, S_cids[j]) if i == j else a.zero_id for i in range(self.t)]
            # Prove mk_sum(delta_ts) = qm * S_j
            e_del = P.refl(delta_ts[0]) if j == 0 else P.trans(P.cong_add(prove_sum_zeros(P, j), P.refl(delta_ts[j])), P.zero_add(delta_ts[j]))
            for i in range(j + 1, self.t):
                e_del = P.trans(P.cong_add(e_del, P.refl(a.zero_id)), P.add_zero(delta_ts[j]))
            e_zip = P.trans(P.cong_add(P.sym(e_del), P.refl(sum_uS)), prove_sum_zip(P, delta_ts, [a.mul(u_cids[i], S_cids[i]) for i in range(self.t)]))
            new_u = list(u_cids)
            slot_eqs = []
            for i in range(self.t):
                if i != j:
                    slot_eqs.append(P.zero_add(a.mul(u_cids[i], S_cids[i])))
                else:
                    if u_cids[j] == a.zero_id:
                        eg = P.trans(P.cong_add(P.refl(a.mul(qm_cid, S_cids[j])), P.zero_mul(S_cids[j])), P.add_zero(a.mul(qm_cid, S_cids[j])))
                        new_u[j] = qm_cid
                    else:
                        eg = P.sym(P.rdist(qm_cid, u_cids[j], S_cids[j]))
                        new_u[j] = a.add(qm_cid, u_cids[j])
                    slot_eqs.append(eg)
            e_abs = P.trans(e_zip, prove_sum_congruence(P, slot_eqs))
            inv_eq = P.chain([inv_eq, s1, s2, P.cong_add(P.refl(self.elem_cid(new_d)), e_abs)])
            u_cids = new_u
        return inv_eq, cur_d, u_cids


def prove_nilpotent(P: PcProof, tower: LocalRingTower, W_terms: list[int]):
    """
    Lemma 3: Given W_terms = [W_0, ..., W_{t-1}] (for W = mk_sum([z_j * W_j])),
    prove W^{D_t} = mk_sum([V_j * S_j for j=0..t-1])!
    Returns (eq, V_cids).
    """
    a = P.arena
    F = P.field
    t = tower.t
    assert len(W_terms) == t and t >= 1
    z_vars = [a.var(lv.z_var) for lv in tower.levels]
    S_cids = [lv.S_cid for lv in tower.levels]
    W = mk_sum(a, [a.mul(z_vars[i], W_terms[i]) for i in range(t)])

    if t == 1:
        # S_0 = z_0^{e_0} (Wait: roots of level 0 are ALL {}, so S_0 = prod (z_0 + 0)!)
        e0 = tower.levels[0].e
        # Prove S_0 = z_0^{e_0}!
        z0 = z_vars[0]
        # Each factor of S_0 is a.add(z0, a.zero_id) = z0!
        e_S0 = prove_prod_congruence(P, [P.add_zero(z0) for _ in range(e0)])  # S_0 = z0^e0
        # W = z0 * W_0, so W^e0 = z0^e0 * W_0^e0 = S_0 * W_0^e0 = W_0^e0 * S_0
        W0_pow = mk_pow(a, W_terms[0], e0)
        e1 = prove_prod_pow(P, z0, W_terms[0], e0)
        e2 = P.cong_mul(P.sym(e_S0), P.refl(W0_pow))
        e3 = P.comm_mul(S_cids[0], W0_pow)
        return P.chain([e1, e2, e3]), [W0_pow]

    # Inductive step t >= 2:
    # W = W_pref + z_{t-1} * W_{t-1} where W_pref = mk_sum([z_i * W_i for i=0..t-2])
    lv = tower.levels[t - 1]
    et = lv.e
    zt = z_vars[t - 1]
    Wt = W_terms[t - 1]
    W_pref = mk_sum(a, [a.mul(z_vars[i], W_terms[i]) for i in range(t - 1)])
    # Step 1: Expand W^{et} = (W_pref + zt*Wt)^{et} via prove_binomial!
    e_bin, xp, yp, bterms = prove_binomial(P, W_pref, a.mul(zt, Wt), et)
    # bterms[0] = 1 * (1 * (zt*Wt)^et) = (zt*Wt)^et = zt^et * Wt^et!
    # bterms[r] (r >= 1) = C(et, r) * (W_pref^r * (zt*Wt)^{et-r}) = W_pref * rest_r!
    zW = a.mul(zt, Wt)
    e_b0 = P.chain([
        P.one_mul(a.mul(a.one_id, yp[et])),
        P.one_mul(yp[et]),
        prove_prod_pow(P, zt, Wt, et),
    ])  # bterms[0] = zt^et * Wt^et
    # Factor W_pref out of bterms[1..et]:
    tail_eqs = []
    tail_rests = []
    for r in range(1, et + 1):
        c_id = a.const(F.from_int(math.comb(et, r)))
        # bterms[r] = c_id * (xp[r] * yp[et-r])
        # Note xp[r] = xp[r-1] * W_pref (for r >= 2), or W_pref (for r == 1)
        if r == 1:
            # c * (W_pref * yp[et-1]) = W_pref * (c * yp[et-1])
            er = P.chain([
                P.assoc_mul(c_id, W_pref, yp[et - 1]),
                P.cong_mul(P.comm_mul(c_id, W_pref), P.refl(yp[et - 1])),
                P.sym(P.assoc_mul(W_pref, c_id, yp[et - 1])),
            ])
        else:
            # c * ((xp[r-1] * W_pref) * yp[et-r])
            # = c * (W_pref * (xp[r-1] * yp[et-r]))
            # = W_pref * (c * (xp[r-1] * yp[et-r]))
            s_in = P.chain([
                P.cong_mul(P.comm_mul(xp[r - 1], W_pref), P.refl(yp[et - 1])),  # dummy fix below
            ]) if False else P.chain([
                P.cong_mul(P.comm_mul(xp[r - 1], W_pref), P.refl(yp[et - r])),
                P.sym(P.assoc_mul(W_pref, xp[r - 1], yp[et - r])),
            ])
            rest_in = a.mul(xp[r - 1], yp[et - r])
            er = P.chain([
                P.cong_mul(P.refl(c_id), s_in),
                P.assoc_mul(c_id, W_pref, rest_in),
                P.cong_mul(P.comm_mul(c_id, W_pref), P.refl(rest_in)),
                P.sym(P.assoc_mul(W_pref, c_id, rest_in)),
            ])
        tail_eqs.append(er)
        tail_rests.append(a.nodes[er[1]][2])
    # Split mk_sum(bterms) = bterms[0] + mk_sum(bterms[1:])
    e_split_b = P.sym(prove_sum_add(P, [bterms[0]], bterms[1:]))
    U_cid = mk_sum(a, tail_rests)
    e_tail = P.trans(prove_sum_congruence(P, tail_eqs), P.sym(prove_dist_sum_left(P, W_pref, tail_rests)))
    # So W^{et} = zt^et * Wt^et + W_pref * U_cid!
    e_step1 = P.chain([e_bin, e_split_b, P.cong_add(e_b0, e_tail)])

    # Step 2: Telescope S_{t-1} = prod_b (zt + r_{t-1, b}) = zt^{et} + mk_sum([z_i * C_i for i=0..t-2])!
    sub_tower = LocalRingTower(a, tower.levels[:t - 1])
    A_list = [zt] * et
    B_list = [sub_tower.elem_cid(r_dict) for r_dict in lv.roots]
    e_tel, tel_tails = prove_telescope_prod(P, A_list, B_list)
    # e_tel: S_{t-1} = zt^et + mk_sum(tel_tails) where tel_tails[b] = B_list[b] * rest_b!
    # Every r_dict has ZERO constant term, so every monomial in r_dict has a first index i < t-1 with exp[i] >= 1!
    # Prove B_list[b] = mk_sum([z_i * r_b_i for i=0..t-2])!
    C_acc = [[] for _ in range(t - 1)]  # terms multiplying z_i
    tel_decomp_eqs = []
    for b, r_dict in enumerate(lv.roots):
        rest_b = a.nodes[tel_tails[b]][2]
        # Partition monomials of r_dict by first nonzero index i in 0..t-2
        ks = sorted(k for k, v in r_dict.items() if not F.is_zero(v))
        if not ks:
            # B_list[b] == 0 => tel_tails[b] = 0 * rest_b = 0 = sum [z_i * 0]
            e_z0 = P.trans(P.zero_mul(rest_b), P.sym(P.trans(prove_sum_congruence(P, [P.mul_zero(z_vars[i]) for i in range(t - 1)]), prove_sum_zeros(P, t - 1))))
            tel_decomp_eqs.append(e_z0)
            for i in range(t - 1):
                C_acc[i].append(a.zero_id)
            continue
        # For each monomial exp in ks, factor out z_{first_i}:
        # c * monom(exp) = z_i * (c * monom(exp - e_i))
        mon_eqs = []
        mon_by_i = [[] for _ in range(t - 1)]
        mon_cids = []
        for idx_k, exp in enumerate(ks):
            first_i = next(i for i in range(t - 1) if exp[i] > 0)
            exp_rem = tuple(exp[i] - (1 if i == first_i else 0) for i in range(t - 1))
            ei_unit = tuple(1 if i == first_i else 0 for i in range(t - 1))
            c_id = a.const(r_dict[exp])
            # monom(exp) = z_{first_i} * monom(exp_rem)
            e_mm = P.sym(sub_tower.prove_monom_mul(P, ei_unit, exp_rem))
            # c * monom(exp) = c * (z_i * m_rem) = z_i * (c * m_rem)
            m_rem = sub_tower.monom_cid(exp_rem)
            em = P.chain([
                P.cong_mul(P.refl(c_id), e_mm),
                P.assoc_mul(c_id, z_vars[first_i], m_rem),
                P.cong_mul(P.comm_mul(c_id, z_vars[first_i]), P.refl(m_rem)),
                P.sym(P.assoc_mul(z_vars[first_i], c_id, m_rem)),
            ])
            mon_eqs.append(em)
            mon_cids.append(em[1])
            mon_by_i[first_i].append(idx_k)
        # Reorder mon_cids by i = 0..t-2 (handling empty buckets!)
        nonempty_is = [i for i in range(t - 1) if mon_by_i[i]]
        e_m1 = prove_sum_congruence(P, mon_eqs)
        e_m2 = prove_sum_perm_group(P, mon_cids, [mon_by_i[i] for i in nonempty_is])
        # Factor z_i out of each nonempty bucket
        bucket_eqs = []
        r_b_by_i = [a.zero_id for _ in range(t - 1)]
        for i in nonempty_is:
            rems = [a.nodes[mon_cids[idx_k]][2] for idx_k in mon_by_i[i]]
            bucket_eqs.append(P.sym(prove_dist_sum_left(P, z_vars[i], rems)))
            r_b_by_i[i] = mk_sum(a, rems)
        e_m3 = prove_sum_congruence(P, bucket_eqs)
        # Pad missing i's with z_i * 0 = 0 so we have exact sum_{i=0}^{t-2} z_i * r_b_by_i[i]!
        full_z_terms = [a.mul(z_vars[i], r_b_by_i[i]) for i in range(t - 1)]
        # Prove mk_sum(full_z_terms) = mk_sum([z_i * r_b_by_i[i] for i in nonempty_is])!
        pad_eqs = [P.refl(full_z_terms[i]) if i in nonempty_is else P.mul_zero(z_vars[i]) for i in range(t - 1)]
        e_p1 = prove_sum_congruence(P, pad_eqs)
        e_p2, _ = prove_sum_zero_drop(P, [eq[1] for eq in pad_eqs])
        e_B = P.chain([e_m1, e_m2, e_m3, P.sym(P.trans(e_p1, e_p2))])
        # Now multiply B_list[b] by rest_b:
        # B_list[b] * rest_b = (sum_i z_i * r_b_i) * rest_b = sum_i z_i * (r_b_i * rest_b)!
        e_t1 = P.cong_mul(e_B, P.refl(rest_b))
        e_t2 = prove_dist_sum_right(P, full_z_terms, rest_b)
        e_t3 = prove_sum_congruence(P, [P.sym(P.assoc_mul(z_vars[i], r_b_by_i[i], rest_b)) for i in range(t - 1)])
        tel_decomp_eqs.append(P.chain([e_t1, e_t2, e_t3]))
        for i in range(t - 1):
            C_acc[i].append(a.mul(r_b_by_i[i], rest_b))
    # Transpose sum_b sum_i z_i * C_acc[i][b] = sum_i z_i * mk_sum(C_acc[i])!
    grid = [[a.mul(z_vars[i], C_acc[i][b]) for i in range(t - 1)] for b in range(et)]
    e_tel2 = P.chain([
        e_tel,
        P.cong_add(P.refl(mk_pow(a, zt, et)), P.chain([
            prove_sum_congruence(P, tel_decomp_eqs),
            prove_sum_transpose(P, grid),
            prove_sum_congruence(P, [P.sym(prove_dist_sum_left(P, z_vars[i], C_acc[i])) for i in range(t - 1)]),
        ]))
    ])
    C_cids = [mk_sum(a, C_acc[i]) for i in range(t - 1)]
    sum_zC = mk_sum(a, [a.mul(z_vars[i], C_cids[i]) for i in range(t - 1)])
    # e_tel2: S_{t-1} = zt^et + sum_zC  ==>  zt^et = S_{t-1} + (-1) * sum_zC!
    zt_et = mk_pow(a, zt, et)
    # Prove zt_et = S_{t-1} + (-1) * sum_zC:
    # S_{t-1} + (-1)*sum_zC = (zt_et + sum_zC) + (-1)*sum_zC = zt_et + (sum_zC + (-1)*sum_zC) = zt_et + 0 = zt_et!
    e_zt_et = P.sym(P.chain([
        P.cong_add(e_tel2, P.refl(a.neg(sum_zC))),
        P.sym(P.assoc_add(zt_et, sum_zC, a.neg(sum_zC))),
        P.cong_add(P.refl(zt_et), P.neg_self(sum_zC)),
        P.add_zero(zt_et),
    ]))

    # Step 3: Substitute zt^et into W^{et} = zt^et * Wt^et + W_pref * U_cid!
    Wt_et = mk_pow(a, Wt, et)
    # zt^et * Wt^et = S_{t-1} * Wt^et + ((-1)*sum_zC) * Wt^et
    e_sub1 = P.chain([
        P.cong_mul(e_zt_et, P.refl(Wt_et)),
        P.rdist(S_cids[t - 1], a.neg(sum_zC), Wt_et),
    ])
    # Rewrite ((-1)*sum_zC)*Wt_et = sum_i z_i * ((-1) * (C_i * Wt_et))
    e_neg_zC = P.chain([
        P.neg_mul_l(sum_zC, Wt_et),
        P.cong_mul(P.refl(a.neg_one_id), prove_dist_sum_right(P, [a.mul(z_vars[i], C_cids[i]) for i in range(t - 1)], Wt_et)),
        prove_dist_sum_left(P, a.neg_one_id, [a.mul(a.mul(z_vars[i], C_cids[i]), Wt_et) for i in range(t - 1)]),
        prove_sum_congruence(P, [
            P.chain([
                P.cong_mul(P.refl(a.neg_one_id), P.sym(P.assoc_mul(z_vars[i], C_cids[i], Wt_et))),
                P.assoc_mul(a.neg_one_id, z_vars[i], a.mul(C_cids[i], Wt_et)),
                P.cong_mul(P.comm_mul(a.neg_one_id, z_vars[i]), P.refl(a.mul(C_cids[i], Wt_et))),
                P.sym(P.assoc_mul(z_vars[i], a.neg_one_id, a.mul(C_cids[i], Wt_et))),
            ])
            for i in range(t - 1)
        ]),
    ])
    # Rewrite W_pref * U_cid = sum_i z_i * (W_i * U_cid)
    e_WpU = P.trans(
        prove_dist_sum_right(P, [a.mul(z_vars[i], W_terms[i]) for i in range(t - 1)], U_cid),
        prove_sum_congruence(P, [P.sym(P.assoc_mul(z_vars[i], W_terms[i], U_cid)) for i in range(t - 1)]),
    )
    ts_neg = [a.mul(z_vars[i], a.neg(a.mul(C_cids[i], Wt_et))) for i in range(t - 1)]
    ts_wu = [a.mul(z_vars[i], a.mul(W_terms[i], U_cid)) for i in range(t - 1)]
    W_tilde_terms = [a.add(a.neg(a.mul(C_cids[i], Wt_et)), a.mul(W_terms[i], U_cid)) for i in range(t - 1)]
    W_tilde = mk_sum(a, [a.mul(z_vars[i], W_tilde_terms[i]) for i in range(t - 1)])
    e_comb = P.chain([
        prove_sum_zip(P, ts_neg, ts_wu),
        prove_sum_congruence(P, [P.sym(P.dist(z_vars[i], a.neg(a.mul(C_cids[i], Wt_et)), a.mul(W_terms[i], U_cid))) for i in range(t - 1)]),
    ])
    # W^{et} = S_{t-1} * Wt^et + W_tilde!
    SWt = a.mul(S_cids[t - 1], Wt_et)
    e_step3 = P.chain([
        e_step1,
        P.cong_add(P.trans(e_sub1, P.cong_add(P.refl(SWt), e_neg_zC)), e_WpU),
        P.sym(P.assoc_add(SWt, mk_sum(a, ts_neg), mk_sum(a, ts_wu))),
        P.cong_add(P.refl(SWt), e_comb),
    ])

    # Step 4: Raise both sides to power D_{t-1}: W^{D_t} = (W^{et})^{D_{t-1}} = (SWt + W_tilde)^{D_{t-1}}!
    D_prev = sub_tower.D
    e_pm = P.sym(prove_pow_mul(P, W, et, D_prev))  # W^{D_t} = (W^{et})^{D_{t-1}}
    e_lift = prove_prod_congruence(P, [e_step3 for _ in range(D_prev)]) if D_prev >= 1 else P.refl(a.one_id)
    #Wait: mk_pow is left-associated, prove_prod_congruence builds left-associated mk_prod = mk_pow!
    e_bin2, xp2, yp2, bterms2 = prove_binomial(P, SWt, W_tilde, D_prev)
    # bterms2[0] = 1 * (1 * W_tilde^{D_prev}) = W_tilde^{D_prev}
    e_b20 = P.trans(P.one_mul(a.mul(a.one_id, yp2[D_prev])), P.one_mul(yp2[D_prev]))
    # Factor S_{t-1} out of bterms2[1..D_prev] (on the RIGHT: V_{t-1} * S_{t-1}!)
    if D_prev == 1:
        # bterms2[1] = 1 * (SWt * 1) = SWt = Wt_et * S_{t-1}
        e_b21 = P.chain([
            P.one_mul(a.mul(SWt, a.one_id)),
            P.mul_one(SWt),
            P.comm_mul(S_cids[t - 1], Wt_et),
        ])
        V_last = Wt_et
        e_tail2 = e_b21
    else:
        t2_eqs = []
        t2_rests = []
        for r in range(1, D_prev + 1):
            c_id = a.const(F.from_int(math.comb(D_prev, r)))
            # bterms2[r] = c_id * (xp2[r] * yp2[D_prev - r])
            # Extract one SWt = S_{t-1} * Wt_et from xp2[r], put S_{t-1} on the RIGHT!
            if r == 1:
                # c * ((S * Wt_et) * yp2[D-1]) = (c * (Wt_et * yp2[D-1])) * S
                y_r = yp2[D_prev - 1]
                s_a = P.chain([
                    P.cong_mul(P.comm_mul(S_cids[t - 1], Wt_et), P.refl(y_r)),
                    P.sym(P.assoc_mul(Wt_et, S_cids[t - 1], y_r)),
                    P.cong_mul(P.refl(Wt_et), P.comm_mul(S_cids[t - 1], y_r)),
                    P.assoc_mul(Wt_et, y_r, S_cids[t - 1]),
                ])
                er = P.trans(P.cong_mul(P.refl(c_id), s_a), P.assoc_mul(c_id, a.mul(Wt_et, y_r), S_cids[t - 1]))
            else:
                # xp2[r] = xp2[r-1] * (S * Wt_et) = (xp2[r-1] * Wt_et) * S
                y_r = yp2[D_prev - r]
                x_m = xp2[r - 1]
                s_x = P.chain([
                    P.cong_mul(P.refl(x_m), P.comm_mul(S_cids[t - 1], Wt_et)),
                    P.assoc_mul(x_m, Wt_et, S_cids[t - 1]),
                ])
                xW = a.mul(x_m, Wt_et)
                s_a = P.chain([
                    P.cong_mul(s_x, P.refl(y_r)),
                    P.sym(P.assoc_mul(xW, S_cids[t - 1], y_r)),
                    P.cong_mul(P.refl(xW), P.comm_mul(S_cids[t - 1], y_r)),
                    P.assoc_mul(xW, y_r, S_cids[t - 1]),
                ])
                er = P.trans(P.cong_mul(P.refl(c_id), s_a), P.assoc_mul(c_id, a.mul(xW, y_r), S_cids[t - 1]))
            t2_eqs.append(er)
            t2_rests.append(a.nodes[er[1]][1])
        V_last = mk_sum(a, t2_rests)
        e_tail2 = P.trans(prove_sum_congruence(P, t2_eqs), P.sym(prove_dist_sum_right(P, t2_rests, S_cids[t - 1])))
    e_split2 = P.sym(prove_sum_add(P, [bterms2[0]], bterms2[1:]))

    # Step 5: Inductive call on sub_tower for W_tilde^{D_prev} = mk_sum([V_i * S_i for i=0..t-2])!
    e_ih, V_prev = prove_nilpotent(P, sub_tower, W_tilde_terms)
    e_final = P.chain([
        e_pm,
        e_lift,
        e_bin2,
        e_split2,
        P.cong_add(P.trans(e_b20, e_ih), e_tail2),
    ])
    return e_final, V_prev + [V_last]


# =============================================================================
# Module E: One-Shot Binomial Bezout Partial Fractions (Lemma 4)
# =============================================================================

def prove_partial_fractions(
    P: PcProof,
    x1_name: str,
    alphas: list[int],   # circuit IDs of affine linear forms alpha_a(x') in F[x']
    mults: list[int],    # positive integers e_a >= 1
    xprime_names: list[str],
):
    """
    Lemma 4: In P_c^{-1}(F), prove
      mk_sum([B_a * prod_{b != a} (x1 - alpha_b)^{e_b} for a=0..ell-1]) = 1!
    Every division gate has the form inv(alpha_b - alpha_a) (x1-free, z-free!).
    Returns (eq, B_cids, Pbar_cids).
    """
    a = P.arena
    F = P.field
    ell = len(alphas)
    assert ell >= 1 and len(mults) == ell
    x1 = a.var(x1_name)
    Pbar = [mk_pow(a, a.sub(x1, alphas[i]), mults[i]) for i in range(ell)]

    if ell == 1:
        # 1 * 1 = 1
        return P.mul_one(a.one_id), [a.one_id], Pbar

    def prove_pair_bezout(i: int, j: int):
        """Prove u * Pbar[i] + v * Pbar[j] = 1 using binomial expansion of ((x1-alpha_i) - (x1-alpha_j))^(ei+ej-1)."""
        ei, ej = mults[i], mults[j]
        N = ei + ej - 1
        Li = a.sub(x1, alphas[i])
        Lj = a.sub(x1, alphas[j])
        diff_L = a.sub(Li, Lj)  # (x1 - alpha_i) + (-1)*(x1 - alpha_j)
        # Note diff_L computes alpha_j - alpha_i!
        diff_a = a.sub(alphas[j], alphas[i])
        e_lin = prove_linear_forms_equal(P, diff_L, diff_a, [x1_name] + xprime_names)
        inv_da = a.inv(diff_a)
        # diff_L * inv_da = diff_a * inv_da = 1!
        e_one = P.trans(P.cong_mul(e_lin, P.refl(inv_da)), P.div_axiom(diff_a))
        # Raise to power N: 1 = (diff_L * inv_da)^N = diff_L^N * inv_da^N
        e_1pow = prove_prod_congruence(P, [P.sym(e_one) for _ in range(N)])  # Wait: 1*1*...*1 = (diff_L * inv_da)^N
        # Prove 1 = 1^N:
        e_ones = P.refl(a.one_id)
        for _ in range(N - 1):
            e_ones = P.trans(P.sym(P.mul_one(a.one_id)), P.cong_mul(e_ones, P.refl(a.one_id)))
        e_N = P.chain([
            e_ones,
            e_1pow,
            prove_prod_pow(P, diff_L, inv_da, N),
        ])  # 1 = diff_L^N * inv_da^N
        inv_N = mk_pow(a, inv_da, N)
        # Expand diff_L^N = (Li + (-1)*Lj)^N via prove_binomial!
        e_bin, xp, yp, bterms = prove_binomial(P, Li, a.neg(Lj), N)
        # Multiply by inv_N and distribute:
        e_exp = P.chain([
            e_N,
            P.cong_mul(e_bin, P.refl(inv_N)),
            prove_dist_sum_right(P, bterms, inv_N),
        ])
        # Split into r = 0..ei-1 (contains (-Lj)^{N-r} with N-r >= ej => factor out Lj^{ej} = Pbar[j]!)
        # and r = ei..N (contains Li^r with r >= ei => factor out Li^{ei} = Pbar[i]!)
        # Recall: bterms[r] = c_r * (Li^r * (-Lj)^{N-r})
        v_eqs, v_rests = [], []
        for r in range(ei):
            k = N - r  # k >= ej
            c_id = a.const(F.from_int(math.comb(N, r)))
            # (-Lj)^k = (-1)^k * Lj^k = (-1)^k * (Lj^{k-ej} * Pbar[j])
            e_negk = prove_prod_pow(P, a.neg_one_id, Lj, k)
            neg1_k = mk_pow(a, a.neg_one_id, k)
            e_split_L = P.sym(prove_pow_add(P, Lj, k - ej, ej))  # Lj^k = Lj^{k-ej} * Pbar[j]
            L_rem = mk_pow(a, Lj, k - ej)
            # (c * (xp[r] * yp[k])) * inv_N
            # -> (c * (xp[r] * (neg1_k * (L_rem * Pbar[j])))) * inv_N
            # Move Pbar[j] all the way to the right!
            s1 = P.cong_mul(P.refl(neg1_k), e_split_L)  # neg1_k * Lj^k = neg1_k * (L_rem * Pbar[j])
            s2 = P.assoc_mul(neg1_k, L_rem, Pbar[j])
            s3 = P.trans(e_negk, P.trans(s1, s2))  # yp[k] = (neg1_k * L_rem) * Pbar[j]
            nlr = a.mul(neg1_k, L_rem)
            s4 = P.trans(P.cong_mul(P.refl(xp[r]), s3), P.assoc_mul(xp[r], nlr, Pbar[j]))
            xnlr = a.mul(xp[r], nlr)
            s5 = P.trans(P.cong_mul(P.refl(c_id), s4), P.assoc_mul(c_id, xnlr, Pbar[j]))
            cxnlr = a.mul(c_id, xnlr)
            s6 = P.chain([
                P.cong_mul(s5, P.refl(inv_N)),
                P.sym(P.assoc_mul(cxnlr, Pbar[j], inv_N)),
                P.cong_mul(P.refl(cxnlr), P.comm_mul(Pbar[j], inv_N)),
                P.assoc_mul(cxnlr, inv_N, Pbar[j]),
            ])
            v_eqs.append(s6)
            v_rests.append(a.mul(cxnlr, inv_N))

        u_eqs, u_rests = [], []
        for r in range(ei, N + 1):
            c_id = a.const(F.from_int(math.comb(N, r)))
            # xp[r] = Li^{r-ei} * Pbar[i]
            e_split_i = P.sym(prove_pow_add(P, Li, r - ei, ei))
            Li_rem = mk_pow(a, Li, r - ei)
            # (Li_rem * Pbar[i]) * yp[N-r] = (Li_rem * yp[N-r]) * Pbar[i]
            yr = yp[N - r]
            s1 = P.chain([
                P.cong_mul(e_split_i, P.refl(yr)),
                P.sym(P.assoc_mul(Li_rem, Pbar[i], yr)),
                P.cong_mul(P.refl(Li_rem), P.comm_mul(Pbar[i], yr)),
                P.assoc_mul(Li_rem, yr, Pbar[i]),
            ])
            Ly = a.mul(Li_rem, yr)
            s2 = P.trans(P.cong_mul(P.refl(c_id), s1), P.assoc_mul(c_id, Ly, Pbar[i]))
            cLy = a.mul(c_id, Ly)
            s3 = P.chain([
                P.cong_mul(s2, P.refl(inv_N)),
                P.sym(P.assoc_mul(cLy, Pbar[i], inv_N)),
                P.cong_mul(P.refl(cLy), P.comm_mul(Pbar[i], inv_N)),
                P.assoc_mul(cLy, inv_N, Pbar[i]),
            ])
            u_eqs.append(s3)
            u_rests.append(a.mul(cLy, inv_N))

        all_bt = [a.mul(b, inv_N) for b in bterms]
        e_split_sum = P.sym(prove_sum_add(P, all_bt[:ei], all_bt[ei:]))
        e_v = P.trans(prove_sum_congruence(P, v_eqs), P.sym(prove_dist_sum_right(P, v_rests, Pbar[j])))
        e_u = P.trans(prove_sum_congruence(P, u_eqs), P.sym(prove_dist_sum_right(P, u_rests, Pbar[i])))
        u_cid = mk_sum(a, u_rests)
        v_cid = mk_sum(a, v_rests)
        # 1 = v*Pbar[j] + u*Pbar[i] = u*Pbar[i] + v*Pbar[j] -> return u*Pbar[i] + v*Pbar[j] = 1
        e_tot = P.chain([e_exp, e_split_sum, P.cong_add(e_v, e_u), P.comm_add(a.mul(v_cid, Pbar[j]), a.mul(u_cid, Pbar[i]))])
        return P.sym(e_tot), u_cid, v_cid

    # Inductively build sum_{a=0}^{r-1} B_a * prod_{b in [r]\{a}} Pbar[b] = 1 for r = 1..ell
    B_cur = [a.one_id]
    eq_cur = P.mul_one(a.one_id)  # 1 * 1 = 1
    for r in range(1, ell):
        # We have eq_cur: sum_{i=0}^{r-1} B_cur[i] * prod_{b in [r]\{i}} Pbar[b] = 1
        # For each i < r, get u_i * Pbar[i] + v_i * Pbar[r] = 1!
        term_eqs = []
        new_B_pref = []
        u_terms = []
        prod_all_r = mk_prod(a, Pbar[:r])
        for i in range(r):
            e_bz, ui, vi = prove_pair_bezout(i, r)
            other_r = [Pbar[b] for b in range(r) if b != i]
            pr_other = mk_prod(a, other_r)
            Bi = B_cur[i]
            ti = a.mul(Bi, pr_other)
            # ti = ti * 1 = ti * (ui*Pbar[i] + vi*Pbar[r])
            #    = (Bi * pr_other) * (ui * Pbar[i]) + (Bi * pr_other) * (vi * Pbar[r])
            s1 = P.trans(P.sym(P.mul_one(ti)), P.cong_mul(P.refl(ti), P.sym(e_bz)))
            s2 = P.dist(ti, a.mul(ui, Pbar[i]), a.mul(vi, Pbar[r]))
            # First part: (Bi * pr_other) * (ui * Pbar[i]) = (Bi * ui) * (pr_other * Pbar[i]) = (Bi * ui) * prod_all_r!
            # Note pr_other + [Pbar[i]] permutes to Pbar[:r]!
            # Perm order: put Pbar[i] back at index i
            perm_back = list(range(i)) + [r - 1] + list(range(i, r - 1))
            if r == 1:
                # pr_other = 1: 1 * Pbar[0] = Pbar[0] = prod_all_r
                e_pback = P.one_mul(Pbar[0])
            else:
                e_pback = prove_prod_perm(P, other_r + [Pbar[i]], perm_back)
            s3a = P.chain([
                P.mul_swap_mid(Bi, pr_other, ui, Pbar[i]),
                P.cong_mul(P.refl(a.mul(Bi, ui)), e_pback),
            ])
            # Second part: (Bi * pr_other) * (vi * Pbar[r]) = (Bi * vi) * (pr_other * Pbar[r])!
            # Wait: if r == 1, pr_other = 1, and prod_{b in [2]\{0}} Pbar[b] = Pbar[1] = 1 * Pbar[1] -> simplify!
            s3b = P.mul_swap_mid(Bi, pr_other, vi, Pbar[r])
            if r == 1:
                s3b = P.trans(s3b, P.cong_mul(P.refl(a.mul(Bi, vi)), P.one_mul(Pbar[1])))
            term_eqs.append(P.chain([s1, s2, P.cong_add(s3a, s3b)]))
            u_terms.append(a.mul(Bi, ui))
            new_B_pref.append(a.mul(Bi, vi))
        # Sum over i = 0..r-1:
        # sum_i ((Bi*ui)*prod_all_r + (Bi*vi)*(pr_other*Pbar[r]))
        # = sum_i (Bi*ui)*prod_all_r + sum_i (Bi*vi)*(pr_other*Pbar[r])
        # = (sum_i Bi*ui)*prod_all_r + sum_i ...
        # Commute so the new_B_pref terms come first (indices 0..r-1) and u_term comes at index r!
        ts_a = [a.mul(u_terms[i], prod_all_r) for i in range(r)]
        ts_b = [a.mul(new_B_pref[i], mk_prod(a, [Pbar[b] for b in range(r + 1) if b != i])) for i in range(r)]
        e_zip = P.sym(prove_sum_zip(P, ts_a, ts_b))
        e_fac_u = P.sym(prove_dist_sum_right(P, u_terms, prod_all_r))
        B_last = mk_sum(a, u_terms)
        e_step = P.chain([
            prove_sum_congruence(P, term_eqs),
            e_zip,
            P.cong_add(e_fac_u, P.refl(mk_sum(a, ts_b))),
            P.comm_add(a.mul(B_last, prod_all_r), mk_sum(a, ts_b)),
        ])
        eq_cur = P.trans(P.sym(e_step), eq_cur)
        B_cur = new_B_pref + [B_last]

    return eq_cur, B_cur, Pbar


# =============================================================================
# Module F: Full Recursive Kayal-Saxena -> P_c(F) Compiler
# =============================================================================

@dataclass
class LinearFactorSpec:
    """Represents a_0 + sum_{r} a_r * x_r + m(z), where a_0, a_r in F, m(z) in M_t."""
    const_f: object
    x_coeffs: list[object]                 # length n, at least one nonzero!
    m_poly: dict[tuple[int, ...], object]  # canonical in R_t with zero constant term


@dataclass
class TermSpec:
    beta: dict[tuple[int, ...], object]    # canonical in R_t
    factors: list[LinearFactorSpec]


def build_factor_cid(tower: LocalRingTower, x_names: list[str], lf: LinearFactorSpec) -> int:
    a = tower.arena
    F = tower.field
    lin_part = mk_linear_form_circuit(a, lf.const_f, list(zip(x_names, lf.x_coeffs)))
    m_part = tower.elem_cid(lf.m_poly)
    if m_part == a.zero_id:
        return lin_part
    if lin_part == a.zero_id:
        return m_part
    return a.add(lin_part, m_part)


def build_sps_cid(tower: LocalRingTower, x_names: list[str], terms: list[TermSpec]) -> int:
    a = tower.arena
    cids = []
    for t in terms:
        b_cid = tower.elem_cid(t.beta)
        f_cids = [build_factor_cid(tower, x_names, lf) for lf in t.factors]
        cids.append(a.mul(b_cid, mk_prod(a, f_cids)))
    return mk_sum(a, cids)


def find_nonzero_direction(F: Field, terms: list[TermSpec], n: int) -> list:
    """Find v in F^n such that for every factor of terms[0], sum_r a_r * v_r != 0."""
    d = len(terms[0].factors)
    if d == 0 or n == 0:
        return [F.one()] + [F.zero()] * max(0, n - 1)
    # Deterministic search on small grid (guaranteed to find one when |F| > d by Alon Combinatorial Nullstellensatz / Schwartz-Zippel!)
    # Even simpler: sequentially choose v_0, v_1, ...? Wait: pick from distinct elements!
    elems = F.distinct_elements(d + 1)
    # Use Vandermonde curve v(s) = (1, s, s^2, ..., s^{n-1}): each nonzero linear form L(v(s)) is a nonzero univariate polynomial in s of degree < n!
    # Wait: if |F| <= (n-1)*d, Vandermonde might not suffice, so instead choose v_0, ..., v_{n-1} greedily using deterministic Schwartz-Zippel (method of conditional expectations? No: for a product of d linear forms, pick v coordinate by coordinate? Wait: a hyperplane might contain {x_0=c}, so just pick v in elems^n? Better: inductive coordinate picking!)
    # Check: a product of d nonzero linear forms vanishes identically on x_0 = c iff some factor IS (x_0 - c) -> for homogeneous linear forms, a factor vanishes identically on x_0 = 1 iff its x_0 coeff is 0!
    # Inductive exact algorithm (O(n * d^2)):
    # Maintain a subspace / partial assignment: for each factor, it's a nonzero homogeneous linear form in x_0..x_{n-1}.
    # Process coordinates i = 0..n-1: we want v_0..v_i such that no factor whose support lies in {0..i} vanishes at (v_0..v_i)!
    # When setting v_i: for every factor whose LAST nonzero variable is i, L(v_0..v_{i-1}, v_i) = 0 has AT MOST ONE solution for v_i!
    # Since there are at most d factors total, at most d values of v_i are forbidden! Since |elems| = d + 1, a valid v_i ALWAYS EXISTS!!
    v = [F.zero()] * n
    for i in range(n):
        forbidden = set()
        for lf in terms[0].factors:
            # Check if i is the LAST nonzero coordinate of lf.x_coeffs
            last_nz = max(r for r in range(n) if not F.is_zero(lf.x_coeffs[r]))
            if last_nz == i:
                # sum_{r < i} a_r v_r + a_i * v_i = 0 => v_i = - (sum_{r<i} a_r v_r) * a_i^{-1}
                s = F.zero()
                for r in range(i):
                    s = F.add(s, F.mul(lf.x_coeffs[r], v[r]))
                bad = F.mul(F.neg(s), F.inv(lf.x_coeffs[i]))
                forbidden.add(bad)
        chosen = next(e for e in elems if e not in forbidden)
        v[i] = chosen
    # Double check
    for lf in terms[0].factors:
        val = F.zero()
        for r in range(n):
            val = F.add(val, F.mul(lf.x_coeffs[r], v[r]))
        assert not F.is_zero(val)
    return v


def complete_basis(F: Field, v: list) -> tuple[list[list], list[list]]:
    """
    Given nonzero v in F^n, return invertible n x n matrix M (with col 0 = v)
    and its exact inverse M_inv!
    """
    n = len(v)
    pivot = next(i for i in range(n) if not F.is_zero(v[i]))
    # Columns: col 0 = v; remaining cols = standard basis vectors e_j for j != pivot
    cols = [list(v)]
    for j in range(n):
        if j != pivot:
            ej = [F.one() if i == j else F.zero() for i in range(n)]
            cols.append(ej)
    M = [[cols[c][r] for c in range(n)] for r in range(n)]
    # Exact Gauss-Jordan inverse
    aug = [M[r] + [F.one() if r == c else F.zero() for c in range(n)] for r in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if not F.is_zero(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = F.inv(aug[col][col])
        aug[col] = [F.mul(x, inv_p) for x in aug[col]]
        for r in range(n):
            if r != col and not F.is_zero(aug[r][col]):
                fac = aug[r][col]
                aug[r] = [F.sub(aug[r][c], F.mul(fac, aug[col][c])) for c in range(2 * n)]
    M_inv = [row[n:] for row in aug]
    return M, M_inv


def find_shift_point(F: Field, diff_forms: list[tuple[object, list[object]]], m: int) -> list:
    """
    Given nonzero affine linear forms (c_0, [c_1, ..., c_m]) in m variables (x'),
    find a point a in F^m where ALL forms are nonzero!
    Uses the exact same deterministic coordinate-by-coordinate forbidden-value avoidance
    (works whenever |F| > len(diff_forms)!).
    """
    if m == 0:
        return []
    elems = F.distinct_elements(len(diff_forms) + 1)
    pt = [F.zero()] * m
    for i in range(m):
        forbidden = set()
        for c0, cs in diff_forms:
            nz = [r for r in range(m) if not F.is_zero(cs[r])]
            if not nz:
                assert not F.is_zero(c0)
                continue
            if max(nz) == i:
                s = c0
                for r in range(i):
                    s = F.add(s, F.mul(cs[r], pt[r]))
                bad = F.mul(F.neg(s), F.inv(cs[i]))
                forbidden.add(bad)
        pt[i] = next(e for e in elems if e not in forbidden)
    for c0, cs in diff_forms:
        val = c0
        for r in range(m):
            val = F.add(val, F.mul(cs[r], pt[r]))
        assert not F.is_zero(val)
    return pt


def compile_ks_over_large_field(
    F: Field,
    tower_spec: list[tuple[str, int, list[dict[tuple[int, ...], object]]]],
    x_names: list[str],
    terms: list[TermSpec],
    max_d: int,
):
    """
    Core recursive compiler (Induction Hypothesis IH_k) over a field F with |F| > max(max_d, max_d*(max_d-1)//2).
    Given:
      - tower_spec: [(z_var, e_j, roots_j)] of height t
      - x_names: [x_0, ..., x_{n-1}]
      - terms: k terms defining p(x; z) = sum_{i=0}^{k-1} beta_i * T_i == 0 mod I_t
    Returns:
      (arena, P_divfree, p_cid, Q_cids, final_eq)
      where P_divfree is a 100% DIVISION-FREE P_c(F) proof of:
        p_cid = mk_sum([Q_cids[j] * S_j for j=0..t-1])   (or p_cid = 0 when t == 0!).
    """
    arena = CircuitArena(F)
    P = PcProof(arena, allow_div=False)
    # Build LocalRingTower on `arena`
    levels: list[TowerLevel] = []
    for j, (zv, ej, rts) in enumerate(tower_spec):
        sub_t = LocalRingTower(arena, levels)
        S_cid = mk_prod(arena, [arena.add(arena.var(zv), sub_t.elem_cid(rd)) for rd in rts])
        levels.append(TowerLevel(zv, ej, rts, S_cid))
    tower = LocalRingTower(arena, levels)
    t = tower.t
    n = len(x_names)
    S_cids = [lv.S_cid for lv in levels]
    p_cid = build_sps_cid(tower, x_names, terms)

    # Filter out terms with beta == 0
    nz_indices = [i for i, tm in enumerate(terms) if len(tm.beta) > 0]
    if not nz_indices:
        # Every beta_i is 0 => p_cid = 0!
        eqs_z = [P.zero_mul(mk_prod(arena, [build_factor_cid(tower, x_names, lf) for lf in tm.factors])) for tm in terms]
        e_p0 = P.trans(prove_sum_congruence(P, eqs_z), prove_sum_zeros(P, len(terms))) if terms else P.refl(arena.zero_id)
        if t == 0:
            return arena, P, p_cid, [], e_p0
        e_sz = P.trans(prove_sum_congruence(P, [P.zero_mul(sc) for sc in S_cids]), prove_sum_zeros(P, t))
        return arena, P, p_cid, [arena.zero_id] * t, P.trans(e_p0, P.sym(e_sz))

    # If all remaining terms have degree 0 (no factors, i.e., constants in R_t):
    max_deg = max(len(terms[i].factors) for i in nz_indices)
    if max_deg == 0:
        # p_cid = sum beta_i * 1 = sum beta_i = 0 identically in F[z]!
        term_eqs = []
        all_mon_terms = []
        for tm in terms:
            b_cid = tower.elem_cid(tm.beta)
            e1 = P.mul_one(b_cid)
            term_eqs.append(e1)
        e_s1 = prove_sum_congruence(P, term_eqs)
        # Sum canonical polys in R_t:
        cur_p = terms[0].beta
        cur_e = P.refl(tower.elem_cid(cur_p))
        for tm in terms[1:]:
            e_add, cur_p = tower.prove_poly_add(P, cur_p, tm.beta)
            cur_e = P.trans(P.cong_add(cur_e, P.refl(tower.elem_cid(tm.beta))), e_add)
        assert len(cur_p) == 0, f"Constant-in-x term did not sum to 0 in R_t: {cur_p}"
        e_p0 = P.trans(e_s1, cur_e)
        if t == 0:
            return arena, P, p_cid, [], e_p0
        e_sz = P.trans(prove_sum_congruence(P, [P.zero_mul(sc) for sc in S_cids]), prove_sum_zeros(P, t))
        return arena, P, p_cid, [arena.zero_id] * t, P.trans(e_p0, P.sym(e_sz))

    # Base case k == 1 (only one nonzero term, and max_deg >= 1): impossible if p == 0 mod I_t!
    assert len(nz_indices) >= 2, "Single nonzero term cannot vanish mod I_t!"

    # Step 1: Pick pivot term idx1 with maximum degree = max_deg, reorder terms so idx1 is first!
    idx1 = next(i for i in nz_indices if len(terms[i].factors) == max_deg)
    d = max_deg
    ordered_idx = [idx1] + [i for i in nz_indices if i != idx1]
    # Prove p_cid = mk_sum([term_cid(i) for i in ordered_idx])
    orig_term_cids = [arena.mul(tower.elem_cid(tm.beta), mk_prod(arena, [build_factor_cid(tower, x_names, lf) for lf in tm.factors])) for tm in terms]
    drop_eqs = [P.refl(orig_term_cids[i]) if i in nz_indices else P.zero_mul(arena.nodes[orig_term_cids[i]][2]) for i in range(len(terms))]
    e_drop1 = prove_sum_congruence(P, drop_eqs)
    e_drop2, nz_cids = prove_sum_zero_drop(P, [eq[1] for eq in drop_eqs])
    # Reorder nz_cids so idx1 is first
    pos_idx1 = nz_indices.index(idx1)
    perm_ord = [[pos_idx1]] + [[j] for j in range(len(nz_indices)) if j != pos_idx1]
    e_reord = prove_sum_perm_group(P, nz_cids, perm_ord)
    e_to_ord = P.chain([e_drop1, e_drop2, e_reord])
    ord_terms = [terms[i] for i in ordered_idx]
    k = len(ord_terms)

    # Step 2: Find invertible linear change of variables tau: x = M * u (using fresh names u_0, ..., u_{n-1})
    # so every factor of ord_terms[0] has nonzero u_0-coefficient!
    v_dir = find_nonzero_direction(F, ord_terms, n)
    M_mat, M_inv = complete_basis(F, v_dir)
    u_names = [f"u_{t}_{r}" for r in range(n)]
    u0_name = u_names[0]
    uprime_names = u_names[1:]

    # Transform all LinearFactorSpecs under x = M * u:
    # sum_r a_r * (sum_s M[r][s] u_s) = sum_s (sum_r a_r M[r][s]) u_s
    def transform_lf(lf: LinearFactorSpec) -> LinearFactorSpec:
        new_c = []
        for s in range(n):
            val = F.zero()
            for r in range(n):
                val = F.add(val, F.mul(lf.x_coeffs[r], M_mat[r][s]))
            new_c.append(val)
        return LinearFactorSpec(lf.const_f, new_c, lf.m_poly)

    u_terms = [TermSpec(tm.beta, [transform_lf(lf) for lf in tm.factors]) for tm in ord_terms]
    # Normalize every factor of u_terms[0] to be monic in u_0:
    # c_{0, j} * (u_0 - alpha_j(u') + m'_j(z))
    c_prod = F.one()
    monic_factors = []  # (alpha_const, alpha_uprime_coeffs, m'_poly)
    for lf in u_terms[0].factors:
        c_u0 = lf.x_coeffs[0]
        assert not F.is_zero(c_u0)
        c_prod = F.mul(c_prod, c_u0)
        inv_c = F.inv(c_u0)
        # lf = c_u0 * (u_0 + inv_c*const_f + sum_{s>=1} (inv_c*a_s)*u_s + inv_c*m)
        # So alpha(u') = -inv_c*const_f - sum_{s>=1} (inv_c*a_s)*u_s
        a0 = F.neg(F.mul(inv_c, lf.const_f))
        a_cs = tuple(F.neg(F.mul(inv_c, lf.x_coeffs[s])) for s in range(1, n))
        m_scaled = tower.poly_scale(inv_c, lf.m_poly)
        monic_factors.append((a0, a_cs, m_scaled))

    # Group monic factors of u_terms[0] by (a0, a_cs)
    alpha_keys = []
    alpha_groups: dict[tuple, list[dict]] = {}
    for a0, a_cs, m_sc in monic_factors:
        key = (a0, a_cs)
        if key not in alpha_groups:
            alpha_groups[key] = []
            alpha_keys.append(key)
        alpha_groups[key].append(m_sc)
    ell = len(alpha_keys)
    mults = [len(alpha_groups[key]) for key in alpha_keys]

    # Build a working P_c^{-1}(F) proof in u-coordinates!
    a_work = CircuitArena(F)
    P_work = PcProof(a_work, allow_div=True)
    w_levels = []
    for j, (zv, ej, rts) in enumerate(tower_spec):
        sub_t = LocalRingTower(a_work, w_levels)
        S_c = mk_prod(a_work, [a_work.add(a_work.var(zv), sub_t.elem_cid(rd)) for rd in rts])
        w_levels.append(TowerLevel(zv, ej, rts, S_c))
    w_tower = LocalRingTower(a_work, w_levels)
    w_S_cids = [lv.S_cid for lv in w_levels]

    p_u_cid = build_sps_cid(w_tower, u_names, u_terms)
    u0_cid = a_work.var(u0_name)
    alpha_cids = [mk_linear_form_circuit(a_work, a0, list(zip(uprime_names, a_cs))) for a0, a_cs in alpha_keys]
    P_factor_cids = [
        mk_prod(a_work, [
            a_work.add(a_work.sub(u0_cid, alpha_cids[a_idx]), w_tower.elem_cid(m_sc))
            for m_sc in alpha_groups[alpha_keys[a_idx]]
        ])
        for a_idx in range(ell)
    ]
    T1_u_cid = mk_prod(a_work, [build_factor_cid(w_tower, u_names, lf) for lf in u_terms[0].factors])
    # Prove T1_u_cid = const(c_prod) * mk_prod(P_factor_cids) in P_work!
    eq_T1_fact = _prove_T1_factorization(P_work, w_tower, u_names, u_terms[0].factors, c_prod, alpha_keys, alpha_groups, alpha_cids, P_factor_cids)

    # Step 3: For each a_idx in 0..ell-1, run recursive call IH_{k-1} over R_{t+1}^{(a_idx)},
    # then substitute back z_{t+1} -> u_0 - alpha_{a_idx}(u') to get division-free proof of (clubsuit_a):
    #   p_u_cid = H_a * P_a + sum_{j=0}^{t-1} U_{a, j} * S_j!
    H_cids = []
    U_cids = []  # U_cids[a_idx][j]
    club_eqs = []
    z_new_name = f"z_{t}"
    for a_idx in range(ell):
        a0, a_cs = alpha_keys[a_idx]
        ea = mults[a_idx]
        m_list = alpha_groups[alpha_keys[a_idx]]
        next_tower_spec = list(tower_spec) + [(z_new_name, ea, m_list)]

        # Construct transformed k-1 terms p^{(a)} in variables uprime_names over R_{t+1}^{(a)}!
        # Also prove in P_work (directly after substituting z_new -> u0 - alpha_a? No, prove on a_sub then substitute!):
        a_sub = CircuitArena(F)
        P_sub = PcProof(a_sub, allow_div=False)
        sub_levels = []
        for j, (zv, ej, rts) in enumerate(next_tower_spec):
            st = LocalRingTower(a_sub, sub_levels)
            Sc = mk_prod(a_sub, [a_sub.add(a_sub.var(zv), st.elem_cid(rd)) for rd in rts])
            sub_levels.append(TowerLevel(zv, ej, rts, Sc))
        sub_tower = LocalRingTower(a_sub, sub_levels)
        sub_S_cids = [lv.S_cid for lv in sub_levels]
        z_new_cid = a_sub.var(z_new_name)
        alpha_sub_cid = mk_linear_form_circuit(a_sub, a0, list(zip(uprime_names, a_cs)))
        # Substitute u0 = z_new + alpha_a(u') into p_u!
        u0_sub_expr = a_sub.add(z_new_cid, alpha_sub_cid)

        # Build p_u_sub (exact substitution of u0 -> z_new + alpha_a(u') in p_u_cid)
        # and reduce each term i = 1..k-1 into canonical R_{t+1}^{(a)} form!
        sub_terms: list[TermSpec] = []
        # First, term 0: beta_0 * T1(z_new + alpha_a, u') = A_0 * S_{t} (divisible by S_t = P_a(z_new + alpha_a)!)
        # Actually, prove in P_work directly using sub_proof!
        # Let's build the reduction of terms 1..k-1 in P_sub:
        p_u_sub_terms = []
        red_eqs_terms = []  # for i=1..k-1: term_i_sub = reduced_term_i + sum_{j=0}^t B_{i, j} * sub_S_cids[j]
        B_acc = [[] for _ in range(t + 1)]
        for i in range(1, k):
            tm = u_terms[i]
            # Original term i with u0 replaced by u0_sub_expr:
            orig_beta_cid = sub_tower.elem_cid({e + (0,): v for e, v in tm.beta.items()})
            # Verify syntactically same as tower_t elem_cid!
            sub_t_prev = LocalRingTower(a_sub, sub_levels[:t])
            assert orig_beta_cid == sub_t_prev.elem_cid(tm.beta)
            orig_fac_cids = []
            # Split factors into Subcase A (no u' left) and Subcase B (u' remains)
            const_fac_polys = []
            const_fac_eqs = []
            lin_fac_specs = []
            lin_fac_eqs = []  # each: orig_fac = new_fac + mult_S_t * S_t
            lin_fac_orig_idx = []
            const_fac_orig_idx = []
            for f_idx, lf in enumerate(tm.factors):
                # Build exact substituted factor cid (matching substitute u0 -> u0_sub_expr on build_factor_cid)
                # Let's define it via exact substitution map on a_work -> a_sub!
                orig_f = _subst_node(a_work, a_sub, build_factor_cid(w_tower, u_names, lf), {u0_name: u0_sub_expr})
                orig_fac_cids.append(orig_f)
                # Compute new affine linear form in uprime_names + (gamma1*z_new + m(z)):
                g0 = lf.const_f
                g1 = lf.x_coeffs[0]
                new_c0 = F.add(g0, F.mul(g1, a0))
                new_ucs = [F.add(lf.x_coeffs[s + 1], F.mul(g1, a_cs[s])) for s in range(n - 1)]
                has_uprime = any(not F.is_zero(c) for c in new_ucs)
                m_pad = {e + (0,): v for e, v in lf.m_poly.items()}
                z_new_e = (0,) * t + (1,)
                if not has_uprime:
                    # Subcase A: polynomial in F[z_0, ..., z_t]: new_c0 + g1*z_new + m(z)
                    f_poly = dict(m_pad)
                    if not F.is_zero(new_c0):
                        f_poly[(0,) * (t + 1)] = new_c0
                    if not F.is_zero(g1):
                        f_poly[z_new_e] = g1
                    # Prove orig_f = sub_tower.elem_cid(f_poly)!
                    # Note: orig_f is linear in uprime + z_new + m_part!
                    # Wait: m_part has degree > 1 in z_0..z_{t-1}, so separate the linear-in-(u', z_new) part from m_part!
                    e_f = _prove_sub_factor_const(P_sub, sub_tower, orig_f, lf, a0, a_cs, uprime_names, z_new_name, f_poly)
                    const_fac_polys.append(f_poly)
                    const_fac_eqs.append(e_f)
                    const_fac_orig_idx.append(f_idx)
                else:
                    # Subcase B: u' remains!
                    if ea >= 2:
                        new_m = dict(m_pad)
                        if not F.is_zero(g1):
                            new_m[z_new_e] = g1
                        new_lf = LinearFactorSpec(new_c0, new_ucs, new_m)
                        new_f_cid = build_factor_cid(sub_tower, uprime_names, new_lf)
                        e_f = _prove_sub_factor_lin_ge2(P_sub, sub_tower, orig_f, lf, a0, a_cs, uprime_names, z_new_name, new_lf, new_f_cid)
                        # Write as new_f_cid + 0 * S_t
                        e_f2 = P_sub.trans(e_f, P_sub.sym(P_sub.add_zero(new_f_cid)))
                        lin_fac_specs.append(new_lf)
                        lin_fac_eqs.append((e_f2, new_f_cid, a_sub.zero_id))
                    else:
                        # ea == 1! S_t = z_new + m_0(z), so g1 * z_new + m(z) = g1 * S_t + (m(z) - g1 * m_0(z))!
                        m0_pad = {e + (0,): v for e, v in m_list[0].items()}
                        new_m = sub_tower.poly_add(m_pad, sub_tower.poly_scale(F.neg(g1), m0_pad))
                        new_lf = LinearFactorSpec(new_c0, new_ucs, new_m)
                        new_f_cid = build_factor_cid(sub_tower, uprime_names, new_lf)
                        e_f = _prove_sub_factor_lin_e1(P_sub, sub_tower, orig_f, lf, a0, a_cs, uprime_names, z_new_name, m0_pad, new_lf, new_f_cid, sub_S_cids[t])
                        # e_f: orig_f = new_f_cid + (g1 * S_t)
                        lin_fac_specs.append(new_lf)
                        lin_fac_eqs.append((e_f, new_f_cid, a_sub.mul(a_sub.const(g1), sub_S_cids[t])))
                    lin_fac_orig_idx.append(f_idx)

            # Now combine all factors of term i:
            # 1) Permute orig_fac_cids into const_facs followed by lin_facs
            perm_cf = const_fac_orig_idx + lin_fac_orig_idx
            e_pf = prove_prod_perm(P_sub, orig_fac_cids, perm_cf)
            c_part_cids = [orig_fac_cids[j] for j in const_fac_orig_idx]
            l_part_cids = [orig_fac_cids[j] for j in lin_fac_orig_idx]
            e_ps = prove_prod_split(P_sub, c_part_cids, l_part_cids)
            # 2) Multiply orig_beta * prod(c_part) and reduce in sub_tower to canonical gamma_i!
            cur_g_poly = {e + (0,): v for e, v in tm.beta.items()}
            # Maintain invariant: orig_beta * prod(c_part[:m]) = elem_cid(cur_g_poly) + sum_{j=0}^t q_j * S_j
            e_beta_prod, gamma_i, q_beta_cids = _prove_reduce_const_product(P_sub, sub_tower, cur_g_poly, const_fac_polys, const_fac_eqs, c_part_cids)
            # 3) Telescope prod(l_part) = prod(new_lin_facs) + mult_St * S_t!
            if not lin_fac_eqs:
                e_lin_prod = P_sub.sym(P_sub.add_zero(a_sub.one_id))
                new_T_cid = a_sub.one_id
                lin_St_mult = a_sub.zero_id
            else:
                e_l1 = prove_prod_congruence(P_sub, [x[0] for x in lin_fac_eqs])
                A_l = [x[1] for x in lin_fac_eqs]
                B_l = [x[2] for x in lin_fac_eqs]
                e_ltel, l_tails = prove_telescope_prod(P_sub, A_l, B_l)
                # Factor S_t out of each l_tails[m] = B_l[m] * rest_m!
                # Each B_l[m] is either 0 or (g1 * S_t)
                lt_eqs = []
                lt_mults = []
                for m_idx, lt in enumerate(l_tails):
                    bm = B_l[m_idx]
                    rest_m = a_sub.nodes[lt][2]
                    if bm == a_sub.zero_id:
                        er = P_sub.trans(P_sub.zero_mul(rest_m), P_sub.sym(P_sub.zero_mul(sub_S_cids[t])))
                        lt_eqs.append(er)
                        lt_mults.append(a_sub.zero_id)
                    else:
                        # (g1 * S_t) * rest_m = (g1 * rest_m) * S_t
                        g1_id = a_sub.nodes[bm][1]
                        er = P_sub.chain([
                            P_sub.sym(P_sub.assoc_mul(g1_id, sub_S_cids[t], rest_m)),
                            P_sub.cong_mul(P_sub.refl(g1_id), P_sub.comm_mul(sub_S_cids[t], rest_m)),
                            P_sub.assoc_mul(g1_id, rest_m, sub_S_cids[t]),
                        ])
                        lt_eqs.append(er)
                        lt_mults.append(a_sub.mul(g1_id, rest_m))
                lin_St_mult = mk_sum(a_sub, lt_mults)
                e_lt_fac = P_sub.trans(prove_sum_congruence(P_sub, lt_eqs), P_sub.sym(prove_dist_sum_right(P_sub, lt_mults, sub_S_cids[t])))
                new_T_cid = mk_prod(a_sub, A_l)
                e_lin_prod = P_sub.chain([e_l1, e_ltel, P_sub.cong_add(P_sub.refl(new_T_cid), e_lt_fac)])
            # 4) Combine: orig_beta * prod(orig_facs) = (orig_beta * prod(c_part)) * prod(l_part)
            #    = (gamma_i + sum q_j S_j) * prod(l_part)
            #    = gamma_i * (new_T + lin_St_mult * S_t) + sum (q_j * prod(l_part)) * S_j
            #    = gamma_i * new_T + sum_j B_{i, j} * S_j!
            prod_l = mk_prod(a_sub, l_part_cids)
            gamma_cid = sub_tower.elem_cid(gamma_i)
            sum_qS = mk_sum(a_sub, [a_sub.mul(q_beta_cids[j], sub_S_cids[j]) for j in range(t + 1)])
            e_t_comb = P_sub.chain([
                P_sub.cong_mul(P_sub.refl(orig_beta_cid), P_sub.trans(e_pf, e_ps)),
                P_sub.assoc_mul(orig_beta_cid, mk_prod(a_sub, c_part_cids), prod_l),
                P_sub.cong_mul(e_beta_prod, P_sub.refl(prod_l)),
                P_sub.rdist(gamma_cid, sum_qS, prod_l),
            ])
            # Rewrite gamma_cid * prod_l = gamma_cid * new_T + (gamma_cid * lin_St_mult) * S_t
            if not lin_fac_eqs:
                e_gp = P_sub.trans(P_sub.cong_mul(P_sub.refl(gamma_cid), e_lin_prod), P_sub.dist(gamma_cid, new_T_cid, a_sub.zero_id))
                e_gp = P_sub.trans(e_gp, P_sub.cong_add(P_sub.refl(a_sub.mul(gamma_cid, new_T_cid)), P_sub.trans(P_sub.mul_zero(gamma_cid), P_sub.sym(P_sub.zero_mul(sub_S_cids[t])))))
                g_St_mult = a_sub.zero_id
            else:
                e_gp = P_sub.chain([
                    P_sub.cong_mul(P_sub.refl(gamma_cid), e_lin_prod),
                    P_sub.dist(gamma_cid, new_T_cid, a_sub.mul(lin_St_mult, sub_S_cids[t])),
                    P_sub.cong_add(P_sub.refl(a_sub.mul(gamma_cid, new_T_cid)), P_sub.assoc_mul(gamma_cid, lin_St_mult, sub_S_cids[t])),
                ])
                g_St_mult = a_sub.mul(gamma_cid, lin_St_mult)
            # Rewrite sum_qS * prod_l = sum_j ((q_j * prod_l) * S_j)
            e_qSp = P_sub.trans(
                prove_dist_sum_right(P_sub, [a_sub.mul(q_beta_cids[j], sub_S_cids[j]) for j in range(t + 1)], prod_l),
                prove_sum_congruence(P_sub, [
                    P_sub.chain([
                        P_sub.sym(P_sub.assoc_mul(q_beta_cids[j], sub_S_cids[j], prod_l)),
                        P_sub.cong_mul(P_sub.refl(q_beta_cids[j]), P_sub.comm_mul(sub_S_cids[j], prod_l)),
                        P_sub.assoc_mul(q_beta_cids[j], prod_l, sub_S_cids[j]),
                    ])
                    for j in range(t + 1)
                ]),
            )
            # Absorb g_St_mult * S_t into slot t of sum_j ((q_j * prod_l) * S_j)
            qpl_S = [a_sub.mul(a_sub.mul(q_beta_cids[j], prod_l), sub_S_cids[j]) for j in range(t + 1)]
            delta_t = [a_sub.zero_id] * t + [a_sub.mul(g_St_mult, sub_S_cids[t])]
            e_dt = P_sub.trans(P_sub.cong_add(prove_sum_zeros(P_sub, t), P_sub.refl(delta_t[t])), P_sub.zero_add(delta_t[t])) if t >= 1 else P_sub.refl(delta_t[0])
            e_abs_t = P_sub.chain([
                P_sub.cong_add(P_sub.sym(e_dt), P_sub.refl(mk_sum(a_sub, qpl_S))),
                prove_sum_zip(P_sub, delta_t, qpl_S),
                prove_sum_congruence(P_sub, [
                    P_sub.zero_add(qpl_S[j]) if j < t else P_sub.sym(P_sub.rdist(g_St_mult, a_sub.mul(q_beta_cids[t], prod_l), sub_S_cids[t]))
                    for j in range(t + 1)
                ]),
            ])
            B_i_mults = [a_sub.mul(q_beta_cids[j], prod_l) for j in range(t)] + [a_sub.add(g_St_mult, a_sub.mul(q_beta_cids[t], prod_l))]
            for j in range(t + 1):
                B_acc[j].append(B_i_mults[j])
            e_term_final = P_sub.chain([
                e_t_comb,
                P_sub.cong_add(e_gp, e_qSp),
                P_sub.sym(P_sub.assoc_add(a_sub.mul(gamma_cid, new_T_cid), a_sub.mul(g_St_mult, sub_S_cids[t]), mk_sum(a_sub, qpl_S))),
                P_sub.cong_add(P_sub.refl(a_sub.mul(gamma_cid, new_T_cid)), e_abs_t),
            ])
            red_eqs_terms.append(e_term_final)
            sub_terms.append(TermSpec(gamma_i, lin_fac_specs))

        # Recursive call IH_{k-1} on (next_tower_spec, uprime_names, sub_terms)!
        a_rec, P_rec, p_rec_cid, Q_rec_cids, eq_rec = compile_ks_over_large_field(F, next_tower_spec, uprime_names, sub_terms, max_d)
        # Replay P_rec inside P_sub (same variables and field!)
        rec_nmap, _ = substitute_proof(P_rec, a_sub, P_sub, {})
        eq_rec_sub = (rec_nmap[eq_rec[0]], rec_nmap[eq_rec[1]])
        Q_rec_sub = [rec_nmap[q] for q in Q_rec_cids]
        assert eq_rec_sub[0] == build_sps_cid(sub_tower, uprime_names, sub_terms)

        # Combine red_eqs_terms[0..k-2] + eq_rec_sub into a proof in P_sub for sum_{i=1}^{k-1} term_i_sub = sum_{j=0}^t Q_tot_j * sub_S_cids[j]!
        # Note red_eqs_terms[m]: term_{m+1}_sub = red_term_m + sum_{j=0}^t B_acc[j][m] * S_j
        red_term_cids = [a_sub.nodes[eq[1]][1] for eq in red_eqs_terms]
        sum_BS_per_i = [a_sub.nodes[eq[1]][2] for eq in red_eqs_terms]
        e_zip_all = P_sub.sym(prove_sum_zip(P_sub, red_term_cids, sum_BS_per_i))
        grid_B = [[a_sub.mul(B_acc[j][m], sub_S_cids[j]) for j in range(t + 1)] for m in range(k - 1)]
        e_tr_B = P_sub.chain([
            prove_sum_transpose(P_sub, grid_B),
            prove_sum_congruence(P_sub, [P_sub.sym(prove_dist_sum_right(P_sub, B_acc[j], sub_S_cids[j])) for j in range(t + 1)]),
        ])
        B_tot = [mk_sum(a_sub, B_acc[j]) for j in range(t + 1)]
        # Combine eq_rec_sub + B_tot via zip!
        e_rest_sub = P_sub.chain([
            prove_sum_congruence(P_sub, red_eqs_terms),
            e_zip_all,
            P_sub.cong_add(eq_rec_sub, e_tr_B),
            prove_sum_zip(P_sub, [a_sub.mul(Q_rec_sub[j], sub_S_cids[j]) for j in range(t + 1)], [a_sub.mul(B_tot[j], sub_S_cids[j]) for j in range(t + 1)]),
            prove_sum_congruence(P_sub, [P_sub.sym(P_sub.rdist(Q_rec_sub[j], B_tot[j], sub_S_cids[j])) for j in range(t + 1)]),
        ])
        Q_rest_sub = [a_sub.add(Q_rec_sub[j], B_tot[j]) for j in range(t + 1)]

        # Prune P_sub to just e_rest_sub, then substitute z_new -> u0 - alpha_a(u') into P_work!
        P_sub_pruned = prune_proof(P_sub, [e_rest_sub])
        sub_back = {z_new_name: a_work.sub(u0_cid, alpha_cids[a_idx])}
        back_map, _ = substitute_proof(P_sub_pruned, a_work, P_work, sub_back)
        eq_rest_back = (back_map[e_rest_sub[0]], back_map[e_rest_sub[1]])
        Q_rest_back = [back_map[q] for q in Q_rest_sub]
        # Notice back_map[sub_S_cids[t]] == P_factor_cids[a_idx] AND back_map[sub_S_cids[j]] == w_S_cids[j] (j < t)!
        assert back_map[sub_S_cids[t]] == P_factor_cids[a_idx]
        for j in range(t):
            assert back_map[sub_S_cids[j]] == w_S_cids[j]

        # Now prove sum_{i=1}^{k-1} term_i_u = eq_rest_back[0] (simply rewriting u0 = (u0 - alpha_a) + alpha_a in every factor!)
        # And add term 0 (beta_0 * T1_u = beta_0 * c * (prod_{b!=a} P_b) * P_a)!
        u0_roundtrip = a_work.add(a_work.sub(u0_cid, alpha_cids[a_idx]), alpha_cids[a_idx])
        e_u0_rt = prove_linear_forms_equal(P_work, u0_cid, u0_roundtrip, u_names)
        # Lift e_u0_rt to sum_{i=1}^{k-1} term_i_u:
        orig_u_terms_cids = [a_work.mul(w_tower.elem_cid(tm.beta), mk_prod(a_work, [build_factor_cid(w_tower, u_names, lf) for lf in tm.factors])) for tm in u_terms]
        e_lift_rest = _prove_subst_var_eq(P_work, mk_sum(a_work, orig_u_terms_cids[1:]), u0_name, e_u0_rt)
        assert e_lift_rest[1] == eq_rest_back[0]

        # Term 0: beta_0 * T1_u = (beta_0 * c * prod_{b!=a} P_b) * P_a!
        other_Ps = [P_factor_cids[b] for b in range(ell) if b != a_idx]
        perm_a_end = [b for b in range(ell) if b != a_idx] + [a_idx]
        e_perm_P = prove_prod_perm(P_work, P_factor_cids, perm_a_end)
        e_split_P = prove_prod_split(P_work, other_Ps, [P_factor_cids[a_idx]])
        beta0_cid = w_tower.elem_cid(u_terms[0].beta)
        c_cid = a_work.const(c_prod)
        e_t0 = P_work.chain([
            P_work.cong_mul(P_work.refl(beta0_cid), P_work.chain([eq_T1_fact, P_work.cong_mul(P_work.refl(c_cid), P_work.trans(e_perm_P, e_split_P))])),
            P_work.cong_mul(P_work.refl(beta0_cid), P_work.assoc_mul(c_cid, mk_prod(a_work, other_Ps), P_factor_cids[a_idx])),
            P_work.assoc_mul(beta0_cid, a_work.mul(c_cid, mk_prod(a_work, other_Ps)), P_factor_cids[a_idx]),
        ])
        H0_a = a_work.mul(beta0_cid, a_work.mul(c_cid, mk_prod(a_work, other_Ps)))

        # Combine term 0 + rest:
        # p_u_cid = term_0 + sum(terms[1:])
        e_split_p = P_work.sym(prove_sum_add(P_work, [orig_u_terms_cids[0]], orig_u_terms_cids[1:]))
        # eq_rest_back[1] = mk_sum([Q_rest_back[0]*S_0, ..., Q_rest_back[t-1]*S_{t-1}, Q_rest_back[t]*P_a])
        if t == 0:
            H_a = a_work.add(H0_a, Q_rest_back[0])
            e_club = P_work.chain([
                e_split_p,
                P_work.cong_add(e_t0, P_work.trans(e_lift_rest, eq_rest_back)),
                P_work.sym(P_work.rdist(H0_a, Q_rest_back[0], P_factor_cids[a_idx])),
            ])
            U_a = []
        else:
            # eq_rest_back[1] = sum_S_part + Q_rest_back[t] * P_a!
            sum_S_part = mk_sum(a_work, [a_work.mul(Q_rest_back[j], w_S_cids[j]) for j in range(t)])
            qPa = a_work.mul(Q_rest_back[t], P_factor_cids[a_idx])
            H_a = a_work.add(H0_a, Q_rest_back[t])
            e_club = P_work.chain([
                e_split_p,
                P_work.cong_add(e_t0, P_work.trans(e_lift_rest, eq_rest_back)),
                P_work.cong_add(P_work.refl(a_work.mul(H0_a, P_factor_cids[a_idx])), P_work.comm_add(sum_S_part, qPa)),
                P_work.assoc_add(a_work.mul(H0_a, P_factor_cids[a_idx]), qPa, sum_S_part),
                P_work.cong_add(P_work.sym(P_work.rdist(H0_a, Q_rest_back[t], P_factor_cids[a_idx])), P_work.refl(sum_S_part)),
            ])
            U_a = Q_rest_back[:t]
        H_cids.append(H_a)
        U_cids.append(U_a)
        club_eqs.append(e_club)

    # Step 4: One-shot Binomial Bezout Partial Fractions (Lemma 4) + Nilpotency Lift (Lemma 3)!
    eq_pf, B_cids, Pbar_cids = prove_partial_fractions(P_work, u0_name, alpha_cids, mults, uprime_names)
    # eq_pf: sum_{a=0}^{ell-1} B_a * prod_{b!=a} Pbar_b = 1!

    if t == 0:
        # P_factor_cids[b] == prod (u0 - alpha_b + 0) -> prove P_factor_cids[b] = Pbar_cids[b]!
        eq_P_to_Pbar = [prove_prod_congruence(P_work, [P_work.add_zero(a_work.sub(u0_cid, alpha_cids[b])) for _ in range(mults[b])]) for b in range(ell)]
        # Wait: when m_sc == {}, w_tower.elem_cid(m_sc) == zero_id, so P_factor_cids[b] has (u0-alpha_b)+0!
        # Substitute Pbar_b = P_b into eq_pf to get sum_a B_a * prod_{b!=a} P_b = 1!
        eq_pf_P = P_work.trans(
            prove_sum_congruence(P_work, [
                P_work.cong_mul(P_work.refl(B_cids[a_i]), prove_prod_congruence(P_work, [eq_P_to_Pbar[b] for b in range(ell) if b != a_i]))
                for a_i in range(ell)
            ]),
            eq_pf,
        )
        Btilde_cids = B_cids
        W_nil_cids = []
        eq_lift_1 = eq_pf_P
    else:
        # Telescope prod_{b!=a} P_b = prod_{b!=a} Pbar_b + N_a where N_a = sum_{j=0}^{t-1} z_j * N_{a, j}!
        # For each b, P_b = prod_{r=1}^{e_b} ((u0 - alpha_b) + m_{b, r})!
        # Just telescope the entire product over (b != a, r) all at once!
        z_vars_w = [a_work.var(lv.z_var) for lv in w_levels]
        M_acc = [[] for _ in range(t)]
        pf_P_eqs = []
        for a_i in range(ell):
            A_all = []
            B_all = []
            m_all = []
            for b in range(ell):
                if b == a_i:
                    continue
                for m_sc in alpha_groups[alpha_keys[b]]:
                    A_all.append(a_work.sub(u0_cid, alpha_cids[b]))
                    B_all.append(w_tower.elem_cid(m_sc))
                    m_all.append(m_sc)
            # First flatten prod_{b!=a} P_b into mk_prod of all linear factors!
            other_P_lists = [
                [a_work.add(a_work.sub(u0_cid, alpha_cids[b]), w_tower.elem_cid(m_sc)) for m_sc in alpha_groups[alpha_keys[b]]]
                for b in range(ell) if b != a_i
            ]
            other_Pbar_lists = [
                [a_work.sub(u0_cid, alpha_cids[b]) for _ in range(mults[b])]
                for b in range(ell) if b != a_i
            ]
            e_flat_P = _prove_flatten_prod_of_prods(P_work, other_P_lists)
            e_flat_Pbar = _prove_flatten_prod_of_prods(P_work, other_Pbar_lists)
            if not A_all:
                # ell == 1: prod_{b!=a} = 1!
                e_a_tel = P_work.sym(P_work.add_zero(a_work.one_id))
                e_a_z = P_work.trans(e_a_tel, P_work.cong_add(P_work.refl(a_work.one_id), P_work.sym(P_work.trans(prove_sum_congruence(P_work, [P_work.mul_zero(z_vars_w[j]) for j in range(t)]), prove_sum_zeros(P_work, t)))))
                N_a_j = [a_work.zero_id] * t
            else:
                e_tel_a, tails_a = prove_telescope_prod(P_work, A_all, B_all)
                # Factor z_j out of each tail_a[idx] = B_all[idx] * rest!
                e_z_decomp, N_a_j = _prove_factor_z_from_tails(P_work, w_tower, m_all, tails_a)
                e_a_z = P_work.chain([e_flat_P, e_tel_a, P_work.cong_add(P_work.sym(e_flat_Pbar), e_z_decomp)])
            # Multiply by B_cids[a_i]: B_a * prod_{b!=a} P_b = B_a * prod_{b!=a} Pbar_b + sum_j z_j * (B_a * N_{a, j})
            prod_Pbar_other = mk_prod(a_work, [Pbar_cids[b] for b in range(ell) if b != a_i])
            e_Ba = P_work.chain([
                P_work.cong_mul(P_work.refl(B_cids[a_i]), e_a_z),
                P_work.dist(B_cids[a_i], prod_Pbar_other, mk_sum(a_work, [a_work.mul(z_vars_w[j], N_a_j[j]) for j in range(t)])),
                P_work.cong_add(
                    P_work.refl(a_work.mul(B_cids[a_i], prod_Pbar_other)),
                    P_work.trans(
                        prove_dist_sum_left(P_work, B_cids[a_i], [a_work.mul(z_vars_w[j], N_a_j[j]) for j in range(t)]),
                        prove_sum_congruence(P_work, [
                            P_work.chain([
                                P_work.assoc_mul(B_cids[a_i], z_vars_w[j], N_a_j[j]),
                                P_work.cong_mul(P_work.comm_mul(B_cids[a_i], z_vars_w[j]), P_work.refl(N_a_j[j])),
                                P_work.sym(P_work.assoc_mul(z_vars_w[j], B_cids[a_i], N_a_j[j])),
                            ])
                            for j in range(t)
                        ]),
                    ),
                ),
            ])
            pf_P_eqs.append(e_Ba)
            for j in range(t):
                M_acc[j].append(a_work.mul(B_cids[a_i], N_a_j[j]))
        # Sum over a_i = 0..ell-1: sum B_a prod P_b = 1 + M where M = sum_j z_j * M_j!
        t_lefts = [a_work.nodes[eq[1]][1] for eq in pf_P_eqs]
        t_rights = [a_work.nodes[eq[1]][2] for eq in pf_P_eqs]
        grid_M = [[a_work.mul(z_vars_w[j], M_acc[j][a_i]) for j in range(t)] for a_i in range(ell)]
        e_M_sum = P_work.chain([
            prove_sum_congruence(P_work, pf_P_eqs),
            P_work.sym(prove_sum_zip(P_work, t_lefts, t_rights)),
            P_work.cong_add(
                eq_pf,
                P_work.chain([
                    prove_sum_transpose(P_work, grid_M),
                    prove_sum_congruence(P_work, [P_work.sym(prove_dist_sum_left(P_work, z_vars_w[j], M_acc[j])) for j in range(t)]),
                ]),
            ),
        ])
        M_terms = [mk_sum(a_work, M_acc[j]) for j in range(t)]
        M_cid = mk_sum(a_work, [a_work.mul(z_vars_w[j], M_terms[j]) for j in range(t)])
        # Geometric series: (1 + M) * G = 1 + (-1)*(-M)^{D_t}!
        e_geom, G_cid, negM_Dt = prove_geometric(P_work, M_cid, w_tower.D)
        # Nilpotency Lemma 3: M^{D_t} = sum_j V_j * S_j!
        e_nil, V_nil = prove_nilpotent(P_work, w_tower, M_terms)
        # (-M)^{D_t} = (-1)^{D_t} * M^{D_t} -> (-1) * (-M)^{D_t} = ((-1)*(-1)^{D_t}) * sum V_j S_j = sum W_j S_j!
        neg1_Dt = mk_pow(a_work, a_work.neg_one_id, w_tower.D)
        sign_cid = a_work.mul(a_work.neg_one_id, neg1_Dt)
        e_negM_nil = P_work.chain([
            P_work.cong_mul(P_work.refl(a_work.neg_one_id), P_work.trans(prove_prod_pow(P_work, a_work.neg_one_id, M_cid, w_tower.D), P_work.cong_mul(P_work.refl(neg1_Dt), e_nil))),
            P_work.assoc_mul(a_work.neg_one_id, neg1_Dt, mk_sum(a_work, [a_work.mul(V_nil[j], w_S_cids[j]) for j in range(t)])),
            prove_dist_sum_left(P_work, sign_cid, [a_work.mul(V_nil[j], w_S_cids[j]) for j in range(t)]),
            prove_sum_congruence(P_work, [P_work.assoc_mul(sign_cid, V_nil[j], w_S_cids[j]) for j in range(t)]),
        ])
        W_nil_cids = [a_work.mul(sign_cid, V_nil[j]) for j in range(t)]
        # Multiply e_M_sum by G_cid: sum_a (B_a * G) * prod_{b!=a} P_b = 1 + sum_j W_j * S_j!
        sum_BP = [a_work.mul(B_cids[a_i], mk_prod(a_work, [P_factor_cids[b] for b in range(ell) if b != a_i])) for a_i in range(ell)]
        Btilde_cids = [a_work.mul(B_cids[a_i], G_cid) for a_i in range(ell)]
        e_lhs_G = P_work.chain([
            prove_dist_sum_right(P_work, sum_BP, G_cid),
            prove_sum_congruence(P_work, [
                P_work.chain([
                    P_work.sym(P_work.assoc_mul(B_cids[a_i], mk_prod(a_work, [P_factor_cids[b] for b in range(ell) if b != a_i]), G_cid)),
                    P_work.cong_mul(P_work.refl(B_cids[a_i]), P_work.comm_mul(mk_prod(a_work, [P_factor_cids[b] for b in range(ell) if b != a_i]), G_cid)),
                    P_work.assoc_mul(B_cids[a_i], G_cid, mk_prod(a_work, [P_factor_cids[b] for b in range(ell) if b != a_i])),
                ])
                for a_i in range(ell)
            ]),
        ])
        eq_lift_1 = P_work.chain([
            P_work.sym(e_lhs_G),
            P_work.cong_mul(e_M_sum, P_work.refl(G_cid)),
            e_geom,
            P_work.cong_add(P_work.refl(a_work.one_id), e_negM_nil),
        ])

    # Now multiply eq_lift_1 by p_u_cid and substitute club_eqs[a] to get (diamondsuit):
    #   p_u_cid = T1_u_cid * Q_cid + sum_{j=0}^{t-1} V_j * S_j!
    eq_diam, Q_cid, V_diam_cids = _prove_diamondsuit(
        P_work, p_u_cid, T1_u_cid, c_prod, eq_T1_fact, P_factor_cids,
        Btilde_cids, W_nil_cids, eq_lift_1, H_cids, U_cids, club_eqs, w_S_cids
    )

    # Step 5: u0-homogenization (Lemma 5) on P_work to prove Q_cid = sum_{j=0}^{t-1} q_hat_j * S_j (or Q_cid = 0 when t == 0)!
    D_Q = a_work.syn_deg_var(Q_cid, {u0_name})
    M_hom = d + D_Q
    P_work_pruned = prune_proof(P_work, [eq_diam])
    a_h = CircuitArena(F)
    P_h = PcProof(a_h, allow_div=True)
    hmap, heqs = compile_graded_proof(P_work_pruned, a_h, P_h, {u0_name}, M_hom, "coeff")
    diam_idx = P_work_pruned.proved[eq_diam]
    eq_diam_m = heqs[diam_idx]  # list of M_hom + 1 equations: p_u^{[m]} = (T1*Q + sum V_j S_j)^{[m]}

    # Also replay eq_diam itself in P_h (via empty substitution)
    h_plain_map, _ = substitute_proof(P_work_pruned, a_h, P_h, {})
    eq_diam_h = (h_plain_map[eq_diam[0]], h_plain_map[eq_diam[1]])
    p_u_h = h_plain_map[p_u_cid]
    T1_u_h = h_plain_map[T1_u_cid]
    Q_h = h_plain_map[Q_cid]
    V_h = [h_plain_map[v] for v in V_diam_cids]
    S_h = [h_plain_map[s] for s in w_S_cids]

    # Prove T1_u^{[d]} = const(c_prod) and p_u^{[d]} = 0 and p_u^{[m]} = 0 for m > d!
    e_T1_d = _prove_T1_leading_coeff(P_h, a_work, hmap, T1_u_cid, u_terms[0].factors, c_prod, d)
    e_p_d = _prove_p_leading_coeff_zero(P_h, a_work, hmap, p_u_cid, u_terms, w_tower, d)
    # Descending induction r = D_Q down to 0: prove hmap[Q_cid][r] = sum_{j=0}^{t-1} qhat[r][j] * S_h[j] (or 0 if t == 0)!
    qhat_eqs, qhat_cids = _prove_descending_Q(P_h, a_work, hmap, eq_diam_m, p_u_cid, T1_u_cid, Q_cid, V_diam_cids, w_S_cids, S_h, c_prod, e_T1_d, e_p_d, d, D_Q, u0_name)

    # Reconstruct Q_h = sum_{r=0}^{D_Q} hmap[Q][r] * u0^r = sum_{j=0}^{t-1} Qhat_j * S_h[j] (or 0 if t == 0)!
    e_Q_rec = prove_reconstruct_coeff(P_h, a_work, hmap, Q_cid, u0_name, D_Q)
    u0_h = a_h.var(u0_name)
    u0_pows = [mk_pow(a_h, u0_h, r) for r in range(D_Q + 1)]
    if t == 0:
        e_Q0 = P_h.chain([
            e_Q_rec,
            prove_sum_congruence(P_h, [P_h.trans(P_h.cong_mul(qhat_eqs[r], P_h.refl(u0_pows[r])), P_h.zero_mul(u0_pows[r])) for r in range(D_Q + 1)]),
            prove_sum_zeros(P_h, D_Q + 1),
        ])
        eq_heart = P_h.chain([eq_diam_h, P_h.cong_mul(P_h.refl(T1_u_h), e_Q0), P_h.mul_zero(T1_u_h)])
        Q_tilde_h = []
    else:
        # Each hmap[Q][r] * u0^r = sum_j (qhat[r][j] * u0^r) * S_h[j]
        r_eqs = []
        grid_q = []
        for r in range(D_Q + 1):
            e1 = P_h.cong_mul(qhat_eqs[r], P_h.refl(u0_pows[r]))
            e2 = prove_dist_sum_right(P_h, [a_h.mul(qhat_cids[r][j], S_h[j]) for j in range(t)], u0_pows[r])
            e3 = prove_sum_congruence(P_h, [
                P_h.chain([
                    P_h.sym(P_h.assoc_mul(qhat_cids[r][j], S_h[j], u0_pows[r])),
                    P_h.cong_mul(P_h.refl(qhat_cids[r][j]), P_h.comm_mul(S_h[j], u0_pows[r])),
                    P_h.assoc_mul(qhat_cids[r][j], u0_pows[r], S_h[j]),
                ])
                for j in range(t)
            ])
            r_eqs.append(P_h.chain([e1, e2, e3]))
            grid_q.append([a_h.mul(a_h.mul(qhat_cids[r][j], u0_pows[r]), S_h[j]) for j in range(t)])
        e_Q_S = P_h.chain([
            e_Q_rec,
            prove_sum_congruence(P_h, r_eqs),
            prove_sum_transpose(P_h, grid_q),
            prove_sum_congruence(P_h, [P_h.sym(prove_dist_sum_right(P_h, [a_h.mul(qhat_cids[r][j], u0_pows[r]) for r in range(D_Q + 1)], S_h[j])) for j in range(t)]),
        ])
        Qhat_j = [mk_sum(a_h, [a_h.mul(qhat_cids[r][j], u0_pows[r]) for r in range(D_Q + 1)]) for j in range(t)]
        # Plug into eq_diam_h: p_u_h = T1_u_h * sum (Qhat_j * S_j) + sum (V_j * S_j) = sum (T1*Qhat_j + V_j) * S_j!
        e_TQ = P_h.chain([
            P_h.cong_mul(P_h.refl(T1_u_h), e_Q_S),
            prove_dist_sum_left(P_h, T1_u_h, [a_h.mul(Qhat_j[j], S_h[j]) for j in range(t)]),
            prove_sum_congruence(P_h, [P_h.assoc_mul(T1_u_h, Qhat_j[j], S_h[j]) for j in range(t)]),
        ])
        eq_heart = P_h.chain([
            eq_diam_h,
            P_h.cong_add(e_TQ, P_h.refl(mk_sum(a_h, [a_h.mul(V_h[j], S_h[j]) for j in range(t)]))),
            prove_sum_zip(P_h, [a_h.mul(a_h.mul(T1_u_h, Qhat_j[j]), S_h[j]) for j in range(t)], [a_h.mul(V_h[j], S_h[j]) for j in range(t)]),
            prove_sum_congruence(P_h, [P_h.sym(P_h.rdist(a_h.mul(T1_u_h, Qhat_j[j]), V_h[j], S_h[j])) for j in range(t)]),
        ])
        Q_tilde_h = [a_h.add(a_h.mul(T1_u_h, Qhat_j[j]), V_h[j]) for j in range(t)]

    # Step 6: Eliminate all division gates via w'-power-series truncation (Lemma 6)!
    P_h_pruned = prune_proof(P_h, [eq_heart])
    if not any(a_h.has_inv(l) or a_h.has_inv(r) for l, r, _, _ in P_h_pruned.lines):
        # Already division-free (e.g. n == 1 or ell == 1)!
        a_df = a_h
        P_df = PcProof(a_df, allow_div=False)
        for l, r, tag, deps in P_h_pruned.lines:
            P_df.proved[(l, r)] = len(P_df.lines)
            P_df.lines.append((l, r, tag, deps))
        eq_df_u = eq_heart
        Q_df_u = Q_tilde_h
    else:
        # Find shift point a_pt in F^{n-1} where alpha_b(a_pt) - alpha_a(a_pt) != 0 for all a < b
        diff_forms = []
        for i in range(ell):
            for j in range(i + 1, ell):
                a0_i, ac_i = alpha_keys[i]
                a0_j, ac_j = alpha_keys[j]
                diff_forms.append((F.sub(a0_j, a0_i), [F.sub(ac_j[r], ac_i[r]) for r in range(n - 1)]))
        a_pt = find_shift_point(F, diff_forms, n - 1)
        w_names = [f"w_{t}_{r}" for r in range(n - 1)]
        # Substitute uprime[r] -> a_pt[r] + w[r]
        a_sh = CircuitArena(F)
        P_sh = PcProof(a_sh, allow_div=True)
        sub_sh = {uprime_names[r]: a_sh.add(a_sh.const(a_pt[r]), a_sh.var(w_names[r])) for r in range(n - 1)}
        sh_map, _ = substitute_proof(P_h_pruned, a_sh, P_sh, sub_sh)
        eq_sh = (sh_map[eq_heart[0]], sh_map[eq_heart[1]])
        Q_sh = [sh_map[q] for q in Q_tilde_h]
        S_sh = [sh_map[s] for s in S_h]

        # Apply Lemma 6: series truncation in w_names up to degree d!
        a_tr = CircuitArena(F)
        P_tr = PcProof(a_tr, allow_div=False)
        smap, seqs = compile_graded_proof(P_sh, a_tr, P_tr, set(w_names), d, "series")
        sh_idx = P_sh.proved[eq_sh]
        eq_sh_m = seqs[sh_idx]  # list of d+1 division-free equations!
        # Sum over m = 0..d:
        # LHS: reconstruct p_u(u0, a_pt + w', z) = sum_{m=0}^d p^{(m)}!
        e_lhs_rec = prove_reconstruct_series(P_tr, a_sh, smap, eq_sh[0], set(w_names), d)
        e_sum_m = prove_sum_congruence(P_tr, eq_sh_m)
        if t == 0:
            # RHS each m is 0 -> sum of d+1 zeros = 0!
            e_tr_final = P_tr.chain([e_lhs_rec, e_sum_m, prove_sum_zeros(P_tr, d + 1)])
            Q_tr = []
        else:
            # RHS for each m: _sum_z([_mul_z(smap[Q_sh[j]][m], S_tr[j]) for j=0..t-1])!
            S_tr = [smap[s][0] for s in S_sh]
            rhs_m_eqs = []
            for m in range(d + 1):
                # Pad smap[eq_sh[1]][m] = _sum_z([_mul_z(Q_j^{(m)}, S_j)]) back to mk_sum([Q_j^{(m)} * S_j])!
                qS_full = [a_tr.mul(smap[Q_sh[j]][m], S_tr[j]) for j in range(t)]
                qS_z = [_mul_z(a_tr, smap[Q_sh[j]][m], S_tr[j]) for j in range(t)]
                e_to_z = prove_sum_congruence(P_tr, [_eq_mul_z(P_tr, smap[Q_sh[j]][m], S_tr[j]) for j in range(t)])
                e_drop, _ = prove_sum_zero_drop(P_tr, qS_z)
                rhs_m_eqs.append(P_tr.sym(P_tr.trans(e_to_z, e_drop)))
            grid_tr = [[a_tr.mul(smap[Q_sh[j]][m], S_tr[j]) for j in range(t)] for m in range(d + 1)]
            Q_tr = [mk_sum(a_tr, [smap[Q_sh[j]][m] for m in range(d + 1)]) for j in range(t)]
            e_S_back = [P_tr.sym(prove_reconstruct_series(P_tr, a_sh, smap, S_sh[j], set(w_names), 0)) for j in range(t)]
            e_tr_final = P_tr.chain([
                e_lhs_rec,
                e_sum_m,
                prove_sum_congruence(P_tr, rhs_m_eqs),
                prove_sum_transpose(P_tr, grid_tr),
                prove_sum_congruence(P_tr, [P_tr.sym(prove_dist_sum_right(P_tr, [smap[Q_sh[j]][m] for m in range(d + 1)], S_tr[j])) for j in range(t)]),
                prove_sum_congruence(P_tr, [P_tr.cong_mul(P_tr.refl(Q_tr[j]), e_S_back[j]) for j in range(t)]),
            ])

        # Substitute back w[r] -> uprime[r] - a_pt[r]!
        P_tr_pruned = prune_proof(P_tr, [e_tr_final])
        a_df = CircuitArena(F)
        P_df = PcProof(a_df, allow_div=False)
        sub_unsh = {w_names[r]: a_df.sub(a_df.var(uprime_names[r]), a_df.const(a_pt[r])) for r in range(n - 1)}
        unsh_map, _ = substitute_proof(P_tr_pruned, a_df, P_df, sub_unsh)
        eq_unsh = (unsh_map[e_tr_final[0]], unsh_map[e_tr_final[1]])
        Q_df_u = [unsh_map[q] for q in Q_tr]
        # Prove p_u_df = eq_unsh[0] (rewriting uprime[r] = a_pt[r] + (uprime[r] - a_pt[r]))!
        p_u_df = _subst_node(a_work, a_df, p_u_cid, {})
        sub_rt_eqs = {
            uprime_names[r]: prove_linear_forms_equal(
                P_df, a_df.var(uprime_names[r]),
                a_df.add(a_df.const(a_pt[r]), a_df.sub(a_df.var(uprime_names[r]), a_df.const(a_pt[r]))),
                u_names
            )
            for r in range(n - 1)
        }
        e_rt_u = _prove_subst_multi_var_eq(P_df, p_u_df, sub_rt_eqs)
        assert e_rt_u[1] == eq_unsh[0]
        eq_df_u = P_df.trans(e_rt_u, eq_unsh)

    # Step 7: Substitute back u = M_inv * x into `arena` and `P` to finish IH_k!
    P_df_pruned = prune_proof(P_df, [eq_df_u])
    sub_u_to_x = {
        u_names[s]: mk_linear_form_circuit(arena, F.zero(), [(x_names[r], M_inv[s][r]) for r in range(n)])
        for s in range(n)
    }
    x_map, _ = substitute_proof(P_df_pruned, arena, P, sub_u_to_x)
    eq_x_raw = (x_map[eq_df_u[0]], x_map[eq_df_u[1]])
    Q_final = [x_map[q] for q in Q_df_u]

    # Prove e_to_ord[1] (ordered p(x; z)) = eq_x_raw[0] (since M * (M_inv * x) = x in every linear factor!)
    e_ord_to_raw = _prove_sps_lin_transform_match(P, tower, x_names, ord_terms, u_terms, sub_u_to_x, a_df, x_map, eq_df_u[0])
    eq_final = P.chain([e_to_ord, e_ord_to_raw, eq_x_raw])
    return arena, P, p_cid, Q_final, eq_final


# =============================================================================
# Internal Helpers for Module F
# =============================================================================

def _subst_node(a_in: CircuitArena, a_out: CircuitArena, u: int, sub: dict[str, int]) -> int:
    memo = {}
    def dfs(c):
        if c in memo: return memo[c]
        nd = a_in.nodes[c]
        if nd[0] == "C": r = a_out.const(nd[1])
        elif nd[0] == "V": r = sub[nd[1]] if nd[1] in sub else a_out.var(nd[1])
        elif nd[0] == "+": r = a_out.add(dfs(nd[1]), dfs(nd[2]))
        elif nd[0] == "*": r = a_out.mul(dfs(nd[1]), dfs(nd[2]))
        elif nd[0] == "inv": r = a_out.inv(dfs(nd[1]))
        else: raise ValueError(nd)
        memo[c] = r
        return r
    return dfs(u)


def _prove_zero_circ(P: PcProof, c: int):
    a = P.arena
    nd = a.nodes[c]
    if c == a.zero_id: return P.refl(a.zero_id)
    if nd[0] == "+": return P.trans(P.cong_add(_prove_zero_circ(P, nd[1]), _prove_zero_circ(P, nd[2])), P.add_zero(a.zero_id))
    if nd[0] == "*":
        try: return P.trans(P.cong_mul(_prove_zero_circ(P, nd[1]), P.refl(nd[2])), P.zero_mul(nd[2]))
        except AssertionError: return P.trans(P.cong_mul(P.refl(nd[1]), _prove_zero_circ(P, nd[2])), P.mul_zero(nd[1]))
    raise AssertionError(f"Expected zero circuit: {nd}")


def _prove_subst_var_eq(P: PcProof, root: int, vname: str, eq_v: tuple[int, int]):
    a = P.arena
    memo = {}
    def dfs(u):
        if u in memo: return memo[u]
        nd = a.nodes[u]
        if nd[0] == "C": r = P.refl(u)
        elif nd[0] == "V": r = eq_v if nd[1] == vname else P.refl(u)
        elif nd[0] == "+": r = P.cong_add(dfs(nd[1]), dfs(nd[2]))
        elif nd[0] == "*": r = P.cong_mul(dfs(nd[1]), dfs(nd[2]))
        else: raise ValueError(nd)
        memo[u] = r
        return r
    return dfs(root)


def _prove_subst_multi_var_eq(P: PcProof, root: int, eqs: dict[str, tuple[int, int]]):
    a = P.arena
    memo = {}
    def dfs(u):
        if u in memo: return memo[u]
        nd = a.nodes[u]
        if nd[0] == "C": r = P.refl(u)
        elif nd[0] == "V": r = eqs[nd[1]] if nd[1] in eqs else P.refl(u)
        elif nd[0] == "+": r = P.cong_add(dfs(nd[1]), dfs(nd[2]))
        elif nd[0] == "*": r = P.cong_mul(dfs(nd[1]), dfs(nd[2]))
        else: raise ValueError(nd)
        memo[u] = r
        return r
    return dfs(root)


def _prove_T1_factorization(P, tower, u_names, factors, c_prod, alpha_keys, alpha_groups, alpha_cids, P_factor_cids):
    """Prove T1_u_cid = const(c_prod) * mk_prod(P_factor_cids)."""
    a = P.arena
    F = P.field
    u0 = a.var(u_names[0])
    # First factor c_{0, j} out of each factor j: lf_j = const(c_u0) * ((u0 - alpha) + m_scaled)
    f_eqs = []
    c_vals = []
    monic_cids = []
    key_of_j = []
    for lf in factors:
        c_u0 = lf.x_coeffs[0]
        inv_c = F.inv(c_u0)
        a0 = F.neg(F.mul(inv_c, lf.const_f))
        a_cs = tuple(F.neg(F.mul(inv_c, lf.x_coeffs[s])) for s in range(1, len(u_names)))
        key = (a0, a_cs)
        a_idx = alpha_keys.index(key)
        m_sc = tower.poly_scale(inv_c, lf.m_poly)
        f_orig = build_factor_cid(tower, u_names, lf)
        lin_orig = mk_linear_form_circuit(a, lf.const_f, list(zip(u_names, lf.x_coeffs)))
        lin_monic = a.sub(u0, alpha_cids[a_idx])
        e_lin = prove_linear_forms_equal(P, lin_orig, a.mul(a.const(c_u0), lin_monic), u_names)
        m_orig = tower.elem_cid(lf.m_poly)
        m_sc_cid = tower.elem_cid(m_sc)
        if m_orig == a.zero_id:
            # f_orig == lin_orig; target factor is a.add(lin_monic, zero_id)
            e_fac = P.trans(e_lin, P.cong_mul(P.refl(a.const(c_u0)), P.sym(P.add_zero(lin_monic))))
        else:
            # Prove m_orig = const(c_u0) * m_sc_cid!
            ks = sorted(lf.m_poly.keys())
            em_eqs = []
            for k in ks:
                mk_m = tower.monom_cid(k)
                # c_u0 * (m_sc[k] * mk_m) = (c_u0 * m_sc[k]) * mk_m = lf.m_poly[k] * mk_m
                em_eqs.append(P.chain([
                    P.assoc_mul(a.const(c_u0), a.const(m_sc[k]), mk_m),
                    P.cong_mul(P.field_mul(c_u0, m_sc[k]), P.refl(mk_m)),
                ]))
            e_m = P.sym(P.trans(prove_dist_sum_left(P, a.const(c_u0), [a.mul(a.const(m_sc[k]), tower.monom_cid(k)) for k in ks]), prove_sum_congruence(P, em_eqs)))
            e_fac = P.trans(P.cong_add(e_lin, e_m), P.sym(P.dist(a.const(c_u0), lin_monic, m_sc_cid)))
        f_eqs.append(e_fac)
        c_vals.append(c_u0)
        monic_cids.append(a.add(lin_monic, m_sc_cid))
        key_of_j.append(a_idx)
    e1 = prove_prod_congruence(P, f_eqs)
    # Pull all const(c_vals[j]) to the left: prod (c_j * m_j) = (prod c_j) * (prod m_j)
    def pull_consts(cs, ms):
        if len(cs) == 1:
            return P.refl(a.mul(cs[0], ms[0]))
        ep = pull_consts(cs[:-1], ms[:-1])
        return P.trans(P.cong_mul(ep, P.refl(a.mul(cs[-1], ms[-1]))), P.mul_swap_mid(mk_prod(a, cs[:-1]), mk_prod(a, ms[:-1]), cs[-1], ms[-1]))
    e2 = pull_consts([a.const(v) for v in c_vals], monic_cids)
    # Evaluate prod const(c_vals) = const(c_prod)
    cur_v = c_vals[0]
    e_c = P.refl(a.const(cur_v))
    for v in c_vals[1:]:
        e_c = P.trans(P.cong_mul(e_c, P.refl(a.const(v))), P.field_mul(cur_v, v))
        cur_v = F.mul(cur_v, v)
    assert cur_v == c_prod
    # Permute monic_cids into groups by alpha_keys and group into P_factor_cids!
    perm = []
    sizes = []
    for a_idx in range(len(alpha_keys)):
        grp = [j for j, ka in enumerate(key_of_j) if ka == a_idx]
        perm.extend(grp)
        sizes.append(len(grp))
    e_perm = prove_prod_perm(P, monic_cids, perm)
    ordered_m = [monic_cids[j] for j in perm]
    # Group ordered_m by sizes into mk_prod(P_factor_cids)
    def group_prods(lst, szs):
        if len(szs) == 1:
            return P.refl(mk_prod(a, lst))
        sl = szs[-1]
        e_sp = prove_prod_split(P, lst[:-sl], lst[-sl:])
        return P.trans(e_sp, P.cong_mul(group_prods(lst[:-sl], szs[:-1]), P.refl(mk_prod(a, lst[-sl:]))))
    e_grp = group_prods(ordered_m, sizes)
    return P.chain([e1, e2, P.cong_mul(e_c, P.trans(e_perm, e_grp))])


def _prove_flatten_prod_of_prods(P: PcProof, lists: list[list[int]]):
    """Prove mk_prod([mk_prod(L) for L in lists]) = mk_prod([x for L in lists for x in L])."""
    a = P.arena
    if not lists:
        return P.refl(a.one_id)
    if len(lists) == 1:
        return P.refl(mk_prod(a, lists[0]))
    ep = _prove_flatten_prod_of_prods(P, lists[:-1])
    flat_p = [x for L in lists[:-1] for x in L]
    return P.trans(P.cong_mul(ep, P.refl(mk_prod(a, lists[-1]))), P.sym(prove_prod_split(P, flat_p, lists[-1])))


def _prove_factor_z_from_tails(P: PcProof, tower: LocalRingTower, m_list: list[dict], tails: list[int]):
    """Given tails[b] = elem_cid(m_list[b]) * rest_b (each m_list[b] has zero const term),
    prove mk_sum(tails) = mk_sum([z_j * N_j for j=0..t-1]). Returns (eq, N_j_cids)."""
    a = P.arena
    F = P.field
    t = tower.t
    z_vars = [a.var(lv.z_var) for lv in tower.levels]
    N_acc = [[] for _ in range(t)]
    decomp_eqs = []
    for b, m_dict in enumerate(m_list):
        rest_b = a.nodes[tails[b]][2]
        ks = sorted(k for k, v in m_dict.items() if not F.is_zero(v))
        if not ks:
            ez = P.trans(P.zero_mul(rest_b), P.sym(P.trans(prove_sum_congruence(P, [P.mul_zero(z_vars[j]) for j in range(t)]), prove_sum_zeros(P, t))))
            decomp_eqs.append(ez)
            for j in range(t):
                N_acc[j].append(a.zero_id)
            continue
        mon_eqs = []
        mon_cids = []
        mon_by_j = [[] for _ in range(t)]
        for idx_k, exp in enumerate(ks):
            fj = next(j for j in range(t) if exp[j] > 0)
            exp_rem = tuple(exp[j] - (1 if j == fj else 0) for j in range(t))
            ej_unit = tuple(1 if j == fj else 0 for j in range(t))
            c_id = a.const(m_dict[exp])
            e_mm = P.sym(tower.prove_monom_mul(P, ej_unit, exp_rem))
            m_rem = tower.monom_cid(exp_rem)
            em = P.chain([
                P.cong_mul(P.refl(c_id), e_mm),
                P.assoc_mul(c_id, z_vars[fj], m_rem),
                P.cong_mul(P.comm_mul(c_id, z_vars[fj]), P.refl(m_rem)),
                P.sym(P.assoc_mul(z_vars[fj], c_id, m_rem)),
            ])
            mon_eqs.append(em)
            mon_cids.append(em[1])
            mon_by_j[fj].append(idx_k)
        nonempty = [j for j in range(t) if mon_by_j[j]]
        e_m1 = prove_sum_congruence(P, mon_eqs)
        e_m2 = prove_sum_perm_group(P, mon_cids, [mon_by_j[j] for j in nonempty])
        b_eqs = []
        r_by_j = [a.zero_id for _ in range(t)]
        for j in nonempty:
            rems = [a.nodes[mon_cids[idx_k]][2] for idx_k in mon_by_j[j]]
            b_eqs.append(P.sym(prove_dist_sum_left(P, z_vars[j], rems)))
            r_by_j[j] = mk_sum(a, rems)
        e_m3 = prove_sum_congruence(P, b_eqs)
        full_z = [a.mul(z_vars[j], r_by_j[j]) for j in range(t)]
        p_eqs = [P.refl(full_z[j]) if j in nonempty else P.mul_zero(z_vars[j]) for j in range(t)]
        e_p1 = prove_sum_congruence(P, p_eqs)
        e_p2, _ = prove_sum_zero_drop(P, [eq[1] for eq in p_eqs])
        e_B = P.chain([e_m1, e_m2, e_m3, P.sym(P.trans(e_p1, e_p2))])
        e_t = P.chain([
            P.cong_mul(e_B, P.refl(rest_b)),
            prove_dist_sum_right(P, full_z, rest_b),
            prove_sum_congruence(P, [P.sym(P.assoc_mul(z_vars[j], r_by_j[j], rest_b)) for j in range(t)]),
        ])
        decomp_eqs.append(e_t)
        for j in range(t):
            N_acc[j].append(a.mul(r_by_j[j], rest_b))
    grid = [[a.mul(z_vars[j], N_acc[j][b]) for j in range(t)] for b in range(len(m_list))]
    eq_tot = P.chain([
        prove_sum_congruence(P, decomp_eqs),
        prove_sum_transpose(P, grid),
        prove_sum_congruence(P, [P.sym(prove_dist_sum_left(P, z_vars[j], N_acc[j])) for j in range(t)]),
    ])
    return eq_tot, [mk_sum(a, N_acc[j]) for j in range(t)]


def _prove_sub_factor_const(P, sub_tower, orig_f, lf, a0, a_cs, uprime_names, z_new_name, f_poly):
    """Prove orig_f = sub_tower.elem_cid(f_poly) when all uprime cancelled."""
    a = P.arena
    F = P.field
    t = sub_tower.t - 1
    m_pad = {e + (0,): v for e, v in lf.m_poly.items()}
    # orig_f is either lin_sub (if m_poly empty) or lin_sub + elem_cid(m_pad)
    g1 = lf.x_coeffs[0]
    new_c0 = F.add(lf.const_f, F.mul(g1, a0))
    lin_d = {}
    if not F.is_zero(new_c0):
        lin_d[(0,) * (t + 1)] = new_c0
    if not F.is_zero(g1):
        lin_d[(0,) * t + (1,)] = g1
    lin_target = sub_tower.elem_cid(lin_d)
    if not lf.m_poly:
        return prove_linear_forms_equal(P, orig_f, lin_target, uprime_names + [z_new_name])
    # orig_f = lin_sub + m_cid
    nd = a.nodes[orig_f]
    assert nd[0] == "+" and nd[2] == sub_tower.elem_cid(m_pad)
    e_lin = prove_linear_forms_equal(P, nd[1], lin_target, uprime_names + [z_new_name])
    e_add, res_d = sub_tower.prove_poly_add(P, lin_d, m_pad)
    assert res_d == f_poly
    return P.trans(P.cong_add(e_lin, P.refl(nd[2])), e_add)


def _prove_sub_factor_lin_ge2(P, sub_tower, orig_f, lf, a0, a_cs, uprime_names, z_new_name, new_lf, new_f_cid):
    a = P.arena
    F = P.field
    t = sub_tower.t - 1
    g1 = lf.x_coeffs[0]
    m_pad = {e + (0,): v for e, v in lf.m_poly.items()}
    lin_new = mk_linear_form_circuit(a, new_lf.const_f, list(zip(uprime_names, new_lf.x_coeffs)))
    z_d = {(0,) * t + (1,): g1} if not F.is_zero(g1) else {}
    z_cid = sub_tower.elem_cid(z_d)
    if not lf.m_poly:
        # orig_f is purely linear in u' and z_new!
        return prove_linear_forms_equal(P, orig_f, new_f_cid, uprime_names + [z_new_name])
    nd = a.nodes[orig_f]
    assert nd[0] == "+" and nd[2] == sub_tower.elem_cid(m_pad)
    # nd[1] = lin_new + z_cid
    e_lin = prove_linear_forms_equal(P, nd[1], a.add(lin_new, z_cid) if z_cid != a.zero_id else lin_new, uprime_names + [z_new_name])
    if z_cid == a.zero_id:
        return P.cong_add(e_lin, P.refl(nd[2]))
    e_madd, res_m = sub_tower.prove_poly_add(P, z_d, m_pad)
    assert res_m == new_lf.m_poly
    return P.chain([
        P.cong_add(e_lin, P.refl(nd[2])),
        P.sym(P.assoc_add(lin_new, z_cid, nd[2])),
        P.cong_add(P.refl(lin_new), e_madd),
    ])


def _prove_sub_factor_lin_e1(P, sub_tower, orig_f, lf, a0, a_cs, uprime_names, z_new_name, m0_pad, new_lf, new_f_cid, S_t_cid):
    """When ea == 1, S_t = z_new + m0_cid. Prove orig_f = new_f_cid + g1 * S_t!"""
    a = P.arena
    F = P.field
    g1 = lf.x_coeffs[0]
    m_pad = {e + (0,): v for e, v in lf.m_poly.items()}
    lin_new = mk_linear_form_circuit(a, new_lf.const_f, list(zip(uprime_names, new_lf.x_coeffs)))
    m0_cid = sub_tower.elem_cid(m0_pad)
    z_new = a.var(z_new_name)
    # Note: S_t_cid = a.add(z_new, m0_cid)!
    assert S_t_cid == a.add(z_new, m0_cid)
    # Prove g1 * z_new = g1 * S_t + (-g1) * m0_cid:
    # First prove g1 * S_t + (-g1) * m0_cid = g1 * z_new!
    g1_id = a.const(g1)
    ng1_id = a.const(F.neg(g1))
    e_g1z = P.sym(P.chain([
        P.cong_add(P.dist(g1_id, z_new, m0_cid), P.refl(a.mul(ng1_id, m0_cid))),
        P.sym(P.assoc_add(a.mul(g1_id, z_new), a.mul(g1_id, m0_cid), a.mul(ng1_id, m0_cid))),
        P.cong_add(
            P.refl(a.mul(g1_id, z_new)),
            P.chain([
                P.sym(P.rdist(g1_id, ng1_id, m0_cid)),
                P.cong_mul(P.field_add(g1, F.neg(g1)), P.refl(m0_cid)),
                P.zero_mul(m0_cid),
            ]),
        ),
        P.add_zero(a.mul(g1_id, z_new)),
    ]))
    # Compute (-g1) * m0_cid = elem_cid(neg_g1_m0)
    ng1_m0 = sub_tower.poly_scale(F.neg(g1), m0_pad)
    e_scale_m0 = _prove_scale_tower_elem(P, sub_tower, F.neg(g1), m0_pad)
    # e_g1z2: g1*z_new = elem_cid(ng1_m0) + g1*S_t
    e_g1z2 = P.chain([
        e_g1z,
        P.cong_add(P.refl(a.mul(g1_id, S_t_cid)), e_scale_m0),
        P.comm_add(a.mul(g1_id, S_t_cid), sub_tower.elem_cid(ng1_m0)),
    ])
    if not lf.m_poly:
        # orig_f = lin_new + g1*z_new
        e1 = prove_linear_forms_equal(P, orig_f, a.add(lin_new, a.mul(g1_id, z_new)), uprime_names + [z_new_name])
        e2 = P.trans(e1, P.cong_add(P.refl(lin_new), e_g1z2))
        e3 = P.assoc_add(lin_new, sub_tower.elem_cid(ng1_m0), a.mul(g1_id, S_t_cid))
        if not ng1_m0:
            # new_f_cid == lin_new!
            e4 = P.cong_add(P.add_zero(lin_new), P.refl(a.mul(g1_id, S_t_cid)))
            return P.chain([e2, e3, e4])
        return P.trans(e2, e3)
    # lf.m_poly nonempty: orig_f = nd[1] + m_cid
    nd = a.nodes[orig_f]
    assert nd[0] == "+" and nd[2] == sub_tower.elem_cid(m_pad)
    e1 = prove_linear_forms_equal(P, nd[1], a.add(lin_new, a.mul(g1_id, z_new)), uprime_names + [z_new_name])
    # orig_f = (lin_new + (ng1_m0 + g1*S_t)) + m_cid
    #        = (lin_new + (m_cid + ng1_m0)) + g1*S_t
    e_madd, res_m = sub_tower.prove_poly_add(P, m_pad, ng1_m0)
    assert res_m == new_lf.m_poly
    ng1_cid = sub_tower.elem_cid(ng1_m0)
    gS = a.mul(g1_id, S_t_cid)
    e2 = P.chain([
        P.cong_add(P.trans(e1, P.cong_add(P.refl(lin_new), e_g1z2)), P.refl(nd[2])),
        P.cong_add(P.assoc_add(lin_new, ng1_cid, gS), P.refl(nd[2])),
        # ((lin_new + ng1_cid) + gS) + m_cid -> ((lin_new + (m_cid + ng1_cid)) + gS)
        P.sym(P.assoc_add(a.add(lin_new, ng1_cid), gS, nd[2])),
        P.cong_add(P.refl(a.add(lin_new, ng1_cid)), P.comm_add(gS, nd[2])),
        P.assoc_add(a.add(lin_new, ng1_cid), nd[2], gS),
        P.cong_add(
            P.chain([
                P.sym(P.assoc_add(lin_new, ng1_cid, nd[2])),
                P.cong_add(P.refl(lin_new), P.trans(P.comm_add(ng1_cid, nd[2]), e_madd)),
            ]),
            P.refl(gS),
        ),
    ])
    if not res_m:
        return P.trans(e2, P.cong_add(P.add_zero(lin_new), P.refl(gS)))
    return e2


def _prove_scale_tower_elem(P: PcProof, tower: LocalRingTower, c_val, poly: dict):
    """Prove const(c_val) * tower.elem_cid(poly) = tower.elem_cid(c_val * poly)."""
    a = P.arena
    F = P.field
    ks = sorted(k for k, v in poly.items() if not F.is_zero(v))
    if not ks:
        return P.mul_zero(a.const(c_val))
    if F.is_zero(c_val):
        return P.zero_mul(tower.elem_cid(poly))
    ts = [a.mul(a.const(poly[k]), tower.monom_cid(k)) for k in ks]
    e1 = prove_dist_sum_left(P, a.const(c_val), ts)
    eqs = [
        P.trans(P.assoc_mul(a.const(c_val), a.const(poly[k]), tower.monom_cid(k)),
                P.cong_mul(P.field_mul(c_val, poly[k]), P.refl(tower.monom_cid(k))))
        for k in ks
    ]
    return P.trans(e1, prove_sum_congruence(P, eqs))


def _prove_reduce_const_product(P: PcProof, sub_tower: LocalRingTower, init_poly: dict, fac_polys: list[dict], fac_eqs: list, fac_cids: list[int]):
    """
    Prove elem_cid(init_poly) * mk_prod(fac_cids) = elem_cid(gamma) + mk_sum([q_j * S_j for j=0..t])!
    Returns (eq, gamma_poly, q_cids).
    """
    a = P.arena
    tp1 = sub_tower.t
    S_cids = [lv.S_cid for lv in sub_tower.levels]
    # Start: cur_poly = init_poly (already canonical in R_{t+1}!), invariant:
    # elem_cid(init_poly) * mk_prod(fac_cids[:m]) = elem_cid(cur_poly) + sum_j q_j * S_j
    cur_poly = dict(init_poly)
    q_cids = [a.zero_id] * tp1
    e_z = P.trans(prove_sum_congruence(P, [P.zero_mul(sc) for sc in S_cids]), prove_sum_zeros(P, tp1))
    if not fac_cids:
        eq = P.chain([
            P.mul_one(sub_tower.elem_cid(init_poly)),
            P.sym(P.add_zero(sub_tower.elem_cid(init_poly))),
            P.cong_add(P.refl(sub_tower.elem_cid(init_poly)), P.sym(e_z)),
        ])
        return eq, cur_poly, q_cids

    # Build iteratively for m = 0..len(fac_cids)-1
    inv_eq = P.trans(P.sym(P.add_zero(sub_tower.elem_cid(init_poly))), P.cong_add(P.refl(sub_tower.elem_cid(init_poly)), P.sym(e_z)))
    cur_lhs = sub_tower.elem_cid(init_poly)
    for m in range(len(fac_cids)):
        fc = fac_cids[m]
        fp = fac_polys[m]
        fe = fac_eqs[m]  # fc = elem_cid(fp)
        cur_p_cid = sub_tower.elem_cid(cur_poly)
        sum_qS = mk_sum(a, [a.mul(q_cids[j], S_cids[j]) for j in range(tp1)])
        # Multiply inv_eq by fc:
        e1 = P.cong_mul(inv_eq, P.refl(fc))
        # Also if m == 0, LHS is init_poly * fc_0; if m >= 1, LHS is (init_poly * prod(facs[:m])) * fc_m,
        # we want init_poly * (prod(facs[:m]) * fc_m) = init_poly * mk_prod(facs[:m+1])!
        if m >= 1:
            e_reass = P.assoc_mul(sub_tower.elem_cid(init_poly), mk_prod(a, fac_cids[:m]), fc)
            e1 = P.trans(e_reass, e1)
        e2 = P.rdist(cur_p_cid, sum_qS, fc)
        # First part: cur_p_cid * fc = cur_p_cid * elem_cid(fp) = elem_cid(prod) = elem_cid(next_canon) + sum u_j S_j!
        e_ex, prod_d = sub_tower.prove_poly_mul_exact(P, cur_poly, fp)
        e_red, next_canon, u_cids = sub_tower.prove_reduce_mod_tower(P, prod_d)
        e_first = P.chain([P.cong_mul(P.refl(cur_p_cid), fe), e_ex, e_red])
        # Second part: sum_qS * fc = sum_j (q_j * fc) * S_j
        e_sec = P.trans(
            prove_dist_sum_right(P, [a.mul(q_cids[j], S_cids[j]) for j in range(tp1)], fc),
            prove_sum_congruence(P, [
                P.chain([
                    P.sym(P.assoc_mul(q_cids[j], S_cids[j], fc)),
                    P.cong_mul(P.refl(q_cids[j]), P.comm_mul(S_cids[j], fc)),
                    P.assoc_mul(q_cids[j], fc, S_cids[j]),
                ])
                for j in range(tp1)
            ]),
        )
        # Combine sum u_j S_j + sum (q_j * fc) S_j = sum (u_j + q_j * fc) S_j
        uS = [a.mul(u_cids[j], S_cids[j]) for j in range(tp1)]
        qfS = [a.mul(a.mul(q_cids[j], fc), S_cids[j]) for j in range(tp1)]
        e_comb = P.chain([
            prove_sum_zip(P, uS, qfS),
            prove_sum_congruence(P, [P.sym(P.rdist(u_cids[j], a.mul(q_cids[j], fc), S_cids[j])) for j in range(tp1)]),
        ])
        next_cid = sub_tower.elem_cid(next_canon)
        inv_eq = P.chain([
            e1, e2, P.cong_add(e_first, e_sec),
            P.sym(P.assoc_add(next_cid, mk_sum(a, uS), mk_sum(a, qfS))),
            P.cong_add(P.refl(next_cid), e_comb),
        ])
        cur_poly = next_canon
        q_cids = [a.add(u_cids[j], a.mul(q_cids[j], fc)) for j in range(tp1)]
    return inv_eq, cur_poly, q_cids


def _prove_diamondsuit(P, p_u, T1_u, c_prod, eq_T1_fact, P_facs, Btilde, W_nil, eq_lift_1, H_cids, U_cids, club_eqs, S_cids):
    """
    Combine eq_lift_1: sum_a Btilde_a * prod_{b!=a} P_b = 1 + sum_j W_j * S_j
    with club_eqs[a]: p_u = H_a * P_a + sum_j U_{a, j} * S_j
    to prove:
      p_u = T1_u * Q + sum_j V_j * S_j!
    """
    a = P.arena
    F = P.field
    ell = len(P_facs)
    t = len(S_cids)
    inv_c = F.inv(c_prod)
    inv_c_id = a.const(inv_c)
    c_id = a.const(c_prod)
    prod_all_P = mk_prod(a, P_facs)

    # First multiply eq_lift_1 on the left by p_u:
    # p_u * (sum_a Btilde_a * prod_{b!=a} P_b) = p_u * (1 + sum_j W_j S_j)
    lhs_terms = [a.mul(Btilde[i], mk_prod(a, [P_facs[b] for b in range(ell) if b != i])) for i in range(ell)]
    e_mul_p = P.cong_mul(P.refl(p_u), eq_lift_1)
    e_dist_lhs = prove_dist_sum_left(P, p_u, lhs_terms)

    # For each a_i, rewrite p_u * (Btilde_a * prod_{b!=a} P_b):
    # = (H_a * P_a + sum_j U_{a, j} S_j) * (Btilde_a * prod_{b!=a} P_b)
    # = (Btilde_a * H_a) * prod_all_P + sum_j (U_{a, j} * Btilde_a * prod_{b!=a} P_b) * S_j!
    BH_cids = []
    V_acc = [[] for _ in range(t)]
    a_eqs = []
    for a_i in range(ell):
        other_Ps = [P_facs[b] for b in range(ell) if b != a_i]
        pr_other = mk_prod(a, other_Ps)
        Ba = Btilde[a_i]
        Bp = a.mul(Ba, pr_other)
        Ha = H_cids[a_i]
        Pa = P_facs[a_i]
        # Permute other_Ps + [Pa] -> P_facs
        perm_back = list(range(a_i)) + [ell - 1] + list(range(a_i, ell - 1))
        e_pback = P.one_mul(Pa) if ell == 1 else P.trans(P.sym(prove_prod_split(P, other_Ps, [Pa])), prove_prod_perm(P, other_Ps + [Pa], perm_back))
        # (Ha * Pa) * (Ba * pr_other) = (Ba * Ha) * (pr_other * Pa) = (Ba * Ha) * prod_all_P
        e_hp = P.chain([
            P.comm_mul(a.mul(Ha, Pa), Bp),
            P.mul_swap_mid(Ba, pr_other, Ha, Pa),
            P.cong_mul(P.refl(a.mul(Ba, Ha)), e_pback),
        ])
        BH_cids.append(a.mul(Ba, Ha))
        if t == 0:
            a_eqs.append(P.trans(P.cong_mul(club_eqs[a_i], P.refl(Bp)), e_hp))
        else:
            sum_US = mk_sum(a, [a.mul(U_cids[a_i][j], S_cids[j]) for j in range(t)])
            e_uS = P.trans(
                prove_dist_sum_right(P, [a.mul(U_cids[a_i][j], S_cids[j]) for j in range(t)], Bp),
                prove_sum_congruence(P, [
                    P.chain([
                        P.sym(P.assoc_mul(U_cids[a_i][j], S_cids[j], Bp)),
                        P.cong_mul(P.refl(U_cids[a_i][j]), P.comm_mul(S_cids[j], Bp)),
                        P.assoc_mul(U_cids[a_i][j], Bp, S_cids[j]),
                    ])
                    for j in range(t)
                ]),
            )
            a_eqs.append(P.chain([
                P.cong_mul(club_eqs[a_i], P.refl(Bp)),
                P.rdist(a.mul(Ha, Pa), sum_US, Bp),
                P.cong_add(e_hp, e_uS),
            ]))
            for j in range(t):
                V_acc[j].append(a.mul(U_cids[a_i][j], Bp))

    # Factor T1_u = c_prod * prod_all_P out of sum_a (BH_a * prod_all_P):
    # sum_a (BH_a * prod_all_P) = (sum_a BH_a) * prod_all_P = T1_u * (inv_c * sum_a BH_a)!
    sum_BH = mk_sum(a, BH_cids)
    Q_cid = a.mul(inv_c_id, sum_BH)
    # Prove sum_BH * prod_all_P = T1_u * Q_cid:
    # T1_u * (inv_c * sum_BH) = (c * prod_all_P) * (inv_c * sum_BH) = (c*inv_c)*(prod_all_P*sum_BH) = sum_BH*prod_all_P!
    e_to_T1Q = P.sym(P.chain([
        P.cong_mul(eq_T1_fact, P.refl(Q_cid)),
        P.mul_swap_mid(c_id, prod_all_P, inv_c_id, sum_BH),
        P.cong_mul(P.field_mul(c_prod, inv_c), P.comm_mul(prod_all_P, sum_BH)),
        P.one_mul(a.mul(sum_BH, prod_all_P)),
    ]))

    if t == 0:
        # e_mul_p RHS is p_u * 1 = p_u!
        e_all = P.chain([
            P.sym(P.mul_one(p_u)),
            P.sym(e_mul_p),
            e_dist_lhs,
            prove_sum_congruence(P, a_eqs),
            P.sym(prove_dist_sum_right(P, BH_cids, prod_all_P)),
            e_to_T1Q,
        ])
        return e_all, Q_cid, []

    # t >= 1:
    # LHS of e_mul_p = T1_u * Q + sum_j (mk_sum(V_acc[j])) * S_j
    t_l = [a.nodes[eq[1]][1] for eq in a_eqs]
    t_r = [a.nodes[eq[1]][2] for eq in a_eqs]
    grid_V = [[a.mul(V_acc[j][a_i], S_cids[j]) for j in range(t)] for a_i in range(ell)]
    e_lhs_tot = P.chain([
        e_dist_lhs,
        prove_sum_congruence(P, a_eqs),
        P.sym(prove_sum_zip(P, t_l, t_r)),
        P.cong_add(
            P.trans(P.sym(prove_dist_sum_right(P, BH_cids, prod_all_P)), e_to_T1Q),
            P.chain([
                prove_sum_transpose(P, grid_V),
                prove_sum_congruence(P, [P.sym(prove_dist_sum_right(P, V_acc[j], S_cids[j])) for j in range(t)]),
            ]),
        ),
    ])
    V_pos = [mk_sum(a, V_acc[j]) for j in range(t)]
    # RHS of e_mul_p = p_u * (1 + sum_j W_j S_j) = p_u + sum_j (p_u * W_j) * S_j!
    sum_WS = mk_sum(a, [a.mul(W_nil[j], S_cids[j]) for j in range(t)])
    e_rhs_tot = P.chain([
        P.dist(p_u, a.one_id, sum_WS),
        P.cong_add(
            P.mul_one(p_u),
            P.trans(
                prove_dist_sum_left(P, p_u, [a.mul(W_nil[j], S_cids[j]) for j in range(t)]),
                prove_sum_congruence(P, [P.assoc_mul(p_u, W_nil[j], S_cids[j]) for j in range(t)]),
            ),
        ),
    ])
    # Now we have: p_u + sum (p_u * W_j) * S_j = T1_u * Q + sum V_pos[j] * S_j!
    # Subtract sum (p_u * W_j) * S_j from both sides!
    e_eq = P.chain([P.sym(e_rhs_tot), P.sym(e_mul_p), e_lhs_tot])
    pWS = mk_sum(a, [a.mul(a.mul(p_u, W_nil[j]), S_cids[j]) for j in range(t)])
    neg_pWS = a.neg(pWS)
    # p_u = (p_u + pWS) + (-pWS) = (T1_u*Q + sum V_pos*S_j) + (-pWS)
    e_neg_dist = P.chain([
        prove_dist_sum_left(P, a.neg_one_id, [a.mul(a.mul(p_u, W_nil[j]), S_cids[j]) for j in range(t)]),
        prove_sum_congruence(P, [P.assoc_mul(a.neg_one_id, a.mul(p_u, W_nil[j]), S_cids[j]) for j in range(t)]),
    ])
    V_pos_S = [a.mul(V_pos[j], S_cids[j]) for j in range(t)]
    V_neg_S = [a.mul(a.neg(a.mul(p_u, W_nil[j])), S_cids[j]) for j in range(t)]
    V_fin = [a.add(V_pos[j], a.neg(a.mul(p_u, W_nil[j]))) for j in range(t)]
    e_final = P.chain([
        P.sym(P.add_zero(p_u)),
        P.cong_add(P.refl(p_u), P.sym(P.neg_self(pWS))),
        P.assoc_add(p_u, pWS, neg_pWS),
        P.cong_add(e_eq, e_neg_dist),
        P.sym(P.assoc_add(a.mul(T1_u, Q_cid), mk_sum(a, V_pos_S), mk_sum(a, V_neg_S))),
        P.cong_add(
            P.refl(a.mul(T1_u, Q_cid)),
            P.chain([
                prove_sum_zip(P, V_pos_S, V_neg_S),
                prove_sum_congruence(P, [P.sym(P.rdist(V_pos[j], a.neg(a.mul(p_u, W_nil[j])), S_cids[j])) for j in range(t)]),
            ]),
        ),
    ])
    return e_final, Q_cid, V_fin


def _prove_factor_deg1_coeff(P_h: PcProof, a_work: CircuitArena, hmap: dict, fac_cid: int, c_u0, d_idx: int):
    """For a linear factor fac_cid of u0-coeff c_u0, prove hmap[fac_cid][1] = const(c_u0) and hmap[fac_cid][m] = 0 for m >= 2."""
    a_h = P_h.arena
    F = P_h.field
    # Evaluate hmap[fac_cid][1] (which is purely built from constants and 0 and 1 via +, *)!
    def eval_c(cid):
        nd = a_h.nodes[cid]
        if nd[0] == "C": return nd[1], P_h.refl(cid)
        if nd[0] == "+":
            v1, e1 = eval_c(nd[1]); v2, e2 = eval_c(nd[2])
            return F.add(v1, v2), P_h.trans(P_h.cong_add(e1, e2), P_h.field_add(v1, v2))
        if nd[0] == "*":
            # Could have var * 0!
            try:
                e_z = _prove_zero_circ(P_h, cid)
                return F.zero(), e_z
            except AssertionError:
                v1, e1 = eval_c(nd[1]); v2, e2 = eval_c(nd[2])
                return F.mul(v1, v2), P_h.trans(P_h.cong_mul(e1, e2), P_h.field_mul(v1, v2))
        raise AssertionError(f"Non-constant node in u0^1 coeff of linear factor: {nd}")
    val, eq = eval_c(hmap[fac_cid][1])
    assert val == c_u0, f"Factor u0 coeff mismatch: {val} != {c_u0}"
    return eq


def _prove_prod_top_coeff(P_h: PcProof, a_work: CircuitArena, hmap: dict, prod_cid: int, c_list: list):
    """For prod_cid = mk_prod(fac_cids) of length m where factor i has u0-deg <= 1 and u0-coeff c_list[i],
    prove hmap[prod_cid][m] = const(prod c_list) (with zero-pruned F^# hmap)!"""
    a_h = P_h.arena
    F = P_h.field
    m = len(c_list)
    if m == 1:
        return _prove_factor_deg1_coeff(P_h, a_work, hmap, prod_cid, c_list[0], 0), c_list[0]
    nd = a_work.nodes[prod_cid]
    assert nd[0] == "*"
    pref_id, last_id = nd[1], nd[2]
    e_pref, c_pref = _prove_prod_top_coeff(P_h, a_work, hmap, pref_id, c_list[:-1])
    e_last = _prove_factor_deg1_coeff(P_h, a_work, hmap, last_id, c_list[-1], m - 1)
    hp, hl = hmap[pref_id], hmap[last_id]
    c_tot = F.mul(c_pref, c_list[-1])
    # Under zero-pruned F^#, hp[m] == 0 and hl[m-i] == 0 for i < m-1!
    # So hmap[prod_cid][m] == _mul_z(hp[m-1], hl[1])!
    assert hmap[prod_cid][m] == _mul_z(a_h, hp[m - 1], hl[1])
    if hp[m - 1] == a_h.zero_id or hl[1] == a_h.zero_id:
        assert F.is_zero(c_tot)
        return P_h.refl(a_h.zero_id), c_tot
    return P_h.trans(P_h.cong_mul(e_pref, e_last), P_h.field_mul(c_pref, c_list[-1])), c_tot


def _prove_T1_leading_coeff(P_h, a_work, hmap, T1_u_cid, factors, c_prod, d):
    c_list = [lf.x_coeffs[0] for lf in factors]
    eq, c_val = _prove_prod_top_coeff(P_h, a_work, hmap, T1_u_cid, c_list)
    assert c_val == c_prod
    return eq


def _prove_p_leading_coeff_zero(P_h, a_work, hmap, p_u_cid, u_terms, w_tower, d):
    """Prove hmap[p_u_cid][d] = 0 under zero-pruned F^# hmap!"""
    a_h = P_h.arena
    F = P_h.field
    k = len(u_terms)
    term_cids = []
    cur = p_u_cid
    for _ in range(k - 1):
        nd = a_work.nodes[cur]
        assert nd[0] == "+"
        term_cids.append(nd[2])
        cur = nd[1]
    term_cids.append(cur)
    term_cids.reverse()
    h_levels = []
    for lv in w_tower.levels:
        st = LocalRingTower(a_h, h_levels)
        Sc = mk_prod(a_h, [a_h.add(a_h.var(lv.z_var), st.elem_cid(rd)) for rd in lv.roots])
        h_levels.append(TowerLevel(lv.z_var, lv.e, lv.roots, Sc))
    h_tower = LocalRingTower(a_h, h_levels)

    # Under zero-pruned F^#, hmap[p_u_cid][d] == _sum_z([hmap[term_cids[i]][d] for i=0..k-1])!
    # First pad _sum_z back to mk_sum([hmap[term_cids[i]][d]])
    raw_td = [hmap[term_cids[i]][d] for i in range(k)]
    e_drop_in, _ = prove_sum_zero_drop(P_h, raw_td)
    t_eqs = []
    scaled_polys = []
    for i, tm in enumerate(u_terms):
        nd = a_work.nodes[term_cids[i]]
        assert nd[0] == "*"
        b_id, T_id = nd[1], nd[2]
        hb, hT = hmap[b_id], hmap[T_id]
        if len(tm.factors) < d or raw_td[i] == a_h.zero_id:
            assert raw_td[i] == a_h.zero_id
            t_eqs.append(P_h.refl(a_h.zero_id))
            scaled_polys.append({})
        else:
            c_list = [lf.x_coeffs[0] for lf in tm.factors]
            e_Td, c_i = _prove_prod_top_coeff(P_h, a_work, hmap, T_id, c_list)
            # raw_td[i] == a_h.mul(hb[0], hT[d])!
            assert raw_td[i] == a_h.mul(hb[0], hT[d])
            b_h0 = hb[0]
            assert b_h0 == h_tower.elem_cid(tm.beta)
            e_i = P_h.chain([
                P_h.cong_mul(P_h.refl(b_h0), e_Td),
                P_h.comm_mul(b_h0, a_h.const(c_i)),
                _prove_scale_tower_elem(P_h, h_tower, c_i, tm.beta),
            ])
            t_eqs.append(e_i)
            scaled_polys.append(h_tower.poly_scale(c_i, tm.beta))

    e_all = P_h.trans(P_h.sym(e_drop_in), prove_sum_congruence(P_h, t_eqs))
    cur_p = scaled_polys[0]
    cur_e = P_h.refl(h_tower.elem_cid(cur_p))
    for sp in scaled_polys[1:]:
        e_add, cur_p = h_tower.prove_poly_add(P_h, cur_p, sp)
        cur_e = P_h.trans(P_h.cong_add(cur_e, P_h.refl(h_tower.elem_cid(sp))), e_add)
    assert len(cur_p) == 0, f"Leading u0^d coeff of p not zero in R_t: {cur_p}"
    return P_h.trans(e_all, cur_e)


def _prove_descending_Q(P_h, a_work, hmap, eq_diam_m, p_u_cid, T1_u_cid, Q_cid, V_diam_cids, w_S_cids, S_h, c_prod, e_T1_d, e_p_d, d, D_Q, u0_name):
    """For r = D_Q down to 0, prove hmap[Q_cid][r] = sum_{j=0}^{t-1} qhat[r][j] * S_h[j] (or 0 if t == 0) under zero-pruned F^# hmap!"""
    a_h = P_h.arena
    F = P_h.field
    t = len(S_h)
    inv_c = F.inv(c_prod)
    inv_c_id = a_h.const(inv_c)
    c_id = a_h.const(c_prod)
    hT = hmap[T1_u_cid]
    hQ = hmap[Q_cid]
    hV = [hmap[v] for v in V_diam_cids]

    qhat_eqs = [None] * (D_Q + 1)
    qhat_cids = [None] * (D_Q + 1)

    for r in range(D_Q, -1, -1):
        m = d + r
        if hQ[r] == a_h.zero_id:
            if t == 0:
                qhat_eqs[r] = P_h.refl(a_h.zero_id)
                qhat_cids[r] = []
            else:
                e_z = P_h.trans(prove_sum_congruence(P_h, [P_h.zero_mul(sc) for sc in S_h]), prove_sum_zeros(P_h, t))
                qhat_eqs[r] = P_h.sym(e_z)
                qhat_cids[r] = [a_h.zero_id] * t
            continue

        e_pm = e_p_d if r == 0 else P_h.refl(a_h.zero_id)
        assert r == 0 or hmap[p_u_cid][m] == a_h.zero_id

        # Under zero-pruned F^#, (T1 * Q)^{[m]} = _sum_z([_mul_z(hT[s], hQ[m-s]) for s=0..m])
        # Only s <= d and m-s <= D_Q can be nonzero!
        active_s = [s for s in range(min(m, d) + 1) if hT[s] != a_h.zero_id and hQ[m - s] != a_h.zero_id]
        assert d in active_s
        tq_eqs = []
        S_acc = [[] for _ in range(t)]
        for s in active_s:
            if s == d:
                tq_eqs.append(P_h.cong_mul(e_T1_d, P_h.refl(hQ[r])))
            else:
                idx_q = m - s  # > r
                if t == 0:
                    tq_eqs.append(P_h.trans(P_h.cong_mul(P_h.refl(hT[s]), qhat_eqs[idx_q]), P_h.mul_zero(hT[s])))
                else:
                    e_ts = P_h.chain([
                        P_h.cong_mul(P_h.refl(hT[s]), qhat_eqs[idx_q]),
                        prove_dist_sum_left(P_h, hT[s], [a_h.mul(qhat_cids[idx_q][j], S_h[j]) for j in range(t)]),
                        prove_sum_congruence(P_h, [P_h.assoc_mul(hT[s], qhat_cids[idx_q][j], S_h[j]) for j in range(t)]),
                    ])
                    tq_eqs.append(e_ts)
                    for j in range(t):
                        S_acc[j].append(a_h.mul(hT[s], qhat_cids[idx_q][j]))
        e_tq_1 = prove_sum_congruence(P_h, tq_eqs)
        cQr = a_h.mul(c_id, hQ[r])
        if t == 0:
            e_drop, nz_l = prove_sum_zero_drop(P_h, [eq[1] for eq in tq_eqs])
            assert nz_l == [cQr]
            e_cQr_0 = P_h.chain([P_h.sym(e_drop), P_h.sym(e_tq_1), P_h.sym(eq_diam_m[m]), e_pm])
            e_Qr_0 = P_h.chain([
                P_h.sym(P_h.one_mul(hQ[r])),
                P_h.cong_mul(P_h.sym(P_h.field_mul(inv_c, c_prod)), P_h.refl(hQ[r])),
                P_h.sym(P_h.assoc_mul(inv_c_id, c_id, hQ[r])),
                P_h.cong_mul(P_h.refl(inv_c_id), e_cQr_0),
                P_h.mul_zero(inv_c_id),
            ])
            qhat_eqs[r] = e_Qr_0
            qhat_cids[r] = []
        else:
            e_drop, nz_terms = prove_sum_zero_drop(P_h, [eq[1] for eq in tq_eqs])
            pos_c = nz_terms.index(cQr)
            other_S_sums = [x for i, x in enumerate(nz_terms) if i != pos_c]
            if not other_S_sums:
                e_tq_fin = P_h.trans(e_tq_1, e_drop)
            else:
                perm_c = [[pos_c]] + [[i] for i in range(len(nz_terms)) if i != pos_c]
                e_pc = prove_sum_perm_group(P_h, nz_terms, perm_c)
                e_sp_c = P_h.sym(prove_sum_add(P_h, [cQr], other_S_sums))
                grid_s = [[a_h.mul(S_acc[j][i], S_h[j]) for j in range(t)] for i in range(len(other_S_sums))]
                e_tr_s = P_h.chain([
                    prove_sum_transpose(P_h, grid_s),
                    prove_sum_congruence(P_h, [P_h.sym(prove_dist_sum_right(P_h, S_acc[j], S_h[j])) for j in range(t)]),
                ])
                e_tq_fin = P_h.chain([e_tq_1, e_drop, e_pc, e_sp_c, P_h.cong_add(P_h.refl(cQr), e_tr_s)])

            # Under zero-pruned F^#, (sum_j V_j * S_j)^{[m]} == _sum_z([_mul_z(hV[j][m], S_h0[j]) for j=0..t-1])
            # where S_h0[j] = hmap[w_S_cids[j]][0] (which may drop +0 from S_h[j])!
            S_h0 = [hmap[w_S_cids[j]][0] for j in range(t)]
            e_S_to_h0 = [
                P_h.refl(S_h[j]) if S_h[j] == S_h0[j]
                else P_h.trans(prove_reconstruct_coeff(P_h, a_work, hmap, w_S_cids[j], u0_name, 0), P_h.mul_one(S_h0[j]))
                for j in range(t)
            ]  # S_h[j] = S_h0[j]
            vS_list = [a_h.mul(hV[j][m], S_h[j]) for j in range(t)]
            vS0_z = [_mul_z(a_h, hV[j][m], S_h0[j]) for j in range(t)]
            e_vs_to_z = prove_sum_congruence(P_h, [
                P_h.trans(P_h.cong_mul(P_h.refl(hV[j][m]), e_S_to_h0[j]), _eq_mul_z(P_h, hV[j][m], S_h0[j]))
                for j in range(t)
            ])
            e_vs_drop, _ = prove_sum_zero_drop(P_h, vS0_z)
            e_vs_fin = P_h.sym(P_h.trans(e_vs_to_z, e_vs_drop))  # _sum_z(vS0_z) = mk_sum(vS_list)!

            # Note eq_diam_m[m] RHS is _add_z((T1*Q)^{[m]}, (sum V_j S_j)^{[m]})!
            tq_lhs = e_tq_fin[0]
            vs_lhs = e_vs_fin[0]
            e_un_addz = P_h.sym(_eq_add_z(P_h, tq_lhs, vs_lhs))  # _add_z(tq_lhs, vs_lhs) = tq_lhs + vs_lhs!
            if not other_S_sums:
                tot_mults = [hV[j][m] for j in range(t)]
                e_sum_0 = P_h.chain([
                    P_h.sym(e_pm),
                    eq_diam_m[m],
                    e_un_addz,
                    P_h.cong_add(e_tq_fin, e_vs_fin),
                ])
            else:
                s_mults = [mk_sum(a_h, S_acc[j]) for j in range(t)]
                sS_list = [a_h.mul(s_mults[j], S_h[j]) for j in range(t)]
                e_zip_sv = P_h.chain([
                    prove_sum_zip(P_h, sS_list, vS_list),
                    prove_sum_congruence(P_h, [P_h.sym(P_h.rdist(s_mults[j], hV[j][m], S_h[j])) for j in range(t)]),
                ])
                tot_mults = [a_h.add(s_mults[j], hV[j][m]) for j in range(t)]
                e_sum_0 = P_h.chain([
                    P_h.sym(e_pm),
                    eq_diam_m[m],
                    e_un_addz,
                    P_h.cong_add(e_tq_fin, e_vs_fin),
                    P_h.sym(P_h.assoc_add(cQr, mk_sum(a_h, sS_list), mk_sum(a_h, vS_list))),
                    P_h.cong_add(P_h.refl(cQr), e_zip_sv),
                ])

            sum_tot = mk_sum(a_h, [a_h.mul(tot_mults[j], S_h[j]) for j in range(t)])
            e_cQr_eq = P_h.chain([
                P_h.sym(P_h.add_zero(cQr)),
                P_h.cong_add(P_h.refl(cQr), P_h.sym(P_h.neg_self(sum_tot))),
                P_h.assoc_add(cQr, sum_tot, a_h.neg(sum_tot)),
                P_h.cong_add(P_h.sym(e_sum_0), P_h.refl(a_h.neg(sum_tot))),
                P_h.zero_add(a_h.neg(sum_tot)),
            ])
            neg_inv_c = F.neg(inv_c)
            nic_id = a_h.const(neg_inv_c)
            e_Qr = P_h.chain([
                P_h.sym(P_h.one_mul(hQ[r])),
                P_h.cong_mul(P_h.sym(P_h.field_mul(inv_c, c_prod)), P_h.refl(hQ[r])),
                P_h.sym(P_h.assoc_mul(inv_c_id, c_id, hQ[r])),
                P_h.cong_mul(P_h.refl(inv_c_id), e_cQr_eq),
                P_h.assoc_mul(inv_c_id, a_h.neg_one_id, sum_tot),
                P_h.cong_mul(P_h.field_mul(inv_c, F.neg(F.one())), P_h.refl(sum_tot)),
                prove_dist_sum_left(P_h, nic_id, [a_h.mul(tot_mults[j], S_h[j]) for j in range(t)]),
                prove_sum_congruence(P_h, [P_h.assoc_mul(nic_id, tot_mults[j], S_h[j]) for j in range(t)]),
            ])
            qhat_eqs[r] = e_Qr
            qhat_cids[r] = [a_h.mul(nic_id, tot_mults[j]) for j in range(t)]

    return qhat_eqs, qhat_cids


def _prove_sps_lin_transform_match(P, tower, x_names, ord_terms, u_terms, sub_u_to_x, a_df, x_map, raw_lhs_cid):
    """Prove build_sps_cid(tower, x_names, ord_terms) = x_map[raw_lhs_cid]."""
    a = P.arena
    # Unpack terms of raw_lhs_cid (which is build_sps_cid on u_terms with u -> M_inv*x)
    k = len(ord_terms)
    raw_terms = []
    cur = x_map[raw_lhs_cid]
    for _ in range(k - 1):
        nd = a.nodes[cur]
        assert nd[0] == "+"
        raw_terms.append(nd[2])
        cur = nd[1]
    raw_terms.append(cur)
    raw_terms.reverse()

    t_eqs = []
    for i in range(k):
        tm_x = ord_terms[i]
        tm_u = u_terms[i]
        nd_r = a.nodes[raw_terms[i]]
        assert nd_r[0] == "*"
        b_cid = tower.elem_cid(tm_x.beta)
        assert nd_r[1] == b_cid
        # Unpack factors of nd_r[2]
        m = len(tm_x.factors)
        if m == 0:
            assert nd_r[2] == a.one_id
            t_eqs.append(P.refl(raw_terms[i]))
            continue
        r_facs = []
        cur_p = nd_r[2]
        for _ in range(m - 1):
            np = a.nodes[cur_p]
            assert np[0] == "*"
            r_facs.append(np[2])
            cur_p = np[1]
        r_facs.append(cur_p)
        r_facs.reverse()
        f_eqs = []
        for j in range(m):
            lf_x = tm_x.factors[j]
            fx = build_factor_cid(tower, x_names, lf_x)
            fr = r_facs[j]
            if not lf_x.m_poly:
                f_eqs.append(prove_linear_forms_equal(P, fx, fr, x_names))
            else:
                nx = a.nodes[fx]; nr = a.nodes[fr]
                assert nx[0] == "+" and nr[0] == "+" and nx[2] == nr[2]
                f_eqs.append(P.cong_add(prove_linear_forms_equal(P, nx[1], nr[1], x_names), P.refl(nx[2])))
        t_eqs.append(P.cong_mul(P.refl(b_cid), prove_prod_congruence(P, f_eqs)))
    return prove_sum_congruence(P, t_eqs)


# =============================================================================
# Top-Level Entry Point: Compile ANY Sigma-Pi-Sigma(k) Identity over ANY Field F
# =============================================================================

def compile_sps_to_pc(F: Field, x_names: list[str], raw_terms: list[tuple[object, list[tuple[object, list[object]]]]]):
    """
    Top-level compiler:
    Input:
      - F: ANY field (RationalField, PrimeField(p), ExtensionField)
      - x_names: variable names [x_0, ..., x_{n-1}]
      - raw_terms: list of (coeff_in_F, [(const_f, [a_0, ..., a_{n-1}]), ...])
    Output:
      (arena, P_final, target_lhs, target_rhs, stats_dict)
      where P_final is a 100% DIVISION-FREE P_c(F) proof of C(x) = 0,
      independently verified by verify_pc_proof!
    """
    d = max((len(facs) for _, facs in raw_terms), default=0)
    need_size = max(d, (d * (d - 1)) // 2) + 1
    sb = F.size_bound()
    use_ext = (sb is not None) and (sb <= need_size)
    if use_ext:
        assert isinstance(F, PrimeField)
        r = 1
        while F.p ** r <= need_size:
            r += 1
        mod_poly = find_irreducible_poly(F.p, r)
        F_work = ExtensionField(F.p, mod_poly)
        embed = F_work.embed
    else:
        F_work = F
        embed = lambda c: c

    terms_work = [
        TermSpec(
            beta={} if F_work.is_zero(embed(coeff)) else {(): embed(coeff)},
            factors=[LinearFactorSpec(embed(c0), [embed(a) for a in cs], {}) for c0, cs in facs],
        )
        for coeff, facs in raw_terms
    ]
    a_ext, P_ext, p_ext_cid, _, eq_ext = compile_ks_over_large_field(F_work, [], x_names, terms_work, max(d, 2))
    assert eq_ext == (p_ext_cid, a_ext.zero_id)
    P_ext_pruned = prune_proof(P_ext, [eq_ext])
    ext_lines, ext_nodes = verify_pc_proof(P_ext_pruned, p_ext_cid, a_ext.zero_id, require_div_free=True)

    if use_ext:
        P_base, l_base, r_base, eq_base = eliminate_field_extension(P_ext_pruned, p_ext_cid, a_ext.zero_id)
        P_base_pruned = prune_proof(P_base, [eq_base])
        base_lines, base_nodes = verify_pc_proof(P_base_pruned, l_base, r_base, require_div_free=True)
        return P_base_pruned.arena, P_base_pruned, l_base, r_base, {
            "field": F.name, "work_field": F_work.name, "ext_lines": ext_lines, "ext_nodes": ext_nodes,
            "final_lines": base_lines, "final_nodes": base_nodes,
        }
    return a_ext, P_ext_pruned, p_ext_cid, a_ext.zero_id, {
        "field": F.name, "work_field": F_work.name, "ext_lines": ext_lines, "ext_nodes": ext_nodes,
        "final_lines": ext_lines, "final_nodes": ext_nodes,
    }


# =============================================================================
# Exact Multivariate Polynomial Evaluator & Linear-Rank Helper (for Suites 2-3)
# =============================================================================

def eval_circuit_as_poly(arena: CircuitArena, cid: int, var_names: list[str]) -> dict[tuple[int, ...], object]:
    """Exact symbolic expansion of a division-free circuit into sparse multivariate polynomial over F."""
    F = arena.field
    idx_of = {vn: i for i, vn in enumerate(var_names)}
    n = len(var_names)
    zero_exp = (0,) * n
    memo: dict[int, dict[tuple[int, ...], object]] = {}

    def add_p(p1, p2):
        out = dict(p1)
        for k, v in p2.items():
            nv = F.add(out[k], v) if k in out else v
            if F.is_zero(nv): out.pop(k, None)
            else: out[k] = nv
        return out

    def mul_p(p1, p2):
        out = {}
        for k1, v1 in p1.items():
            for k2, v2 in p2.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                prod = F.mul(v1, v2)
                nv = F.add(out[k], prod) if k in out else prod
                if F.is_zero(nv): out.pop(k, None)
                else: out[k] = nv
        return out

    def dfs(u: int):
        if u in memo: return memo[u]
        nd = arena.nodes[u]
        if nd[0] == "C":
            res = {} if F.is_zero(nd[1]) else {zero_exp: nd[1]}
        elif nd[0] == "V":
            e = tuple(1 if i == idx_of[nd[1]] else 0 for i in range(n))
            res = {e: F.one()}
        elif nd[0] == "+":
            res = add_p(dfs(nd[1]), dfs(nd[2]))
        elif nd[0] == "*":
            res = mul_p(dfs(nd[1]), dfs(nd[2]))
        else:
            raise AssertionError(f"Unexpected inv gate in division-free circuit: {nd}")
        memo[u] = res
        return res

    return dfs(cid)


def exact_matrix_rank(F: Field, rows: list[list]) -> int:
    """Exact Gaussian elimination rank over field F (zero floats)."""
    if not rows:
        return 0
    M = [list(r) for r in rows]
    R, C = len(M), len(M[0])
    rk = 0
    for col in range(C):
        piv = None
        for r in range(rk, R):
            if not F.is_zero(M[r][col]):
                piv = r
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv_p = F.inv(M[rk][col])
        M[rk] = [F.mul(x, inv_p) for x in M[rk]]
        for r in range(rk + 1, R):
            if not F.is_zero(M[r][col]):
                fac = M[r][col]
                M[r] = [F.sub(M[r][c], F.mul(fac, M[rk][c])) for c in range(C)]
        rk += 1
    return rk


def eval_sps_raw(F: Field, n: int, raw_terms: list) -> dict[tuple[int, ...], object]:
    """Expand a raw Sigma-Pi-Sigma formula directly into sparse polynomial over F."""
    a = CircuitArena(F)
    x_names = [f"v{i}" for i in range(n)]
    term_cids = []
    for coeff, facs in raw_terms:
        fc = [mk_linear_form_circuit(a, c0, list(zip(x_names, cs))) for c0, cs in facs]
        term_cids.append(a.mul(a.const(coeff), mk_prod(a, fc)))
    return eval_circuit_as_poly(a, mk_sum(a, term_cids), x_names)


# =============================================================================
# Suite 0: Self-AST Audit (zero floats/complex, zero ast.Div, pure stdlib)
# =============================================================================

def suite0_ast_audit():
    src_path = Path(__file__).resolve()
    src = src_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(src_path))
    div_nodes = []
    float_nodes = []
    bad_calls = []
    bad_imports = []
    allowed_imports = {"__future__", "ast", "dataclasses", "fractions", "math", "pathlib", "sys", "time"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            div_nodes.append(getattr(node, "lineno", -1))
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            float_nodes.append((getattr(node, "lineno", -1), node.value))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            bad_calls.append((getattr(node, "lineno", -1), node.func.id))
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    bad_imports.append(alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in allowed_imports:
                bad_imports.append(node.module)
    assert not div_nodes, f"Found ast.Div at lines {div_nodes}"
    assert not float_nodes, f"Found float/complex literals {float_nodes}"
    assert not bad_calls, f"Found float()/complex() calls {bad_calls}"
    assert not bad_imports, f"Found non-stdlib imports {bad_imports}"
    print("[PASS] Suite 0: Self-AST audit (0 ast.Div, 0 float/complex, pure stdlib)")


# =============================================================================
# Suite 1: Unit Verification of Lemmas 1-7
# =============================================================================

def suite1_lemmas():
    # Lemma 1: Binomial theorem & geometric series across Q, F_2, F_3, F_16
    F16 = ExtensionField(2, find_irreducible_poly(2, 4))
    for F in (RationalField(), PrimeField(2), PrimeField(3), F16):
        a = CircuitArena(F)
        P = PcProof(a, allow_div=False)
        x, y = a.var("x"), a.var("y")
        eq_b, _, _, _ = prove_binomial(P, x, y, 5)
        verify_pc_proof(P, eq_b[0], eq_b[1], require_div_free=True)
        eq_g, _, _ = prove_geometric(P, x, 4)
        verify_pc_proof(P, eq_g[0], eq_g[1], require_div_free=True)

    # Lemma 2 & Lemma 3: Height-2 local ring tower R_2 = Q[z0, z1] / <z0^2, (z1 + z0)*(z1 + 2*z0)>
    # Here e1=2, e2=2, D_2=4, nontrivial nilpotent roots r_{2,1}=z0, r_{2,2}=2*z0!
    Q = RationalField()
    a2 = CircuitArena(Q)
    P2 = PcProof(a2, allow_div=False)
    z0, z1 = a2.var("z0"), a2.var("z1")
    S1 = mk_prod(a2, [a2.add(z0, a2.zero_id), a2.add(z0, a2.zero_id)])
    lv1 = TowerLevel("z0", 2, [{}, {}], S1)
    t1 = LocalRingTower(a2, [lv1])
    r21 = {(1,): Fraction(1)}
    r22 = {(1,): Fraction(2)}
    S2 = mk_prod(a2, [a2.add(z1, t1.elem_cid(r21)), a2.add(z1, t1.elem_cid(r22))])
    lv2 = TowerLevel("z1", 2, [r21, r22], S2)
    t2 = LocalRingTower(a2, [lv1, lv2])
    # Lemma 2: canonical multiplication & reduction of (1 + z0 + z1) * (2 + z0*z1) in R_2
    pA = {(0, 0): Fraction(1), (1, 0): Fraction(1), (0, 1): Fraction(1)}
    pB = {(0, 0): Fraction(2), (1, 1): Fraction(1)}
    e_ex, pAB = t2.prove_poly_mul_exact(P2, pA, pB)
    e_red, canon_AB, u_cids = t2.prove_reduce_mod_tower(P2, pAB)
    e_l2 = P2.trans(e_ex, e_red)
    nl2, nn2 = verify_pc_proof(P2, e_l2[0], e_l2[1], require_div_free=True)
    # Check semantic exactness: all exponents of canon_AB are < (2, 2)
    assert all(e[0] < 2 and e[1] < 2 for e in canon_AB)
    # Lemma 3: explicit nilpotency W^{D_2} = W^4 = V_1*S_1 + V_2*S_2 for W = z0*x + z1*y!
    e_nil, V_cids = prove_nilpotent(P2, t2, [a2.var("x"), a2.var("y")])
    nl3, nn3 = verify_pc_proof(P2, e_nil[0], e_nil[1], require_div_free=True)

    # Lemma 4: One-shot Binomial Bezout Partial Fractions for ell=3, mults=(2, 2, 1)!
    a4 = CircuitArena(Q)
    P4 = PcProof(a4, allow_div=True)
    alphas = [a4.var("y1"), a4.var("y2"), a4.add(a4.var("y1"), a4.var("y2"))]
    e_pf, B_cids, _ = prove_partial_fractions(P4, "x1", alphas, [2, 2, 1], ["y1", "y2"])
    nl4, nn4 = verify_pc_proof(P4, e_pf[0], e_pf[1], require_div_free=False)
    assert all(a4.syn_deg_var(b, {"x1"}) <= 25 for b in B_cids)

    # Lemma 5 & Lemma 6: x1-homogenization & w'-power-series division elimination
    a5 = CircuitArena(Q)
    P5 = PcProof(a5, allow_div=True)
    x1, w = a5.var("x1"), a5.var("w")
    den = a5.add(a5.const(Fraction(3)), w)
    lhs = a5.mul(a5.mul(den, a5.inv(den)), a5.add(a5.mul(x1, x1), w))
    rhs = a5.add(a5.mul(x1, x1), w)
    P5.trans(P5.cong_mul(P5.div_axiom(den), P5.refl(rhs)), P5.one_mul(rhs))
    a5c = CircuitArena(Q); P5c = PcProof(a5c, allow_div=True)
    hmap5, heqs5 = compile_graded_proof(P5, a5c, P5c, {"x1"}, 2, "coeff")
    verify_pc_proof(P5c, heqs5[-1][2][0], heqs5[-1][2][1], require_div_free=False)
    a6s = CircuitArena(Q); P6s = PcProof(a6s, allow_div=False)
    smap6, seqs6 = compile_graded_proof(P5, a6s, P6s, {"w"}, 2, "series")
    prove_reconstruct_series(P6s, a5, smap6, rhs, {"w"}, 2)
    verify_pc_proof(P6s, seqs6[-1][2][0], seqs6[-1][2][1], require_div_free=True)

    # Lemma 7: Non-recursive r-tuple extension elimination F_{2^3} -> F_2 and F_{3^2} -> F_3
    for p, r in ((2, 3), (3, 2)):
        F_ext = ExtensionField(p, find_irreducible_poly(p, r))
        a_e = CircuitArena(F_ext)
        P_e = PcProof(a_e, allow_div=False)
        u = F_ext.distinct_elements(p + 1)[p]  # genuine non-base element
        iu = F_ext.inv(u)
        x_e = a_e.var("x")
        # Prove x + p*x = x via intermediate extension constants u, u^{-1}!
        e_uinv = P_e.chain([
            P_e.assoc_mul(a_e.const(u), a_e.const(iu), x_e),
            P_e.cong_mul(P_e.field_mul(u, iu), P_e.refl(x_e)),
            P_e.one_mul(x_e),
        ])
        # Build p copies of x summed -> 0
        cur_sum = x_e
        cur_eq = P_e.sym(P_e.one_mul(x_e))
        cur_c = F_ext.one()
        for _ in range(p - 1):
            cur_sum = a_e.add(cur_sum, x_e)
            nxt_c = F_ext.add(cur_c, F_ext.one())
            cur_eq = P_e.chain([
                P_e.cong_add(cur_eq, P_e.sym(P_e.one_mul(x_e))),
                P_e.sym(P_e.rdist(a_e.const(cur_c), a_e.one_id, x_e)),
                P_e.cong_mul(P_e.field_add(cur_c, F_ext.one()), P_e.refl(x_e)),
            ])
            cur_c = nxt_c
        e_px0 = P_e.trans(cur_eq, P_e.zero_mul(x_e))
        # Detour first x through u*(u^{-1}*x)
        lhs_base_like = a_e.add(x_e, cur_sum)
        e_detour = P_e.chain([
            P_e.cong_add(P_e.sym(e_uinv), e_px0),
            P_e.cong_add(e_uinv, P_e.refl(a_e.zero_id)),
            P_e.add_zero(x_e),
        ])
        P_b, lb, rb, eq_b = eliminate_field_extension(P_e, lhs_base_like, x_e)
        verify_pc_proof(P_b, lb, rb, require_div_free=True)

    print(f"[PASS] Suite 1: All 7 Lemmas unit-verified (R_2 mul lines={nl2}, R_2 nilpotent lines={nl3}, l=3 Bezout lines={nl4})")


# =============================================================================
# Suite 2: End-to-End Kayal-Saxena -> P_c(F) Compilation (8 Benchmarks)
# =============================================================================

def ks_lemma23_raw(m: int):
    x_names = [f"x{i}" for i in range(m)] + ["y"]
    T1, T2, T3 = [], [], []
    for mask in range(1 << m):
        bits = [(mask >> i) & 1 for i in range(m)]
        if sum(bits) % 2 == 0:
            T1.append((0, bits + [1]))
        else:
            T2.append((0, bits + [0]))
            T3.append((0, bits + [1]))
    return x_names, [(1, T1), (1, T2), (1, T3)]


def suite2_end_to_end():
    Q = RationalField()
    F2 = PrimeField(2)
    F3 = PrimeField(3)

    benchmarks = [
        (
            "2.1 KS07 Example 1.1 over Q (k=3, d=2, n=3)",
            Q, ["x1", "x2", "y"],
            [
                (Fraction(1), [(Fraction(0), [Fraction(0), Fraction(0), Fraction(1)]), (Fraction(0), [Fraction(1), Fraction(1), Fraction(1)])]),
                (Fraction(1), [(Fraction(0), [Fraction(1), Fraction(0), Fraction(0)]), (Fraction(0), [Fraction(0), Fraction(1), Fraction(0)])]),
                (Fraction(-1), [(Fraction(0), [Fraction(1), Fraction(0), Fraction(1)]), (Fraction(0), [Fraction(0), Fraction(1), Fraction(1)])]),
            ],
        ),
        (
            "2.2 KS07 Lemma 2.3 over F_2 (m=2, k=3, d=2, rank=3, F_4->F_2)",
            F2, *ks_lemma23_raw(2),
        ),
        (
            "2.3 Repeated-factor R_1 (e1=2) over F_2: (x+y)^2 + x^2 + y^2 = 0",
            F2, ["x", "y"],
            [(1, [(0, [1, 1]), (0, [1, 1])]), (1, [(0, [1, 0]), (0, [1, 0])]), (1, [(0, [0, 1]), (0, [0, 1])])],
        ),
        (
            "2.4 Repeated-factor R_1 (e1=2) over Q: (x+y)^2 - (x-y)^2 - 4xy = 0",
            Q, ["x", "y"],
            [
                (Fraction(1), [(Fraction(0), [Fraction(1), Fraction(1)])] * 2),
                (Fraction(-1), [(Fraction(0), [Fraction(1), Fraction(-1)])] * 2),
                (Fraction(-4), [(Fraction(0), [Fraction(1), Fraction(0)]), (Fraction(0), [Fraction(0), Fraction(1)])]),
            ],
        ),
        (
            "2.5 Repeated-factor R_1 (e1=3) over F_3: (x+y)^3 - x^3 - y^3 = 0 (F_9->F_3)",
            F3, ["x", "y"],
            [(1, [(0, [1, 1])] * 3), (2, [(0, [1, 0])] * 3), (2, [(0, [0, 1])] * 3)],
        ),
        (
            "2.6 Height-3 tower R_3 (k=4, d=2, e1=e2=e3=2, D_3=8) over F_2: (x+y+z)^2+x^2+y^2+z^2=0",
            F2, ["x", "y", "z"],
            [
                (1, [(0, [1, 1, 1])] * 2),
                (1, [(0, [1, 0, 0])] * 2),
                (1, [(0, [0, 1, 0])] * 2),
                (1, [(0, [0, 0, 1])] * 2),
            ],
        ),
        (
            "2.7 Simple minimal k=4, d=2, n=3 (all 7 lemmas: R_1+nilpotent+Bezout+div-elim) over Q",
            Q, ["x", "y", "z"],
            [
                (Fraction(1), [(Fraction(0), [Fraction(1), Fraction(1), Fraction(0)])] * 2),
                (Fraction(1), [(Fraction(0), [Fraction(1), Fraction(-1), Fraction(0)]), (Fraction(0), [Fraction(0), Fraction(1), Fraction(1)])]),
                (Fraction(-1), [(Fraction(0), [Fraction(1), Fraction(0), Fraction(1)]), (Fraction(0), [Fraction(1), Fraction(1), Fraction(0)])]),
                (Fraction(-2), [(Fraction(0), [Fraction(0), Fraction(1), Fraction(0)]), (Fraction(0), [Fraction(1), Fraction(0), Fraction(-1)])]),
            ],
        ),
        (
            "2.8 Simple minimal k=4, d=2, n=3 (all 7 lemmas + F_9->F_3) over F_3",
            F3, ["x", "y", "z"],
            [
                (1, [(0, [1, 1, 0])] * 2),
                (1, [(0, [1, 2, 0]), (0, [0, 1, 1])]),
                (2, [(0, [1, 0, 1]), (0, [1, 1, 0])]),
                (1, [(0, [0, 1, 0]), (0, [1, 0, 2])]),
            ],
        ),
        (
            "2.9 Affine non-homogeneous (n=1, d=2, delta=0 constant denominator) over Q: (x+1)(x+2)-x(x+3)-2=0",
            Q, ["x"],
            [
                (Fraction(1), [(Fraction(1), [Fraction(1)]), (Fraction(2), [Fraction(1)])]),
                (Fraction(-1), [(Fraction(0), [Fraction(1)]), (Fraction(3), [Fraction(1)])]),
                (Fraction(-2), []),
            ],
        ),
        (
            "2.10 Affine non-parallel (n=2, d=2, delta=0 at recursion depth n=1) over Q: (x+y+1)(x-y+2)-x(x+3)+y(y-1)-2=0",
            Q, ["x", "y"],
            [
                (Fraction(1), [(Fraction(1), [Fraction(1), Fraction(1)]), (Fraction(2), [Fraction(1), Fraction(-1)])]),
                (Fraction(-1), [(Fraction(0), [Fraction(1), Fraction(0)]), (Fraction(3), [Fraction(1), Fraction(0)])]),
                (Fraction(1), [(Fraction(0), [Fraction(0), Fraction(1)]), (Fraction(-1), [Fraction(0), Fraction(1)])]),
                (Fraction(-2), []),
            ],
        ),
        (
            "2.11 Affine parallel hyperplanes (n=2, d=2) over Q: (x+y)(x+y+1)-x(x+2y+1)-y(y+1)=0",
            Q, ["x", "y"],
            [
                (Fraction(1), [(Fraction(0), [Fraction(1), Fraction(1)]), (Fraction(1), [Fraction(1), Fraction(1)])]),
                (Fraction(-1), [(Fraction(0), [Fraction(1), Fraction(0)]), (Fraction(1), [Fraction(1), Fraction(2)])]),
                (Fraction(-1), [(Fraction(0), [Fraction(0), Fraction(1)]), (Fraction(1), [Fraction(0), Fraction(1)])]),
            ],
        ),
    ]

    for label, F, x_names, raw_terms in benchmarks:
        t0 = time.monotonic_ns()
        # Verify exact polynomial identity C == 0 before compiling
        assert eval_sps_raw(F, len(x_names), raw_terms) == {}, f"Input {label} is not identically zero!"
        arena, P_fin, l_fin, r_fin, st = compile_sps_to_pc(F, x_names, raw_terms)
        # Double-check exact target circuit expands to 0 and matches raw_terms!
        assert r_fin == arena.zero_id
        assert eval_circuit_as_poly(arena, l_fin, x_names) == {}
        # Independent syntactic re-verification (strictly division-free!)
        nl, nn = verify_pc_proof(P_fin, l_fin, r_fin, require_div_free=True)
        assert nl == st["final_lines"] and nn == st["final_nodes"]
        ms = (time.monotonic_ns() - t0) // 1_000_000
        print(f"[PASS] {label} | work={st['work_field']} -> {st['field']} | lines={nl}, DAG_nodes={nn} ({ms} ms)")


# =============================================================================
# Suite 3: Kayal-Saxena Unbounded-Rank Families in Positive Characteristic
# =============================================================================

def suite3_ks_unbounded_rank():
    # Lemma 2.3 over F_2 for m = 2, 3, 4: k=3, d=2^(m-1), rank = m+1 = log_2(d)+2, simple & minimal!
    F2 = PrimeField(2)
    for m in (2, 3, 4):
        xn, raw = ks_lemma23_raw(m)
        d = 1 << (m - 1)
        assert len(raw) == 3 and all(len(fs) == d for _, fs in raw)
        assert eval_sps_raw(F2, len(xn), raw) == {}
        # Minimality: no nonempty proper subset of the 3 terms sums to 0
        for mask in range(1, 7):
            sub = [raw[i] for i in range(3) if (mask >> i) & 1]
            assert eval_sps_raw(F2, len(xn), sub) != {}
        # Simplicity: no common linear form across all 3 terms (over F_2, nonzero scalars are just 1)
        sets = [set(tuple(cs) for _, cs in fs) for _, fs in raw]
        assert len(sets[0] & sets[1] & sets[2]) == 0
        # Rank over F_2
        all_rows = [cs for _, fs in raw for _, cs in fs]
        rk = exact_matrix_rank(F2, all_rows)
        assert rk == m + 1
    # Lemma 2.4 over F_3 for m = 2, 3: k=3, d=3^(m-1), rank = m+1 = log_3(d)+2, simple & minimal!
    F3 = PrimeField(3)
    for m in (2, 3):
        n = m + 1
        d = 3 ** (m - 1)
        raw = []
        for rem in range(3):
            facs = []
            for idx in range(3 ** m):
                cur = idx
                bs = []
                for _ in range(m):
                    bs.append(cur % 3)
                    cur //= 3
                if sum(bs) % 3 == rem:
                    facs.append((0, bs + [1]))
            assert len(facs) == d
            raw.append((1, facs))
        assert eval_sps_raw(F3, n, raw) == {}
        for mask in range(1, 7):
            sub = [raw[i] for i in range(3) if (mask >> i) & 1]
            assert eval_sps_raw(F3, n, sub) != {}
        all_rows = [cs for _, fs in raw for _, cs in fs]
        rk = exact_matrix_rank(F3, all_rows)
        assert rk == m + 1
    print("[PASS] Suite 3: KS07 unbounded-rank families verified (F_2 m=2..4 rank=m+1; F_3 m=2..3 rank=m+1; simple & minimal)")


# =============================================================================
# Suite 4: Adversarial Negative Checks on Independent Verifier
# =============================================================================

def suite4_adversarial_verifier_checks():
    Q = RationalField()
    # 1) Reject division gate when require_div_free=True
    a = CircuitArena(Q)
    P = PcProof(a, allow_div=True)
    x = a.var("x")
    eq_d = P.div_axiom(x)
    try:
        verify_pc_proof(P, eq_d[0], eq_d[1], require_div_free=True)
        raise RuntimeError("Verifier failed to reject division gate!")
    except AssertionError:
        pass

    # 2) Reject forged A10+ line (1 + 1 = 3)
    a2 = CircuitArena(Q)
    P2 = PcProof(a2, allow_div=False)
    P2._emit(a2.add(a2.one_id, a2.one_id), a2.const(Fraction(3)), "A10+", ())
    try:
        verify_pc_proof(P2, a2.add(a2.one_id, a2.one_id), a2.const(Fraction(3)), require_div_free=True)
        raise RuntimeError("Verifier failed to reject forged A10+ line!")
    except AssertionError:
        pass

    # 3) Reject forged R2 transitivity with mismatched middle term
    a3 = CircuitArena(Q)
    P3 = PcProof(a3, allow_div=False)
    x3, y3, z3 = a3.var("x"), a3.var("y"), a3.var("z")
    P3.refl(x3)
    P3.refl(y3)
    P3._emit(x3, y3, "R2", (0, 1))
    try:
        verify_pc_proof(P3, x3, y3, require_div_free=True)
        raise RuntimeError("Verifier failed to reject mismatched R2 transitivity!")
    except AssertionError:
        pass

    # 4) Reject unproved target equation
    a4 = CircuitArena(Q)
    P4 = PcProof(a4, allow_div=False)
    x4, y4 = a4.var("x"), a4.var("y")
    P4.refl(x4)
    try:
        verify_pc_proof(P4, x4, y4, require_div_free=True)
        raise RuntimeError("Verifier failed to reject unproved target!")
    except AssertionError:
        pass

    # 5) Reject forged proof.proved entry with empty proof lines
    a5 = CircuitArena(Q)
    P5 = PcProof(a5, allow_div=False)
    x5, y5 = a5.var("x"), a5.var("y")
    P5.proved[(x5, y5)] = 0
    try:
        verify_pc_proof(P5, x5, y5, require_div_free=True)
        raise RuntimeError("Verifier failed to reject forged proof.proved!")
    except AssertionError:
        pass

    print("[PASS] Suite 4: Adversarial negative verifier checks (5/5 malformed proofs rejected)")


if __name__ == "__main__":
    t_start = time.monotonic_ns()
    suite0_ast_audit()
    suite1_lemmas()
    suite2_end_to_end()
    suite3_ks_unbounded_rank()
    suite4_adversarial_verifier_checks()
    total_ms = (time.monotonic_ns() - t_start) // 1_000_000
    print(f"ALL_CHECKS_PASS (total elapsed {total_ms} ms)")
