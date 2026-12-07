#!/usr/bin/env python3
"""Exact pure-stdlib verifier for PROOF.md (SP* <=qp CP* and Depth-Stratified Collapse of Binary CP).

Zero floats, zero complex numbers, zero ast.Div (/ or /=), pure Python stdlib only.
Run with: .venv/bin/python -W error -u targets/cook-coullard-turan-1987-unary-cp-vs-cp/verify.py
"""
from __future__ import annotations

import ast
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import sys
from typing import Optional


# ---------------------------------------------------------------------------
# Exact integer & rational utilities (zero float, zero ast.Div)
# ---------------------------------------------------------------------------

def igcd(a: int, b: int) -> int:
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def ilog2_floor(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


def ilog2_ceil(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def ceil_div(num: int, den: int) -> int:
    assert den > 0
    return -((-num) // den)


def frac_div(x: Fraction, y: Fraction) -> Fraction:
    assert y != 0
    return Fraction(x.numerator * y.denominator, x.denominator * y.numerator)


def frac_ceil(x: Fraction) -> int:
    return ceil_div(x.numerator, x.denominator)


# ---------------------------------------------------------------------------
# Strict Minimal Syntactic Cutting Planes (CP_min) data structures & verifier
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Ineq:
    a: tuple[int, ...]  # a . x >= b
    b: int

    def is_zero_vec(self) -> bool:
        return all(c == 0 for c in self.a)

    def max_var_coeff(self) -> int:
        return max((abs(c) for c in self.a), default=0)

    def max_coeff(self) -> int:
        return max(self.max_var_coeff(), abs(self.b))

    def l1_norm(self) -> int:
        return sum(abs(c) for c in self.a)

    def is_contradiction(self) -> bool:
        return self.is_zero_vec() and self.b >= 1

    def min_on_cube(self) -> int:
        return sum(c for c in self.a if c < 0)

    def max_on_cube(self) -> int:
        return sum(c for c in self.a if c > 0)


@dataclass
class Step:
    ineq: Ineq
    rule: str  # "axiom", "box", "add", "div"
    parents: tuple[int, ...]
    divisor: int = 1


class CPMinProof:
    """Strict CP_min proof builder: ONLY axiom, box, binary add, and nontrivial div (k >= 2).
    Never emits 0 >= 0; virtual empty line (0, 0) is represented by index None!
    """

    def __init__(self, n: int, premises: list[Ineq]):
        assert n >= 1
        self.n = n
        self.premises = list(premises)
        self.steps: list[Step] = []
        self.index: dict[Ineq, int] = {}
        self.box_pos: list[int] = []
        self.box_neg: list[int] = []
        for i in range(n):
            a_pos = tuple(1 if j == i else 0 for j in range(n))
            a_neg = tuple(-1 if j == i else 0 for j in range(n))
            self.box_pos.append(self._emit(Ineq(a_pos, 0), "box", ()))
            self.box_neg.append(self._emit(Ineq(a_neg, -1), "box", ()))
        self.premise_set = set(premises)
        self.zero_ge_m1_idx: Optional[int] = None

    def _emit(self, ineq: Ineq, rule: str, parents: tuple[int, ...], divisor: int = 1) -> int:
        if ineq in self.index:
            return self.index[ineq]
        idx = len(self.steps)
        self.steps.append(Step(ineq, rule, parents, divisor))
        self.index[ineq] = idx
        return idx

    def ensure_axiom(self, ax: Ineq) -> int:
        if ax in self.index:
            return self.index[ax]
        assert ax in self.premise_set, f"Not a valid premise: {ax}"
        return self._emit(ax, "axiom", ())

    def get_zero_ge_m1(self) -> int:
        if self.zero_ge_m1_idx is None:
            self.zero_ge_m1_idx = self.add(self.box_pos[0], self.box_neg[0])
        return self.zero_ge_m1_idx

    def add(self, i1: Optional[int], i2: Optional[int]) -> Optional[int]:
        if i1 is None:
            return i2
        if i2 is None:
            return i1
        L1 = self.steps[i1].ineq
        L2 = self.steps[i2].ineq
        a = tuple(L1.a[j] + L2.a[j] for j in range(self.n))
        b = L1.b + L2.b
        if all(c == 0 for c in a) and b == 0:
            return None
        return self._emit(Ineq(a, b), "add", (i1, i2))

    def div(self, i1: int, k: int) -> int:
        assert k >= 2
        L1 = self.steps[i1].ineq
        for c in L1.a:
            assert c % k == 0
        if L1.is_zero_vec():
            assert L1.b >= 2 and k == L1.b
        a = tuple(c // k for c in L1.a)
        b = ceil_div(L1.b, k)
        return self._emit(Ineq(a, b), "div", (i1,), divisor=k)

    def mul_add_chain(self, idx: Optional[int], mult: int) -> Optional[int]:
        assert mult >= 0
        if mult == 0 or idx is None:
            return None
        if mult == 1:
            return idx
        res: Optional[int] = None
        cur: Optional[int] = idx
        m = mult
        while m > 0:
            if m & 1:
                res = self.add(res, cur)
            m >>= 1
            if m > 0:
                cur = self.add(cur, cur)
        return res

    def derive_box_bound(self, a: tuple[int, ...], b: int) -> Optional[int]:
        min_v = sum(c for c in a if c < 0)
        assert b <= min_v
        cur: Optional[int] = None
        for j, c in enumerate(a):
            if c > 0:
                cur = self.add(cur, self.mul_add_chain(self.box_pos[j], c))
            elif c < 0:
                cur = self.add(cur, self.mul_add_chain(self.box_neg[j], -c))
        if b < min_v:
            cur = self.add(cur, self.mul_add_chain(self.get_zero_ge_m1(), min_v - b))
        if all(c == 0 for c in a) and b == 0:
            assert cur is None
        else:
            assert cur is not None and self.steps[cur].ineq == Ineq(a, b)
        return cur

    def derive_contradiction_from_unsat_cube_line(self, idx: int) -> int:
        L = self.steps[idx].ineq
        assert L.b > L.max_on_cube()
        cur: Optional[int] = idx
        for j, c in enumerate(L.a):
            if c > 0:
                cur = self.add(cur, self.mul_add_chain(self.box_neg[j], c))
            elif c < 0:
                cur = self.add(cur, self.mul_add_chain(self.box_pos[j], -c))
        assert cur is not None
        K = self.steps[cur].ineq.b
        assert self.steps[cur].ineq.is_zero_vec() and K >= 1
        if K >= 2:
            cur = self.div(cur, K)
        assert self.steps[cur].ineq == Ineq(tuple(0 for _ in range(self.n)), 1)
        return cur

    def max_var_coeff(self) -> int:
        return max((st.ineq.max_var_coeff() for st in self.steps), default=0)

    def max_const(self) -> int:
        return max((abs(st.ineq.b) for st in self.steps), default=0)

    def unary_size(self) -> int:
        return sum(1 + abs(st.ineq.b) + st.ineq.l1_norm() for st in self.steps)


def verify_cp_min_derivation(
    n: int, premises: list[Ineq], proof: CPMinProof, expected_target: Ineq
) -> None:
    """Completely independent strict checker for CP_min derivations."""
    prem_set = set(premises)
    box_set = set()
    for i in range(n):
        box_set.add(Ineq(tuple(1 if j == i else 0 for j in range(n)), 0))
        box_set.add(Ineq(tuple(-1 if j == i else 0 for j in range(n)), -1))
    assert len(proof.steps) >= 1
    for i, st in enumerate(proof.steps):
        assert not (st.ineq.is_zero_vec() and st.ineq.b == 0), f"Step {i}: forbidden 0 >= 0 line"
        if st.rule == "axiom":
            assert st.ineq in prem_set, f"Step {i}: invalid axiom {st.ineq}"
            assert st.parents == ()
        elif st.rule == "box":
            assert st.ineq in box_set, f"Step {i}: invalid box {st.ineq}"
            assert st.parents == ()
        elif st.rule == "add":
            p1, p2 = st.parents
            assert 0 <= p1 < i and 0 <= p2 < i
            L1, L2 = proof.steps[p1].ineq, proof.steps[p2].ineq
            exp = Ineq(tuple(L1.a[j] + L2.a[j] for j in range(n)), L1.b + L2.b)
            assert st.ineq == exp, f"Step {i}: add mismatch"
        elif st.rule == "div":
            (p1,) = st.parents
            assert 0 <= p1 < i and st.divisor >= 2
            L1 = proof.steps[p1].ineq
            k = st.divisor
            if L1.is_zero_vec():
                assert L1.b >= 2 and k == L1.b, f"Step {i}: forbidden zero-vec division"
            for c in L1.a:
                assert c % k == 0
            exp_a = tuple(c // k for c in L1.a)
            exp_b = ceil_div(L1.b, k)
            assert st.ineq == Ineq(exp_a, exp_b), f"Step {i}: div mismatch"
        else:
            raise AssertionError(f"Unknown rule {st.rule}")
    assert expected_target in proof.index, f"Target {expected_target} not derived in proof"


# ---------------------------------------------------------------------------
# Exact rational Phase-I simplex (zero ast.Div, zero float)
# ---------------------------------------------------------------------------

def exact_farkas_certificate(n: int, ineqs: list[Ineq]) -> tuple[list[int], list[int], int]:
    """Find Caratheodory subset of <= n+1 inequalities and integer multipliers c_k >= 1
    with sum c_k a_k = 0 and sum c_k b_k = K >= 1.
    """
    m = len(ineqs)
    num_rows = n + 1
    num_vars = m + 2 * n + 1
    tab = [[Fraction(0) for _ in range(num_vars + 1)] for _ in range(num_rows + 1)]
    for j in range(n):
        for i in range(m):
            tab[j][i] = Fraction(ineqs[i].a[j])
        tab[j][m + j] = Fraction(1)
        tab[j][m + n + j] = Fraction(-1)
    for i in range(m):
        tab[n][i] = Fraction(ineqs[i].b)
    tab[n][m + 2 * n] = Fraction(1)
    tab[n][num_vars] = Fraction(1)

    basis = [m + j for j in range(n)] + [m + 2 * n]
    for col in range(m, num_vars):
        tab[num_rows][col] = Fraction(1)
    for r in range(num_rows):
        for col in range(num_vars + 1):
            tab[num_rows][col] -= tab[r][col]

    pivots = 0
    while True:
        enter = -1
        if pivots < 80:
            best_rc = Fraction(0)
            for col in range(num_vars):
                if tab[num_rows][col] < best_rc:
                    best_rc = tab[num_rows][col]
                    enter = col
        else:
            for col in range(num_vars):
                if tab[num_rows][col] < 0:
                    enter = col
                    break
        if enter == -1:
            break
        leave = -1
        best_ratio: Optional[Fraction] = None
        for r in range(num_rows):
            coeff = tab[r][enter]
            if coeff > 0:
                ratio = frac_div(tab[r][num_vars], coeff)
                if (best_ratio is None or ratio < best_ratio or
                        (ratio == best_ratio and basis[r] < basis[leave])):
                    best_ratio = ratio
                    leave = r
        assert leave != -1
        piv = tab[leave][enter]
        for c in range(num_vars + 1):
            tab[leave][c] = frac_div(tab[leave][c], piv)
        for r in range(num_rows + 1):
            if r != leave and tab[r][enter] != 0:
                factor = tab[r][enter]
                for c in range(num_vars + 1):
                    tab[r][c] -= factor * tab[leave][c]
        basis[leave] = enter
        pivots += 1

    assert tab[num_rows][num_vars] == 0, "LP is feasible!"
    y_vals: dict[int, Fraction] = {}
    for r in range(num_rows):
        v = basis[r]
        val = tab[r][num_vars]
        if v < m and val > 0:
            y_vals[v] = val
    assert 1 <= len(y_vals) <= n + 1
    lcm_den = 1
    for val in y_vals.values():
        lcm_den = (lcm_den * val.denominator) // igcd(lcm_den, val.denominator)
    idxs = sorted(y_vals.keys())
    cs = [int(y_vals[i] * lcm_den) for i in idxs]
    g = 0
    for c in cs:
        g = igcd(g, c)
    if g > 1:
        cs = [c // g for c in cs]
    K = sum(cs[k] * ineqs[idxs[k]].b for k in range(len(idxs)))
    assert K >= 1
    for j in range(n):
        assert sum(cs[k] * ineqs[idxs[k]].a[j] for k in range(len(idxs))) == 0
    return idxs, cs, K


# ---------------------------------------------------------------------------
# Lemma 2, Lemma 3, Lemma 4, Theorem 1A/1B, Theorem 2A/2B implementations
# ---------------------------------------------------------------------------

def unary_farkas_refutation(n: int, premises: list[Ineq]) -> CPMinProof:
    """Lemma 2: Early-Stop Buss-Clote Unary Farkas Refutation."""
    proof = CPMinProof(n, premises)
    all_ineqs: list[Ineq] = []
    for i in range(n):
        all_ineqs.append(proof.steps[proof.box_pos[i]].ineq)
        all_ineqs.append(proof.steps[proof.box_neg[i]].ineq)
    for ax in premises:
        all_ineqs.append(ax)

    idxs, cs, _ = exact_farkas_certificate(n, all_ineqs)
    F_idx: list[int] = []
    for i in idxs:
        ineq = all_ineqs[i]
        if ineq in proof.index:
            F_idx.append(proof.index[ineq])
        else:
            F_idx.append(proof.ensure_axiom(ineq))
    r = len(F_idx)
    J = max(cs).bit_length()
    G_idx: Optional[int] = None
    for j in range(J - 1, -1, -1):
        cur = proof.add(G_idx, G_idx)
        for i in range(r):
            if (cs[i] >> j) & 1:
                cur = proof.add(cur, F_idx[i])
        G_idx = cur
        if G_idx is not None:
            G_ineq = proof.steps[G_idx].ineq
            if G_ineq.b > G_ineq.max_on_cube():
                proof.derive_contradiction_from_unsat_cube_line(G_idx)
                return proof
    raise AssertionError("Early-stop Farkas failed to terminate!")


def binary_averaging_compress(
    proof: CPMinProof,
    e: tuple[int, ...],
    f: int,
    a: tuple[int, ...],
    beta: int,
    face_idx: int,
    high_idx: Optional[int],
    M: int,
) -> tuple[Optional[int], int, bool]:
    """Lemma 3: Binary-Averaging Multiplier Compression.

    Returns (idx, M_out, is_contradiction):
    - If is_contradiction is True: idx is the step index of 0 * x >= 1 in proof (M_out = 0).
    - Otherwise: idx is the step index (or None for virtual (0, 0)) of
      (e + M_out * a) . x >= f + M_out * beta, with 0 <= M_out <= min(M, B).
    """
    n = proof.n
    min_a = sum(c for c in a if c < 0)
    assert beta >= min_a, f"Lemma 3 requires beta >= m(a): got beta={beta}, m(a)={min_a}"
    min_e = sum(c for c in e if c < 0)
    max_e = sum(c for c in e if c > 0)
    assert f <= max_e, f"Lemma 3 requires f <= M(e): got f={f}, M(e)={max_e}"
    B = f - min_e
    if B <= 0:
        return proof.derive_box_bound(e, f), 0, False
    if M <= B:
        return high_idx, M, False
    assert high_idx is not None
    cur_A: Optional[int] = proof.derive_box_bound(e, f - B)
    k = 0
    gap = B
    zero_vec = tuple(0 for _ in range(n))
    while gap > 0:
        diff = M - k
        assert diff >= 2
        p = ilog2_ceil(diff)
        Q_idx: Optional[int] = high_idx
        m_cur = M
        g_cur = 0
        for _ in range(p):
            delta = (m_cur + k) & 1
            m_sum = m_cur + k + delta
            m_next = m_sum // 2
            g_next = (g_cur + gap) // 2
            next_a = tuple(e[j] + m_next * a[j] for j in range(n))
            next_b = f + m_next * beta - g_next
            if next_a == zero_vec:
                R_r = 2 * (f + m_next * beta) - (g_cur + gap)
                assert ceil_div(R_r, 2) == next_b
                if R_r == 1:
                    s = proof.add(Q_idx, cur_A)
                    if delta:
                        s = proof.add(s, face_idx)
                    assert s is not None and proof.steps[s].ineq == Ineq(zero_vec, 1)
                    return s, 0, True
                elif R_r >= 2:
                    s = proof.add(Q_idx, cur_A)
                    if delta:
                        s = proof.add(s, face_idx)
                    assert s is not None and proof.steps[s].ineq == Ineq(zero_vec, R_r)
                    contra = proof.div(s, R_r)
                    assert proof.steps[contra].ineq == Ineq(zero_vec, 1)
                    return contra, 0, True
                elif R_r in (-1, 0):
                    assert next_b == 0
                    Q_idx = None
                else:
                    assert R_r <= -2 and next_b <= -1
                    Q_idx = proof.derive_box_bound(zero_vec, next_b)
                    assert Q_idx is not None and proof.steps[Q_idx].ineq == Ineq(zero_vec, next_b)
            else:
                s = proof.add(Q_idx, cur_A)
                if delta:
                    s = proof.add(s, face_idx)
                assert s is not None and not proof.steps[s].ineq.is_zero_vec()
                Q_idx = proof.div(s, 2)
                assert proof.steps[Q_idx].ineq == Ineq(next_a, next_b)
            m_cur = m_next
            g_cur = g_next
        assert m_cur == k + 1 and 0 <= g_cur <= gap - 1
        cur_A = Q_idx
        k = m_cur
        gap = g_cur
    assert k <= B
    if cur_A is None:
        assert all(e[j] + k * a[j] == 0 for j in range(n)) and f + k * beta == 0
    else:
        assert proof.steps[cur_A].ineq == Ineq(tuple(e[j] + k * a[j] for j in range(n)), f + k * beta)
    return cur_A, k, False


def lift_face_refutation(
    target: CPMinProof,
    face_a: tuple[int, ...],
    face_beta: int,
    face_idx: int,
    sub_proof: CPMinProof,
) -> int:
    """Lemma 4: Low-Weight Syntactic Face-Lifting."""
    n = target.n
    assert any(c != 0 for c in face_a), "Lemma 4 requires a != 0"
    min_face_a = sum(c for c in face_a if c < 0)
    assert face_beta >= min_face_a, f"Lemma 4 requires beta >= m(a): got {face_beta} < {min_face_a}"
    neg_face = Ineq(tuple(-c for c in face_a), -face_beta)
    lifted: list[Optional[tuple[Optional[int], int]]] = [None] * len(sub_proof.steps)

    def finish_from_contradiction(e: tuple[int, ...], idx_t: Optional[int], M: int) -> int:
        cur = idx_t
        for j, c in enumerate(e):
            if c > 0:
                cur = target.add(cur, target.mul_add_chain(target.box_neg[j], c))
            elif c < 0:
                cur = target.add(cur, target.mul_add_chain(target.box_pos[j], -c))
        assert cur is not None
        L_cur = target.steps[cur].ineq
        K = L_cur.b - M * face_beta
        assert K >= 1
        if M == 0:
            if K >= 2:
                cur = target.div(cur, K)
            return cur
        res = target.div(cur, M) if M >= 2 else cur
        got = target.steps[res].ineq
        assert got.a == face_a and got.b >= face_beta + 1
        if got.b > face_beta + 1:
            res_opt = target.add(res, target.mul_add_chain(target.get_zero_ge_m1(), got.b - (face_beta + 1)))
            assert res_opt is not None
            res = res_opt
        return res

    for i, st in enumerate(sub_proof.steps):
        e, f = st.ineq.a, st.ineq.b
        if f <= st.ineq.min_on_cube():
            idx_t = target.derive_box_bound(e, f)
            lifted[i] = (idx_t, 0)
            continue
        if st.rule == "box":
            lifted[i] = (target.index[st.ineq], 0)
        elif st.rule == "axiom":
            if st.ineq == neg_face:
                idx_a: Optional[int] = None
                M_a = 1
            elif st.ineq == Ineq(face_a, face_beta):
                idx_a = face_idx
                M_a = 0
            else:
                idx_a = target.ensure_axiom(st.ineq)
                M_a = 0
            if f > st.ineq.max_on_cube():
                return finish_from_contradiction(e, idx_a, M_a)
            lifted[i] = (idx_a, M_a)
        elif st.rule == "add":
            p1, p2 = st.parents
            l1, l2 = lifted[p1], lifted[p2]
            assert l1 is not None and l2 is not None
            idx_t = target.add(l1[0], l2[0])
            M_t = l1[1] + l2[1]
            if f > st.ineq.max_on_cube():
                return finish_from_contradiction(e, idx_t, M_t)
            idx_t, M_t, is_contra = binary_averaging_compress(
                target, e, f, face_a, face_beta, face_idx, idx_t, M_t
            )
            if is_contra:
                assert idx_t is not None
                return idx_t
            lifted[i] = (idx_t, M_t)
        elif st.rule == "div":
            (p1,) = st.parents
            l1 = lifted[p1]
            assert l1 is not None
            k = st.divisor
            idx1, M1 = l1
            rem = (-M1) % k
            M_t = (M1 + rem) // k
            post_a = tuple(e[j] + M_t * face_a[j] for j in range(n))
            K_prime = sub_proof.steps[p1].ineq.b + (M1 + rem) * face_beta
            if all(c == 0 for c in post_a) and K_prime <= 0:
                new_b = ceil_div(K_prime, k)
                assert new_b == f + M_t * face_beta and new_b <= 0
                idx_t = target.derive_box_bound(tuple(0 for _ in range(n)), new_b)
            else:
                if rem > 0:
                    idx1 = target.add(idx1, target.mul_add_chain(face_idx, rem))
                assert idx1 is not None
                L_pre = target.steps[idx1].ineq
                if L_pre.is_zero_vec():
                    assert L_pre.b == K_prime and K_prime >= 1
                    return target.div(idx1, L_pre.b) if L_pre.b >= 2 else idx1
                idx_t = target.div(idx1, k)
            if f > st.ineq.max_on_cube():
                return finish_from_contradiction(e, idx_t, M_t)
            idx_t, M_t, is_contra = binary_averaging_compress(
                target, e, f, face_a, face_beta, face_idx, idx_t, M_t
            )
            if is_contra:
                assert idx_t is not None
                return idx_t
            lifted[i] = (idx_t, M_t)
        else:
            raise AssertionError(st.rule)
    raise AssertionError("sub_proof did not end with contradiction!")


@dataclass
class SPNode:
    query_a: Optional[tuple[int, ...]] = None
    query_b: int = 0
    left: Optional[SPNode] = None
    right: Optional[SPNode] = None

    def leaf_size(self) -> int:
        if self.query_a is None:
            return 1
        assert self.left is not None and self.right is not None
        return self.left.leaf_size() + self.right.leaf_size()


def check_cube_facelike_depth(n: int, premises: list[Ineq], root: SPNode) -> int:
    """Strictly verifies that root is a Cube-Facelike SP tree and returns its face-branching depth."""
    if root.query_a is None:
        return 0
    assert root.left is not None and root.right is not None
    a_orig = root.query_a
    b_orig = root.query_b
    neg_a = tuple(-c for c in a_orig)
    min_orig = sum(c for c in a_orig if c < 0)
    max_orig = sum(c for c in a_orig if c > 0)
    min_neg = sum(c for c in neg_a if c < 0)

    if b_orig >= max_orig:
        return check_cube_facelike_depth(n, premises, root.left)
    if b_orig + 1 <= min_orig:
        return check_cube_facelike_depth(n, premises, root.right)

    prem_set = set(premises)
    if b_orig == min_orig or Ineq(a_orig, b_orig) in prem_set:
        d_face = 1 + check_cube_facelike_depth(n, premises + [Ineq(neg_a, -b_orig)], root.left)
        d_adv = check_cube_facelike_depth(n, premises + [Ineq(a_orig, b_orig + 1)], root.right)
        return max(d_face, d_adv)
    if -(b_orig + 1) == min_neg or Ineq(neg_a, -(b_orig + 1)) in prem_set:
        d_face = 1 + check_cube_facelike_depth(n, premises + [Ineq(a_orig, b_orig + 1)], root.right)
        d_adv = check_cube_facelike_depth(n, premises + [Ineq(neg_a, -b_orig)], root.left)
        return max(d_face, d_adv)
    raise AssertionError(f"Non-Cube-Facelike SP node: a={a_orig}, b={b_orig}")


def replay_subproof_into(target: CPMinProof, sub: CPMinProof) -> int:
    mapping: list[int] = []
    for st in sub.steps:
        if st.rule == "box":
            mapping.append(target.index[st.ineq])
        elif st.rule == "axiom":
            if st.ineq in target.index:
                mapping.append(target.index[st.ineq])
            else:
                mapping.append(target.ensure_axiom(st.ineq))
        elif st.rule == "add":
            p1, p2 = st.parents
            res = target.add(mapping[p1], mapping[p2])
            assert res is not None
            mapping.append(res)
        elif st.rule == "div":
            (p1,) = st.parents
            mapping.append(target.div(mapping[p1], st.divisor))
        else:
            raise AssertionError(st.rule)
    return mapping[-1]


def compile_sp_to_unary_cp(
    n: int,
    premises: list[Ineq],
    root: SPNode,
    mode: str = "heavy_light",
    depth_tracker: Optional[list[int]] = None,
    _cur_lift_depth: int = 0,
) -> CPMinProof:
    """Theorem 1A (mode='heavy_light') and Theorem 1B (mode='facelike') compiler into strict CP_min."""
    assert mode in ("heavy_light", "facelike")
    if depth_tracker is not None and _cur_lift_depth > depth_tracker[0]:
        depth_tracker[0] = _cur_lift_depth
    if root.query_a is None:
        return unary_farkas_refutation(n, premises)
    assert root.left is not None and root.right is not None
    a_orig = root.query_a
    b_orig = root.query_b
    neg_a = tuple(-c for c in a_orig)
    sL = root.left.leaf_size()
    sR = root.right.leaf_size()

    lb_pos = max((p.b for p in premises if p.a == a_orig), default=None)
    lb_neg = max((p.b for p in premises if p.a == neg_a), default=None)
    min_orig = sum(c for c in a_orig if c < 0)
    max_orig = sum(c for c in a_orig if c > 0)
    min_neg = sum(c for c in neg_a if c < 0)

    if mode == "heavy_light":
        # Theorem 1A: strictly lift the lighter subtree (s_light <= floor(s/2)) to guarantee
        # face-lifting nesting depth <= floor(log2 s) even on arbitrarily skewed facelike trees.
        if sL <= sR:
            a, b = a_orig, b_orig
            light_sub, heavy_sub = root.left, root.right
            start_beta = lb_pos
        else:
            a, b = neg_a, -(b_orig + 1)
            light_sub, heavy_sub = root.right, root.left
            start_beta = lb_neg
    else:
        # Theorem 1B: Cube-Facelike SP sharpening — strictly follow the Cube-Facelike face edge.
        if b_orig >= max_orig:
            return compile_sp_to_unary_cp(
                n, premises, root.left, mode=mode, depth_tracker=depth_tracker, _cur_lift_depth=_cur_lift_depth
            )
        if b_orig + 1 <= min_orig:
            return compile_sp_to_unary_cp(
                n, premises, root.right, mode=mode, depth_tracker=depth_tracker, _cur_lift_depth=_cur_lift_depth
            )
        if (lb_pos is not None and lb_pos >= b_orig) or b_orig == min_orig:
            a, b = a_orig, b_orig
            light_sub, heavy_sub = root.left, root.right
            start_beta = lb_pos
        elif (lb_neg is not None and lb_neg >= -(b_orig + 1)) or -(b_orig + 1) == min_neg:
            a, b = neg_a, -(b_orig + 1)
            light_sub, heavy_sub = root.right, root.left
            start_beta = lb_neg
        else:
            raise AssertionError(f"mode='facelike' called on non-Cube-Facelike node: a={a_orig}, b={b_orig}")

    min_a = sum(c for c in a if c < 0)
    max_a = sum(c for c in a if c > 0)

    # Degenerate Cases 1 & 2 (cube-tautological branch inequality; no lifting needed)
    if b >= max_a:
        return compile_sp_to_unary_cp(
            n, premises, light_sub, mode=mode, depth_tracker=depth_tracker, _cur_lift_depth=_cur_lift_depth
        )
    if b + 1 <= min_a:
        return compile_sp_to_unary_cp(
            n, premises, heavy_sub, mode=mode, depth_tracker=depth_tracker, _cur_lift_depth=_cur_lift_depth
        )

    proof = CPMinProof(n, premises)

    if start_beta is not None and start_beta >= min_a:
        if start_beta >= b + 1:
            ax_idx = proof.ensure_axiom(Ineq(a, start_beta))
            if start_beta > b + 1:
                proof.add(ax_idx, proof.mul_add_chain(proof.get_zero_ge_m1(), start_beta - (b + 1)))
            heavy_p = compile_sp_to_unary_cp(
                n,
                premises + [Ineq(a, b + 1)],
                heavy_sub,
                mode=mode,
                depth_tracker=depth_tracker,
                _cur_lift_depth=_cur_lift_depth,
            )
            replay_subproof_into(proof, heavy_p)
            return proof
        cur_face_idx = proof.ensure_axiom(Ineq(a, start_beta))
        beta_lo = start_beta
    else:
        cur_face_opt = proof.derive_box_bound(a, min_a)
        assert cur_face_opt is not None
        cur_face_idx = cur_face_opt
        beta_lo = min_a

    if mode == "facelike":
        assert beta_lo == b, f"Cube-Facelike mode expected 1 slab, got {b - beta_lo + 1}"

    for beta in range(beta_lo, b + 1):
        sub_prems = premises + [Ineq(a, beta), Ineq(tuple(-c for c in a), -beta)]
        sub_p = compile_sp_to_unary_cp(
            n,
            sub_prems,
            light_sub,
            mode=mode,
            depth_tracker=depth_tracker,
            _cur_lift_depth=_cur_lift_depth + 1,
        )
        res_idx = lift_face_refutation(proof, a, beta, cur_face_idx, sub_p)
        if proof.steps[res_idx].ineq.is_contradiction():
            return proof
        cur_face_idx = res_idx

    assert proof.steps[cur_face_idx].ineq == Ineq(a, b + 1)
    heavy_p = compile_sp_to_unary_cp(
        n,
        premises + [Ineq(a, b + 1)],
        heavy_sub,
        mode=mode,
        depth_tracker=depth_tracker,
        _cur_lift_depth=_cur_lift_depth,
    )
    replay_subproof_into(proof, heavy_p)
    return proof


def unary_cg_cut_derivation(
    n: int, premises: list[Ineq], target_a: tuple[int, ...], target_gamma: int
) -> CPMinProof:
    """Theorem 2A: Unary elimination of arbitrary-divisor rank-1 CG cut (gamma >= m(a), (a, gamma) != (0, 0))."""
    min_a = sum(c for c in target_a if c < 0)
    max_a = sum(c for c in target_a if c > 0)
    assert target_gamma >= min_a, f"Theorem 2A requires gamma >= m(a): got {target_gamma} < {min_a}"
    assert any(c != 0 for c in target_a) or target_gamma != 0, "Theorem 2A requires (a, gamma) != (0, 0)"
    proof = CPMinProof(n, premises)
    if target_gamma == min_a:
        res_opt = proof.derive_box_bound(target_a, target_gamma)
        assert res_opt is not None
        return proof
    if target_gamma > max_a:
        return unary_farkas_refutation(n, premises)
    cur_opt = proof.derive_box_bound(target_a, min_a)
    assert cur_opt is not None
    cur_idx = cur_opt
    for beta in range(min_a, target_gamma):
        sub_prems = premises + [Ineq(target_a, beta), Ineq(tuple(-c for c in target_a), -beta)]
        sub_p = unary_farkas_refutation(n, sub_prems)
        res_idx = lift_face_refutation(proof, target_a, beta, cur_idx, sub_p)
        if proof.steps[res_idx].ineq.is_contradiction():
            return proof
        cur_idx = res_idx
    assert proof.steps[cur_idx].ineq == Ineq(target_a, target_gamma)
    return proof


# ---------------------------------------------------------------------------
# General Binary Cutting Planes (CP) & Theorem 2B Step 1+2 Compiler
# ---------------------------------------------------------------------------

@dataclass
class BinaryCPStep:
    ineq: Ineq
    rule: str  # "axiom", "box", "lincomb", "div"
    parents: tuple[int, ...]
    coeffs: tuple[int, ...] = ()
    divisor: int = 1


class BinaryCPProof:
    """General binary Cutting Planes proof DAG allowing arbitrary nonnegative integer
    linear combinations and arbitrary integer divisors k >= 1."""

    def __init__(self, n: int, premises: list[Ineq]):
        assert n >= 1
        self.n = n
        self.premises = list(premises)
        self.premise_set = set(premises)
        self.steps: list[BinaryCPStep] = []
        self.box_pos: list[int] = []
        self.box_neg: list[int] = []
        for i in range(n):
            a_pos = tuple(1 if j == i else 0 for j in range(n))
            a_neg = tuple(-1 if j == i else 0 for j in range(n))
            self.box_pos.append(self._append(BinaryCPStep(Ineq(a_pos, 0), "box", ())))
            self.box_neg.append(self._append(BinaryCPStep(Ineq(a_neg, -1), "box", ())))

    def _append(self, st: BinaryCPStep) -> int:
        idx = len(self.steps)
        self.steps.append(st)
        return idx

    def axiom(self, ax: Ineq) -> int:
        assert ax in self.premise_set
        return self._append(BinaryCPStep(ax, "axiom", ()))

    def lincomb(self, p1: int, c1: int, p2: int, c2: int) -> int:
        assert c1 >= 0 and c2 >= 0
        L1, L2 = self.steps[p1].ineq, self.steps[p2].ineq
        a = tuple(c1 * L1.a[j] + c2 * L2.a[j] for j in range(self.n))
        b = c1 * L1.b + c2 * L2.b
        return self._append(BinaryCPStep(Ineq(a, b), "lincomb", (p1, p2), coeffs=(c1, c2)))

    def div(self, p1: int, k: int) -> int:
        assert k >= 1
        L1 = self.steps[p1].ineq
        for c in L1.a:
            assert c % k == 0
        a = tuple(c // k for c in L1.a)
        b = ceil_div(L1.b, k)
        return self._append(BinaryCPStep(Ineq(a, b), "div", (p1,), divisor=k))

    def max_var_coeff(self) -> int:
        return max((st.ineq.max_var_coeff() for st in self.steps), default=0)

    def max_divisor(self) -> int:
        return max((st.divisor for st in self.steps if st.rule == "div"), default=1)


def verify_binary_cp_refutation(n: int, premises: list[Ineq], proof: BinaryCPProof) -> int:
    """Completely independent checker for general binary CP refutations; returns division-depth d."""
    prem_set = set(premises)
    box_set = set()
    for i in range(n):
        box_set.add(Ineq(tuple(1 if j == i else 0 for j in range(n)), 0))
        box_set.add(Ineq(tuple(-1 if j == i else 0 for j in range(n)), -1))
    assert len(proof.steps) >= 1
    depths: list[int] = []
    for i, st in enumerate(proof.steps):
        if st.rule == "axiom":
            assert st.ineq in prem_set and st.parents == ()
            depths.append(0)
        elif st.rule == "box":
            assert st.ineq in box_set and st.parents == ()
            depths.append(0)
        elif st.rule == "lincomb":
            p1, p2 = st.parents
            c1, c2 = st.coeffs
            assert 0 <= p1 < i and 0 <= p2 < i and c1 >= 0 and c2 >= 0
            L1, L2 = proof.steps[p1].ineq, proof.steps[p2].ineq
            exp_a = tuple(c1 * L1.a[j] + c2 * L2.a[j] for j in range(n))
            exp_b = c1 * L1.b + c2 * L2.b
            assert st.ineq == Ineq(exp_a, exp_b)
            d_val = 0
            if c1 > 0:
                d_val = max(d_val, depths[p1])
            if c2 > 0:
                d_val = max(d_val, depths[p2])
            depths.append(d_val)
        elif st.rule == "div":
            (p1,) = st.parents
            k = st.divisor
            assert 0 <= p1 < i and k >= 1
            L1 = proof.steps[p1].ineq
            for c in L1.a:
                assert c % k == 0
            exp_a = tuple(c // k for c in L1.a)
            exp_b = ceil_div(L1.b, k)
            assert st.ineq == Ineq(exp_a, exp_b)
            depths.append(depths[p1] + (1 if k >= 2 else 0))
        else:
            raise AssertionError(f"Unknown binary CP rule: {st.rule}")
    assert proof.steps[-1].ineq == Ineq(tuple(0 for _ in range(n)), 1)
    return depths[-1]


def compile_binary_cp_to_unary_cp(
    n: int, premises: list[Ineq], bin_proof: BinaryCPProof
) -> tuple[CPMinProof, int, dict[int, Ineq]]:
    """Theorem 2B Step 1 (Depth-Stratified Residue Normal Form) + Step 2 (Level-by-level CP_min compilation)."""
    d = verify_binary_cp_refutation(n, premises, bin_proof)
    L = len(bin_proof.steps)
    N = L + 2 * n
    zero_vec = tuple(0 for _ in range(n))

    # Step 1: Depth-Stratified Residue Normal Form
    depths: list[int] = []
    reduced: dict[int, Ineq] = {}
    levels: dict[int, list[int]] = {r: [] for r in range(d + 1)}
    comb: list[dict[int, int]] = []

    for i, st in enumerate(bin_proof.steps):
        if st.rule in ("axiom", "box"):
            depths.append(0)
            reduced[i] = st.ineq
            levels[0].append(i)
            comb.append({i: 1})
        elif st.rule == "lincomb":
            p1, p2 = st.parents
            c1, c2 = st.coeffs
            d_val = 0
            cur_comb: dict[int, int] = {}
            if c1 > 0:
                d_val = max(d_val, depths[p1])
                for j, mu in comb[p1].items():
                    cur_comb[j] = cur_comb.get(j, 0) + c1 * mu
            if c2 > 0:
                d_val = max(d_val, depths[p2])
                for j, mu in comb[p2].items():
                    cur_comb[j] = cur_comb.get(j, 0) + c2 * mu
            depths.append(d_val)
            comb.append(cur_comb)
        elif st.rule == "div":
            (p1,) = st.parents
            c_i = st.divisor
            if c_i == 1:
                # Trivial k=1 division is a no-op; contributes 0 to division-depth
                depths.append(depths[p1])
                comb.append(dict(comb[p1]))
                continue
            r = depths[p1] + 1
            depths.append(r)
            parent_comb = comb[p1]
            # Verify parent_comb exactly recovers H_i
            sum_a = [0] * n
            sum_b = 0
            for j, mu in parent_comb.items():
                Ej = reduced[j]
                for u in range(n):
                    sum_a[u] += mu * Ej.a[u]
                sum_b += mu * Ej.b
            assert Ineq(tuple(sum_a), sum_b) == bin_proof.steps[p1].ineq

            # Decompose mu_j = q_j * c_i + b_j with 0 <= b_j < c_i
            q_map: dict[int, int] = {}
            red_a = [0] * n
            red_b = 0
            for j, mu in parent_comb.items():
                q_j, b_j = divmod(mu, c_i)
                if q_j > 0:
                    q_map[j] = q_j
                if b_j > 0:
                    Ej = reduced[j]
                    for u in range(n):
                        red_a[u] += b_j * Ej.a[u]
                    red_b += b_j * Ej.b
            for u in range(n):
                assert red_a[u] % c_i == 0
            a_prime = tuple(red_a[u] // c_i for u in range(n))
            gamma_prime = ceil_div(red_b, c_i)
            E_prime = Ineq(a_prime, gamma_prime)
            assert E_prime.max_var_coeff() <= N ** r, f"Step 1 coeff bound violated at level {r}"

            reduced[i] = E_prime
            levels.setdefault(r, []).append(i)
            my_comb = dict(q_map)
            my_comb[i] = my_comb.get(i, 0) + 1
            comb.append(my_comb)

            # Verify exact recovery E_i == E'_i + sum q_j E'_j
            rec_a = [0] * n
            rec_b = 0
            for j, mu in my_comb.items():
                Ej = reduced[j]
                for u in range(n):
                    rec_a[u] += mu * Ej.a[u]
                rec_b += mu * Ej.b
            assert Ineq(tuple(rec_a), rec_b) == st.ineq
        else:
            raise AssertionError(st.rule)

    # Step 2: Level-by-level unary compilation via Theorem 2A and Lemma 2
    master = CPMinProof(n, premises)
    active_prems: list[Ineq] = list(premises)
    active_set: set[Ineq] = set(premises)
    contra_ineq = Ineq(zero_vec, 1)

    for r in range(1, d + 1):
        for i in levels.get(r, []):
            E_p = reduced[i]
            a_p, g_p = E_p.a, E_p.b
            min_ap = E_p.min_on_cube()
            max_ap = E_p.max_on_cube()
            if g_p > max_ap:
                p_fin = unary_farkas_refutation(n, active_prems)
                replay_subproof_into(master, p_fin)
                return master, d, reduced
            g_tilde = max(g_p, min_ap)
            if a_p == zero_vec and g_tilde == 0:
                continue
            clamped = Ineq(a_p, g_tilde)
            if clamped in active_set:
                continue
            if g_tilde == min_ap:
                master.derive_box_bound(a_p, g_tilde)
                active_prems.append(clamped)
                active_set.add(clamped)
            else:
                assert g_tilde == g_p and g_tilde > min_ap and a_p != zero_vec
                p_cut = unary_cg_cut_derivation(n, active_prems, a_p, g_tilde)
                replay_subproof_into(master, p_cut)
                if contra_ineq in master.index:
                    return master, d, reduced
                assert clamped in master.index
                active_prems.append(clamped)
                active_set.add(clamped)

    p_fin = unary_farkas_refutation(n, active_prems)
    replay_subproof_into(master, p_fin)
    return master, d, reduced


# ---------------------------------------------------------------------------
# Suite 0: Static AST Purity & Zero-Float / Zero-Div / Zero-NegPow Audit
# ---------------------------------------------------------------------------

def suite_0_ast_audit() -> None:
    print("[Suite 0] Static AST Purity & Zero-Float / Zero-ast.Div / Zero-NegPow Audit")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"__future__", "ast", "dataclasses", "fractions", "pathlib", "sys", "typing"}
    found_imports: set[str] = set()
    div_count = 0
    float_count = 0
    neg_pow_count = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            found_imports.add(node.module.split(".")[0])
        elif isinstance(node, ast.Div):
            div_count += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            float_count += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            float_count += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                neg_pow_count += 1
            elif isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                neg_pow_count += 1
    assert found_imports <= allowed_imports, f"Unexpected imports: {found_imports - allowed_imports}"
    assert div_count == 0, f"Found {div_count} ast.Div nodes!"
    assert float_count == 0, f"Found {float_count} float/complex nodes!"
    assert neg_pow_count == 0, f"Found {neg_pow_count} negative ast.Pow nodes!"
    print(f"  PASS: imports={sorted(found_imports)}, ast.Div=0, float/complex=0, neg_pow=0")


# ---------------------------------------------------------------------------
# Suite 1: Lemma 2 — Early-Stop Buss-Clote Unary Farkas Refutation
# ---------------------------------------------------------------------------

def suite_1_unary_farkas() -> None:
    print("[Suite 1] Lemma 2: Early-Stop Buss-Clote Unary Farkas Refutation")
    # 1a. Doubling chain with exponential minimal Farkas multiplier 2^(k-1)
    for k in [6, 10, 14, 18, 24]:
        prems = [Ineq(tuple(1 if j == 0 else 0 for j in range(k)), 1)]
        for i in range(k - 1):
            row = [0] * k
            row[i] = -1
            row[i + 1] = 2
            prems.append(Ineq(tuple(row), 0))
        row_last = [0] * k
        row_last[k - 1] = -1
        prems.append(Ineq(tuple(row_last), 0))

        box = [Ineq(tuple(1 if j == i else 0 for j in range(k)), 0) for i in range(k)] + \
              [Ineq(tuple(-1 if j == i else 0 for j in range(k)), -1) for i in range(k)]
        _, cs, _ = exact_farkas_certificate(k, box + prems)
        assert max(cs) == (1 << (k - 1))

        proof = unary_farkas_refutation(k, prems)
        contra = Ineq(tuple(0 for _ in range(k)), 1)
        verify_cp_min_derivation(k, prems, proof, contra)

        C = 2
        assert proof.max_var_coeff() <= 3 * (k + 1) * C
        assert proof.max_const() <= 7 * k * (k + 1) * C
        assert len(proof.steps) <= 11 * k * k * ilog2_ceil(2 * k * C)
        print(f"  k={k:2d}: min Farkas mult=2^{k-1}={max(cs):8d} -> CP_min len={len(proof.steps):3d}, "
              f"W_var={proof.max_var_coeff()}, W_const={proof.max_const()}")

    # 1b. Dense Fibonacci-multiplier LP-infeasible system (x_0 >= 1, x_{i+1} + x_{i+2} >= x_i, x_{k-2} <= 0, x_{k-1} <= 0)
    for k in [8, 12, 16]:
        prems_f = [Ineq(tuple(1 if j == 0 else 0 for j in range(k)), 1)]
        for i in range(k - 2):
            row = [0] * k
            row[i] = -1
            row[i + 1] = 1
            row[i + 2] = 1
            prems_f.append(Ineq(tuple(row), 0))
        for idx_end in (k - 2, k - 1):
            row = [0] * k
            row[idx_end] = -1
            prems_f.append(Ineq(tuple(row), 0))
        box = [Ineq(tuple(1 if j == i else 0 for j in range(k)), 0) for i in range(k)] + \
              [Ineq(tuple(-1 if j == i else 0 for j in range(k)), -1) for i in range(k)]
        _, cs_f, _ = exact_farkas_certificate(k, box + prems_f)
        proof_f = unary_farkas_refutation(k, prems_f)
        verify_cp_min_derivation(k, prems_f, proof_f, Ineq(tuple(0 for _ in range(k)), 1))
        assert proof_f.max_var_coeff() <= 3 * (k + 1)
        assert proof_f.max_const() <= 7 * k * (k + 1)
        assert len(proof_f.steps) <= 11 * k * k * ilog2_ceil(2 * k)
        print(f"  Fibonacci k={k:2d}: max Farkas mult={max(cs_f):4d} -> CP_min len={len(proof_f.steps):3d}, "
              f"W_var={proof_f.max_var_coeff()}, W_const={proof_f.max_const()}")
    print("  PASS: Suite 1")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 3 (Binary-Averaging Compression) & Proposition 3 (Chvatal Rank)
# ---------------------------------------------------------------------------

def clip_poly_exact(
    poly: list[tuple[Fraction, Fraction]], u: int, v: int, d: int
) -> list[tuple[Fraction, Fraction]]:
    out: list[tuple[Fraction, Fraction]] = []
    m = len(poly)
    for i in range(m):
        p1 = poly[i]
        p2 = poly[(i + 1) % m]
        v1 = u * p1[0] + v * p1[1] - d
        v2 = u * p2[0] + v * p2[1] - d
        if v1 >= 0:
            if not out or out[-1] != p1:
                out.append(p1)
            if v2 < 0:
                t = frac_div(v1, v1 - v2)
                pt = (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]))
                if not out or out[-1] != pt:
                    out.append(pt)
        elif v2 >= 0:
            t = frac_div(v1, v1 - v2)
            pt = (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]))
            if not out or out[-1] != pt:
                out.append(pt)
    if len(out) > 1 and out[0] == out[-1]:
        out.pop()
    return out


def suite_2_compression_and_chvatal_rank() -> None:
    print("[Suite 2] Lemma 3 (Binary-Averaging Compression & All 4 Zero-Vector Regimes) & Proposition 3")
    # 2a. Verify Lemma 3 bounds over general stress vectors AND all four zero-vector regimes:
    #     (name, e, f, a, beta, M, expect_contra)
    cases = [
        ("general-3d-a", (2, -3, 1), 1, (1, 2, -1), 0, 12, False),
        ("general-4d", (3, -2, 4, -1), 2, (-2, 1, 3, -2), -1, 20, False),
        ("general-3d-b", (1, 1, -2), -1, (2, -1, 1), 1, 15, False),
        # All 4 zero-vector regimes (including exact reproducers from AUDIT.md):
        ("zero-vec R_r=1 (early contra)", (-2,), -1, (1,), 1, 4, True),
        ("zero-vec R_r=3>=2 (div by R_r -> contra)", (-4,), -1, (2,), 2, 4, True),
        ("zero-vec R_r=0 (skip 0>=0)", (-8, 0), -1, (4, 0), 3, 8, False),
        ("zero-vec R_r=-1 (virtual (0,0))", (-2, -2, 0), -1, (1, 1, 0), 1, 4, False),
        ("zero-vec R_r=-2 (Lemma 1(2), 3-CNF crash)", (2, 2, 0), 3, (-2, -2, 0), -2, 4, False),
        ("zero-vec R_r=-13 (Lemma 1(2) doubling)", (4, 4, 0), 3, (-2, -2, 0), -4, 4, False),
        ("zero-vec virtual (0,0) final output", (-1, 0), 0, (1, 0), 0, 2, False),
    ]
    for name, e, f, a, beta, M, expect_contra in cases:
        n = len(e)
        face = Ineq(a, beta)
        hi = Ineq(tuple(e[j] + M * a[j] for j in range(n)), f + M * beta)
        prems = [face, hi]
        p = CPMinProof(n, prems)
        f_idx = p.ensure_axiom(face)
        hi_idx = p.ensure_axiom(hi)
        before_len = len(p.steps)
        new_idx, new_M, is_contra = binary_averaging_compress(p, e, f, a, beta, f_idx, hi_idx, M)
        added = len(p.steps) - before_len
        B = f - sum(c for c in e if c < 0)
        assert is_contra == expect_contra, f"{name}: expected is_contra={expect_contra}, got {is_contra}"
        zero_vec = tuple(0 for _ in range(n))
        if is_contra:
            assert new_idx is not None
            verify_cp_min_derivation(n, prems, p, Ineq(zero_vec, 1))
        else:
            assert 0 <= new_M <= B
            target = Ineq(tuple(e[j] + new_M * a[j] for j in range(n)), f + new_M * beta)
            if target == Ineq(zero_vec, 0):
                assert new_idx is None
                verify_cp_min_derivation(n, prems, p, p.steps[-1].ineq)
            else:
                assert new_idx is not None
                verify_cp_min_derivation(n, prems, p, target)
        W_e = max(abs(c) for c in e)
        c_a = max(abs(c) for c in a)
        bound_lines = n * (2 * ilog2_floor(max(1, W_e)) + 1) + B * (3 * ilog2_ceil(M) + 2 * ilog2_ceil(n * W_e))
        assert added <= bound_lines, f"{name}: added={added} > bound={bound_lines}"
        for st in p.steps[before_len:]:
            assert st.ineq.max_var_coeff() <= 2 * W_e + (M + B) * c_a
            assert abs(st.ineq.b) <= 4 * n * W_e + (M + B) * n * c_a
    print(f"  Lemma 3 verified on all {len(cases)} stress & zero-vector cases (exact line/coeff bounds)")

    # 2b. Proposition 3: exact Chvatal closure Q_{2B,B}^{(r)} for B = 1..12
    for B in range(1, 13):
        poly = [
            (Fraction(0), Fraction(0)),
            (Fraction(1, 2), Fraction(-B)),
            (Fraction(2), Fraction(-B)),
            (Fraction(2), Fraction(1)),
            (Fraction(0), Fraction(1)),
        ]
        for r in range(B + 1):
            q_r = (Fraction(1, 2), Fraction(-2 * B + r, 2))
            if r < B:
                # Verify q_r is in poly (as an exact vertex!) and violates Y + B*X >= 0
                assert q_r in poly, f"B={B}, r={r}: q_r={q_r} not in poly={poly}"
                assert B * q_r[0] + q_r[1] < 0
                assert any(B * x + y < 0 for x, y in poly)
            else:
                # At round r == B, Y + B*X >= 0 holds on the entire closure!
                assert all(B * x + y >= 0 for x, y in poly)
                break
            cuts: list[tuple[int, int, int]] = []
            for v in range(1, 5):
                for u in range(0, 2 * B * v + 1):
                    if igcd(u, v) != 1:
                        continue
                    mn = min(u * x + v * y for x, y in poly)
                    rhs = frac_ceil(mn)
                    if rhs > mn:
                        cuts.append((u, v, rhs))
            for u, v, rhs in cuts:
                poly = clip_poly_exact(poly, u, v, rhs)
    print("  Proposition 3 verified: exact Chvatal rank(Y + B*X >= 0; Q_{2B,B}) == B for all B=1..12")
    print("  PASS: Suite 2")


# ---------------------------------------------------------------------------
# Suite 3: Theorems 1A & 1B — General SP, Tseitin(K_4), Oblique PHP, F_3-Linear,
#          Adversarial Skewed Tree, 8-Clause 3-CNF Reproducer, Empty-Clause CNF
# ---------------------------------------------------------------------------

def build_tseitin_sp(edges: list[tuple[int, int]], charges: list[int], facelike: bool) -> tuple[int, list[Ineq], SPNode]:
    num_v = len(charges)
    n = len(edges)
    inc: list[list[int]] = [[] for _ in range(num_v)]
    for e_idx, (u, v) in enumerate(edges):
        inc[u].append(e_idx)
        inc[v].append(e_idx)
    clauses: list[Ineq] = []
    for v in range(num_v):
        deg = len(inc[v])
        for mask in range(1 << deg):
            bits = [(mask >> k) & 1 for k in range(deg)]
            if sum(bits) % 2 != charges[v]:
                a = [0] * n
                b = 1
                for k, e_idx in enumerate(inc[v]):
                    if bits[k] == 0:
                        a[e_idx] += 1
                    else:
                        a[e_idx] -= 1
                        b -= 1
                clauses.append(Ineq(tuple(a), b))

    def vec_subset(verts: list[int]) -> tuple[int, ...]:
        v = [0] * n
        for u in verts:
            for e_idx in inc[u]:
                v[e_idx] += 1
        return tuple(v)

    def q_val(a_vec: tuple[int, ...], lo: int, hi: int, cont) -> SPNode:
        if lo == hi:
            return cont(lo)
        if facelike:
            return SPNode(a_vec, lo, cont(lo), q_val(a_vec, lo + 1, hi, cont))
        m = (lo + hi) // 2
        return SPNode(a_vec, m, q_val(a_vec, lo, m, cont), q_val(a_vec, m + 1, hi, cont))

    def refute_sub(verts: list[int], k_I: int) -> SPNode:
        if len(verts) == 1:
            v = verts[0]
            def br(k: int) -> SPNode:
                if k == len(inc[v]):
                    return SPNode()
                e_idx = inc[v][k]
                a = tuple(1 if j == e_idx else 0 for j in range(n))
                return SPNode(a, 0, br(k + 1), br(k + 1))
            return br(0)
        mid = len(verts) // 2
        I1, I2 = verts[:mid], verts[mid:]
        a1 = vec_subset(I1)
        p1 = sum(charges[v] for v in I1) % 2
        def after_a1(val1: int) -> SPNode:
            if val1 % 2 != p1:
                return refute_sub(I1, val1)
            return refute_sub(I2, k_I - val1)
        return q_val(a1, 0, min(sum(a1), k_I), after_a1)

    all_v = list(range(num_v))
    a_all = vec_subset(all_v)
    half_all = tuple(1 for _ in range(n))

    def after_root(k_all: int) -> SPNode:
        if k_all % 2 == 1:
            if facelike:
                # Strictly Cube-Facelike sweep Q(x) = 0, 1, ..., k_all // 2 (matching Corollary 1.2)
                return q_val(half_all, 0, k_all // 2 + 1, lambda _: SPNode())
            return SPNode(half_all, k_all // 2, SPNode(), SPNode())
        return refute_sub(all_v, k_all)

    return n, clauses, q_val(a_all, 0, 2 * n, after_root)


def suite_3_sp_to_cpstar() -> None:
    print("[Suite 3] Theorems 1A & 1B: SP* -> Unary CP* (Tseitin, PHP, F_3, Reproducers, Skewed Tree)")
    # 3a. Tseitin(K_4) — Theorem 1A (heavy_light) on Balanced SP & Theorem 1B (facelike) on Cube-Facelike SP
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    k4_charges = [1, 0, 0, 0]
    for label, facelike, comp_mode in [
        ("Balanced SP -> Thm 1A heavy_light", False, "heavy_light"),
        ("Cube-Facelike SP -> Thm 1B facelike", True, "facelike"),
    ]:
        n, clauses, sp_root = build_tseitin_sp(k4_edges, k4_charges, facelike=facelike)
        s = sp_root.leaf_size()
        c = 2
        tracker = [0]
        cp = compile_sp_to_unary_cp(n, clauses, sp_root, mode=comp_mode, depth_tracker=tracker)
        verify_cp_min_derivation(n, clauses, cp, Ineq(tuple(0 for _ in range(n)), 1))
        if comp_mode == "heavy_light":
            d_bound = ilog2_floor(s)
            assert tracker[0] <= d_bound
        else:
            d_bound = check_cube_facelike_depth(n, clauses, sp_root)
            assert tracker[0] <= d_bound
        assert cp.max_var_coeff() <= (6 * n * c) ** (d_bound + 1)
        assert cp.max_const() <= 3 * n * cp.max_var_coeff()
        print(f"  Tseitin(K_4) [{label}]: leaves={s}, lift_depth={tracker[0]}<={d_bound}, "
              f"CP_min len={len(cp.steps)}, W_var={cp.max_var_coeff()}, W_const={cp.max_const()}")

    # 3b. Oblique non-facelike SP tree on PHP_2^3 with query coeff c = 3 (Theorem 1A)
    php_clauses: list[Ineq] = []
    for i in range(3):
        a = [0] * 6
        a[2 * i] = 1
        a[2 * i + 1] = 1
        php_clauses.append(Ineq(tuple(a), 1))
    for j in range(2):
        for i1 in range(3):
            for i2 in range(i1 + 1, 3):
                a = [0] * 6
                a[2 * i1 + j] = -1
                a[2 * i2 + j] = -1
                php_clauses.append(Ineq(tuple(a), -1))

    def php_hole(j: int) -> SPNode:
        def br(i: int) -> SPNode:
            if i == 3:
                return SPNode()
            a = tuple(1 if k == 2 * i + j else 0 for k in range(6))
            return SPNode(a, 0, br(i + 1), br(i + 1))
        return br(0)

    mid = SPNode((1, 0, 1, 0, 1, 0), 1, php_hole(1), php_hole(0))
    oblique = SPNode((2, -1, -2, 3, 1, -1), 0, mid, mid)
    tracker_php = [0]
    cp_php = compile_sp_to_unary_cp(6, php_clauses, oblique, mode="heavy_light", depth_tracker=tracker_php)
    verify_cp_min_derivation(6, php_clauses, cp_php, Ineq(tuple(0 for _ in range(6)), 1))
    s_php = oblique.leaf_size()
    assert tracker_php[0] <= ilog2_floor(s_php)
    assert cp_php.max_var_coeff() <= (6 * 6 * 3) ** (ilog2_floor(s_php) + 1)
    print(f"  PHP_2^3 [Oblique SP, c=3]: leaves={s_php}, lift_depth={tracker_php[0]}<={ilog2_floor(s_php)}, "
          f"CP_min len={len(cp_php.steps)}, W_var={cp_php.max_var_coeff()}, W_const={cp_php.max_const()}")

    # 3c. Unsatisfiable F_3 linear system (both Theorem 1A heavy_light & Theorem 1B facelike)
    f3_clauses: list[Ineq] = [
        Ineq((-1, -1, 0, 0), -1),  # z_0 <= 2
        Ineq((0, 0, -1, -1), -1),  # z_1 <= 2
    ]
    for mask in range(16):
        bits = [(mask >> k) & 1 for k in range(4)]
        z0 = bits[0] + 2 * bits[1]
        z1 = bits[2] + 2 * bits[3]
        if z0 >= 3 or z1 >= 3:
            continue
        if (z0 + z1) % 3 != 0 or (z0 + z1) % 3 != 1:
            a = tuple(1 if bits[k] == 0 else -1 for k in range(4))
            b = 1 - sum(bits)
            f3_clauses.append(Ineq(a, b))
    zsum = (1, 2, 1, 2)
    def br_all4(k: int) -> SPNode:
        if k == 4:
            return SPNode()
        a = tuple(1 if j == k else 0 for j in range(4))
        return SPNode(a, 0, br_all4(k + 1), br_all4(k + 1))

    def sweep_zsum(lo: int) -> SPNode:
        if lo == 4:
            return br_all4(0)
        return SPNode(zsum, lo, br_all4(0), sweep_zsum(lo + 1))

    sp_f3 = sweep_zsum(0)
    d_face_f3 = check_cube_facelike_depth(4, f3_clauses, sp_f3)
    for m_name in ("heavy_light", "facelike"):
        tr_f3 = [0]
        cp_f3 = compile_sp_to_unary_cp(4, f3_clauses, sp_f3, mode=m_name, depth_tracker=tr_f3)
        verify_cp_min_derivation(4, f3_clauses, cp_f3, Ineq(tuple(0 for _ in range(4)), 1))
        d_lim = ilog2_floor(sp_f3.leaf_size()) if m_name == "heavy_light" else d_face_f3
        assert tr_f3[0] <= d_lim
        print(f"  F_3-linear [{m_name}]: leaves={sp_f3.leaf_size()}, lift_depth={tr_f3[0]}<={d_lim}, "
              f"CP_min len={len(cp_f3.steps)}, W_var={cp_f3.max_var_coeff()}, W_const={cp_f3.max_const()}")

    # 3d. Regression: audit-71's exact 8-clause 3-CNF 24-leaf parallel-query SP reproducer (Bug 1)
    cnf3_all8: list[Ineq] = []
    for mask in range(8):
        bits = [(mask >> k) & 1 for k in range(3)]
        a = tuple(1 if bits[k] == 0 else -1 for k in range(3))
        b = 1 - sum(bits)
        cnf3_all8.append(Ineq(a, b))

    def var_tree(nv: int, idx: int = 0) -> SPNode:
        if idx == nv:
            return SPNode()
        a = tuple(1 if j == idx else 0 for j in range(nv))
        return SPNode(a, 0, var_tree(nv, idx + 1), var_tree(nv, idx + 1))

    sp_repro = SPNode(
        (1, 1, 0), 1,
        SPNode((-2, -2, 0), -2, var_tree(3), var_tree(3)),
        var_tree(3),
    )
    assert sp_repro.leaf_size() == 24
    tr_repro = [0]
    cp_repro = compile_sp_to_unary_cp(3, cnf3_all8, sp_repro, mode="heavy_light", depth_tracker=tr_repro)
    verify_cp_min_derivation(3, cnf3_all8, cp_repro, Ineq((0, 0, 0), 1))
    assert tr_repro[0] <= ilog2_floor(24)
    assert cp_repro.max_var_coeff() <= (6 * 3 * 2) ** (ilog2_floor(24) + 1)
    print(f"  3-CNF 8-clause 24-leaf parallel-query reproducer: lift_depth={tr_repro[0]}<=4, "
          f"CP_min len={len(cp_repro.steps)}, W_var={cp_repro.max_var_coeff()}, W_const={cp_repro.max_const()}")

    # 3e. Regression: audit-71's direct Lemma 4 reproducer on feasible 3-var system + empty-clause CNF (Bugs 1 & 2)
    feas_prems = [
        Ineq((1, 1, 0), 1),
        Ineq((1, 1, 2), 3),
        Ineq((1, 1, -2), 0),
    ]
    # Verify feasibility at x = (1, 1, 1)
    assert all(sum(p.a[j] for j in range(3)) >= p.b for p in feas_prems)
    sub_feas = CPMinProof(3, feas_prems + [Ineq((-1, -1, 0), -1)])
    p1_i = sub_feas.ensure_axiom(Ineq((1, 1, 2), 3))
    p2_i = sub_feas.ensure_axiom(Ineq((1, 1, -2), 0))
    nf_i = sub_feas.ensure_axiom(Ineq((-1, -1, 0), -1))
    nf2_i = sub_feas.add(nf_i, nf_i)
    la_i = sub_feas.add(p1_i, nf2_i)  # -x0 - x1 + 2x2 >= 1 (M=2, B=3)
    lb_i = sub_feas.add(p2_i, nf2_i)  # -x0 - x1 - 2x2 >= -2 (M=2, B=2)
    lc_i = sub_feas.add(la_i, lb_i)   # -2x0 - 2x1 >= -1 (hits e=(-2,-2,0), f=-1, M=4, B=3 -> R_1=-1!)
    p12_i = sub_feas.add(p1_i, p2_i)  # 2x0 + 2x1 >= 3
    c2_i = sub_feas.add(lc_i, p12_i)  # 0 >= 2
    assert c2_i is not None
    sub_feas.div(c2_i, 2)             # 0 >= 1
    verify_cp_min_derivation(3, feas_prems + [Ineq((-1, -1, 0), -1)], sub_feas, Ineq((0, 0, 0), 1))

    tgt_feas = CPMinProof(3, feas_prems)
    f_feas_idx = tgt_feas.ensure_axiom(Ineq((1, 1, 0), 1))
    res_feas = lift_face_refutation(tgt_feas, (1, 1, 0), 1, f_feas_idx, sub_feas)
    assert tgt_feas.steps[res_feas].ineq == Ineq((1, 1, 0), 2)
    verify_cp_min_derivation(3, feas_prems, tgt_feas, Ineq((1, 1, 0), 2))
    print(f"  Direct Lemma 4 feasible 3-var zero-vec reproducer: CP_min len={len(tgt_feas.steps)}, "
          f"W_var={tgt_feas.max_var_coeff()}, derived x0+x1>=2")

    # Empty-clause CNF (0 >= 1) and cube-infeasible axiom (0 >= 5 -> div 5 -> 0 >= 1) tests (Bug 2)
    cp_empty = compile_sp_to_unary_cp(
        2, [Ineq((0, 0), 1)], SPNode((1, 0), 0, SPNode(), SPNode()), mode="heavy_light"
    )
    verify_cp_min_derivation(2, [Ineq((0, 0), 1)], cp_empty, Ineq((0, 0), 1))

    sub_k5 = CPMinProof(2, [Ineq((1, 0), 0), Ineq((-1, 0), 0), Ineq((0, 0), 5)])
    k5_idx = sub_k5.ensure_axiom(Ineq((0, 0), 5))
    sub_k5.div(k5_idx, 5)
    verify_cp_min_derivation(2, [Ineq((1, 0), 0), Ineq((-1, 0), 0), Ineq((0, 0), 5)], sub_k5, Ineq((0, 0), 1))
    tgt_k5 = CPMinProof(2, [Ineq((0, 0), 5)])
    res_k5 = lift_face_refutation(tgt_k5, (1, 0), 0, tgt_k5.box_pos[0], sub_k5)
    assert tgt_k5.steps[res_k5].ineq == Ineq((0, 0), 1)
    verify_cp_min_derivation(2, [Ineq((0, 0), 5)], tgt_k5, Ineq((0, 0), 1))
    print("  Empty-clause CNF (0>=1) & 0>=5 axiom early-termination regressions: PASS")

    # 3f. Adversarial skewed Cube-Facelike SP tree (face child size s-1, advance child size 1; Bug 5.1)
    k_sk = 10
    nv_sk = 2 * k_sk
    sk_clauses: list[Ineq] = [
        Ineq(tuple(1 if j < k_sk else 0 for j in range(nv_sk)), 1)  # x_0 v ... v x_{k-1}
    ]
    for i in range(k_sk):
        r1 = [0] * nv_sk
        r1[i] = -1
        r1[k_sk + i] = 1
        sk_clauses.append(Ineq(tuple(r1), 0))   # !x_i v y_i
        r2 = [0] * nv_sk
        r2[i] = -1
        r2[k_sk + i] = -1
        sk_clauses.append(Ineq(tuple(r2), -1))  # !x_i v !y_i
    # Verify LP-feasibility at root: x_i = y_i = 1/2
    pt_sk = [Fraction(1, 2)] * nv_sk
    assert all(sum(cl.a[j] * pt_sk[j] for j in range(nv_sk)) >= cl.b for cl in sk_clauses)

    def build_skewed(idx: int) -> SPNode:
        if idx == k_sk:
            return SPNode()
        a = tuple(1 if j == idx else 0 for j in range(nv_sk))
        # Left child (x_idx <= 0, Cube-Facelike face edge!) has k_sk - idx leaves; right child (x_idx >= 1) has 1 leaf!
        return SPNode(a, 0, build_skewed(idx + 1), SPNode())

    sp_skewed = build_skewed(0)
    s_sk = sp_skewed.leaf_size()
    assert s_sk == k_sk + 1
    d_face_sk = check_cube_facelike_depth(nv_sk, sk_clauses, sp_skewed)
    assert d_face_sk == k_sk  # Linear face-branching depth s - 1 = 10!
    tr_sk = [0]
    cp_sk = compile_sp_to_unary_cp(nv_sk, sk_clauses, sp_skewed, mode="heavy_light", depth_tracker=tr_sk)
    verify_cp_min_derivation(nv_sk, sk_clauses, cp_sk, Ineq(tuple(0 for _ in range(nv_sk)), 1))
    assert tr_sk[0] <= ilog2_floor(s_sk), f"Skewed tree violated Thm 1A depth: {tr_sk[0]} > {ilog2_floor(s_sk)}"
    assert tr_sk[0] < d_face_sk
    assert cp_sk.max_var_coeff() <= (6 * nv_sk * 1) ** (ilog2_floor(s_sk) + 1)
    print(f"  Adversarial skewed facelike tree (n={nv_sk}, s={s_sk}, d_face={d_face_sk}): "
          f"Thm 1A heavy_light lift_depth={tr_sk[0]} <= floor(log2 s)={ilog2_floor(s_sk)}, "
          f"CP_min len={len(cp_sk.steps)}, W_var={cp_sk.max_var_coeff()}")
    print("  PASS: Suite 3")


# ---------------------------------------------------------------------------
# Suite 4: Theorems 2A & 2B — Unary CG-Cut Elimination & Genuine Step 1+2
#          Depth-Stratified Collapse of High-Weight Binary CP Proof DAGs
# ---------------------------------------------------------------------------

def suite_4_unary_cg_and_depth_collapse() -> None:
    print("[Suite 4] Theorems 2A & 2B: Unary CG-Cut Elimination & Depth-Stratified Collapse (Step 1 + Step 2)")
    # 4a. Theorem 2A: Rank-1 CG cut x_0 >= 1 requiring binary divisor c = 2^k
    for k in [6, 10, 14]:
        prems: list[Ineq] = []
        for i in range(k - 1):
            row = [0] * k
            row[i] = 2
            row[i + 1] = -1
            prems.append(Ineq(tuple(row), 0))
        row_end = [0] * k
        row_end[k - 1] = 2
        prems.append(Ineq(tuple(row_end), 1))
        target_a = tuple(1 if j == 0 else 0 for j in range(k))
        target = Ineq(target_a, 1)
        p_cg = unary_cg_cut_derivation(k, prems, target_a, 1)
        verify_cp_min_derivation(k, prems, p_cg, target)
        W = 2
        assert p_cg.max_var_coeff() <= 30 * k * k * W * W
        assert p_cg.max_const() <= 90 * k * k * k * W * W
        print(f"  Theorem 2A (k={k:2d}, binary divisor 2^{k}={1<<k:5d}): CP_min len={len(p_cg.steps):3d}, "
              f"W_var={p_cg.max_var_coeff()}, W_const={p_cg.max_const()}")

    # 4b. Theorem 2B Step 1 + Step 2 on genuine Rank-2 binary CP proof DAGs (including gigantic 10^40 weights & 3^50 / 7^30 divisors!)
    for k_r, use_huge in [(5, False), (8, False), (5, True)]:
        # Variables: x_0..x_{k_r-1}, y_0..y_{k_r-1}, w, (and z_1, z_2 when use_huge=True)
        nv = 2 * k_r + (3 if use_huge else 1)
        w_idx = 2 * k_r
        z1_idx = 2 * k_r + 1
        z2_idx = 2 * k_r + 2
        prems_r2: list[Ineq] = []
        # Layer 1 (rank 1): forces x_0 >= 1
        p1_ineqs: list[Ineq] = []
        for i in range(k_r - 1):
            row = [0] * nv
            row[i] = 2
            row[i + 1] = -1
            ineq = Ineq(tuple(row), 0)
            prems_r2.append(ineq)
            p1_ineqs.append(ineq)
        row_e1 = [0] * nv
        row_e1[k_r - 1] = 2
        ineq_e1 = Ineq(tuple(row_e1), 1)
        prems_r2.append(ineq_e1)
        p1_ineqs.append(ineq_e1)
        # Layer 2 (rank 2, gated by x_0): forces y_0 >= 1 once x_0 >= 1
        p2_ineqs: list[Ineq] = []
        row_g = [0] * nv
        row_g[0] = -1
        row_g[k_r] = 2
        row_g[k_r + 1] = -1
        ineq_g = Ineq(tuple(row_g), -1)
        prems_r2.append(ineq_g)
        p2_ineqs.append(ineq_g)
        for i in range(1, k_r - 1):
            row = [0] * nv
            row[k_r + i] = 2
            row[k_r + i + 1] = -1
            ineq = Ineq(tuple(row), 0)
            prems_r2.append(ineq)
            p2_ineqs.append(ineq)
        row_e2 = [0] * nv
        row_e2[2 * k_r - 1] = 2
        ineq_e2 = Ineq(tuple(row_e2), 1)
        prems_r2.append(ineq_e2)
        p2_ineqs.append(ineq_e2)
        # Pure 3-CNF clauses: (!x_0 v !y_0 v w) and (!x_0 v !y_0 v !w)
        row_c1 = [0] * nv
        row_c1[0] = -1
        row_c1[k_r] = -1
        row_c1[w_idx] = 1
        ineq_c1 = Ineq(tuple(row_c1), -1)
        prems_r2.append(ineq_c1)
        row_c2 = [0] * nv
        row_c2[0] = -1
        row_c2[k_r] = -1
        row_c2[w_idx] = -1
        ineq_c2 = Ineq(tuple(row_c2), -2)
        prems_r2.append(ineq_c2)

        if use_huge:
            # Two 2-CNF clauses enforcing z_1 == z_2 (used to inject 10^40 intermediate weights!)
            rzp = [0] * nv
            rzp[z1_idx] = 1
            rzp[z2_idx] = -1
            ineq_zp = Ineq(tuple(rzp), 0)
            rzn = [0] * nv
            rzn[z1_idx] = -1
            rzn[z2_idx] = 1
            ineq_zn = Ineq(tuple(rzn), 0)
            prems_r2.extend([ineq_zp, ineq_zn])

        # Explicitly verify LP-feasibility at level 0 AND level 1!
        extra_half = [Fraction(1, 2), Fraction(1, 2)] if use_huge else []
        pt_l0 = [Fraction(1, 1 << (k_r - i)) for i in range(k_r)] + \
                [Fraction(1, 1 << (k_r - i)) for i in range(k_r)] + [Fraction(1, 2)] + extra_half
        assert all(Fraction(0) <= v <= Fraction(1) for v in pt_l0)
        assert all(sum(pr.a[j] * pt_l0[j] for j in range(nv)) >= pr.b for pr in prems_r2)

        pt_l1 = [Fraction(1)] + [Fraction(1, 1 << (k_r - i)) for i in range(1, k_r)] + \
                [Fraction(1, 1 << (k_r - i)) for i in range(k_r)] + [Fraction(1, 2)] + extra_half
        assert all(Fraction(0) <= v <= Fraction(1) for v in pt_l1)
        assert pt_l1[0] == Fraction(1)
        assert all(sum(pr.a[j] * pt_l1[j] for j in range(nv)) >= pr.b for pr in prems_r2)

        # Construct the explicit general binary CP proof DAG
        bp = BinaryCPProof(nv, prems_r2)
        p1_ids = [bp.axiom(q) for q in p1_ineqs]
        p2_ids = [bp.axiom(q) for q in p2_ineqs]
        c1_id = bp.axiom(ineq_c1)
        c2_id = bp.axiom(ineq_c2)

        # Combine Layer 1 -> 2^k_r * x_0 >= 1
        s1_id = p1_ids[0]
        for i in range(1, k_r):
            s1_id = bp.lincomb(s1_id, 2, p1_ids[i], 1)

        if not use_huge:
            e1_id = bp.div(s1_id, 1 << k_r)  # Depth 1: x_0 >= 1
            x0_id = e1_id
        else:
            zp_id = bp.axiom(ineq_zp)
            zn_id = bp.axiom(ineq_zn)
            W_huge = 10 ** 40
            m1_big = 3 ** 50
            c1_big = (1 << k_r) * m1_big
            h1_id = bp.lincomb(s1_id, m1_big, zp_id, c1_big * W_huge)
            # Also exercise a trivial k = 1 no-op division (Minor Typo 5)
            h1_noop = bp.div(h1_id, 1)
            e1_id = bp.div(h1_noop, c1_big)  # Depth 1: x_0 + 10^40 z_1 - 10^40 z_2 >= 1
            assert bp.steps[e1_id].ineq.max_var_coeff() == W_huge
            x0_id = bp.lincomb(e1_id, 1, zn_id, W_huge)  # x_0 >= 1 (depth 1)

        # Combine Layer 2 -> 2^k_r * y_0 >= 1 (depth 1)
        g0_id = bp.lincomb(p2_ids[0], 1, x0_id, 1)
        s2_id = g0_id
        for i in range(1, k_r):
            s2_id = bp.lincomb(s2_id, 2, p2_ids[i], 1)

        if not use_huge:
            e2_id = bp.div(s2_id, 1 << k_r)  # Depth 2: y_0 >= 1
            e12_id = bp.lincomb(e1_id, 1, e2_id, 1)
        else:
            m2_big = 7 ** 30
            c2_big = (1 << k_r) * m2_big
            # Inject BOTH huge quotient q = 10^30 AND huge nonzero remainder b = c2_big // 2 on depth-1 cut E1!
            # Since E1 + (-x_0 >= -1) + W_huge * Z_neg == (0 >= 0), adding c2_big * 10^30 copies preserves H2!
            zero_pad_a = bp.lincomb(e1_id, 1, bp.box_neg[0], 1)
            zero_pad = bp.lincomb(zero_pad_a, 1, zn_id, W_huge)
            h2_a = bp.lincomb(s2_id, m2_big, zn_id, c2_big * W_huge)
            h2_id = bp.lincomb(h2_a, 1, zero_pad, c2_big * (10 ** 30))
            e2_id = bp.div(h2_id, c2_big)  # Depth 2: y_0 - 10^40 z_1 + 10^40 z_2 >= 1
            assert bp.steps[e2_id].ineq.max_var_coeff() == W_huge
            e12_id = bp.lincomb(e1_id, 1, e2_id, 1)  # x_0 + y_0 >= 2 (10^40 terms cancel!)

        c12_id = bp.lincomb(c1_id, 1, c2_id, 1)  # -2 x_0 - 2 y_0 >= -3
        bp.lincomb(e12_id, 2, c12_id, 1)          # 0 >= 1

        # Execute Theorem 2B Step 1 + Step 2 completely blindly on the binary CP DAG!
        master, depth_d, reduced = compile_binary_cp_to_unary_cp(nv, prems_r2, bp)
        assert depth_d == 2
        verify_cp_min_derivation(nv, prems_r2, master, Ineq(tuple(0 for _ in range(nv)), 1))
        N_val = len(bp.steps) + 2 * nv
        assert master.max_var_coeff() <= 30 * nv * nv * (N_val ** (2 * depth_d))
        assert master.max_const() <= 90 * nv * nv * nv * (N_val ** (2 * depth_d))
        max_red_w = max(ineq.max_var_coeff() for ineq in reduced.values())
        if use_huge:
            assert bp.max_var_coeff() >= 10 ** 65
            assert bp.max_divisor() >= 7 ** 30
            assert max_red_w <= 2
            print(f"  Theorem 2B Step 1+2 HUGE-WEIGHT DAG (n={nv}, d=2, bin_W>10^65, div>=7^30): "
                  f"Step-1 max reduced coeff={max_red_w} -> CP_min len={len(master.steps)}, "
                  f"W_var={master.max_var_coeff()}, W_const={master.max_const()}")
        else:
            print(f"  Theorem 2B Step 1+2 Rank-2 DAG (k_r={k_r}, n={nv}, div=2^{k_r}={1<<k_r:3d}): "
                  f"CP_min len={len(master.steps):3d}, W_var={master.max_var_coeff()}, W_const={master.max_const()}")
    print("  PASS: Suite 4")


# ---------------------------------------------------------------------------
# Suite 5: Exact Algebraic Verification of All Closed-Form Constant Bounds
# ---------------------------------------------------------------------------

def suite_5_closed_form_bounds() -> None:
    print("[Suite 5] Exact Integer Verification of Closed-Form Bounds in Lemmas 1-4 & Theorems 1-2")
    # 5a. Lemma 2 length constant: (n^2 + 4n)*q + 4n + 2 <= 11 * n^2 * q for all n >= 1, q >= 1
    for n in range(1, 60):
        for C in [1, 2, 5, 10, 100]:
            q = ilog2_ceil(2 * n * C)
            assert q >= 1
            lhs = (n * n + 4 * n) * q + 4 * n + 2
            rhs = 11 * n * n * q
            assert lhs <= rhs
            # Also check Hadamard J bound: floor(log2((n*C)^n)) + 1 <= n * ceil(log2(2*n*C))
            J_max = ilog2_floor((n * C) ** n) + 1
            assert J_max <= n * q
            # Constant ratio bound: 7*n*(n+1)*C <= 3*n * (3*(n+1)*C)
            assert 7 * n * (n + 1) * C <= 3 * n * (3 * (n + 1) * C)

    # 5b. Updated Lemma 3 & Lemma 4 per-step line bounds & coefficient preservation
    for n in range(1, 25):
        for c in [1, 2, 5, 20]:
            for W_sub in [c, 3 * (n + 1) * c, 100 * c]:
                q = ilog2_ceil(4 * n * W_sub)
                assert q >= 2
                # Lemma 3 outer-round bound inside Lemma 4: 3*(q-1) + 2*(q-2) <= 5*q
                assert 3 * (q - 1) + 2 * (q - 2) <= 5 * q
                # Case 0, Case 1 (with early term), Case 2 (with Lemma 3 / early term), Case 3 (W_sub >= 2)
                c0 = n * (2 * q + 1) + 2 * q + 2
                c1_term = n * (2 * q + 1) + 2 * q + 4
                c2 = 1 + n * (2 * q + 1) + 5 * n * W_sub * q
                assert max(c0, c1_term, c2) <= 9 * n * W_sub * q
                if W_sub >= 2:
                    assert q >= 3
                    c3 = (4 * q + 3) + n * (2 * q + 1) + 5 * n * W_sub * q
                    c3_term = n * (2 * q + 1) + 4 * q + 5
                    assert max(c3, c3_term) <= 9 * n * W_sub * q
                assert 9 * n * W_sub * q + 1 <= 10 * n * W_sub * q
                # Coefficient bounds
                assert (3 * n * c + 2) * W_sub <= 5 * n * c * W_sub
                assert (3 * n * n * c + 4 * n) * W_sub <= 15 * n * n * c * W_sub

    # 5c. Theorem 1A exact telescoping product & asymptotic upper bound
    for n in [1, 2, 5, 10]:
        for c in [1, 2, 5]:
            for d in range(0, 7):
                # 3*(n+1)*c * (5*n*c)^d <= (6*n*c)^(d+1)
                assert 3 * (n + 1) * c * ((5 * n * c) ** d) <= (6 * n * c) ** (d + 1)
                # Per-level Phi(j) bound
                for j in range(d):
                    W_j = (6 * n * c) ** (j + 1)
                    q_j = ilog2_ceil(4 * n * W_j)
                    assert q_j <= 4 * (j + 2) * ilog2_ceil(6 * n * c)
                    Phi_j = 10 * n * W_j * q_j
                    assert 2 * n * c * Phi_j + 1 <= 81 * n * n * c * (j + 2) * ilog2_ceil(6 * n * c) * W_j

    # 5d. Theorem 2A & 2B bounds
    for n in range(1, 20):
        for W in [1, 2, 10, 50]:
            assert 5 * n * W * 3 * (n + 1) * W <= 30 * n * n * W * W
            assert 3 * n * (30 * n * n * W * W) == 90 * n * n * n * W * W
    print("  PASS: Suite 5 (all closed-form bounds verified across exhaustive integer grids)")


def main() -> None:
    suite_0_ast_audit()
    suite_1_unary_farkas()
    suite_2_compression_and_chvatal_rank()
    suite_3_sp_to_cpstar()
    suite_4_unary_cg_and_depth_collapse()
    suite_5_closed_form_bounds()
    print("\nALL 6 VERIFICATION SUITES PASSED!")


if __name__ == "__main__":
    main()
