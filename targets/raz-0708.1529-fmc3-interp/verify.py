#!/usr/bin/env python3
"""Exact, pure-stdlib, zero-float, zero-complex, zero-ast.Div verifier for:
  Theorem 1, Corollary 1, and Corollary 2 (targets/raz-0708.1529-fmc3-interp)
  Refutation of Feasible Monotone Interpolation for depth-3 fMC (and fMC)
  (Raz-Tzameret arXiv:0708.1529v1 / APAL 2008, section 1 L583-586).

Verifies:
  Suite 1: Self-AST audit (pure stdlib, 0 floats, 0 complex, 0 ast.Div '/', 0 negative pow).
  Suite 2: Full independent exact symbolic verification over Q (Encoding A: RT06 xbar-clauses)
           for CLIQUE(2,2,1), CLIQUE(3,2,1), CLIQUE(3,3,1), CLIQUE(3,3,2), CLIQUE(4,2,1).
  Suite 3: Full independent exact symbolic verification over Q (Encoding B: (1-x)-clauses)
           for CLIQUE(2,2,1), CLIQUE(3,2,1), CLIQUE(3,3,2).
  Suite 4: Full independent exact symbolic verification over tight finite fields F_p
           (p = max(n+1, k+2) or next prime) for CLIQUE(2,2,1)/F_5, CLIQUE(3,2,1)/F_5,
           CLIQUE(3,3,1)/F_5 (tight p=5, k-k'=2), CLIQUE(3,3,2)/F_5 (tight p=5),
           and CLIQUE(4,3,2)/F_5 (tight p=5).
  Suite 5: Larger-parameter structural + exact symbolic axiom check + exact deterministic
           multi-point evaluation checks for CLIQUE(4,3,2)/Q, CLIQUE(4,4,2)/F_7, and
           CLIQUE(5,3,2)/F_7 + explicit closed-form polynomial upper bounds from PROOF.md §4.
  Suite 6: Exact integer verification of Alon-Boppana (Theorem 7.2) exponential monotone
           interpolant separation vs Theorem 1 polynomial depth-3 fMC size (Corollaries 1 & 2).
  Suite 7: Adversarial negative tests (depth-4, non-multilinear mul, invalid single-var prod,
           wrong add coefficient, smuggled axiom, non-1 conclusion, satisfiable CLIQUE(3,2,2)).
"""

import ast
import math
import pathlib
import sys
from fractions import Fraction


# ============================================================================
# Exact Field Abstractions (Q via Fraction, F_p via int mod prime p)
# ============================================================================

class QField:
    name = "Q"
    zero = Fraction(0)
    one = Fraction(1)

    @staticmethod
    def norm(x):
        return Fraction(x)

    @staticmethod
    def is_zero(x):
        return x == 0

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def sub(a, b):
        return a - b

    @staticmethod
    def mul(a, b):
        return a * b

    @staticmethod
    def neg(a):
        return -a

    @staticmethod
    def div(a, b):
        assert b != 0
        return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


class FpField:
    def __init__(self, p):
        assert p >= 2 and all(p % d != 0 for d in range(2, math.isqrt(p) + 1))
        self.p = p
        self.name = f"F_{p}"
        self.zero = 0
        self.one = 1

    def norm(self, x):
        return int(x) % self.p

    def is_zero(self, x):
        return (x % self.p) == 0

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def neg(self, a):
        return (-a) % self.p

    def div(self, a, b):
        b = b % self.p
        assert b != 0
        return (a * pow(b, self.p - 2, self.p)) % self.p


# ============================================================================
# Arithmetic Formula AST Helpers (Definition 8.1 of arXiv:0708.1529v1)
# Nodes:
#   ("const", scalar)                    depth 0, size 1
#   ("var", int_var_id)                  depth 0, size 1
#   ("add", tuple[(scalar, node), ...])  depth 1 + max(child), size 1 + sum(child)
#   ("mul", tuple[(scalar, node), ...])  depth 1 + max(child), size 1 + sum(child)
# ============================================================================

def f_const(F, c):
    return ("const", F.norm(c))


def f_var(vid):
    return ("var", vid)


def f_lin(F, const_term, var_coeffs):
    terms = []
    c0 = F.norm(const_term)
    if not F.is_zero(c0):
        terms.append((c0, ("const", F.one)))
    for vid, c in var_coeffs:
        cn = F.norm(c)
        if not F.is_zero(cn):
            terms.append((cn, ("var", vid)))
    if not terms:
        return ("const", F.zero)
    if len(terms) == 1 and terms[0][1][0] == "const":
        return ("const", F.mul(terms[0][0], terms[0][1][1]))
    if len(terms) == 1 and terms[0][0] == F.one:
        return terms[0][1]
    return ("add", tuple(terms))


def f_prod(F, factors, scalar=None):
    sc = F.one if scalar is None else F.norm(scalar)
    if F.is_zero(sc):
        return ("const", F.zero)
    clean = []
    for fac in factors:
        if fac[0] == "const":
            sc = F.mul(sc, fac[1])
            if F.is_zero(sc):
                return ("const", F.zero)
        elif fac[0] == "mul":
            for c, ch in fac[1]:
                sc = F.mul(sc, c)
                clean.append(ch)
            if F.is_zero(sc):
                return ("const", F.zero)
        else:
            clean.append(fac)
    if not clean:
        return ("const", sc)
    if len(clean) == 1:
        if sc == F.one:
            return clean[0]
        if clean[0][0] == "add":
            return ("add", tuple((F.mul(sc, c), ch) for c, ch in clean[0][1]))
        return ("mul", ((sc, clean[0]),))
    edges = [(sc, clean[0])] + [(F.one, ch) for ch in clean[1:]]
    return ("mul", tuple(edges))


def f_sum_prods(F, weighted_prods):
    edges = []
    for w, p in weighted_prods:
        wn = F.norm(w)
        if F.is_zero(wn):
            continue
        if p[0] == "const" and F.is_zero(p[1]):
            continue
        if p[0] == "add":
            for c, ch in p[1]:
                wc = F.mul(wn, c)
                if not F.is_zero(wc):
                    edges.append((wc, ch))
        else:
            edges.append((wn, p))
    if not edges:
        return ("const", F.zero)
    if len(edges) == 1 and edges[0][0] == F.one:
        return edges[0][1]
    return ("add", tuple(edges))


def fast_depth(node):
    kind = node[0]
    if kind == "const" or kind == "var":
        return 0
    best = 0
    for _, ch in node[1]:
        d = fast_depth(ch)
        if d > best:
            best = d
    return best + 1


def lagrange_coeff_weights(F, points):
    """Exact Lagrange extraction weights over F:
    [T^d] P(T) = sum_{u=0}^D weights[d][u] * P(points[u]) for all deg(P) <= D.
    """
    D = len(points) - 1
    weights = [[F.zero] * (D + 1) for _ in range(D + 1)]
    for u in range(D + 1):
        poly = [F.one]
        denom = F.one
        for v in range(D + 1):
            if v == u:
                continue
            denom = F.mul(denom, F.sub(points[u], points[v]))
            new_poly = [F.zero] * (len(poly) + 1)
            for idx, coeff in enumerate(poly):
                new_poly[idx] = F.sub(new_poly[idx], F.mul(coeff, points[v]))
                new_poly[idx + 1] = F.add(new_poly[idx + 1], coeff)
            poly = new_poly
        for d in range(D + 1):
            weights[d][u] = F.div(poly[d], denom)
    return weights


def make_var_registry(n, k, kp):
    """Canonical ordering of all variables and formal barred variables of CLIQUE(n, k, k')."""
    names = []
    for i in range(n):
        for j in range(i + 1, n):
            names.append(f"p_{i}_{j}")
            names.append(f"b_p_{i}_{j}")
    for l in range(k):
        for i in range(n):
            names.append(f"q_{l}_{i}")
            names.append(f"b_q_{l}_{i}")
    for t in range(kp):
        for i in range(n):
            names.append(f"r_{t}_{i}")
            names.append(f"b_r_{t}_{i}")
    v2id = {name: idx for idx, name in enumerate(names)}
    return names, v2id


# ============================================================================
# Explicit Polynomial-Size Depth-3 fMC Refutation Generator for CLIQUE(n, k, k')
# Supports BOTH Encoding A ("bar", RT06 Def 2.5) and Encoding B ("one_minus", 0708.1529 Def 8.5),
# and ANY field F with |F| >= max(n + 1, k + 2) (including Q and F_p).
# ============================================================================

