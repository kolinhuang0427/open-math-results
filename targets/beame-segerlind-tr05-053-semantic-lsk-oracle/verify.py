#!/usr/bin/env python3
"""
Exact, pure-stdlib, zero-float verification suite for:
  targets/beame-segerlind-tr05-053-semantic-lsk-oracle
  (Beame-Pitassi-Segerlind 2005 / ECCC TR05-053 s.5 p.19 / ICALP 2005 / SICOMP 2007)

Verifies with 100% exact integer / Fraction arithmetic:
  Suite 1: Regev LWE parameter bounds (q prime in [100n^3, 200n^3), 4mB+2 < q,
           2^m >= q^{n+1} * 2^{2n}, alpha*q > 2*sqrt(n)) for all n in [2..150].
  Suite 2: Exhaustive truth-table & syntactic tree-like CP/CP_2 derivations for
           all 3-CNF gadgets (7-clause half-adder, 4-clause disjoint-OR,
           18-clause full-adder, 3-clause AND gate, and the 6-line syntactic
           tree-like LS associativity lemma p=r^a, q=a^s |- p*s = r*q).
  Suite 3: Theorem 1 — End-to-end 3-CNF alpha_z(x) (SAT on Enc(0), strictly
           tree-like syntactic CP refutation of Chvatal rank 2 on Enc(1)),
           including the actual n=2 asymptotic regime (q=809, m=34, B=2).
  Suite 4: Theorem 2 — End-to-end split 3-CNF Phi_n(x,y,z) = A_n(x,z) ^ B_n(y,z)
           with ALL of z=(A,u,c1,c2) as propositional variables (strict x/y/z
           partition, A_n SAT on Enc(0), B_n SAT on Enc(1), and strictly
           tree-like syntactic CP_2 (= Th(2)) refutation of total rank 3).
  Suite 5: Theorem 3 — 1-round CG refutation of the low-weight linear polytope Q_z
           (Chvatal rank 1) and exact enumeration check of the Leftover Hash
           Lemma collision-probability identity over F_q.
"""

from collections import defaultdict
from fractions import Fraction
import itertools
import math


# =============================================================================
# 0. Exact Integer Helpers (ZERO float, ZERO /, ZERO **, ZERO pow(), ZERO random)
# =============================================================================

def int_pow(base, exp):
    """Exact integer exponentiation by repeated squaring (avoids ** and pow())."""
    assert isinstance(base, int) and isinstance(exp, int) and exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def ceil_log2(k):
    """Exact ceil(log2(k)) for integer k >= 1."""
    assert k >= 1
    return (k - 1).bit_length()


def is_prime(num):
    """Deterministic exact primality test using math.isqrt."""
    if num < 2:
        return False
    if num in (2, 3):
        return True
    if (num & 1) == 0 or (num % 3) == 0:
        return False
    limit = math.isqrt(num)
    d = 5
    while d <= limit:
        if (num % d) == 0 or (num % (d + 2)) == 0:
            return False
        d += 6
    return True


def next_prime(start):
    cand = start if start >= 2 else 2
    while not is_prime(cand):
        cand += 1
    return cand


class DetGen:
    """Deterministic 31-bit LCG (exact integer arithmetic, zero random module)."""
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_u31(self):
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return self.state

    def randrange(self, bound):
        assert bound > 0
        return self.next_u31() % bound

    def randint(self, lo, hi):
        return lo + self.randrange(hi - lo + 1)


# =============================================================================
# 1. Multilinear Polynomial Inequalities & Independent Syntactic Verifier
# =============================================================================

def normalize(coeffs, rhs):
    clean = {}
    const = 0
    for mon, c in coeffs.items():
        if c == 0:
            continue
        if len(mon) == 0:
            const += c
        else:
            key = tuple(sorted(set(mon)))  # multilinear reduction x_i^2 = x_i
            clean[key] = clean.get(key, 0) + c
    clean = {k: v for k, v in clean.items() if v != 0}
    return clean, rhs - const


def add_lincomb(ineq1, c1, ineq2, c2):
    assert c1 >= 0 and c2 >= 0
    d1, r1 = ineq1
    d2, r2 = ineq2
    out = {}
    if c1:
        for k, v in d1.items():
            out[k] = out.get(k, 0) + c1 * v
    if c2:
        for k, v in d2.items():
            out[k] = out.get(k, 0) + c2 * v
    return normalize(out, c1 * r1 + c2 * r2)


def ls_lift(ineq, var, negated=False):
    """Syntactic LS lift of degree <= 1 inequality p(x) >= r by var or (1 - var)."""
    d, r = ineq
    for mon in d:
        assert len(mon) <= 1, f"LS lift requires degree <= 1, got {mon}"
    out = {}
    if not negated:
        for mon, c in d.items():
            key = tuple(sorted(set(mon + (var,))))
            out[key] = out.get(key, 0) + c
        if r != 0:
            out[(var,)] = out.get((var,), 0) - r
        return normalize(out, 0)
    else:
        for mon, c in d.items():
            out[mon] = out.get(mon, 0) + c
            key = tuple(sorted(set(mon + (var,))))
            out[key] = out.get(key, 0) - c
        if r != 0:
            out[(var,)] = out.get((var,), 0) + r
        return normalize(out, r)