class ProofBuilder:
    def __init__(self, F, n, k, kp, encoding="bar"):
        assert encoding in ("bar", "one_minus")
        self.F = F
        self.n = n
        self.k = k
        self.kp = kp
        self.encoding = encoding
        self.names, self.v2id = make_var_registry(n, k, kp)
        self.lines = []
        self.line_depths = []
        self.axioms = {}
        self._init_axioms()

    def vid(self, name):
        return self.v2id[name]

    def emit(self, formula, rule):
        idx = len(self.lines)
        self.lines.append((formula, rule))
        self.line_depths.append(fast_depth(formula))
        return idx

    def _add_axiom(self, key, formula, desc):
        idx = self.emit(formula, ("axiom", desc))
        self.axioms[key] = idx
        return idx

    def _init_axioms(self):
        F, n, k, kp = self.F, self.n, self.k, self.kp
        base_vars = []
        for i in range(n):
            for j in range(i + 1, n):
                base_vars.append(f"p_{i}_{j}")
        for l in range(k):
            for i in range(n):
                base_vars.append(f"q_{l}_{i}")
        for t in range(kp):
            for i in range(n):
                base_vars.append(f"r_{t}_{i}")
        for v in base_vars:
            id_v = self.vid(v)
            id_b = self.vid(f"b_{v}")
            self._add_axiom(("bool_sum", v), f_lin(F, -1, [(id_v, 1), (id_b, 1)]), f"bool_sum:{v}")
            self._add_axiom(("bool_prod", v), f_prod(F, [f_var(id_v), f_var(id_b)]), f"bool_prod:{v}")

        # (i) Clique vertex existence
        for l in range(k):
            if self.encoding == "bar":
                facs = [f_var(self.vid(f"b_q_{l}_{i}")) for i in range(n)]
            else:
                facs = [f_lin(F, 1, [(self.vid(f"q_{l}_{i}"), -1)]) for i in range(n)]
            self._add_axiom(("cl_i", l), f_prod(F, facs), f"cl_i:{l}")

        # (ii) Clique functionality: q_{l,i} * q_{l,j} = 0
        for l in range(k):
            for i in range(n):
                for j in range(i + 1, n):
                    self._add_axiom(("cl_ii", l, i, j),
                                    f_prod(F, [f_var(self.vid(f"q_{l}_{i}")), f_var(self.vid(f"q_{l}_{j}"))]),
                                    f"cl_ii:{l}:{i}:{j}")

        # (iii) Clique injectivity: q_{l,i} * q_{lp,i} = 0
        for i in range(n):
            for l in range(k):
                for lp in range(l + 1, k):
                    self._add_axiom(("cl_iii", i, l, lp),
                                    f_prod(F, [f_var(self.vid(f"q_{l}_{i}")), f_var(self.vid(f"q_{lp}_{i}"))]),
                                    f"cl_iii:{i}:{l}:{lp}")

        # (iv) Clique edge requirement
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                a, b = (i, j) if i < j else (j, i)
                for l in range(k):
                    for lp in range(k):
                        if l == lp:
                            continue
                        if self.encoding == "bar":
                            p_fac = f_var(self.vid(f"b_p_{a}_{b}"))
                        else:
                            p_fac = f_lin(F, 1, [(self.vid(f"p_{a}_{b}"), -1)])
                        self._add_axiom(("cl_iv", l, i, lp, j),
                                        f_prod(F, [f_var(self.vid(f"q_{l}_{i}")),
                                                   f_var(self.vid(f"q_{lp}_{j}")),
                                                   p_fac]),
                                        f"cl_iv:{l}:{i}:{lp}:{j}")

        # (v) Coloring existence
        for i in range(n):
            if self.encoding == "bar":
                facs = [f_var(self.vid(f"b_r_{t}_{i}")) for t in range(kp)]
            else:
                facs = [f_lin(F, 1, [(self.vid(f"r_{t}_{i}"), -1)]) for t in range(kp)]
            self._add_axiom(("cl_v", i), f_prod(F, facs), f"cl_v:{i}")

        # (vi) Coloring functionality: r_{t,i} * r_{tp,i} = 0
        for i in range(n):
            for t in range(kp):
                for tp in range(t + 1, kp):
                    self._add_axiom(("cl_vi", i, t, tp),
                                    f_prod(F, [f_var(self.vid(f"r_{t}_{i}")), f_var(self.vid(f"r_{tp}_{i}"))]),
                                    f"cl_vi:{i}:{t}:{tp}")

        # (vii) Coloring properness: p_{i,j} * r_{t,i} * r_{t,j} = 0
        for i in range(n):
            for j in range(i + 1, n):
                for t in range(kp):
                    self._add_axiom(("cl_vii", i, j, t),
                                    f_prod(F, [f_var(self.vid(f"p_{i}_{j}")),
                                               f_var(self.vid(f"r_{t}_{i}")),
                                               f_var(self.vid(f"r_{t}_{j}"))]),
                                    f"cl_vii:{i}:{j}:{t}")

    def add(self, idx1, alpha, idx2, beta, formula=None):
        F = self.F
        a = F.norm(alpha)
        b = F.norm(beta)
        if formula is None:
            formula = f_sum_prods(F, [(a, self.lines[idx1][0]), (b, self.lines[idx2][0])])
        return self.emit(formula, ("add", idx1, a, idx2, b))

    def scale(self, idx, alpha, formula=None):
        return self.add(idx, alpha, idx, self.F.zero, formula=formula)

    def prod_var(self, idx, var_name, formula=None):
        F = self.F
        vid = self.vid(var_name) if isinstance(var_name, str) else var_name
        if formula is None:
            f = self.lines[idx][0]
            if f[0] == "add" and self.line_depths[idx] >= 2:
                formula = f_sum_prods(F, [(c, f_prod(F, [f_var(vid), ch])) for c, ch in f[1]])
            else:
                formula = f_prod(F, [f_var(vid), f])
        return self.emit(formula, ("prod", idx, vid))

    def prod_lin(self, idx, const_term, var_coeffs, target_formula=None):
        F = self.F
        f_base = self.lines[idx][0]
        base_d = self.line_depths[idx]
        c0 = F.norm(const_term)
        terms = []
        for v, c in var_coeffs:
            cn = F.norm(c)
            if not F.is_zero(cn):
                vid = self.vid(v) if isinstance(v, str) else v
                terms.append((vid, cn))

        def make_mul_by_lin(lin_const, lin_terms):
            L = f_lin(F, lin_const, lin_terms)
            if f_base[0] == "add" and base_d >= 2:
                return f_sum_prods(F, [(c, f_prod(F, [L, ch])) for c, ch in f_base[1]])
            return f_prod(F, [L, f_base])

        cur_terms = []
        if not F.is_zero(c0):
            cur_idx = self.scale(idx, c0, formula=make_mul_by_lin(c0, []))
        else:
            cur_idx = None

        for vid, c in terms:
            v_idx = self.prod_var(idx, vid)
            cur_terms.append((vid, c))
            if cur_idx is None:
                cur_idx = self.scale(v_idx, c, formula=make_mul_by_lin(c0, cur_terms))
            else:
                cur_idx = self.add(cur_idx, F.one, v_idx, c, formula=make_mul_by_lin(c0, cur_terms))

        if cur_idx is None:
            cur_idx = self.scale(idx, F.zero, formula=f_const(F, F.zero))
        if target_formula is not None:
            cur_idx = self.scale(cur_idx, F.one, formula=target_formula)
        return cur_idx

    def sum_lines(self, weighted_indices, final_formula=None):
        """Balanced binary tree summation: O(M) lines and O(log M) multiplicative size factor."""
        F = self.F
        items = []
        for idx, w in weighted_indices:
            wn = F.norm(w)
            if not F.is_zero(wn):
                items.append((idx, wn))
        if not items:
            return self.scale(0, F.zero, formula=f_const(F, F.zero) if final_formula is None else final_formula)
        if len(items) == 1:
            idx, w = items[0]
            if final_formula is not None:
                return self.scale(idx, w, formula=final_formula)
            return idx if w == F.one else self.scale(idx, w)

        # Level 1: pair adjacent weighted items directly
        cur = []
        i = 0
        m = len(items)
        while i < m:
            if i + 1 < m:
                i1, w1 = items[i]
                i2, w2 = items[i + 1]
                is_root = (m == 2 and final_formula is not None)
                cur.append(self.add(i1, w1, i2, w2, formula=final_formula if is_root else None))
                i += 2
            else:
                i1, w1 = items[i]
                cur.append(i1 if w1 == F.one else self.scale(i1, w1))
                i += 1

        # Higher levels: combine pairs with weights (1, 1)
        while len(cur) > 1:
            nxt = []
            j = 0
            c_len = len(cur)
            while j < c_len:
                if j + 1 < c_len:
                    is_root = (c_len == 2 and final_formula is not None)
                    nxt.append(self.add(cur[j], F.one, cur[j + 1], F.one,
                                        formula=final_formula if is_root else None))
                    j += 2
                else:
                    nxt.append(cur[j])
                    j += 1
            cur = nxt
        return cur[0]


def generate_fmc3_clique_refutation(F, n, k, kp, encoding="bar"):
    """Constructs a complete, explicit, syntactically multilinear depth-3 fMC refutation
    of CLIQUE(n, k, k') over field F using only single-variable Product and Addition rules.
    """
    assert 1 <= kp < k <= n
    if isinstance(F, FpField):
        assert F.p >= max(n + 1, k + 2), f"Field F_{F.p} too small for (n={n}, k={k})"

    P = ProofBuilder(F, n, k, kp, encoding=encoding)

    def Q_vc(i, ell=None):
        if ell is None:
            ell = k
        return [(P.vid(f"q_{l}_{i}"), F.one) for l in range(ell)]

    def Qtilde_lin(m):
        return (F.norm(k), [(P.vid(f"b_q_{l}_{m}"), F.neg(F.one)) for l in range(k)])

    def F_lin_spec(i, ell, rspec, mu, z):
        mu = F.norm(mu)
        z = F.norm(z)
        c0 = F.one
        vc = []
        q_coeff = F.sub(F.mul(mu, z), F.one)
        if not F.is_zero(q_coeff):
            for l in range(ell):
                vc.append((P.vid(f"q_{l}_{i}"), q_coeff))
        r_coeff = F.mul(F.sub(F.one, mu), z)
        if rspec[0] == "const1":
            c0 = F.add(c0, r_coeff)
        else:
            s = rspec[1]
            if not F.is_zero(r_coeff):
                for t in range(s):
                    vc.append((P.vid(f"r_{t}_{i}"), r_coeff))
        return (c0, vc)

    def F_formula(i, ell, rspec, mu, z):
        c0, vc = F_lin_spec(i, ell, rspec, mu, z)
        return f_lin(F, c0, vc)

    z_pts = [F.norm(u) for u in range(n + 1)]
    z_W = lagrange_coeff_weights(F, z_pts)

    mu_pts = [F.norm(v + 1) for v in range(k + 1)]
    mu_W = lagrange_coeff_weights(F, mu_pts)

    def mul_by_F_prod(idx, indices, ell, rspecs, mu, z_u):
        cur = idx
        for i in indices:
            c0, vc = F_lin_spec(i, ell, rspecs[i], mu, z_u)
            cur = P.prod_lin(cur, c0, vc)
        return cur

    def make_zd_formula(prefix_factors, indices, ell, rspecs, mu, d, extra_z_fn=None):
        terms = []
        for u in range(n + 1):
            w = z_W[d][u]
            if extra_z_fn is not None:
                w = F.mul(w, extra_z_fn(z_pts[u]))
            if F.is_zero(w):
                continue
            facs = list(prefix_factors) + [F_formula(i, ell, rspecs[i], mu, z_pts[u]) for i in indices]
            terms.append((w, f_prod(F, facs)))
        return f_sum_prods(F, terms)

    # --- Lemma 2(0a): sum_{i=0}^{n-1} q_{l,i} - 1 = 0 ---
    sum_q_eq = {}
    for l in range(k):
        cur = P.axioms[("cl_i", l)]
        if encoding == "bar":
            for m in range(n):
                diff = P.axioms[("bool_sum", f"q_{l}_{m}")]
                for i in range(m):
                    diff = P.prod_lin(diff, F.one, [(f"q_{l}_{i}", F.neg(F.one))])
                for i in range(m + 1, n):
                    diff = P.prod_var(diff, f"b_q_{l}_{i}")
                new_f = f_prod(F, [f_lin(F, 1, [(P.vid(f"q_{l}_{i}"), -1)]) for i in range(m + 1)] +
                                  [f_var(P.vid(f"b_q_{l}_{i}")) for i in range(m + 1, n)])
                cur = P.add(cur, F.one, diff, F.neg(F.one), formula=new_f)
        pm_sm = P.scale(0, F.zero, formula=f_const(F, F.zero))
        for m in range(1, n):
            step = P.prod_lin(pm_sm, F.one, [(f"q_{l}_{m}", F.neg(F.one))])
            ii_terms = [(step, F.one)] + [(P.axioms[("cl_ii", l, i, m)], F.one) for i in range(m)]
            P_next = f_prod(F, [f_lin(F, 1, [(P.vid(f"q_{l}_{i}"), -1)]) for i in range(m + 1)])
            S_next = f_lin(F, 1, [(P.vid(f"q_{l}_{i}"), -1) for i in range(m + 1)])
            pm_sm = P.sum_lines(ii_terms, final_formula=f_sum_prods(F, [(F.one, P_next), (F.neg(F.one), S_next)]))
        sum_q_eq[l] = P.add(pm_sm, F.one, cur, F.neg(F.one),
                            formula=f_lin(F, -1, [(P.vid(f"q_{l}_{i}"), 1) for i in range(n)]))

    # --- Lemma 2(0b): sum_{t=0}^{kp-1} r_{t,i} - 1 = 0 ---
    sum_r_eq = {}
    for i in range(n):
        cur = P.axioms[("cl_v", i)]
        if encoding == "bar":
            for m in range(kp):
                diff = P.axioms[("bool_sum", f"r_{m}_{i}")]
                for t in range(m):
                    diff = P.prod_lin(diff, F.one, [(f"r_{t}_{i}", F.neg(F.one))])
                for t in range(m + 1, kp):
                    diff = P.prod_var(diff, f"b_r_{t}_{i}")
                new_f = f_prod(F, [f_lin(F, 1, [(P.vid(f"r_{t}_{i}"), -1)]) for t in range(m + 1)] +
                                  [f_var(P.vid(f"b_r_{t}_{i}")) for t in range(m + 1, kp)])
                cur = P.add(cur, F.one, diff, F.neg(F.one), formula=new_f)
        pm_sm = P.scale(0, F.zero, formula=f_const(F, F.zero))
        for m in range(1, kp):
            step = P.prod_lin(pm_sm, F.one, [(f"r_{m}_{i}", F.neg(F.one))])
            vi_terms = [(step, F.one)] + [(P.axioms[("cl_vi", i, t, m)], F.one) for t in range(m)]
            P_next = f_prod(F, [f_lin(F, 1, [(P.vid(f"r_{t}_{i}"), -1)]) for t in range(m + 1)])
            S_next = f_lin(F, 1, [(P.vid(f"r_{t}_{i}"), -1) for t in range(m + 1)])
            pm_sm = P.sum_lines(vi_terms, final_formula=f_sum_prods(F, [(F.one, P_next), (F.neg(F.one), S_next)]))
        sum_r_eq[i] = P.add(pm_sm, F.one, cur, F.neg(F.one),
                            formula=f_lin(F, -1, [(P.vid(f"r_{t}_{i}"), 1) for t in range(kp)]))

    # --- Lemma 2(0e): Factored local axioms q_{l_var, j} * Q_j^{(l_var)} and r_{s, m} * R_{m, s} ---
    qQ_eq = {}
    for j in range(n):
        for l_var in range(1, k):
            f_qQ = f_prod(F, [f_var(P.vid(f"q_{l_var}_{j}")), f_lin(F, 0, Q_vc(j, l_var))])
            qQ_eq[(j, l_var)] = P.sum_lines([(P.axioms[("cl_iii", j, a, l_var)], F.one) for a in range(l_var)],
                                            final_formula=f_qQ)

    rR_eq = {}
    for m in range(n):
        for s in range(1, kp):
            f_rR = f_prod(F, [f_var(P.vid(f"r_{s}_{m}")),
                              f_lin(F, 0, [(P.vid(f"r_{t}_{m}"), F.one) for t in range(s)])])
            rR_eq[(m, s)] = P.sum_lines([(P.axioms[("cl_vi", m, t, s)], F.one) for t in range(s)],
                                        final_formula=f_rR)

    # --- Lemma 2(0c): Q_a * Q_m * r_{s,a} * r_{s,m} = 0 ---
    QQrr_eq = {}
    for s in range(kp):
        for a in range(n):
            for m in range(a + 1, n):
                terms = []
                for l in range(k):
                    for lp in range(k):
                        if l == lp:
                            t1 = P.prod_var(P.axioms[("cl_ii", l, a, m)], f"r_{s}_{a}")
                            t2 = P.prod_var(t1, f"r_{s}_{m}")
                            terms.append((t2, F.one))
                        else:
                            t_iv = P.prod_var(P.axioms[("cl_iv", l, a, lp, m)], f"r_{s}_{a}")
                            t_iv = P.prod_var(t_iv, f"r_{s}_{m}")
                            t_vii = P.prod_var(P.axioms[("cl_vii", a, m, s)], f"q_{l}_{a}")
                            t_vii = P.prod_var(t_vii, f"q_{lp}_{m}")
                            monom_f = f_prod(F, [f_var(P.vid(f"q_{l}_{a}")),
                                                 f_var(P.vid(f"q_{lp}_{m}")),
                                                 f_var(P.vid(f"r_{s}_{a}")),
                                                 f_var(P.vid(f"r_{s}_{m}"))])
                            if encoding == "bar":
                                t_b = P.prod_var(P.axioms[("bool_sum", f"p_{a}_{m}")], f"q_{l}_{a}")
                                t_b = P.prod_var(t_b, f"q_{lp}_{m}")
                                t_b = P.prod_var(t_b, f"r_{s}_{a}")
                                t_b = P.prod_var(t_b, f"r_{s}_{m}")
                                t_sum = P.add(t_iv, F.one, t_vii, F.one)
                                t_fin = P.add(t_sum, F.one, t_b, F.neg(F.one), formula=monom_f)
                            else:
                                t_fin = P.add(t_iv, F.one, t_vii, F.one, formula=monom_f)
                            terms.append((t_fin, F.one))
                QQrr_f = f_prod(F, [f_lin(F, 0, Q_vc(a)), f_lin(F, 0, Q_vc(m)),
                                    f_var(P.vid(f"r_{s}_{a}")), f_var(P.vid(f"r_{s}_{m}"))])
                QQrr_eq[(s, a, m)] = P.sum_lines(terms, final_formula=QQrr_f)

    # --- Lemma 2(0d): Qtilde_m*(1 - Q_m) = 0 and (Qtilde_m - 1)*Q_m = 0 ---
    Qt_1mQ = {}
    Qtm1_Q = {}
    for m in range(n):
        qt_minus_q = P.sum_lines([(P.axioms[("bool_sum", f"q_{l}_{m}")], F.neg(F.one)) for l in range(k)],
                                 final_formula=f_lin(F, k, [(P.vid(f"b_q_{l}_{m}"), -1) for l in range(k)] +
                                                           [(P.vid(f"q_{l}_{m}"), -1) for l in range(k)]))
        terms = []
        for l in range(k):
            terms.append((P.axioms[("bool_sum", f"q_{l}_{m}")], F.neg(F.one)))
            terms.append((P.axioms[("bool_prod", f"q_{l}_{m}")], F.one))
            for lp in range(k):
                if l == lp:
                    continue
                t_bs = P.prod_var(P.axioms[("bool_sum", f"q_{l}_{m}")], f"q_{lp}_{m}")
                terms.append((t_bs, F.one))
                lo, hi = (l, lp) if l < lp else (lp, l)
                terms.append((P.axioms[("cl_iii", m, lo, hi)], F.neg(F.one)))
        c0_qt, vc_qt = Qtilde_lin(m)
        f_qt_1mq = f_prod(F, [f_lin(F, c0_qt, vc_qt), f_lin(F, 1, [(P.vid(f"q_{l}_{m}"), -1) for l in range(k)])])
        Qt_1mQ[m] = P.sum_lines(terms, final_formula=f_qt_1mq)
        f_qtm1_q = f_prod(F, [f_lin(F, F.sub(c0_qt, F.one), vc_qt), f_lin(F, 0, Q_vc(m))])
        Qtm1_Q[m] = P.add(Qt_1mQ[m], F.neg(F.one), qt_minus_q, F.one, formula=f_qtm1_q)

    # --- Lemma 3: Low z-degree vanishing (+ bonus constant-1 normalization) ---
    lemma3_cache = {}

    def prove_lemma3(rspecs, mu, bonus_const1=False):
        mu = F.norm(mu)
        key = (rspecs, mu)
        if not bonus_const1 and key in lemma3_cache:
            return lemma3_cache[key]
        all_idx = list(range(n))
        A_zero = {}
        A_top = P.scale(0, F.zero, formula=f_const(F, F.zero)) if bonus_const1 else None

        for ell in range(1, k + 1):
            l_var = ell - 1
            err_qQ = [[None] * (n + 1) for _ in range(n)]
            if l_var >= 1:
                for j in range(n):
                    other = [i for i in range(n) if i != j]
                    for u in range(n + 1):
                        zv = z_pts[u]
                        scale_w = F.sub(F.mul(mu, zv), F.one)
                        if F.is_zero(scale_w):
                            err_qQ[j][u] = P.scale(0, F.zero, formula=f_const(F, F.zero))
                        else:
                            t_u = mul_by_F_prod(qQ_eq[(j, l_var)], other, ell - 1, rspecs, mu, zv)
                            err_qQ[j][u] = P.scale(t_u, scale_w)

            qB_zero = {}
            qB_top = {}
            max_d_11 = (ell - 1) if bonus_const1 else (ell - 2)
            for j in range(n):
                other = [i for i in range(n) if i != j]
                for d in range(max_d_11 + 1):
                    if d < ell - 1:
                        cur = P.prod_var(A_zero[d], f"q_{l_var}_{j}")
                    else:
                        cur = P.prod_var(A_top, f"q_{l_var}_{j}")
                    if l_var >= 1:
                        err_d = P.sum_lines([(err_qQ[j][u], z_W[d][u]) for u in range(n + 1)])
                        cur = P.add(cur, F.one, err_d, F.neg(F.one))
                    if d >= 1:
                        prev_idx = qB_zero[(j, d - 1)]
                        one_m_mu = F.sub(F.one, mu)
                        if rspecs[j][0] == "const1":
                            r_term = P.scale(prev_idx, one_m_mu)
                        else:
                            s_j = rspecs[j][1]
                            r_term = P.prod_lin(prev_idx, F.zero, [(P.vid(f"r_{t}_{j}"), one_m_mu) for t in range(s_j)])
                        cur = P.add(cur, F.one, r_term, F.neg(F.one))
                    if d < ell - 1:
                        canon_f = make_zd_formula([f_var(P.vid(f"q_{l_var}_{j}"))], other, ell - 1, rspecs, mu, d)
                        qB_zero[(j, d)] = P.scale(cur, F.one, formula=canon_f)
                    else:
                        canon_f = f_sum_prods(F, [
                            (F.one, make_zd_formula([f_var(P.vid(f"q_{l_var}_{j}"))], other, ell - 1, rspecs, mu, d)),
                            (F.neg(F.one), f_var(P.vid(f"q_{l_var}_{j}")))
                        ])
                        qB_top[j] = P.scale(cur, F.one, formula=canon_f)

            rel_by_u = []
            for u in range(n + 1):
                zv = z_pts[u]
                c_lin = F.sub(F.mul(mu, zv), F.one)
                c_sq = F.mul(c_lin, c_lin)
                step_m_u_list = []
                if not F.is_zero(c_sq):
                    for m in range(n):
                        other_m = [i for i in range(n) if i != m]
                        a_terms = []
                        for a in range(m):
                            t = P.axioms[("cl_ii", l_var, a, m)]
                            for i in range(a):
                                c0, vc = F_lin_spec(i, ell, rspecs[i], mu, zv)
                                t = P.prod_lin(t, c0, vc)
                            for i in range(a + 1, n):
                                if i == m:
                                    continue
                                c0, vc = F_lin_spec(i, ell - 1, rspecs[i], mu, zv)
                                t = P.prod_lin(t, c0, vc)
                            a_terms.append((t, c_sq))
                        if a_terms:
                            f_step_mu = f_sum_prods(F, [
                                (F.one, f_prod(F, [F_formula(i, ell if i <= m else ell - 1, rspecs[i], mu, zv) for i in all_idx])),
                                (F.neg(F.one), f_prod(F, [F_formula(i, ell if i < m else ell - 1, rspecs[i], mu, zv) for i in all_idx])),
                                (F.neg(c_lin), f_prod(F, [f_var(P.vid(f"q_{l_var}_{m}"))] +
                                                         [F_formula(i, ell - 1, rspecs[i], mu, zv) for i in other_m]))
                            ])
                            step_m_u_list.append((P.sum_lines(a_terms, final_formula=f_step_mu), F.one))
                eq2_u = mul_by_F_prod(sum_q_eq[l_var], all_idx, ell - 1, rspecs, mu, zv)
                comb_terms = step_m_u_list + [(eq2_u, F.neg(F.one))]
                if l_var >= 1:
                    for j in range(n):
                        comb_terms.append((err_qQ[j][u], F.one))
                rel_u_prods = [(F.one, f_prod(F, [F_formula(i, ell, rspecs[i], mu, zv) for i in all_idx]))]
                if not F.is_zero(zv):
                    one_m_mu = F.sub(F.one, mu)
                    for j in range(n):
                        other = [i for i in range(n) if i != j]
                        if rspecs[j][0] == "const1":
                            rfac = f_const(F, F.one)
                        else:
                            s_j = rspecs[j][1]
                            rfac = f_lin(F, mu, [(P.vid(f"r_{t}_{j}"), one_m_mu) for t in range(s_j)])
                        rel_u_prods.append((F.neg(zv), f_prod(F, [f_var(P.vid(f"q_{l_var}_{j}")), rfac] +
                                                                 [F_formula(i, ell - 1, rspecs[i], mu, zv) for i in other])))
                rel_by_u.append(P.sum_lines(comb_terms, final_formula=f_sum_prods(F, rel_u_prods)))

            new_A_zero = {}
            max_d_out = ell if bonus_const1 else (ell - 1)
            for d in range(max_d_out + 1):
                comb_list = [(rel_by_u[u], z_W[d][u]) for u in range(n + 1)]
                if d == 0:
                    canon_A = make_zd_formula([], all_idx, ell, rspecs, mu, 0)
                    new_A_zero[0] = P.sum_lines(comb_list, final_formula=canon_A)
                elif d <= ell - 1:
                    one_m_mu = F.sub(F.one, mu)
                    for j in range(n):
                        prev_idx = qB_zero[(j, d - 1)]
                        if rspecs[j][0] == "const1":
                            term_j = prev_idx
                        else:
                            s_j = rspecs[j][1]
                            term_j = P.prod_lin(prev_idx, mu, [(P.vid(f"r_{t}_{j}"), one_m_mu) for t in range(s_j)])
                        comb_list.append((term_j, F.one))
                    canon_A = make_zd_formula([], all_idx, ell, rspecs, mu, d)
                    new_A_zero[d] = P.sum_lines(comb_list, final_formula=canon_A)
                else:
                    for j in range(n):
                        comb_list.append((qB_top[j], F.one))
                    comb_list.append((sum_q_eq[l_var], F.one))
                    canon_top = f_sum_prods(F, [(F.one, make_zd_formula([], all_idx, ell, rspecs, mu, ell)),
                                                (F.neg(F.one), f_const(F, F.one))])
                    A_top = P.sum_lines(comb_list, final_formula=canon_top)

            A_zero = new_A_zero

        if bonus_const1:
            return A_zero, A_top
        lemma3_cache[key] = A_zero
        return A_zero

    # --- Lemma 4: Vertex splitting & barred-variable projection ---
    vsplit_cache = {}

    def derive_vertex_split(rspecs, m, s, mu, need_eqB=False):
        mu = F.norm(mu)
        key = (rspecs, m, s, mu, need_eqB)
        if key in vsplit_cache:
            return vsplit_cache[key]
        assert rspecs[m] == ("colors", s) and not F.is_zero(mu)
        other = [i for i in range(n) if i != m]
        A_zero = prove_lemma3(rspecs, mu)
        c0_qt, vc_qt = Qtilde_lin(m)
        inv_mu = F.div(F.one, mu)
        one_m_mu = F.sub(F.one, mu)

        ax_1mq_r = P.prod_var(Qt_1mQ[m], f"r_{s}_{m}")
        ax_qtm1_r = P.prod_var(Qtm1_Q[m], f"r_{s}_{m}")
        ax_rR_qt = P.prod_lin(rR_eq[(m, s)], c0_qt, vc_qt) if (need_eqB and s >= 1) else None

        err_rR_u = []
        err_1mq_u = []
        err_qtm1_u = []
        err_rRqt_u = []
        for u in range(n + 1):
            zv = z_pts[u]
            err_1mq_u.append(mul_by_F_prod(ax_1mq_r, other, k, rspecs, mu, zv))
            err_qtm1_u.append(mul_by_F_prod(ax_qtm1_r, other, k, rspecs, mu, zv))
            if s >= 1:
                w_r = F.mul(one_m_mu, zv)
                if F.is_zero(w_r):
                    err_rR_u.append(P.scale(0, F.zero, formula=f_const(F, F.zero)))
                    if need_eqB:
                        err_rRqt_u.append(P.scale(0, F.zero, formula=f_const(F, F.zero)))
                else:
                    err_rR_u.append(P.scale(mul_by_F_prod(rR_eq[(m, s)], other, k, rspecs, mu, zv), w_r))
                    if need_eqB:
                        err_rRqt_u.append(P.scale(mul_by_F_prod(ax_rR_qt, other, k, rspecs, mu, zv), w_r))

        d = k - 1
        cur = P.prod_var(A_zero[d], f"r_{s}_{m}")
        if s >= 1:
            err_d = P.sum_lines([(err_rR_u[u], z_W[d][u]) for u in range(n + 1)])
            cur = P.add(cur, F.one, err_d, F.neg(F.one))
        proj = P.prod_lin(cur, c0_qt, vc_qt)
        e1 = P.sum_lines([(err_1mq_u[u], z_W[d][u]) for u in range(n + 1)])
        e2 = P.sum_lines([(err_qtm1_u[u], z_W[d - 1][u]) for u in range(n + 1)])
        proj = P.sum_lines([(proj, F.one), (e1, F.neg(F.one)), (e2, F.neg(mu))])
        canon_M = make_zd_formula([f_var(P.vid(f"r_{s}_{m}")), f_lin(F, 0, Q_vc(m))], other, k, rspecs, mu, d - 1)
        M_km2 = P.scale(proj, inv_mu, formula=canon_M)
        canon_P = make_zd_formula([f_var(P.vid(f"r_{s}_{m}")),
                                   f_lin(F, 1, [(P.vid(f"q_{l}_{m}"), -1) for l in range(k)])],
                                  other, k, rspecs, mu, d)
        P_km1 = P.add(cur, F.one, M_km2, F.neg(mu), formula=canon_P)

        eqB = None
        if need_eqB:
            t1 = P.sum_lines([(err_1mq_u[u], z_W[k][u]) for u in range(n + 1)])
            t2 = P.sum_lines([(err_qtm1_u[u], z_W[k - 1][u]) for u in range(n + 1)])
            eqB_terms = [(t1, F.one), (t2, mu)]
            if s >= 1:
                t3 = P.sum_lines([(err_rRqt_u[u], z_W[k][u]) for u in range(n + 1)])
                eqB_terms.append((t3, F.one))
            eqB_f = f_sum_prods(F, [
                (F.one, make_zd_formula([f_lin(F, c0_qt, vc_qt), f_var(P.vid(f"r_{s}_{m}"))],
                                        list(range(n)), k, rspecs, mu, k)),
                (F.neg(mu), make_zd_formula([f_var(P.vid(f"r_{s}_{m}")), f_lin(F, 0, Q_vc(m))],
                                            other, k, rspecs, mu, k - 1)),
            ])
            eqB = P.sum_lines(eqB_terms, final_formula=eqB_f)

        res = (M_km2, P_km1, eqB)
        vsplit_cache[key] = res
        return res

    # --- Lemma 5: Color-count induction s = 0, 1, ..., kp ---
    C_coeff = {}
    for a in range(k):
        C_coeff[(0, a)] = P.scale(0, F.zero, formula=f_const(F, F.zero))

    for s in range(1, kp + 1):
        c_idx = s - 1
        rspecs_prev = tuple(("colors", s - 1) for _ in range(n))
        rspecs_curr = tuple(("colors", s) for _ in range(n))

        eqA_by_v = []
        eqB_by_mv = {}

        for v in range(k + 1):
            mu = mu_pts[v]
            one_m_mu = F.sub(F.one, mu)
            for m in range(n):
                _, _, eqB_mv = derive_vertex_split(rspecs_prev, m, c_idx, mu, need_eqB=True)
                eqB_by_mv[(m, v)] = eqB_mv

            step_m_eqs = []
            for m in range(n):
                W_m = tuple(("colors", s) if i < m else ("colors", s - 1) for i in range(n))
                W_mp1 = tuple(("colors", s) if i <= m else ("colors", s - 1) for i in range(n))
                _, P_km1_Wm, _ = derive_vertex_split(W_m, m, c_idx, mu, need_eqB=(m == 0))

                inner_diffs = []
                for a in range(m):
                    U_a = tuple(("colors", s) if i < a else ("colors", s - 1) for i in range(n))
                    M_km2_Ua, _, _ = derive_vertex_split(U_a, m, c_idx, mu, need_eqB=(a == 0))
                    t_mul = P.prod_var(M_km2_Ua, f"r_{c_idx}_{a}")
                    other_am = [i for i in range(n) if i != a and i != m]
                    qq_u = []
                    for u in range(n + 1):
                        zv = z_pts[u]
                        w = F.mul(z_W[k - 2][u], F.sub(F.mul(mu, zv), F.one))
                        if not F.is_zero(w):
                            qq_u.append((mul_by_F_prod(QQrr_eq[(c_idx, a, m)], other_am, k, U_a, mu, zv), w))
                    sub_terms = [(t_mul, F.one), (P.sum_lines(qq_u), F.neg(F.one))]
                    if c_idx >= 1:
                        ax_vi_q = P.prod_var(rR_eq[(a, c_idx)], f"r_{c_idx}_{m}")
                        ax_vi_q = P.prod_lin(ax_vi_q, F.zero, Q_vc(m))
                        vi_u = []
                        for u in range(n + 1):
                            zv = z_pts[u]
                            w = F.mul(z_W[k - 2][u], F.mul(one_m_mu, zv))
                            if not F.is_zero(w):
                                vi_u.append((mul_by_F_prod(ax_vi_q, other_am, k, U_a, mu, zv), w))
                        sub_terms.append((P.sum_lines(vi_u), F.neg(F.one)))
                    inner_diffs.append((P.sum_lines(sub_terms), one_m_mu))

                comb_m_terms = [(P_km1_Wm, one_m_mu)] + [
                    (idx_a, F.mul(one_m_mu, w_a)) for idx_a, w_a in inner_diffs
                ]
                other_m = [i for i in range(n) if i != m]
                f_step_m = f_sum_prods(F, [
                    (F.one, make_zd_formula([], list(range(n)), k, W_mp1, mu, k)),
                    (F.neg(F.one), make_zd_formula([], list(range(n)), k, W_m, mu, k)),
                    (F.neg(one_m_mu), make_zd_formula([f_var(P.vid(f"r_{c_idx}_{m}")), f_lin(F, 0, Q_vc(m))],
                                                      other_m, k, rspecs_prev, mu, k - 1)),
                ])
                step_m = P.sum_lines(comb_m_terms, final_formula=f_step_m)
                step_m_eqs.append((step_m, F.one))

            f_eqA = f_sum_prods(F,
                [(F.one, make_zd_formula([], list(range(n)), k, rspecs_curr, mu, k)),
                 (F.neg(F.one), make_zd_formula([], list(range(n)), k, rspecs_prev, mu, k))] +
                [(F.neg(one_m_mu), make_zd_formula([f_var(P.vid(f"r_{c_idx}_{m}")), f_lin(F, 0, Q_vc(m))],
                                                   [i for i in range(n) if i != m],
                                                   k, rspecs_prev, mu, k - 1))
                 for m in range(n)]
            )
            eqA_by_v.append(P.sum_lines(step_m_eqs, final_formula=f_eqA))

        M_coeff = {}
        for m in range(n):
            c0_qt, vc_qt = Qtilde_lin(m)
            other_m = [i for i in range(n) if i != m]
            for a in range(k - s):
                b = a + 1
                interp_B = P.sum_lines([(eqB_by_mv[(m, v)], mu_W[b][v]) for v in range(k + 1)])
                c_prev_r = P.prod_var(C_coeff[(s - 1, b)], f"r_{c_idx}_{m}")
                c_prev_qtr = P.prod_lin(c_prev_r, c0_qt, vc_qt)
                canon_Ma = f_sum_prods(F, [
                    (mu_W[a][v], make_zd_formula([f_var(P.vid(f"r_{c_idx}_{m}")), f_lin(F, 0, Q_vc(m))],
                                                 other_m, k, rspecs_prev, mu_pts[v], k - 1))
                    for v in range(k + 1)
                ])
                M_coeff[(m, a)] = P.add(c_prev_qtr, F.one, interp_B, F.neg(F.one), formula=canon_Ma)

        for a in range(k - s):
            comb_Ca = [(eqA_by_v[v], mu_W[a][v]) for v in range(k + 1)]
            comb_Ca.append((C_coeff[(s - 1, a)], F.one))
            for m in range(n):
                comb_Ca.append((M_coeff[(m, a)], F.one))
                if a >= 1:
                    comb_Ca.append((M_coeff[(m, a - 1)], F.neg(F.one)))
            canon_Ca = f_sum_prods(F, [
                (mu_W[a][v], make_zd_formula([], list(range(n)), k, rspecs_curr, mu_pts[v], k))
                for v in range(k + 1)
            ])
            C_coeff[(s, a)] = P.sum_lines(comb_Ca, final_formula=canon_Ca)

    # --- Final Contradiction ---
    rspecs_kp = tuple(("colors", kp) for _ in range(n))
    rspecs_1 = tuple(("const1",) for _ in range(n))
    C_kp_0 = P.scale(C_coeff[(kp, 0)], F.one,
                     formula=make_zd_formula([], list(range(n)), k, rspecs_kp, F.zero, k))

    cur = C_kp_0
    for m in range(n):
        H_m = tuple(("const1",) if i < m else ("colors", kp) for i in range(n))
        H_mp1 = tuple(("const1",) if i <= m else ("colors", kp) for i in range(n))
        other_m = [i for i in range(n) if i != m]
        diff_u = []
        for u in range(n + 1):
            zv = z_pts[u]
            w = F.mul(z_W[k][u], zv)
            if not F.is_zero(w):
                diff_u.append((mul_by_F_prod(sum_r_eq[m], other_m, k, H_m, F.zero, zv), w))
        diff_m = P.sum_lines(diff_u)
        cur = P.add(cur, F.one, diff_m, F.neg(F.one),
                    formula=make_zd_formula([], list(range(n)), k, H_mp1, F.zero, k))

    _, top_eq = prove_lemma3(rspecs_1, F.zero, bonus_const1=True)
    ref_idx = P.add(cur, F.one, top_eq, F.neg(F.one), formula=f_const(F, F.one))
    return P.lines, ref_idx