def cg_divide(ineq, divisor):
    """Syntactic Chvatal-Gomory division by positive integer divisor."""
    assert divisor > 0
    d, r = ineq
    out = {}
    for mon, c in d.items():
        assert c % divisor == 0, f"Divisor {divisor} does not divide {c} on {mon}"
        out[mon] = c // divisor
    new_rhs = -((-r) // divisor)  # exact integer ceil(r / divisor)
    return normalize(out, new_rhs)


def clause_to_ineq(lits):
    coeffs = {}
    neg_count = 0
    seen = set()
    for v, is_pos in lits:
        assert v not in seen, f"Duplicate variable {v} in clause"
        seen.add(v)
        if is_pos:
            coeffs[(v,)] = 1
        else:
            coeffs[(v,)] = -1
            neg_count += 1
    return normalize(coeffs, 1 - neg_count)


class ProofBuilder:
    """Builds a syntactic CP (max_deg=1) or CP_2 (max_deg=2) derivation."""
    def __init__(self, axiom_ineqs, max_deg=1):
        self.axiom_ineqs = list(axiom_ineqs)
        self.max_deg = max_deg
        self.steps = []

    def _add(self, ineq, rule, args):
        d, r = ineq
        for mon in d:
            assert len(mon) <= self.max_deg, f"Degree {len(mon)} exceeds {self.max_deg}"
        idx = len(self.steps)
        self.steps.append({"ineq": (d, r), "rule": rule, "args": args})
        return idx

    def axiom(self, ax_idx):
        return self._add(self.axiom_ineqs[ax_idx], "axiom", (ax_idx,))

    def axiom_bool(self, var, upper=False):
        if not upper:
            return self._add(({(var,): 1}, 0), "bool_lb", (var,))
        return self._add(({(var,): -1}, -1), "bool_ub", (var,))

    def lincomb(self, i1, c1, i2, c2):
        res = add_lincomb(self.steps[i1]["ineq"], c1, self.steps[i2]["ineq"], c2)
        return self._add(res, "lincomb", (i1, c1, i2, c2))

    def scale(self, i1, c1):
        assert c1 >= 0
        d1, r1 = self.steps[i1]["ineq"]
        res = normalize({k: c1 * v for k, v in d1.items()}, c1 * r1)
        return self._add(res, "scale", (i1, c1))

    def lift(self, i1, var, negated=False):
        res = ls_lift(self.steps[i1]["ineq"], var, negated=negated)
        return self._add(res, "lift", (i1, var, negated))

    def divide(self, i1, divisor):
        res = cg_divide(self.steps[i1]["ineq"], divisor)
        return self._add(res, "divide", (i1, divisor))

    def sum_list(self, weighted_ids):
        """Balanced binary tree summation (gives O(log K) depth & strict tree-likeness)."""
        assert len(weighted_ids) > 0
        cur = [(idx, w) for idx, w in weighted_ids]
        while len(cur) > 1:
            nxt = []
            for k in range(0, len(cur), 2):
                if k + 1 < len(cur):
                    i1, w1 = cur[k]
                    i2, w2 = cur[k + 1]
                    nxt.append((self.lincomb(i1, w1, i2, w2), 1))
                else:
                    nxt.append(cur[k])
            cur = nxt
        idx, w = cur[0]
        return idx if w == 1 else self.scale(idx, w)


def verify_proof(axiom_ineqs, steps, max_deg=1, require_tree_like=True, target_ineq=None):
    """
    Completely independent syntactic proof verifier.
    Checks every inference rule, multilinearity, degree <= max_deg, strict
    tree-likeness (every step index referenced at most once as a premise),
    CG rank, LS lift rank, total rank, depth, max sparsity, max coefficient,
    and final conclusion (default: 0 >= 1).
    """
    used_count = [0] * len(steps)
    derived = []
    cg_ranks = []
    ls_ranks = []
    tot_ranks = []
    depths = []
    max_coeff = 0
    max_sparsity = 0
    rule_counts = defaultdict(int)

    for idx, st in enumerate(steps):
        rule = st["rule"]
        args = st["args"]
        rule_counts[rule] += 1

        if rule == "axiom":
            (aidx,) = args
            assert 0 <= aidx < len(axiom_ineqs)
            expected = axiom_ineqs[aidx]
            cr, lr, tr, dp = 0, 0, 0, 0
        elif rule == "bool_lb":
            (v,) = args
            expected = ({(v,): 1}, 0)
            cr, lr, tr, dp = 0, 0, 0, 0
        elif rule == "bool_ub":
            (v,) = args
            expected = ({(v,): -1}, -1)
            cr, lr, tr, dp = 0, 0, 0, 0
        elif rule == "scale":
            i1, c1 = args
            assert 0 <= i1 < idx and isinstance(c1, int) and c1 >= 0
            used_count[i1] += 1
            d1, r1 = derived[i1]
            expected = normalize({k: c1 * v for k, v in d1.items()}, c1 * r1)
            cr, lr, tr, dp = cg_ranks[i1], ls_ranks[i1], tot_ranks[i1], depths[i1] + 1
        elif rule == "lincomb":
            i1, c1, i2, c2 = args
            assert 0 <= i1 < idx and 0 <= i2 < idx and i1 != i2
            assert isinstance(c1, int) and c1 >= 0 and isinstance(c2, int) and c2 >= 0
            used_count[i1] += 1
            used_count[i2] += 1
            expected = add_lincomb(derived[i1], c1, derived[i2], c2)
            cr = max(cg_ranks[i1], cg_ranks[i2])
            lr = max(ls_ranks[i1], ls_ranks[i2])
            tr = max(tot_ranks[i1], tot_ranks[i2])
            dp = max(depths[i1], depths[i2]) + 1
        elif rule == "lift":
            i1, var, neg = args
            assert 0 <= i1 < idx and isinstance(neg, bool)
            used_count[i1] += 1
            expected = ls_lift(derived[i1], var, negated=neg)
            cr = cg_ranks[i1]
            lr = ls_ranks[i1] + 1
            tr = tot_ranks[i1] + 1
            dp = depths[i1] + 1
        elif rule == "divide":
            i1, div = args
            assert 0 <= i1 < idx and isinstance(div, int) and div > 0
            used_count[i1] += 1
            expected = cg_divide(derived[i1], div)
            cr = cg_ranks[i1] + 1
            lr = ls_ranks[i1]
            tr = tot_ranks[i1] + 1
            dp = depths[i1] + 1
        else:
            raise ValueError(f"Unknown rule {rule}")

        assert st["ineq"] == expected, f"Step {idx} ({rule}) mismatch"
        d, r = expected
        max_sparsity = max(max_sparsity, len(d))
        for mon, c in d.items():
            assert 1 <= len(mon) <= max_deg, f"Step {idx} degree {len(mon)} > {max_deg}"
            assert tuple(sorted(set(mon))) == mon, f"Step {idx} non-multilinear {mon}"
            max_coeff = max(max_coeff, abs(c))
        max_coeff = max(max_coeff, abs(r))
        derived.append(expected)
        cg_ranks.append(cr)
        ls_ranks.append(lr)
        tot_ranks.append(tr)
        depths.append(dp)

    if require_tree_like:
        for idx, cnt in enumerate(used_count[:-1]):
            assert cnt <= 1, f"Non-tree-like: step {idx} used {cnt} times"
        assert used_count[-1] == 0, "Final step must be root"

    final = derived[-1]
    if target_ineq is None:
        assert final[0] == {} and final[1] >= 1, f"Final line not contradiction: {final}"
    else:
        assert final == target_ineq, f"Final line {final} != expected {target_ineq}"

    return {
        "steps": len(steps),
        "max_cg_rank": max(cg_ranks),
        "max_ls_rank": max(ls_ranks),
        "max_total_rank": max(tot_ranks),
        "depth": depths[-1],
        "max_sparsity": max_sparsity,
        "max_coeff": max_coeff,
        "max_coeff_bits": max_coeff.bit_length(),
        "rules": dict(rule_counts),
        "final": final,
    }


# =============================================================================
# 2. 3-CNF Builder and Tree-Like Gadget Derivations
# =============================================================================

class CNFBuilder:
    def __init__(self):
        self.num_vars = 0
        self.var_group = {}
        self.clauses = []
        self.clause_side = []

    def new_var(self, group):
        v = self.num_vars
        self.num_vars += 1
        self.var_group[v] = group
        return v

    def new_bits(self, count, group):
        return [self.new_var(group) for _ in range(count)]

    def add_clause(self, lits, side):
        assert 1 <= len(lits) <= 3, f"Clause width {len(lits)} > 3"
        for v, _ in lits:
            g = self.var_group[v]
            if side == "A":
                assert g in ("x", "z"), f"Side A clause uses {g}-variable"
            elif side == "B":
                assert g in ("y", "z"), f"Side B clause uses {g}-variable"
        idx = len(self.clauses)
        self.clauses.append(list(lits))
        self.clause_side.append(side)
        return idx

    def clause_ineqs(self):
        return [clause_to_ineq(c) for c in self.clauses]

    def add_const_bit(self, val, group, side):
        v = self.new_var(group)
        if val == 0:
            c = self.add_clause([(v, False)], side)
            return v, ("const0", v, c)
        c = self.add_clause([(v, True)], side)
        return v, ("const1", v, c)

    def add_half_adder(self, a, b, group, side):
        u = self.new_var(group)
        v = self.new_var(group)
        c1 = self.add_clause([(a, True), (v, False)], side)
        c2 = self.add_clause([(b, True), (v, False)], side)
        c3 = self.add_clause([(a, False), (b, False), (v, True)], side)
        c4 = self.add_clause([(a, True), (b, True), (u, False)], side)
        c5 = self.add_clause([(u, False), (v, False)], side)
        c6 = self.add_clause([(a, False), (u, True), (v, True)], side)
        c7 = self.add_clause([(b, False), (u, True), (v, True)], side)
        return u, v, ("half_adder", a, b, u, v, (c1, c2, c3, c4, c5, c6, c7))

    def add_disjoint_or(self, v1, v2, group, side):
        cp = self.new_var(group)
        c1 = self.add_clause([(v1, True), (v2, True), (cp, False)], side)
        c2 = self.add_clause([(v1, False), (cp, True)], side)
        c3 = self.add_clause([(v2, False), (cp, True)], side)
        c4 = self.add_clause([(v1, False), (v2, False)], side)
        return cp, ("disjoint_or", v1, v2, cp, (c1, c2, c3, c4))

    def add_full_adder(self, a, b, cin, group, side):
        u, v1, ha1 = self.add_half_adder(a, b, group, side)
        s, v2, ha2 = self.add_half_adder(u, cin, group, side)
        cout, dor = self.add_disjoint_or(v1, v2, group, side)
        return s, cout, ("full_adder", a, b, cin, s, cout, ha1, ha2, dor)

    def add_ripple_adder(self, X_bits, Y_bits, group, side):
        W = len(X_bits)
        assert len(Y_bits) == W
        c0, g_c0 = self.add_const_bit(0, group, side)
        Z_bits = []
        fas = []
        cin = c0
        for t in range(W):
            s, cout, fa = self.add_full_adder(X_bits[t], Y_bits[t], cin, group, side)
            Z_bits.append(s)
            fas.append(fa)
            cin = cout
        c_no_ovf = self.add_clause([(cin, False)], side)
        return Z_bits, ("ripple", W, X_bits, Y_bits, Z_bits, g_c0, fas, cin, c_no_ovf)

    def add_bits_equal(self, X_bits, Y_bits, side):
        assert len(X_bits) == len(Y_bits)
        pairs = []
        for x, y in zip(X_bits, Y_bits):
            c1 = self.add_clause([(x, True), (y, False)], side)
            c2 = self.add_clause([(y, True), (x, False)], side)
            pairs.append((c1, c2))
        return ("bits_eq", X_bits, Y_bits, pairs)

    def add_and_gate(self, a, b, group, side):
        p = self.new_var(group)
        c1 = self.add_clause([(a, True), (p, False)], side)
        c2 = self.add_clause([(b, True), (p, False)], side)
        c3 = self.add_clause([(p, True), (a, False), (b, False)], side)
        return p, ("and_gate", a, b, p, (c1, c2, c3))

    def add_const_int(self, val, W, group, side):
        assert 0 <= val < (1 << W)
        bits, gadgets = [], []
        for t in range(W):
            bv = (val >> t) & 1
            v, g = self.add_const_bit(bv, group, side)
            bits.append(v)
            gadgets.append((bv, g))
        return bits, ("const_int", val, W, bits, gadgets)

    def add_sum_of_ints(self, int_bit_lists, W, group, side):
        assert len(int_bit_lists) >= 1
        cur = int_bit_lists[0]
        ripples = []
        for nxt in int_bit_lists[1:]:
            cur, rip = self.add_ripple_adder(cur, nxt, group, side)
            ripples.append(rip)
        return cur, ("sum_ints", W, int_bit_lists, cur, ripples)

    def add_const_times_bit(self, C, bit_var, W, group, side):
        assert 0 <= C < (1 << W)
        bits, zero_gads = [], []
        for t in range(W):
            if (C >> t) & 1:
                bits.append(bit_var)
                zero_gads.append(None)
            else:
                z, g = self.add_const_bit(0, group, side)
                bits.append(z)
                zero_gads.append(g)
        return bits, ("const_times_bit", C, bit_var, W, bits, zero_gads)

    def pad_shift_bits(self, src_bits, shift, W, group, side):
        assert shift + len(src_bits) <= W
        bits, zero_gads = [], []
        for t in range(W):
            if shift <= t < shift + len(src_bits):
                bits.append(src_bits[t - shift])
                zero_gads.append(None)
            else:
                z, g = self.add_const_bit(0, group, side)
                bits.append(z)
                zero_gads.append(g)
        return bits, ("pad_shift", src_bits, shift, W, bits, zero_gads)


def derive_const_bit(pb, g, sign):
    kind, v, c = g
    if kind == "const0":
        return pb.axiom_bool(v, upper=False) if sign == 1 else pb.axiom(c)
    return pb.axiom(c) if sign == 1 else pb.axiom_bool(v, upper=True)


def derive_half_adder(pb, g, sign):
    _, a, b, u, v, (c1, c2, c3, c4, c5, c6, c7) = g
    if sign == 1:
        l = pb.sum_list([
            (pb.axiom(c1), 2),
            (pb.axiom(c2), 2),
            (pb.axiom(c4), 1),
            (pb.axiom(c5), 2),
        ])
        return pb.divide(l, 3)
    l = pb.sum_list([
        (pb.axiom(c6), 1),
        (pb.axiom(c7), 1),
        (pb.axiom(c3), 1),
        (pb.axiom_bool(v, upper=False), 1),
    ])
    return pb.divide(l, 2)


def derive_disjoint_or(pb, g, sign):
    _, v1, v2, cp, (c1, c2, c3, c4) = g
    if sign == 1:
        return pb.axiom(c1)
    l = pb.sum_list([(pb.axiom(c2), 1), (pb.axiom(c3), 1), (pb.axiom(c4), 1)])
    return pb.divide(l, 2)


def derive_full_adder(pb, g, sign):
    _, a, b, cin, s, cout, ha1, ha2, dor = g
    return pb.sum_list([
        (derive_half_adder(pb, ha1, sign), 1),
        (derive_half_adder(pb, ha2, sign), 1),
        (derive_disjoint_or(pb, dor, sign), 2),
    ])


def derive_ripple_adder(pb, g, sign):
    _, W, X_bits, Y_bits, Z_bits, g_c0, fas, cout_last, c_no_ovf = g
    terms = [(derive_full_adder(pb, fas[t], sign), 1 << t) for t in range(W)]
    terms.append((derive_const_bit(pb, g_c0, -sign), 1))
    if sign == 1:
        terms.append((pb.axiom_bool(cout_last, upper=False), 1 << W))
    else:
        terms.append((pb.axiom(c_no_ovf), 1 << W))
    return pb.sum_list(terms)


def derive_bits_eq(pb, g, sign):
    _, X_bits, Y_bits, pairs = g
    return pb.sum_list([(pb.axiom(c1 if sign == 1 else c2), 1 << t) for t, (c1, c2) in enumerate(pairs)])


def derive_const_int(pb, g, sign):
    _, val, W, bits, gadgets = g
    return pb.sum_list([(derive_const_bit(pb, cg, sign), 1 << t) for t, (_, cg) in enumerate(gadgets)])


def derive_const_times_bit(pb, g, sign):
    _, C, bit_var, W, bits, zero_gads = g
    terms = [(derive_const_bit(pb, zg, sign), 1 << t) for t, zg in enumerate(zero_gads) if zg is not None]
    if not terms:
        return pb.scale(pb.axiom_bool(bit_var, upper=False), 0)
    return pb.sum_list(terms)


def derive_pad_shift(pb, g, sign):
    _, src_bits, shift, W, bits, zero_gads = g
    terms = [(derive_const_bit(pb, zg, sign), 1 << t) for t, zg in enumerate(zero_gads) if zg is not None]
    if not terms:
        return pb.scale(pb.axiom_bool(src_bits[0], upper=False), 0)
    return pb.sum_list(terms)


def derive_sum_of_ints(pb, g, sign):
    _, W, int_bit_lists, out_bits, ripples = g
    if not ripples:
        return pb.scale(pb.axiom_bool(out_bits[0], upper=False), 0)
    return pb.sum_list([(derive_ripple_adder(pb, rip, sign), 1) for rip in ripples])


def derive_and_quad(pb, g, sign):
    """3-line syntactic LS derivation of p - a*b >= 0 (sign=+1) or a*b - p >= 0 (sign=-1)."""
    _, a, b, p, (c1, c2, c3) = g
    if sign == 1:
        l1 = pb.lift(pb.axiom(c3), a, negated=False)
        l2 = pb.lift(pb.axiom_bool(p, upper=False), a, negated=True)
        return pb.lincomb(l1, 1, l2, 1)
    l1 = pb.lift(pb.axiom(c1), b, negated=False)
    l2 = pb.lift(pb.axiom(c2), b, negated=True)
    return pb.lincomb(l1, 1, l2, 1)


def derive_assoc_quad(pb, g_p, g_q, sign):
    """6-line syntactic LS associativity lemma: p=r^a, q=a^s |- p*s = r*q."""
    _, r, a1, p, (a_r_p, a_a_p, a_p_ra) = g_p
    _, a2, s, q, (b_a_q, b_s_q, b_q_as) = g_q
    assert a1 == a2
    a = a1
    if sign == 1:
        l1 = pb.lift(pb.axiom(a_p_ra), q, negated=False)
        l2 = pb.lift(pb.axiom(b_a_q), a, negated=True)
        l3 = pb.lift(pb.axiom(b_s_q), p, negated=False)
        return pb.sum_list([(l1, 1), (l2, 1), (l3, 1)])
    l1 = pb.lift(pb.axiom(b_q_as), p, negated=False)
    l2 = pb.lift(pb.axiom(a_a_p), a, negated=True)
    l3 = pb.lift(pb.axiom(a_r_p), q, negated=False)
    return pb.sum_list([(l1, 1), (l2, 1), (l3, 1)])


# =============================================================================
# 3. Witness Evaluators
# =============================================================================

def eval_const_bit(assign, g):
    kind, v, _ = g
    assign[v] = 0 if kind == "const0" else 1

def eval_half_adder(assign, g):
    _, a, b, u, v, _ = g
    s = assign[a] + assign[b]
    assign[u] = s & 1
    assign[v] = (s >> 1) & 1

def eval_disjoint_or(assign, g):
    _, v1, v2, cp, _ = g
    assert assign[v1] + assign[v2] <= 1
    assign[cp] = assign[v1] + assign[v2]

def eval_full_adder(assign, g):
    _, a, b, cin, s, cout, ha1, ha2, dor = g
    eval_half_adder(assign, ha1)
    eval_half_adder(assign, ha2)
    eval_disjoint_or(assign, dor)

def eval_const_int(assign, g):
    for _, cg in g[4]:
        eval_const_bit(assign, cg)

def eval_const_times_bit(assign, g):
    for zg in g[5]:
        if zg is not None:
            eval_const_bit(assign, zg)

def eval_pad_shift(assign, g):
    for zg in g[5]:
        if zg is not None:
            eval_const_bit(assign, zg)

def eval_ripple(assign, g):
    _, W, X_bits, Y_bits, Z_bits, g_c0, fas, cout_last, _ = g
    eval_const_bit(assign, g_c0)
    for fa in fas:
        eval_full_adder(assign, fa)
    assert assign[cout_last] == 0

def eval_sum_ints(assign, g):
    for rip in g[4]:
        eval_ripple(assign, rip)

def eval_and_gate(assign, g):
    _, a, b, p, _ = g
    assign[p] = assign[a] & assign[b]

def assert_cnf_sat(clauses, assign):
    for idx, cl in enumerate(clauses):
        ok = any((assign[v] == 1 if pos else assign[v] == 0) for v, pos in cl)
        assert ok, f"Clause {idx} falsified: {cl}"


# =============================================================================
# Suite 1: Exact Regev LWE Parameter Inequalities (n = 2 .. 150)
# =============================================================================

def suite_1_parameters():
    print("[Suite 1] Exact Regev LWE parameter bounds for all n in [2..150]...")
    for n in range(2, 151):
        n3 = n * n * n
        q = next_prime(100 * n3)
        assert 100 * n3 <= q < 200 * n3 and is_prime(q) and (q & 1) == 1
        L_q = ceil_log2(q)
        assert (1 << (L_q - 1)) < q <= (1 << L_q)
        m = (n + 1) * L_q + 2 * n
        B = n
        # Decryption gap: 4*m*B + 2 < q
        assert 4 * m * B + 2 < q, f"Failed gap at n={n}"
        half_q = q // 2
        assert half_q - 2 * m * B >= 1
        assert half_q + 2 * m * B <= q - 1
        assert half_q - m * B > 0
        # Leftover Hash Lemma: 2^m >= q^{n+1} * 2^{2n}
        # Equivalently (since q <= 2^{L_q}): m >= (n+1)*L_q + 2n
        assert (1 << m) >= int_pow(q, n + 1) * (1 << (2 * n))
        # Regev Theorem 1.1 noise rate: alpha*q = 3*sqrt(n) > 2*sqrt(n) and alpha < 1
        assert 9 * n > 4 * n and 9 * n < q * q
        # Exact shift bounds for w_i and k_3
        assert B < q - 1
        assert n * (q - 1) * (q - 1) + B < n * q * q
        assert half_q + m * B < q
    print("  [OK] All parameter inequalities verified exactly for n = 2..150.")


# =============================================================================
# Suite 2: Exhaustive Gadget Truth Tables & CP / CP_2 Derivations
# =============================================================================

def suite_2_gadgets():
    print("[Suite 2] Exhaustive gadget truth tables & tree-like CP/CP_2 proofs...")

    # 2a. Half-adder: a + b = u + 2*v
    cnf = CNFBuilder()
    a, b = cnf.new_var("x"), cnf.new_var("x")
    u, v, ha = cnf.add_half_adder(a, b, "x", "A")
    for bits in itertools.product((0, 1), repeat=4):
        asgn = {a: bits[0], b: bits[1], u: bits[2], v: bits[3]}
        sat = all(any((asgn[vr] == 1 if pos else asgn[vr] == 0) for vr, pos in cl) for cl in cnf.clauses)
        assert sat == (bits[0] + bits[1] == bits[2] + 2 * bits[3])
    for sign, tgt in [(+1, ({(a,): 1, (b,): 1, (u,): -1, (v,): -2}, 0)),
                      (-1, ({(a,): -1, (b,): -1, (u,): 1, (v,): 2}, 0))]:
        pb = ProofBuilder(cnf.clause_ineqs(), max_deg=1)
        derive_half_adder(pb, ha, sign)
        st = verify_proof(cnf.clause_ineqs(), pb.steps, max_deg=1, target_ineq=tgt)
        assert st["max_cg_rank"] == 1 and st["max_ls_rank"] == 0

    # 2b. Disjoint-OR: v1 + v2 = cp (with v1*v2 = 0)
    cnf = CNFBuilder()
    v1, v2 = cnf.new_var("x"), cnf.new_var("x")
    cp, dor = cnf.add_disjoint_or(v1, v2, "x", "A")
    for bits in itertools.product((0, 1), repeat=3):
        asgn = {v1: bits[0], v2: bits[1], cp: bits[2]}
        sat = all(any((asgn[vr] == 1 if pos else asgn[vr] == 0) for vr, pos in cl) for cl in cnf.clauses)
        assert sat == (bits[0] + bits[1] == bits[2] and bits[0] + bits[1] <= 1)
    for sign, tgt, exp_rk in [(+1, ({(v1,): 1, (v2,): 1, (cp,): -1}, 0), 0),
                              (-1, ({(v1,): -1, (v2,): -1, (cp,): 1}, 0), 1)]:
        pb = ProofBuilder(cnf.clause_ineqs(), max_deg=1)
        derive_disjoint_or(pb, dor, sign)
        st = verify_proof(cnf.clause_ineqs(), pb.steps, max_deg=1, target_ineq=tgt)
        assert st["max_cg_rank"] == exp_rk and st["max_ls_rank"] == 0

    # 2c. Full-adder: a + b + cin = s + 2*cout (18 clauses, Chvatal rank 1)
    cnf = CNFBuilder()
    a, b, cin = cnf.new_var("x"), cnf.new_var("x"), cnf.new_var("x")
    s, cout, fa = cnf.add_full_adder(a, b, cin, "x", "A")
    assert len(cnf.clauses) == 18
    for bits in itertools.product((0, 1), repeat=3):
        asgn = {a: bits[0], b: bits[1], cin: bits[2]}
        eval_full_adder(asgn, fa)
        assert_cnf_sat(cnf.clauses, asgn)
        assert asgn[a] + asgn[b] + asgn[cin] == asgn[s] + 2 * asgn[cout]
    for sign, tgt in [(+1, ({(a,): 1, (b,): 1, (cin,): 1, (s,): -1, (cout,): -2}, 0)),
                      (-1, ({(a,): -1, (b,): -1, (cin,): -1, (s,): 1, (cout,): 2}, 0))]:
        pb = ProofBuilder(cnf.clause_ineqs(), max_deg=1)
        derive_full_adder(pb, fa, sign)
        st = verify_proof(cnf.clause_ineqs(), pb.steps, max_deg=1, target_ineq=tgt)
        assert st["max_cg_rank"] == 1 and st["max_ls_rank"] == 0

    # 2d. AND gate & 6-line syntactic tree-like LS Associativity Lemma (p=r^a, q=a^s |- p*s = r*q)
    cnf = CNFBuilder()
    r = cnf.new_var("x")
    a = cnf.new_var("z")
    s = cnf.new_var("y")
    p, gp = cnf.add_and_gate(r, a, "x", "A")
    q, gq = cnf.add_and_gate(a, s, "y", "B")
    # Exhaustive check on all 2^5 assignments
    for bits in itertools.product((0, 1), repeat=5):
        asgn = {r: bits[0], a: bits[1], s: bits[2], p: bits[3], q: bits[4]}
        sat = all(any((asgn[vr] == 1 if pos else asgn[vr] == 0) for vr, pos in cl) for cl in cnf.clauses)
        if sat:
            assert asgn[p] == (asgn[r] & asgn[a]) and asgn[q] == (asgn[a] & asgn[s])
            assert asgn[p] * asgn[s] == asgn[r] * asgn[q]
    # Syntactic verification of AND gate degree-2 equality (3 lines, LS rank 1, CG rank 0)
    for sign, tgt in [(+1, ({(p,): 1, tuple(sorted((r, a))): -1}, 0)),
                      (-1, ({(p,): -1, tuple(sorted((r, a))): 1}, 0))]:
        pb = ProofBuilder(cnf.clause_ineqs(), max_deg=2)
        derive_and_quad(pb, gp, sign)
        st = verify_proof(cnf.clause_ineqs(), pb.steps, max_deg=2, target_ineq=tgt)
        assert st["max_cg_rank"] == 0 and st["max_ls_rank"] == 1
    # Syntactic verification of 6-line LS associativity lemma (LS rank 1, CG rank 0)
    m_ps = tuple(sorted((p, s)))
    m_rq = tuple(sorted((r, q)))
    for sign, tgt in [(+1, ({m_ps: 1, m_rq: -1}, 0)),
                      (-1, ({m_ps: -1, m_rq: 1}, 0))]:
        pb = ProofBuilder(cnf.clause_ineqs(), max_deg=2)
        derive_assoc_quad(pb, gp, gq, sign)
        st = verify_proof(cnf.clause_ineqs(), pb.steps, max_deg=2, target_ineq=tgt)
        assert st["max_cg_rank"] == 0 and st["max_ls_rank"] == 1 and st["max_total_rank"] == 1
    print("  [OK] All 3-CNF gadgets and 6-line LS associativity lemma verified exhaustively.")


# =============================================================================
# Suite 3: Theorem 1 — Tree-Like Syntactic CP Refutation of alpha_z(x) (Rank 2)
# =============================================================================

def run_theorem_1_instance(n, m, q, B, seed):
    assert is_prime(q) and 4 * m * B + 2 < q
    rng = DetGen(seed)
    A = [[rng.randrange(q) for _ in range(n)] for _ in range(m)]
    s_star = [rng.randrange(q) for _ in range(n)]
    e_star = [rng.randint(-B, B) for _ in range(m)]
    u = [(sum(A[i][j] * s_star[j] for j in range(n)) + e_star[i]) % q for i in range(m)]

    for bit in (0, 1):
        r0 = [rng.randint(0, 1) for _ in range(m)]
        c1 = [sum(A[i][j] * r0[i] for i in range(m)) % q for j in range(n)]
        c2 = (sum(u[i] * r0[i] for i in range(m)) + bit * (q // 2)) % q

        L_m = ceil_log2(m)
        W = ceil_log2(2 * m * q + q + 1)
        cnf = CNFBuilder()
        r_vars = cnf.new_bits(m, "x")
        k1_vars = [cnf.new_bits(L_m, "x") for _ in range(n)]
        k2_vars = cnf.new_bits(L_m, "x")

        def encode_lin_eq(coeffs, c_const, k_bits):
            lhs_terms, lhs_gads = [], []
            for i in range(m):
                tb, tg = cnf.add_const_times_bit(coeffs[i], r_vars[i], W, "x", "A")
                lhs_terms.append(tb); lhs_gads.append(tg)
            lhs_out, lhs_sum = cnf.add_sum_of_ints(lhs_terms, W, "x", "A")
            rhs_terms, rhs_gads = [], []
            cb, cg = cnf.add_const_int(c_const, W, "x", "A")
            rhs_terms.append(cb); rhs_gads.append(("const_int", cg))
            for b in range(L_m):
                tb, tg = cnf.add_const_times_bit(q * (1 << b), k_bits[b], W, "x", "A")
                rhs_terms.append(tb); rhs_gads.append(("ctb", tg))
            rhs_out, rhs_sum = cnf.add_sum_of_ints(rhs_terms, W, "x", "A")
            eq_g = cnf.add_bits_equal(lhs_out, rhs_out, "A")
            return (lhs_gads, lhs_sum, rhs_gads, rhs_sum, eq_g)

        eq1_gads = [encode_lin_eq([A[i][j] for i in range(m)], c1[j], k1_vars[j]) for j in range(n)]
        eq2_gad = encode_lin_eq(u, c2, k2_vars)

        if bit == 0:
            assign = {}
            for i in range(m):
                assign[r_vars[i]] = r0[i]
            for j in range(n):
                kj = (sum(A[i][j] * r0[i] for i in range(m)) - c1[j]) // q
                assert 0 <= kj < (1 << L_m)
                for b in range(L_m):
                    assign[k1_vars[j][b]] = (kj >> b) & 1
            k2v = (sum(u[i] * r0[i] for i in range(m)) - c2) // q
            assert 0 <= k2v < (1 << L_m)
            for b in range(L_m):
                assign[k2_vars[b]] = (k2v >> b) & 1
            for lhs_gads, lhs_sum, rhs_gads, rhs_sum, _ in eq1_gads + [eq2_gad]:
                for tg in lhs_gads:
                    eval_const_times_bit(assign, tg)
                eval_sum_ints(assign, lhs_sum)
                for kind, tg in rhs_gads:
                    if kind == "const_int":
                        eval_const_int(assign, tg)
                    else:
                        eval_const_times_bit(assign, tg)
                eval_sum_ints(assign, rhs_sum)
            assert_cnf_sat(cnf.clauses, assign)
        else:
            ineqs = cnf.clause_ineqs()
            pb = ProofBuilder(ineqs, max_deg=1)

            def derive_eq(eq_gad, sign):
                lhs_gads, lhs_sum, rhs_gads, rhs_sum, bits_eq = eq_gad
                terms = [(derive_const_times_bit(pb, tg, -sign), 1) for tg in lhs_gads]
                terms.append((derive_sum_of_ints(pb, lhs_sum, sign), 1))
                terms.append((derive_bits_eq(pb, bits_eq, sign), 1))
                terms.append((derive_sum_of_ints(pb, rhs_sum, -sign), 1))
                for kind, tg in rhs_gads:
                    if kind == "const_int":
                        terms.append((derive_const_int(pb, tg, sign), 1))
                    else:
                        terms.append((derive_const_times_bit(pb, tg, sign), 1))
                return pb.sum_list(terms)

            t1 = [(derive_eq(eq2_gad, +1), 1)]
            for j in range(n):
                if s_star[j] > 0:
                    t1.append((derive_eq(eq1_gads[j], -1), s_star[j]))
            for i in range(m):
                if e_star[i] > 0:
                    t1.append((pb.axiom_bool(r_vars[i], upper=True), e_star[i]))
                elif e_star[i] < 0:
                    t1.append((pb.axiom_bool(r_vars[i], upper=False), -e_star[i]))
            line_ub_div = pb.divide(pb.sum_list(t1), q)

            t2 = [(derive_eq(eq2_gad, -1), 1)]
            for j in range(n):
                if s_star[j] > 0:
                    t2.append((derive_eq(eq1_gads[j], +1), s_star[j]))
            for i in range(m):
                if e_star[i] > 0:
                    t2.append((pb.axiom_bool(r_vars[i], upper=False), e_star[i]))
                elif e_star[i] < 0:
                    t2.append((pb.axiom_bool(r_vars[i], upper=True), -e_star[i]))
            line_lb_div = pb.divide(pb.sum_list(t2), q)

            pb.lincomb(line_ub_div, 1, line_lb_div, 1)
            st = verify_proof(ineqs, pb.steps, max_deg=1, require_tree_like=True)
            assert st["max_cg_rank"] == 2 and st["max_ls_rank"] == 0 and st["max_total_rank"] == 2
            print(f"  [OK] (n={n}, m={m}, q={q}, B={B}): 3-CNF ({cnf.num_vars} vars, {len(cnf.clauses)} cls), "
                  f"Enc(0)=SAT, Enc(1)=tree-CP ({st['steps']} steps, CG-rank={st['max_cg_rank']}, "
                  f"depth={st['depth']}, max_bits={st['max_coeff_bits']})")


def suite_3_theorem_1():
    print("[Suite 3] Theorem 1 — Tree-like syntactic CP refutation of alpha_z(x)...")
    run_theorem_1_instance(n=2, m=6, q=67, B=2, seed=101)
    run_theorem_1_instance(n=3, m=10, q=101, B=2, seed=202)
    # Full asymptotic n=2 regime: q=next_prime(800)=809, L_q=10, m=3*10+4=34, B=2!
    run_theorem_1_instance(n=2, m=34, q=809, B=2, seed=303)


# =============================================================================
# Suite 4: Theorem 2 — Tree-Like Syntactic CP_2 (= Th(2)) Refutation of Phi_n
# =============================================================================

def run_theorem_2_instance(n, m, q, B, seed):
    assert is_prime(q) and 4 * m * B + 2 < q
    L_q = ceil_log2(q)
    L_m = ceil_log2(m)
    L_B = ceil_log2(2 * B + 1)
    L_w = ceil_log2(n * q + 3)
    L_d = ceil_log2(2 * m * B + 1)
    L_k3 = ceil_log2(n * q + 4)

    W1 = ceil_log2(2 * m * (1 << L_q) + q * (1 << L_m) + 1)
    W2 = ceil_log2(n * (1 << (2 * L_q)) + (1 << L_B) + 2 * q + (1 << L_q) + B + q * (1 << L_w) + 1)
    W3 = ceil_log2((1 << L_q) + q * (n * q + 2) + n * (1 << (2 * L_q)) + q + (1 << L_d) + q * (1 << L_k3) + 1)
    W_B = L_B + 1
    W_d = L_d + 1

    cnf = CNFBuilder()
    A_vars = [[cnf.new_bits(L_q, "z") for _ in range(n)] for _ in range(m)]
    u_vars = [cnf.new_bits(L_q, "z") for _ in range(m)]
    c1_vars = [cnf.new_bits(L_q, "z") for _ in range(n)]
    c2_vars = cnf.new_bits(L_q, "z")

    # Side A: A_n(x, z)
    r_vars = cnf.new_bits(m, "x")
    k1_vars = [cnf.new_bits(L_m, "x") for _ in range(n)]
    k2_vars = cnf.new_bits(L_m, "x")

    p_vars = [[[None] * L_q for _ in range(n)] for _ in range(m)]
    p_gads = [[[None] * L_q for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for a in range(L_q):
                pv, pg = cnf.add_and_gate(r_vars[i], A_vars[i][j][a], "x", "A")
                p_vars[i][j][a] = pv; p_gads[i][j][a] = pg

    E1_gads = []
    for j in range(n):
        lhs_terms, lhs_ps = [], []
        for i in range(m):
            tb, tg = cnf.pad_shift_bits(p_vars[i][j], 0, W1, "x", "A")
            lhs_terms.append(tb); lhs_ps.append(tg)
        lhs_out, lhs_sum = cnf.add_sum_of_ints(lhs_terms, W1, "x", "A")
        rhs_terms, rhs_gads = [], []
        cb, cg = cnf.pad_shift_bits(c1_vars[j], 0, W1, "x", "A")
        rhs_terms.append(cb); rhs_gads.append(("pad", cg))
        for b in range(L_m):
            tb, tg = cnf.add_const_times_bit(q * (1 << b), k1_vars[j][b], W1, "x", "A")
            rhs_terms.append(tb); rhs_gads.append(("ctb", tg))
        rhs_out, rhs_sum = cnf.add_sum_of_ints(rhs_terms, W1, "x", "A")
        eq_g = cnf.add_bits_equal(lhs_out, rhs_out, "A")
        E1_gads.append((lhs_ps, lhs_sum, rhs_gads, rhs_sum, eq_g))

    g_vars = [[None] * L_q for _ in range(m)]
    g_gads = [[None] * L_q for _ in range(m)]
    for i in range(m):
        for a in range(L_q):
            gv, gg = cnf.add_and_gate(r_vars[i], u_vars[i][a], "x", "A")
            g_vars[i][a] = gv; g_gads[i][a] = gg

    e2_lhs_terms, e2_lhs_ps = [], []
    for i in range(m):
        tb, tg = cnf.pad_shift_bits(g_vars[i], 0, W1, "x", "A")
        e2_lhs_terms.append(tb); e2_lhs_ps.append(tg)
    e2_lhs_out, e2_lhs_sum = cnf.add_sum_of_ints(e2_lhs_terms, W1, "x", "A")
    e2_rhs_terms, e2_rhs_gads = [], []
    cb, cg = cnf.pad_shift_bits(c2_vars, 0, W1, "x", "A")
    e2_rhs_terms.append(cb); e2_rhs_gads.append(("pad", cg))
    for b in range(L_m):
        tb, tg = cnf.add_const_times_bit(q * (1 << b), k2_vars[b], W1, "x", "A")
        e2_rhs_terms.append(tb); e2_rhs_gads.append(("ctb", tg))
    e2_rhs_out, e2_rhs_sum = cnf.add_sum_of_ints(e2_rhs_terms, W1, "x", "A")
    e2_eq = cnf.add_bits_equal(e2_lhs_out, e2_rhs_out, "A")
    E2_gad = (e2_lhs_ps, e2_lhs_sum, e2_rhs_gads, e2_rhs_sum, e2_eq)

    # Side B: B_n(y, z)
    s_vars = [cnf.new_bits(L_q, "y") for _ in range(n)]
    et_vars = [cnf.new_bits(L_B, "y") for _ in range(m)]
    delta_vars = [cnf.new_bits(L_B, "y") for _ in range(m)]
    wt_vars = [cnf.new_bits(L_w, "y") for _ in range(m)]
    dt_vars = cnf.new_bits(L_d, "y")
    gamma_vars = cnf.new_bits(L_d, "y")
    k3t_vars = cnf.new_bits(L_k3, "y")

    e_range_gads = []
    for i in range(m):
        eb, eg = cnf.pad_shift_bits(et_vars[i], 0, W_B, "y", "B")
        db, dg = cnf.pad_shift_bits(delta_vars[i], 0, W_B, "y", "B")
        s_out, s_sum = cnf.add_sum_of_ints([eb, db], W_B, "y", "B")
        c2B, g2B = cnf.add_const_int(2 * B, W_B, "y", "B")
        eq_g = cnf.add_bits_equal(s_out, c2B, "B")
        e_range_gads.append((eg, dg, s_sum, g2B, eq_g))

    dtb, dtg = cnf.pad_shift_bits(dt_vars, 0, W_d, "y", "B")
    gmb, gmg = cnf.pad_shift_bits(gamma_vars, 0, W_d, "y", "B")
    d_out, d_sum = cnf.add_sum_of_ints([dtb, gmb], W_d, "y", "B")
    c2mB, g2mB = cnf.add_const_int(2 * m * B, W_d, "y", "B")
    d_eq = cnf.add_bits_equal(d_out, c2mB, "B")
    d_range_gad = (dtg, gmg, d_sum, g2mB, d_eq)

    q_vars = [[[[None] * L_q for _ in range(L_q)] for _ in range(n)] for _ in range(m)]
    q_gads = [[[[None] * L_q for _ in range(L_q)] for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for a in range(L_q):
                for b in range(L_q):
                    qv, qg = cnf.add_and_gate(A_vars[i][j][a], s_vars[j][b], "y", "B")
                    q_vars[i][j][a][b] = qv; q_gads[i][j][a][b] = qg

    E3_gads = []
    for i in range(m):
        lhs_terms, lhs_gads = [], []
        for j in range(n):
            for b in range(L_q):
                col = [q_vars[i][j][a][b] for a in range(L_q)]
                tb, tg = cnf.pad_shift_bits(col, b, W2, "y", "B")
                lhs_terms.append(tb); lhs_gads.append(("pad", tg))
        eb, eg = cnf.pad_shift_bits(et_vars[i], 0, W2, "y", "B")
        lhs_terms.append(eb); lhs_gads.append(("pad", eg))
        c2q, g2q = cnf.add_const_int(2 * q, W2, "y", "B")
        lhs_terms.append(c2q); lhs_gads.append(("const_int", g2q))
        lhs_out, lhs_sum = cnf.add_sum_of_ints(lhs_terms, W2, "y", "B")

        rhs_terms, rhs_gads = [], []
        ub, ug = cnf.pad_shift_bits(u_vars[i], 0, W2, "y", "B")
        rhs_terms.append(ub); rhs_gads.append(("pad", ug))
        cB, gB = cnf.add_const_int(B, W2, "y", "B")
        rhs_terms.append(cB); rhs_gads.append(("const_int", gB))
        for b in range(L_w):
            tb, tg = cnf.add_const_times_bit(q * (1 << b), wt_vars[i][b], W2, "y", "B")
            rhs_terms.append(tb); rhs_gads.append(("ctb", tg))
        rhs_out, rhs_sum = cnf.add_sum_of_ints(rhs_terms, W2, "y", "B")
        eq_g = cnf.add_bits_equal(lhs_out, rhs_out, "B")
        E3_gads.append((lhs_gads, lhs_sum, rhs_gads, rhs_sum, eq_g))

    h_vars = [[[None] * L_q for _ in range(L_q)] for _ in range(n)]
    h_gads = [[[None] * L_q for _ in range(L_q)] for _ in range(n)]
    for j in range(n):
        for a in range(L_q):
            for b in range(L_q):
                hv, hg = cnf.add_and_gate(c1_vars[j][a], s_vars[j][b], "y", "B")
                h_vars[j][a][b] = hv; h_gads[j][a][b] = hg

    C_shift = n * q + 2
    d_base = (q // 2) - m * B
    assert d_base > 0
    e4_lhs_terms, e4_lhs_gads = [], []
    cb, cg = cnf.pad_shift_bits(c2_vars, 0, W3, "y", "B")
    e4_lhs_terms.append(cb); e4_lhs_gads.append(("pad", cg))
    cC, gC = cnf.add_const_int(q * C_shift, W3, "y", "B")
    e4_lhs_terms.append(cC); e4_lhs_gads.append(("const_int", gC))
    e4_lhs_out, e4_lhs_sum = cnf.add_sum_of_ints(e4_lhs_terms, W3, "y", "B")

    e4_rhs_terms, e4_rhs_gads = [], []
    for j in range(n):
        for b in range(L_q):
            col = [h_vars[j][a][b] for a in range(L_q)]
            tb, tg = cnf.pad_shift_bits(col, b, W3, "y", "B")
            e4_rhs_terms.append(tb); e4_rhs_gads.append(("pad", tg))
    cdb, gdb = cnf.add_const_int(d_base, W3, "y", "B")
    e4_rhs_terms.append(cdb); e4_rhs_gads.append(("const_int", gdb))
    dtb2, dtg2 = cnf.pad_shift_bits(dt_vars, 0, W3, "y", "B")
    e4_rhs_terms.append(dtb2); e4_rhs_gads.append(("pad", dtg2))
    for b in range(L_k3):
        tb, tg = cnf.add_const_times_bit(q * (1 << b), k3t_vars[b], W3, "y", "B")
        e4_rhs_terms.append(tb); e4_rhs_gads.append(("ctb", tg))
    e4_rhs_out, e4_rhs_sum = cnf.add_sum_of_ints(e4_rhs_terms, W3, "y", "B")
    e4_eq = cnf.add_bits_equal(e4_lhs_out, e4_rhs_out, "B")
    E4_gad = (e4_lhs_gads, e4_lhs_sum, e4_rhs_gads, e4_rhs_sum, e4_eq)

    # Independent check of strict variable partition A_n(x,z) ^ B_n(y,z)
    A_vars_used, B_vars_used = set(), set()
    A_clauses, B_clauses = [], []
    for cl, side in zip(cnf.clauses, cnf.clause_side):
        assert 1 <= len(cl) <= 3
        if side == "A":
            A_clauses.append(cl)
            for vr, _ in cl:
                A_vars_used.add(vr)
                assert cnf.var_group[vr] in ("x", "z")
        else:
            B_clauses.append(cl)
            for vr, _ in cl:
                B_vars_used.add(vr)
                assert cnf.var_group[vr] in ("y", "z")
    shared = A_vars_used & B_vars_used
    assert all(cnf.var_group[vr] == "z" for vr in shared)

    # Sanity check SAT witnesses across random + extremal keys/errors/randomness
    rng = DetGen(seed)
    test_cases = []
    # Case 0: deterministic LCG sample
    test_cases.append((
        [[rng.randrange(q) for _ in range(n)] for _ in range(m)],
        [rng.randrange(q) for _ in range(n)],
        [rng.randint(-B, B) for _ in range(m)],
        [rng.randint(0, 1) for _ in range(m)],
    ))
    # Case 1: extremal boundary (s=0, e=-B, A=0, r=1) -> tests w_i = -1 and minimal k3
    test_cases.append((
        [[0 for _ in range(n)] for _ in range(m)],
        [0 for _ in range(n)],
        [-B for _ in range(m)],
        [1 for _ in range(m)],
    ))
    # Case 2: extremal boundary (s=q-1, e=+B, A=q-1, r=1) -> tests maximal w_i and minimal k3
    test_cases.append((
        [[q - 1 for _ in range(n)] for _ in range(m)],
        [q - 1 for _ in range(n)],
        [B for _ in range(m)],
        [1 for _ in range(m)],
    ))

    for A_val, s_val, e_val, r0 in test_cases:
        u_val = [(sum(A_val[i][j] * s_val[j] for j in range(n)) + e_val[i]) % q for i in range(m)]
        for bit in (0, 1):
            c1_val = [sum(A_val[i][j] * r0[i] for i in range(m)) % q for j in range(n)]
            c2_val = (sum(u_val[i] * r0[i] for i in range(m)) + bit * (q // 2)) % q
            assign = {}
            for i in range(m):
                for j in range(n):
                    for a in range(L_q):
                        assign[A_vars[i][j][a]] = (A_val[i][j] >> a) & 1
                for a in range(L_q):
                    assign[u_vars[i][a]] = (u_val[i] >> a) & 1
            for j in range(n):
                for a in range(L_q):
                    assign[c1_vars[j][a]] = (c1_val[j] >> a) & 1
            for a in range(L_q):
                assign[c2_vars[a]] = (c2_val >> a) & 1

            if bit == 0:
                for i in range(m):
                    assign[r_vars[i]] = r0[i]
                for j in range(n):
                    kj = (sum(A_val[i][j] * r0[i] for i in range(m)) - c1_val[j]) // q
                    assert 0 <= kj < (1 << L_m)
                    for b in range(L_m): assign[k1_vars[j][b]] = (kj >> b) & 1
                k2v = (sum(u_val[i] * r0[i] for i in range(m)) - c2_val) // q
                assert 0 <= k2v < (1 << L_m)
                for b in range(L_m): assign[k2_vars[b]] = (k2v >> b) & 1
                for i in range(m):
                    for j in range(n):
                        for a in range(L_q): eval_and_gate(assign, p_gads[i][j][a])
                    for a in range(L_q): eval_and_gate(assign, g_gads[i][a])
                for lhs_ps, lhs_sum, rhs_gads, rhs_sum, _ in E1_gads + [E2_gad]:
                    for tg in lhs_ps: eval_pad_shift(assign, tg)
                    eval_sum_ints(assign, lhs_sum)
                    for kind, tg in rhs_gads:
                        if kind == "pad": eval_pad_shift(assign, tg)
                        else: eval_const_times_bit(assign, tg)
                    eval_sum_ints(assign, rhs_sum)
                assert_cnf_sat(A_clauses, assign)
            else:
                for j in range(n):
                    for b in range(L_q): assign[s_vars[j][b]] = (s_val[j] >> b) & 1
                for i in range(m):
                    eti = e_val[i] + B
                    di = 2 * B - eti
                    for b in range(L_B):
                        assign[et_vars[i][b]] = (eti >> b) & 1
                        assign[delta_vars[i][b]] = (di >> b) & 1
                    wi = (sum(A_val[i][j] * s_val[j] for j in range(n)) + e_val[i] - u_val[i]) // q
                    wti = wi + 2
                    assert 0 <= wti < (1 << L_w)
                    for b in range(L_w): assign[wt_vars[i][b]] = (wti >> b) & 1
                dv = (q // 2) + sum(r0[i] * e_val[i] for i in range(m))
                dtv = dv - d_base
                gmv = 2 * m * B - dtv
                assert 0 <= dtv <= 2 * m * B
                for b in range(L_d):
                    assign[dt_vars[b]] = (dtv >> b) & 1
                    assign[gamma_vars[b]] = (gmv >> b) & 1
                k3v = (c2_val - sum(c1_val[j] * s_val[j] for j in range(n)) - dv) // q
                k3tv = k3v + C_shift
                assert 0 <= k3tv < (1 << L_k3)
                for b in range(L_k3): assign[k3t_vars[b]] = (k3tv >> b) & 1
                for eg, dg, s_sum, g2B, _ in e_range_gads:
                    eval_pad_shift(assign, eg); eval_pad_shift(assign, dg)
                    eval_sum_ints(assign, s_sum); eval_const_int(assign, g2B)
                eval_pad_shift(assign, d_range_gad[0]); eval_pad_shift(assign, d_range_gad[1])
                eval_sum_ints(assign, d_range_gad[2]); eval_const_int(assign, d_range_gad[3])
                for i in range(m):
                    for j in range(n):
                        for a in range(L_q):
                            for b in range(L_q): eval_and_gate(assign, q_gads[i][j][a][b])
                for j in range(n):
                    for a in range(L_q):
                        for b in range(L_q): eval_and_gate(assign, h_gads[j][a][b])
                for lhs_gads, lhs_sum, rhs_gads, rhs_sum, _ in E3_gads + [E4_gad]:
                    for kind, tg in lhs_gads:
                        if kind == "pad": eval_pad_shift(assign, tg)
                        elif kind == "const_int": eval_const_int(assign, tg)
                        else: eval_const_times_bit(assign, tg)
                    eval_sum_ints(assign, lhs_sum)
                    for kind, tg in rhs_gads:
                        if kind == "pad": eval_pad_shift(assign, tg)
                        elif kind == "const_int": eval_const_int(assign, tg)
                        else: eval_const_times_bit(assign, tg)
                    eval_sum_ints(assign, rhs_sum)
                assert_cnf_sat(B_clauses, assign)

    # Build & verify tree-like syntactic CP_2 refutation of Phi_n(x, y, z)
    ineqs = cnf.clause_ineqs()
    pb = ProofBuilder(ineqs, max_deg=2)

    def derive_generic_eq(eq_gad, sign):
        lhs_gads, lhs_sum, rhs_gads, rhs_sum, bits_eq = eq_gad
        terms = []
        for item in lhs_gads:
            if isinstance(item, tuple) and item[0] in ("pad", "const_int", "ctb"):
                kind, tg = item
            else:
                kind, tg = "pad", item
            if kind == "pad": terms.append((derive_pad_shift(pb, tg, -sign), 1))
            elif kind == "const_int": terms.append((derive_const_int(pb, tg, -sign), 1))
            else: terms.append((derive_const_times_bit(pb, tg, -sign), 1))
        terms.append((derive_sum_of_ints(pb, lhs_sum, sign), 1))
        terms.append((derive_bits_eq(pb, bits_eq, sign), 1))
        terms.append((derive_sum_of_ints(pb, rhs_sum, -sign), 1))
        for kind, tg in rhs_gads:
            if kind == "pad": terms.append((derive_pad_shift(pb, tg, sign), 1))
            elif kind == "const_int": terms.append((derive_const_int(pb, tg, sign), 1))
            else: terms.append((derive_const_times_bit(pb, tg, sign), 1))
        return pb.sum_list(terms)

    def derive_R(sign):
        terms = []
        for i in range(m):
            terms.append((pb.lift(derive_generic_eq(E3_gads[i], sign), r_vars[i], negated=False), 1))
        for j in range(n):
            for b in range(L_q):
                terms.append((pb.lift(derive_generic_eq(E1_gads[j], -sign), s_vars[j][b], negated=False), 1 << b))
        for i in range(m):
            for j in range(n):
                for a in range(L_q):
                    for b in range(L_q):
                        terms.append((derive_assoc_quad(pb, p_gads[i][j][a], q_gads[i][j][a][b], sign), 1 << (a + b)))
        terms.append((derive_generic_eq(E2_gad, sign), 1))
        for i in range(m):
            for a in range(L_q):
                terms.append((derive_and_quad(pb, g_gads[i][a], -sign), 1 << a))
        terms.append((derive_generic_eq(E4_gad, sign), 1))
        for j in range(n):
            for a in range(L_q):
                for b in range(L_q):
                    terms.append((derive_and_quad(pb, h_gads[j][a][b], sign), 1 << (a + b)))
        return pb.sum_list(terms)

    # Branch 1: -q*M_0 >= -q*C_shift + (q//2 - 2*m*B) -> -M_0 >= -C_shift + 1
    t_ub = [(derive_R(+1), 1)]
    for i in range(m):
        eg, dg, s_sum, g2B, eq_g = e_range_gads[i]
        et_ub = pb.sum_list([
            (derive_const_int(pb, g2B, -1), 1),
            (derive_bits_eq(pb, eq_g, -1), 1),
            (derive_sum_of_ints(pb, s_sum, -1), 1),
            (derive_pad_shift(pb, eg, +1), 1),
            (derive_pad_shift(pb, dg, +1), 1),
        ] + [(pb.axiom_bool(delta_vars[i][b], upper=False), 1 << b) for b in range(L_B)])
        t_ub.append((pb.lift(et_ub, r_vars[i], negated=False), 1))
        t_ub.append((pb.axiom_bool(r_vars[i], upper=True), B))
    for b in range(L_d):
        t_ub.append((pb.axiom_bool(dt_vars[b], upper=False), 1 << b))
    line_ub_div = pb.divide(pb.sum_list(t_ub), q)

    # Branch 2: +q*M_0 >= q*C_shift - (q//2 + 2*m*B) -> +M_0 >= C_shift
    t_lb = [(derive_R(-1), 1)]
    for i in range(m):
        et_lb = pb.sum_list([(pb.axiom_bool(et_vars[i][b], upper=False), 1 << b) for b in range(L_B)])
        t_lb.append((pb.lift(et_lb, r_vars[i], negated=False), 1))
        t_lb.append((pb.axiom_bool(r_vars[i], upper=True), B))
    dtg, gmg, d_sum, g2mB, d_eq = d_range_gad
    dt_ub = pb.sum_list([
        (derive_const_int(pb, g2mB, -1), 1),
        (derive_bits_eq(pb, d_eq, -1), 1),
        (derive_sum_of_ints(pb, d_sum, -1), 1),
        (derive_pad_shift(pb, dtg, +1), 1),
        (derive_pad_shift(pb, gmg, +1), 1),
    ] + [(pb.axiom_bool(gamma_vars[b], upper=False), 1 << b) for b in range(L_d)])
    t_lb.append((dt_ub, 1))
    line_lb_div = pb.divide(pb.sum_list(t_lb), q)

    pb.lincomb(line_ub_div, 1, line_lb_div, 1)
    st = verify_proof(ineqs, pb.steps, max_deg=2, require_tree_like=True)
    assert st["max_cg_rank"] == 2 and st["max_ls_rank"] == 1 and st["max_total_rank"] == 3
    print(f"  [OK] (n={n}, m={m}, q={q}, B={B}): split 3-CNF ({cnf.num_vars} vars, {len(cnf.clauses)} cls, "
          f"|z|={len(shared)}), 3 SAT pairs OK, tree-CP_2 ({st['steps']} steps, "
          f"CG-rank={st['max_cg_rank']}, LS-rank={st['max_ls_rank']}, total-rank={st['max_total_rank']}, "
          f"depth={st['depth']}, max_bits={st['max_coeff_bits']})")


def suite_4_theorem_2():
    print("[Suite 4] Theorem 2 — Tree-like syntactic CP_2 (= Th(2)) refutation of Phi_n(x,y,z)...")
    run_theorem_2_instance(n=2, m=5, q=53, B=2, seed=404)
    run_theorem_2_instance(n=3, m=6, q=73, B=2, seed=505)


# =============================================================================
# Suite 5: Theorem 3 — Rank-1 Direct Linear Polytope Q_z & Exact LHL Identity
# =============================================================================

def suite_5_theorem_3_and_lhl():
    print("[Suite 5] Theorem 3 (CG rank-1 Q_z) & exact Leftover Hash Lemma identity...")
    for (n, m, q, B, seed) in [(3, 10, 101, 2, 606), (2, 34, 809, 2, 707)]:
        rng = DetGen(seed)
        A = [[rng.randrange(q) for _ in range(n)] for _ in range(m)]
        s_star = [rng.randrange(q) for _ in range(n)]
        e_star = [rng.randint(-B, B) for _ in range(m)]
        u = [(sum(A[i][j] * s_star[j] for j in range(n)) + e_star[i]) % q for i in range(m)]
        r0 = [rng.randint(0, 1) for _ in range(m)]
        c1 = [sum(A[i][j] * r0[i] for i in range(m)) % q for j in range(n)]
        c2 = (sum(u[i] * r0[i] for i in range(m)) + (q // 2)) % q

        L_m = ceil_log2(m)
        # Variables: r_0..r_{m-1}, k1_{j,b}, k2_b
        r_vars = list(range(m))
        cur = m
        k1_vars = []
        for _ in range(n):
            k1_vars.append(list(range(cur, cur + L_m)))
            cur += L_m
        k2_vars = list(range(cur, cur + L_m))
        cur += L_m

        # Axiom inequalities for Q_z: E1_j >= 0, -E1_j >= 0, E2 >= 0, -E2 >= 0
        ax_ineqs = []
        eq1_pos, eq1_neg = [], []
        for j in range(n):
            d_pos = {}
            for i in range(m):
                if A[i][j]: d_pos[(r_vars[i],)] = A[i][j]
            for b in range(L_m):
                d_pos[(k1_vars[j][b],)] = -q * (1 << b)
            eq1_pos.append(len(ax_ineqs)); ax_ineqs.append(normalize(d_pos, c1[j]))
            d_neg = {k: -v for k, v in d_pos.items()}
            eq1_neg.append(len(ax_ineqs)); ax_ineqs.append(normalize(d_neg, -c1[j]))

        d2_pos = {}
        for i in range(m):
            if u[i]: d2_pos[(r_vars[i],)] = u[i]
        for b in range(L_m):
            d2_pos[(k2_vars[b],)] = -q * (1 << b)
        eq2_pos = len(ax_ineqs); ax_ineqs.append(normalize(d2_pos, c2))
        eq2_neg = len(ax_ineqs); ax_ineqs.append(normalize({k: -v for k, v in d2_pos.items()}, -c2))

        pb = ProofBuilder(ax_ineqs, max_deg=1)
        t1 = [(pb.axiom(eq2_pos), 1)]
        for j in range(n):
            if s_star[j] > 0: t1.append((pb.axiom(eq1_neg[j]), s_star[j]))
        for i in range(m):
            if e_star[i] > 0: t1.append((pb.axiom_bool(r_vars[i], upper=True), e_star[i]))
            elif e_star[i] < 0: t1.append((pb.axiom_bool(r_vars[i], upper=False), -e_star[i]))
        l1 = pb.divide(pb.sum_list(t1), q)

        t2 = [(pb.axiom(eq2_neg), 1)]
        for j in range(n):
            if s_star[j] > 0: t2.append((pb.axiom(eq1_pos[j]), s_star[j]))
        for i in range(m):
            if e_star[i] > 0: t2.append((pb.axiom_bool(r_vars[i], upper=False), e_star[i]))
            elif e_star[i] < 0: t2.append((pb.axiom_bool(r_vars[i], upper=True), -e_star[i]))
        l2 = pb.divide(pb.sum_list(t2), q)

        pb.lincomb(l1, 1, l2, 1)
        st = verify_proof(ax_ineqs, pb.steps, max_deg=1, require_tree_like=True)
        assert st["max_cg_rank"] == 1 and st["max_ls_rank"] == 0
        print(f"  [OK] Q_z (n={n}, m={m}, q={q}, B={B}): {cur} vars, CG-rank={st['max_cg_rank']}, "
              f"{st['steps']} steps, max_bits={st['max_coeff_bits']}")

    # Exact Leftover Hash Lemma collision identity over F_q (exhaustive over ALL M in F_3^{3 x 2})
    q_lhl, m_lhl, d_lhl = 3, 3, 2
    total_M = int_pow(q_lhl, m_lhl * d_lhl)
    two_m = 1 << m_lhl
    q_d = int_pow(q_lhl, d_lhl)
    sum_l2_sq = Fraction(0)
    sum_tv = Fraction(0)
    for entries in itertools.product(range(q_lhl), repeat=m_lhl * d_lhl):
        counts = defaultdict(int)
        for rbits in itertools.product((0, 1), repeat=m_lhl):
            y0 = sum(rbits[i] * entries[2 * i] for i in range(m_lhl)) % q_lhl
            y1 = sum(rbits[i] * entries[2 * i + 1] for i in range(m_lhl)) % q_lhl
            counts[(y0, y1)] += 1
        for y0 in range(q_lhl):
            for y1 in range(q_lhl):
                diff = Fraction(counts[(y0, y1)], two_m) - Fraction(1, q_d)
                sum_l2_sq += diff * diff
                sum_tv += abs(diff)
    avg_l2_sq = sum_l2_sq * Fraction(1, total_M)
    exact_expected_l2_sq = Fraction(1, two_m) * (1 - Fraction(1, q_d))
    assert avg_l2_sq == exact_expected_l2_sq
    avg_sd = sum_tv * Fraction(1, 2 * total_M)
    # Cauchy-Schwarz bound: avg_sd^2 <= (1/4) * q^d * 2^{-m}
    assert avg_sd * avg_sd <= Fraction(q_d, 4 * two_m)
    print(f"  [OK] Exact LHL over F_{q_lhl}^{{{m_lhl}x{d_lhl}}} (all {total_M} matrices): "
          f"E[L2^2]={avg_l2_sq} == 2^-m(1-q^-d), SD={avg_sd} <= sqrt(q^d/(4*2^m)).")


if __name__ == "__main__":
    suite_1_parameters()
    suite_2_gadgets()
    suite_3_theorem_1()
    suite_4_theorem_2()
    suite_5_theorem_3_and_lhl()
    print("\nPASS")