# ============================================================================
# Completely Independent From-Scratch Exact Symbolic & Structural Verifiers
# ============================================================================

def qpoly_norm(denom, terms):
    if not terms:
        return (1, {})
    g = denom
    for v in terms.values():
        g = math.gcd(g, v)
        if g == 1:
            return (denom, terms)
    return (denom // g, {m: v // g for m, v in terms.items()})


def qpoly_add_scaled(p1, a, p2, b):
    d1, t1 = p1
    d2, t2 = p2
    an, ad = a.numerator, a.denominator
    bn, bd = b.numerator, b.denominator
    D1 = d1 * ad
    D2 = d2 * bd
    D = math.lcm(D1, D2)
    s1 = an * (D // D1)
    s2 = bn * (D // D2)
    res = {}
    if s1 != 0:
        for m, v in t1.items():
            res[m] = s1 * v
    if s2 != 0:
        for m, v in t2.items():
            nv = res.get(m, 0) + s2 * v
            if nv == 0:
                res.pop(m, None)
            else:
                res[m] = nv
    return qpoly_norm(D, res)


def eval_formula_exact_q(node, memo=None):
    if memo is not None:
        hit = memo.get(node)
        if hit is not None:
            return hit
    kind = node[0]
    if kind == "const":
        c = node[1]
        res = (0, 1, 0, (1, {})) if c == 0 else (0, 1, 0, (c.denominator, {0: c.numerator}))
    elif kind == "var":
        bit = 1 << node[1]
        res = (0, 1, bit, (1, {bit: 1}))
    elif kind == "add":
        max_d = 0
        tot_sz = 1
        vmask = 0
        ch_data = []
        D = 1
        for coeff, ch in node[1]:
            cd, csz, cm, (pd, pt) = eval_formula_exact_q(ch, memo)
            if cd > max_d:
                max_d = cd
            tot_sz += csz
            vmask |= cm
            if coeff != 0 and pt:
                eff_d = pd * coeff.denominator
                D = math.lcm(D, eff_d)
                ch_data.append((coeff.numerator, eff_d, pt))
        acc = {}
        for cn, eff_d, pt in ch_data:
            s = cn * (D // eff_d)
            for m, v in pt.items():
                nv = acc.get(m, 0) + s * v
                if nv == 0:
                    acc.pop(m, None)
                else:
                    acc[m] = nv
        res = (max_d + 1, tot_sz, vmask, qpoly_norm(D, acc))
    elif kind == "mul":
        max_d = 0
        tot_sz = 1
        vmask = 0
        acc_d = 1
        acc_t = {0: 1}
        for coeff, ch in node[1]:
            cd, csz, cm, (pd, pt) = eval_formula_exact_q(ch, memo)
            if cd > max_d:
                max_d = cd
            tot_sz += csz
            assert (vmask & cm) == 0, f"Syntactic multilinearity violation! overlap={vmask & cm}"
            vmask |= cm
            if coeff == 0 or not pt or not acc_t:
                acc_d, acc_t = 1, {}
            else:
                acc_d = acc_d * pd * coeff.denominator
                cn = coeff.numerator
                new_t = {}
                if cn == 1:
                    for m1, v1 in acc_t.items():
                        for m2, v2 in pt.items():
                            new_t[m1 | m2] = v1 * v2
                else:
                    for m1, v1 in acc_t.items():
                        v1c = v1 * cn
                        for m2, v2 in pt.items():
                            new_t[m1 | m2] = v1c * v2
                acc_t = new_t
        res = (max_d + 1, tot_sz, vmask, qpoly_norm(acc_d, acc_t))
    else:
        raise ValueError(kind)
    if memo is not None:
        memo[node] = res
    return res


def eval_formula_exact_fp(node, p, memo=None):
    if memo is not None:
        hit = memo.get(node)
        if hit is not None:
            return hit
    kind = node[0]
    if kind == "const":
        c = node[1] % p
        res = (0, 1, 0, ({0: c} if c != 0 else {}))
    elif kind == "var":
        bit = 1 << node[1]
        res = (0, 1, bit, {bit: 1})
    elif kind == "add":
        max_d = 0
        tot_sz = 1
        vmask = 0
        acc = {}
        for coeff, ch in node[1]:
            cd, csz, cm, cp = eval_formula_exact_fp(ch, p, memo)
            if cd > max_d:
                max_d = cd
            tot_sz += csz
            vmask |= cm
            c = coeff % p
            if c != 0 and cp:
                for m, v in cp.items():
                    nv = (acc.get(m, 0) + c * v) % p
                    if nv == 0:
                        acc.pop(m, None)
                    else:
                        acc[m] = nv
        res = (max_d + 1, tot_sz, vmask, acc)
    elif kind == "mul":
        max_d = 0
        tot_sz = 1
        vmask = 0
        acc = {0: 1}
        for coeff, ch in node[1]:
            cd, csz, cm, cp = eval_formula_exact_fp(ch, p, memo)
            if cd > max_d:
                max_d = cd
            tot_sz += csz
            assert (vmask & cm) == 0, f"Syntactic multilinearity violation! overlap={vmask & cm}"
            vmask |= cm
            c = coeff % p
            if c == 0 or not cp or not acc:
                acc = {}
            else:
                new_acc = {}
                for m1, v1 in acc.items():
                    v1c = (v1 * c) % p
                    for m2, v2 in cp.items():
                        new_acc[m1 | m2] = (v1c * v2) % p
                acc = new_acc
        res = (max_d + 1, tot_sz, vmask, acc)
    else:
        raise ValueError(kind)
    if memo is not None:
        memo[node] = res
    return res


def build_allowed_axioms(F, n, k, kp, encoding="bar"):
    """Independently constructs the exact set of allowed CLIQUE(n,k,k') + Boolean axiom polynomials."""
    names, v2id = make_var_registry(n, k, kp)
    is_fp = isinstance(F, FpField)
    allowed = set()

    def reg(poly_dict):
        if is_fp:
            p = F.p
            cleaned = {m: v % p for m, v in poly_dict.items() if (v % p) != 0}
            allowed.add(frozenset(cleaned.items()))
        else:
            dn, tn = qpoly_norm(1, poly_dict)
            allowed.add((dn, frozenset(tn.items())))

    def expand_one_minus(bits):
        acc = {0: 1}
        for bit in bits:
            nxt = {}
            for m, v in acc.items():
                nxt[m] = nxt.get(m, 0) + v
                nxt[m | bit] = nxt.get(m | bit, 0) - v
            acc = {m: v for m, v in nxt.items() if v != 0}
        return acc

    def add_bool(vname):
        b1 = 1 << v2id[vname]
        b2 = 1 << v2id[f"b_{vname}"]
        reg({0: -1, b1: 1, b2: 1})
        reg({b1 | b2: 1})

    for i in range(n):
        for j in range(i + 1, n):
            add_bool(f"p_{i}_{j}")
    for l in range(k):
        for i in range(n):
            add_bool(f"q_{l}_{i}")
    for t in range(kp):
        for i in range(n):
            add_bool(f"r_{t}_{i}")

    for l in range(k):
        if encoding == "bar":
            m = 0
            for i in range(n):
                m |= 1 << v2id[f"b_q_{l}_{i}"]
            reg({m: 1})
        else:
            reg(expand_one_minus([1 << v2id[f"q_{l}_{i}"] for i in range(n)]))

    for l in range(k):
        for i in range(n):
            for j in range(i + 1, n):
                reg({(1 << v2id[f"q_{l}_{i}"]) | (1 << v2id[f"q_{l}_{j}"]): 1})

    for i in range(n):
        for l in range(k):
            for lp in range(l + 1, k):
                reg({(1 << v2id[f"q_{l}_{i}"]) | (1 << v2id[f"q_{lp}_{i}"]): 1})

    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            a, b = (i, j) if i < j else (j, i)
            for l in range(k):
                for lp in range(k):
                    if l == lp:
                        continue
                    q_bits = (1 << v2id[f"q_{l}_{i}"]) | (1 << v2id[f"q_{lp}_{j}"])
                    if encoding == "bar":
                        reg({q_bits | (1 << v2id[f"b_p_{a}_{b}"]): 1})
                    else:
                        reg({q_bits: 1, q_bits | (1 << v2id[f"p_{a}_{b}"]): -1})

    for i in range(n):
        if encoding == "bar":
            m = 0
            for t in range(kp):
                m |= 1 << v2id[f"b_r_{t}_{i}"]
            reg({m: 1})
        else:
            reg(expand_one_minus([1 << v2id[f"r_{t}_{i}"] for t in range(kp)]))

    for i in range(n):
        for t in range(kp):
            for tp in range(t + 1, kp):
                reg({(1 << v2id[f"r_{t}_{i}"]) | (1 << v2id[f"r_{tp}_{i}"]): 1})

    for i in range(n):
        for j in range(i + 1, n):
            for t in range(kp):
                reg({(1 << v2id[f"p_{i}_{j}"]) | (1 << v2id[f"r_{t}_{i}"]) | (1 << v2id[f"r_{t}_{j}"]): 1})

    return names, allowed


def independent_verify_exact_symbolic(F, n, k, kp, lines, encoding="bar"):
    """Independent from-scratch verifier checking EVERY line for:
      - depth <= 3 (edge count leaf -> root),
      - syntactic multilinearity at EVERY gate,
      - exact formal polynomial equality in F[vars] for Axiom / single-var Prod / Add,
      - final line == constant polynomial 1.
    """
    names, allowed = build_allowed_axioms(F, n, k, kp, encoding=encoding)
    is_fp = isinstance(F, FpField)
    polys = []
    memo = {}
    max_depth = 0
    total_size = 0
    max_line_size = 0

    for idx, (formula, rule) in enumerate(lines):
        if is_fp:
            d, sz, vmask, poly = eval_formula_exact_fp(formula, F.p, memo)
        else:
            d, sz, vmask, poly = eval_formula_exact_q(formula, memo)
        assert d <= 3, f"Line {idx}: depth {d} > 3"
        if d > max_depth:
            max_depth = d
        total_size += sz
        if sz > max_line_size:
            max_line_size = sz

        rkind = rule[0]
        if rkind == "axiom":
            key = frozenset(poly.items()) if is_fp else (poly[0], frozenset(poly[1].items()))
            assert key in allowed, f"Line {idx}: unauthorized axiom {rule}"
        elif rkind == "add":
            _, i1, a, i2, b = rule
            assert 0 <= i1 < idx and 0 <= i2 < idx
            if is_fp:
                p = F.p
                p1, p2 = polys[i1], polys[i2]
                exp = {}
                ca = a % p
                cb = b % p
                if ca != 0:
                    for m, v in p1.items():
                        nv = (ca * v) % p
                        if nv != 0:
                            exp[m] = nv
                if cb != 0:
                    for m, v in p2.items():
                        nv = (exp.get(m, 0) + cb * v) % p
                        if nv == 0:
                            exp.pop(m, None)
                        else:
                            exp[m] = nv
                assert poly == exp, f"Line {idx}: ADD mismatch over F_{p} ({rule})"
            else:
                exp = qpoly_add_scaled(polys[i1], a, polys[i2], b)
                assert poly == exp, f"Line {idx}: ADD mismatch over Q ({rule})"
        elif rkind == "prod":
            _, i1, vid = rule
            assert 0 <= i1 < idx and 0 <= vid < len(names)
            bit = 1 << vid
            if is_fp:
                p1 = polys[i1]
                exp = {}
                for m, v in p1.items():
                    assert (m & bit) == 0, f"Line {idx}: PROD non-multilinear ({rule})"
                    exp[m | bit] = v
                assert poly == exp, f"Line {idx}: PROD mismatch over F_{F.p} ({rule})"
            else:
                d1, t1 = polys[i1]
                exp_t = {}
                for m, v in t1.items():
                    assert (m & bit) == 0, f"Line {idx}: PROD non-multilinear ({rule})"
                    exp_t[m | bit] = v
                assert poly == (d1, exp_t), f"Line {idx}: PROD mismatch over Q ({rule})"
        else:
            raise ValueError(f"Unknown rule {rkind}")
        polys.append(poly)

    expected_one = {0: 1} if is_fp else (1, {0: 1})
    assert polys[-1] == expected_one, f"Final line is not 1: {polys[-1]}"
    return {
        "lines": len(lines),
        "max_depth": max_depth,
        "total_size": total_size,
        "max_line_size": max_line_size,
    }


def eval_formula_point(F, node, env, memo=None):
    """Evaluates formula at a point env[vid] in F, simultaneously verifying depth, size, and syntactic multilinearity."""
    if memo is not None:
        hit = memo.get(node)
        if hit is not None:
            return hit
    kind = node[0]
    if kind == "const":
        res = (0, 1, 0, node[1])
    elif kind == "var":
        vid = node[1]
        res = (0, 1, 1 << vid, env[vid])
    elif kind == "add":
        max_d = 0
        tot_sz = 1
        vmask = 0
        acc = F.zero
        for coeff, ch in node[1]:
            cd, csz, cm, val = eval_formula_point(F, ch, env, memo)
            if cd > max_d:
                max_d = cd
            tot_sz += csz
            vmask |= cm
            acc = F.add(acc, F.mul(coeff, val))
        res = (max_d + 1, tot_sz, vmask, acc)
    elif kind == "mul":
        max_d = 0
        tot_sz = 1
        vmask = 0
        acc = F.one
        for coeff, ch in node[1]:
            cd, csz, cm, val = eval_formula_point(F, ch, env, memo)
            if cd > max_d:
                max_d = cd
            tot_sz += csz
            assert (vmask & cm) == 0, "Syntactic multilinearity violation!"
            vmask |= cm
            acc = F.mul(acc, F.mul(coeff, val))
        res = (max_d + 1, tot_sz, vmask, acc)
    else:
        raise ValueError(kind)
    if memo is not None:
        memo[node] = res
    return res


def independent_verify_structural_and_points(F, n, k, kp, lines, encoding="bar", num_points=3):
    """Independent verifier for larger (n, k, k'): checks depth <= 3 and syntactic
    multilinearity at EVERY gate of EVERY line, verifies EVERY axiom line by exact
    symbolic polynomial membership in the independently built CLIQUE(n,k,k') + Boolean
    axiom set, and verifies exact inference-rule identities at multiple deterministic
    non-Boolean evaluation points in F^N (exact integer/Fraction arithmetic).
    """
    names, allowed = build_allowed_axioms(F, n, k, kp, encoding=encoding)
    is_fp = isinstance(F, FpField)
    N = len(names)
    # Build deterministic exact point vectors via prime-stride linear congruential sequence
    points = []
    for trial in range(num_points):
        env = []
        state = 17 + 1009 * trial + 37 * n + 11 * k + 5 * kp
        for idx in range(N):
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            val = (state % 97) - 48
            env.append(F.norm(val))
        points.append(env)

    max_depth = 0
    total_size = 0
    max_line_size = 0
    line_masks = []
    for trial, env in enumerate(points):
        vals = []
        pt_memo = {}
        for idx, (formula, rule) in enumerate(lines):
            d, sz, vmask, val = eval_formula_point(F, formula, env, pt_memo)
            if trial == 0:
                assert d <= 3, f"Line {idx}: depth {d} > 3"
                if d > max_depth:
                    max_depth = d
                total_size += sz
                if sz > max_line_size:
                    max_line_size = sz
                line_masks.append(vmask)
            rkind = rule[0]
            if rkind == "axiom":
                if trial == 0:
                    if is_fp:
                        _, _, _, poly = eval_formula_exact_fp(formula, F.p)
                        key = frozenset(poly.items())
                    else:
                        _, _, _, poly = eval_formula_exact_q(formula)
                        key = (poly[0], frozenset(poly[1].items()))
                    assert key in allowed, f"Line {idx}: unauthorized axiom {rule}"
            elif rkind == "add":
                _, i1, a, i2, b = rule
                assert 0 <= i1 < idx and 0 <= i2 < idx
                exp = F.add(F.mul(a, vals[i1]), F.mul(b, vals[i2]))
                assert val == exp, f"Line {idx} trial {trial}: ADD mismatch"
            elif rkind == "prod":
                _, i1, vid = rule
                assert 0 <= i1 < idx and 0 <= vid < N
                if trial == 0:
                    assert (line_masks[i1] & (1 << vid)) == 0, f"Line {idx}: PROD variable overlap"
                exp = F.mul(env[vid], vals[i1])
                assert val == exp, f"Line {idx} trial {trial}: PROD mismatch"
            else:
                raise ValueError(rkind)
            vals.append(val)
        assert vals[-1] == F.one, f"Final line not 1 at trial {trial}"

    return {
        "lines": len(lines),
        "max_depth": max_depth,
        "total_size": total_size,
        "max_line_size": max_line_size,
    }


def explicit_size_bounds(n, k, kp):
    """Exact closed-form polynomial upper bounds proved in PROOF.md Section 4."""
    B = n * (k + kp + 3) + 2 * k + 3
    G_max = 3 * (k + 1) * (n + 1) * (n + 1)
    S_max_bound = 1 + G_max * B
    L_bound = 40 * (n ** 5) * (k ** 2) * kp * (k + kp + 1)
    pi_bound = L_bound * S_max_bound
    # Also assert the simplified n-only bounds of Theorem 1 (valid for all 1 <= k' < k <= n)
    assert L_bound <= 80 * (n ** 9)
    assert S_max_bound <= 51 * (n ** 5)
    assert pi_bound <= 4080 * (n ** 14)
    return L_bound, S_max_bound, pi_bound


# ============================================================================
# Suite 1: Self-AST Audit (Pure Stdlib, 0 Floats, 0 Complex, 0 ast.Div)
# ============================================================================

def suite1_ast_audit():
    src_path = pathlib.Path(__file__)
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    allowed_imports = {"ast", "math", "pathlib", "sys", "fractions"}
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            imported.add(node.module.split(".")[0])
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div '/' at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Forbidden float/complex literal at line {node.lineno}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex"):
                raise AssertionError(f"Forbidden call to {node.func.id} at line {node.lineno}")
            if node.func.id == "pow":
                if len(node.args) >= 2 and isinstance(node.args[1], ast.UnaryOp) and isinstance(node.args[1].op, ast.USub):
                    raise AssertionError(f"Negative pow exponent at line {node.lineno}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Negative ** exponent at line {node.lineno}")
    assert imported <= allowed_imports, f"Unexpected imports: {imported - allowed_imports}"
    print(f"[Suite 1] AST self-audit PASS (imports={sorted(imported)}, 0 floats, 0 complex, 0 ast.Div)")


# ============================================================================
# Suites 2-7
# ============================================================================

def suite2_exact_q_bar():
    F = QField()
    cases = [(2, 2, 1), (3, 2, 1), (3, 3, 1), (3, 3, 2), (4, 2, 1)]
    for (n, k, kp) in cases:
        lines, _ = generate_fmc3_clique_refutation(F, n, k, kp, encoding="bar")
        stats = independent_verify_exact_symbolic(F, n, k, kp, lines, encoding="bar")
        L_ub, S_ub, pi_ub = explicit_size_bounds(n, k, kp)
        assert stats["lines"] <= L_ub and stats["max_line_size"] <= S_ub and stats["total_size"] <= pi_ub
        print(f"[Suite 2] CLIQUE({n},{k},{kp}) over Q (Encoding A bar): EXACT SYMBOLIC PASS {stats}")


def suite3_exact_q_one_minus():
    F = QField()
    cases = [(2, 2, 1), (3, 2, 1), (3, 3, 2)]
    for (n, k, kp) in cases:
        lines, _ = generate_fmc3_clique_refutation(F, n, k, kp, encoding="one_minus")
        stats = independent_verify_exact_symbolic(F, n, k, kp, lines, encoding="one_minus")
        print(f"[Suite 3] CLIQUE({n},{k},{kp}) over Q (Encoding B 1-x): EXACT SYMBOLIC PASS {stats}")


def suite4_exact_finite_fields():
    cases = [
        (2, 2, 1, 5),
        (3, 2, 1, 5),
        (3, 3, 1, 5),  # Exact tight boundary p = 5 = max(3+1, 3+2), k - k' = 2 > 1
        (3, 3, 2, 5),  # Exact tight boundary p = 5 = max(3+1, 3+2)
        (4, 3, 2, 5),  # Exact tight boundary p = 5 = max(4+1, 3+2), full k<n & k'=2!
    ]
    for (n, k, kp, p) in cases:
        F = FpField(p)
        lines, _ = generate_fmc3_clique_refutation(F, n, k, kp, encoding="bar")
        stats = independent_verify_exact_symbolic(F, n, k, kp, lines, encoding="bar")
        L_ub, S_ub, pi_ub = explicit_size_bounds(n, k, kp)
        assert stats["lines"] <= L_ub and stats["max_line_size"] <= S_ub and stats["total_size"] <= pi_ub
        print(f"[Suite 4] CLIQUE({n},{k},{kp}) over F_{p} (tight={p == max(n+1, k+2)}): EXACT SYMBOLIC PASS {stats}")


def suite5_larger_structural_and_bounds():
    for (label, F, n, k, kp) in [
        ("Q", QField(), 4, 3, 2),
        ("F_7", FpField(7), 4, 4, 2),
        ("F_7", FpField(7), 5, 3, 2),
    ]:
        lines, _ = generate_fmc3_clique_refutation(F, n, k, kp, encoding="bar")
        stats = independent_verify_structural_and_points(F, n, k, kp, lines, encoding="bar", num_points=3)
        L_ub, S_ub, pi_ub = explicit_size_bounds(n, k, kp)
        assert stats["lines"] <= L_ub, f"lines {stats['lines']} > {L_ub}"
        assert stats["max_line_size"] <= S_ub, f"max_line_size {stats['max_line_size']} > {S_ub}"
        assert stats["total_size"] <= pi_ub, f"total_size {stats['total_size']} > {pi_ub}"
        print(f"[Suite 5] CLIQUE({n},{k},{kp}) over {label}: STRUCTURAL+AXIOMS+POINTS+BOUNDS PASS {stats} (bounds L<={L_ub}, S<={S_ub}, |pi|<={pi_ub})")


def suite6_alon_boppana_separation():
    """Exact integer arithmetic verification of Corollary 1 (Alon-Boppana 1987 Theorem 7.2)
    and Corollary 2 (R^0(lin) Corollary 7.6 separation).
    For n = 2^e (e in {24, 36, 48, 60}), log_2(n) = e exactly!
    Choose k = floor((n // (16 * e))^(2/3)), k' = k - 1:
      - 3 <= k' < k <= n
      - k * sqrt(k') < k^(3/2) <= n / (16 * log_2(n)) < n / (8 * log_2(n))
      - Base B_AB = n / (4 * k * sqrt(k') * log_2(n)) >= 4
      - Exponent E_AB = (sqrt(k') + 1) / 2 >= (isqrt(k') + 1) / 2
      - Monotone circuit lower bound >= (1/8) * 4^(E_AB) >= 2^(isqrt(k') - 2)
    Compare against Theorem 1 explicit depth-3 fMC size bound pi_bound(n, k, k')!
    """
    for e in (24, 36, 48, 60):
        n = 1 << e
        log2_n = e
        M = n // (16 * log2_n)
        target = M * M
        lo, hi = 1, M
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid * mid * mid <= target:
                lo = mid
            else:
                hi = mid - 1
        k = lo
        kp = k - 1
        assert 3 <= kp < k <= n
        assert k * k * kp * (16 * log2_n) * (16 * log2_n) <= n * n
        s = math.isqrt(kp)
        log2_AB_lb = s - 2  # Monotone circuit size >= 2^(log2_AB_lb)
        _, _, pi_ub = explicit_size_bounds(n, k, kp)
        log2_fmc3_ub = pi_ub.bit_length()
        if e >= 48:
            assert log2_AB_lb > 10 * log2_fmc3_ub, f"Expected separation at e={e}: {log2_AB_lb} vs {log2_fmc3_ub}"
        if e >= 60:
            assert log2_AB_lb > 100 * log2_fmc3_ub, f"Expected huge separation at e={e}: {log2_AB_lb} vs {log2_fmc3_ub}"
        print(f"[Suite 6] n=2^{e}: k={k}, k'={kp}, depth-3 fMC size <= 2^{log2_fmc3_ub}, "
              f"Alon-Boppana monotone circuit LB >= 2^{log2_AB_lb}")
    print("[Suite 6] Exact integer Alon-Boppana separation PASS")


def suite7_negative_tests():
    F = QField()
    n, k, kp = 2, 2, 1
    lines, _ = generate_fmc3_clique_refutation(F, n, k, kp, encoding="bar")

    def expect_fail(label, bad_lines):
        try:
            independent_verify_exact_symbolic(F, n, k, kp, bad_lines, encoding="bar")
        except AssertionError:
            return
        raise AssertionError(f"Negative test '{label}' unexpectedly PASSED!")

    # 1. Depth-4 formula (Sigma-Pi-Sigma-Pi)
    d4 = ("add", ((Fraction(1), ("mul", ((Fraction(1), ("add", ((Fraction(1), ("mul", ((Fraction(1), ("var", 0)),))),))),))),))
    expect_fail("depth-4", [(d4, ("axiom", "fake"))])

    # 2. Non-multilinear Mul gate (x_0 * x_0)
    bad_ml = ("mul", ((Fraction(1), ("var", 0)), (Fraction(1), ("var", 0))))
    expect_fail("non-multilinear-mul", [(bad_ml, ("axiom", "fake"))])

    # 3. Invalid Product multiplying by a variable already occurring in premise
    # Line 0 is bool_sum(p_0_1) = p_0_1 + b_p_0_1 - 1, which contains var 0!
    bad_prod = list(lines[:2]) + [(f_prod(F, [f_var(0), f_var(0)]), ("prod", 0, 0))]
    expect_fail("prod-var-overlap", bad_prod)

    # 4. Invalid Addition coefficient
    bad_add = list(lines[:2]) + [(f_const(F, 1), ("add", 0, Fraction(1), 1, Fraction(1)))]
    expect_fail("bad-add-coeff", bad_add)

    # 5. Unauthorized smuggled axiom (1 = 0 directly)
    expect_fail("smuggled-axiom-1", [(f_const(F, 1), ("axiom", "smuggled"))])

    # 6. Valid derivation not ending in 1
    expect_fail("non-1-conclusion", lines[:-1])

    # 7. Satisfiability check on CLIQUE(3, 2, 2) (k = k' = 2: MUST be satisfiable!)
    # Graph on {0,1,2} with single edge (0,1): 2-clique {0,1}, 2-coloring c(0)=0, c(1)=1, c(2)=0.
    names3, v2id3 = make_var_registry(3, 2, 2)
    assign = {v: 0 for v in names3}
    assign["p_0_1"] = 1
    assign["q_0_0"] = 1
    assign["q_1_1"] = 1
    assign["r_0_0"] = 1
    assign["r_1_1"] = 1
    assign["r_0_2"] = 1
    for v in list(assign.keys()):
        if not v.startswith("b_"):
            assign[f"b_{v}"] = 1 - assign[v]
    _, allowed3 = build_allowed_axioms(QField(), 3, 2, 2, encoding="bar")
    for dn, items in allowed3:
        val = 0
        for mask, coeff in items:
            mon = 1
            for idx, vname in enumerate(names3):
                if (mask >> idx) & 1:
                    mon *= assign[vname]
            val += coeff * mon
        assert val == 0, f"CLIQUE(3,2,2) satisfying assignment violated axiom!"

    print("[Suite 7] All 7 adversarial negative & satisfiability tests PASS")


def main():
    suite1_ast_audit()
    suite2_exact_q_bar()
    suite3_exact_q_one_minus()
    suite4_exact_finite_fields()
    suite5_larger_structural_and_bounds()
    suite6_alon_boppana_separation()
    suite7_negative_tests()
    print("ALL 7 SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
