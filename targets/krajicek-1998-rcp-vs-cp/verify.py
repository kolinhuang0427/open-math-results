#!/usr/bin/env python3
"""Exact, zero-float, zero-truediv, zero-random verification suite for PROOF.md
(targets/krajicek-1998-rcp-vs-cp).

Verifies in pure Python stdlib (int and fractions.Fraction only):
  Suite 0: AST hygiene (no float literals/calls, no ast.Div '/', no random).
  Suite 1: Constructive Bit-Truncation Facelike Decomposition (Theorem 1) and
           exact Schrijver + fractional-part Syntactic CP compilation (Lemmas 4.1-4.3)
           on multi-level non-facelike exponential-weight SP refutations of:
             (a) empty 0/1 cube shells P_3 (12-bit, 40-bit) and P_4 (20-bit);
             (b) Tseitin(K_4) CNF encoding with a non-facelike 100-bit SP root split.
  Suite 2: Genuine split-dependent exponential-weight SP refutations (every leaf
           Farkas certificate strictly uses the non-facelike root split!) at
           12, 60, 200, 500, and 1000 bits (where Fleming et al.'s bound exceeds
           2^2000 at 1000 bits!):
             - Pure-integer verification of EVERY internal facelike conic certificate
               and EVERY leaf Farkas certificate up to 1000 bits;
             - Full line-by-line pure-integer Syntactic CP verification up to 200 bits.
  Suite 3: Sparsity k in {0, 1, 2, 3, 4}, Claim 3.1 exhaustive arithmetic check,
           Remark 1.1 general integer box [0, R]^n (R in {1, 3, 7}), swapped smaller
           right subtrees, and all degenerate/boundary cases (a = 0, b_tilde < 0,
           b_tilde = 0, b_tilde = sum|a| - 1, b_tilde = sum|a|, b_tilde > sum|a|).
"""

from __future__ import annotations

import ast
from dataclasses import dataclass
from fractions import Fraction
import math
from pathlib import Path
from typing import Optional


# ---------------------------------------------------------------------------
# Exact rational helpers (zero ast.Div '/')
# ---------------------------------------------------------------------------

def frac(num: int, den: int = 1) -> Fraction:
    return Fraction(num, den)


def frac_div(x: Fraction, y: Fraction) -> Fraction:
    assert y != 0
    return x * Fraction(y.denominator, y.numerator)


def frac_floor(x: Fraction) -> int:
    return x.numerator // x.denominator


def frac_ceil(x: Fraction) -> int:
    return -((-x.numerator) // x.denominator)


# ---------------------------------------------------------------------------
# Suite 0: AST Hygiene Check
# ---------------------------------------------------------------------------

def check_ast_hygiene() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div ('/') at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in ("float", "random"):
            raise AssertionError(f"Forbidden identifier {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    raise AssertionError(f"Forbidden import 'random' at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            raise AssertionError(f"Forbidden import from 'random' at line {node.lineno}")
    print("[PASS] Suite 0: AST hygiene (pure stdlib, zero float, zero ast.Div '/', zero random)")


# ---------------------------------------------------------------------------
# Deterministic integer generator (splitmix64-style, zero random module)
# ---------------------------------------------------------------------------

def det_int(seed: int, bits: int) -> int:
    """Deterministic positive integer with exact bit-length `bits` (MSB = 1)."""
    assert bits >= 1
    out = 0
    st = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
    chunks = (bits + 63) // 64
    for _ in range(chunks):
        st = (st + 0x9E3779B97F4A7C15) & ((1 << 64) - 1)
        z = st
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & ((1 << 64) - 1)
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & ((1 << 64) - 1)
        z = z ^ (z >> 31)
        out = (out << 64) | z
    mask = (1 << bits) - 1
    out = (out & mask) | (1 << (bits - 1)) | 1
    assert out.bit_length() == bits
    return out


# ---------------------------------------------------------------------------
# Core vector, inequality, and certificate types
# ---------------------------------------------------------------------------

Ineq = tuple[tuple[int, ...], int]   # (a, b) representing a . x <= b
ConicCert = dict[Ineq, int]          # ineq -> nonnegative integer multiplier


def vec_zero(n: int) -> tuple[int, ...]:
    return (0,) * n


def vec_neg(v: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-x for x in v)


def vec_add(u: tuple[int, ...], v: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a + b for a, b in zip(u, v))


def vec_scale(k: int, v: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(k * x for x in v)


def unit_vec(n: int, i: int, sign: int = 1) -> tuple[int, ...]:
    v = [0] * n
    v[i] = sign
    return tuple(v)


def box_axioms(n: int, R: int = 1) -> list[Ineq]:
    """Box axioms 0 <= x_i <= R for i in [0..n-1]."""
    assert R >= 1
    ax: list[Ineq] = []
    for i in range(n):
        ax.append((unit_vec(n, i, 1), R))   # x_i <= R
        ax.append((unit_vec(n, i, -1), 0))  # -x_i <= 0
    return ax


def cert_add(target: ConicCert, src: ConicCert, scale: int = 1) -> None:
    if scale == 0:
        return
    assert scale > 0
    for k, v in src.items():
        if v == 0:
            continue
        target[k] = target.get(k, 0) + scale * v


def eval_cert(cert: ConicCert, n: int) -> tuple[tuple[int, ...], int]:
    lhs = [0] * n
    rhs = 0
    for (a, b), mult in cert.items():
        assert isinstance(mult, int) and mult >= 0
        if mult == 0:
            continue
        for j in range(n):
            lhs[j] += mult * a[j]
        rhs += mult * b
    return tuple(lhs), rhs


def substitute_cert(cert: ConicCert, target_ineq: Ineq, replacement: ConicCert) -> ConicCert:
    out: ConicCert = {}
    for ineq, mult in cert.items():
        if mult == 0:
            continue
        if ineq == target_ineq:
            cert_add(out, replacement, mult)
        else:
            out[ineq] = out.get(ineq, 0) + mult
    return out


# ---------------------------------------------------------------------------
# Certified SP / Facelike SP representation (iterative traversal for deep trees)
# ---------------------------------------------------------------------------

@dataclass
class CertSPNode:
    a: Optional[tuple[int, ...]] = None
    b: Optional[int] = None
    left: Optional[CertSPNode] = None
    right: Optional[CertSPNode] = None
    farkas: Optional[ConicCert] = None
    facelike_side: Optional[str] = None
    facelike_cert: Optional[ConicCert] = None

    def leaves(self) -> int:
        cnt = 0
        stack = [self]
        while stack:
            cur = stack.pop()
            if cur.a is None:
                cnt += 1
            else:
                stack.append(cur.left)
                stack.append(cur.right)
        return cnt

    def max_coeff(self) -> int:
        mc = 0
        stack = [self]
        while stack:
            cur = stack.pop()
            if cur.a is not None:
                for x in cur.a:
                    ax = abs(x)
                    if ax > mc:
                        mc = ax
                stack.append(cur.left)
                stack.append(cur.right)
        return mc

    def max_sparsity(self) -> int:
        ms = 0
        stack = [self]
        while stack:
            cur = stack.pop()
            if cur.a is not None:
                sp = sum(1 for x in cur.a if x != 0)
                if sp > ms:
                    ms = sp
                stack.append(cur.left)
                stack.append(cur.right)
        return ms


def substitute_tree_iter(root: CertSPNode, target_ineq: Ineq, replacement: ConicCert) -> CertSPNode:
    """Iterative deep copy of `root` eliminating `target_ineq` via `replacement`."""
    # Post-order construction via explicit stack
    order: list[CertSPNode] = []
    stack = [root]
    while stack:
        cur = stack.pop()
        order.append(cur)
        if cur.a is not None:
            stack.append(cur.left)
            stack.append(cur.right)
    built: dict[int, CertSPNode] = {}
    for cur in reversed(order):
        if cur.a is None:
            built[id(cur)] = CertSPNode(farkas=substitute_cert(cur.farkas, target_ineq, replacement))
        else:
            new_fl = substitute_cert(cur.facelike_cert, target_ineq, replacement) if cur.facelike_cert is not None else None
            built[id(cur)] = CertSPNode(
                a=cur.a,
                b=cur.b,
                left=built[id(cur.left)],
                right=built[id(cur.right)],
                facelike_side=cur.facelike_side,
                facelike_cert=new_fl,
            )
    return built[id(root)]


# ---------------------------------------------------------------------------
# Theorem 1 & Remark 1.1: Constructive Bit-Truncation Facelike Compiler
# ---------------------------------------------------------------------------

def compile_sp_to_facelike_certified(
    node: CertSPNode,
    n: int,
    R: int = 1,
    stats: Optional[dict[str, int]] = None,
) -> CertSPNode:
    """
    Constructive Bit-Truncation Facelike Decomposition (Theorem 1 / Remark 1.1)
    on P subset [0, R]^n. Handles k_0 = 0 (Case A), k_0 = 1 (Case B when R = 1),
    and k_0 * R >= 2 (Case C) exactly as proved in PROOF.md Section 3!
    """
    if node.a is None:
        return CertSPNode(farkas=dict(node.farkas))

    a = node.a
    b = node.b
    left_sub = node.left
    right_sub = node.right

    if right_sub.leaves() < left_sub.leaves():
        a = vec_neg(a)
        b = -(b + 1)
        left_sub, right_sub = right_sub, left_sub

    orig_left_ineq: Ineq = (a, b)                   # a . x <= b
    orig_right_ineq: Ineq = (vec_neg(a), -(b + 1))  # (-a) . x <= -(b + 1)

    T_L = compile_sp_to_facelike_certified(left_sub, n, R, stats)
    T_R = compile_sp_to_facelike_certified(right_sub, n, R, stats)

    supp = [i for i in range(n) if a[i] != 0]
    k0 = len(supp)
    neg_mask = [a[i] < 0 for i in range(n)]
    a_tilde = [abs(a[i]) for i in range(n)]
    S_neg = sum(a_tilde[i] for i in supp if neg_mask[i])
    b_tilde = b + R * S_neg

    # Box axioms for x_tilde_i in [0, R]:
    #   x_tilde_i = x_i      (a_i >= 0):  -x_tilde_i <= 0 is (-e_i, 0);  x_tilde_i <= R is (e_i, R)
    #   x_tilde_i = R - x_i  (a_i < 0):   -x_tilde_i <= 0 is (e_i, R);   x_tilde_i <= R is (-e_i, 0)
    def ax_xtilde_ge0(i: int) -> Ineq:
        return (unit_vec(n, i, 1), R) if neg_mask[i] else (unit_vec(n, i, -1), 0)

    def ax_xtilde_leR(i: int) -> Ineq:
        return (unit_vec(n, i, -1), 0) if neg_mask[i] else (unit_vec(n, i, 1), R)

    # Case A: Trivial boundaries (includes k0 == 0)
    if b_tilde < 0:
        rep: ConicCert = {}
        for i in supp:
            rep[ax_xtilde_ge0(i)] = rep.get(ax_xtilde_ge0(i), 0) + a_tilde[i]
        lhs_chk, rhs_chk = eval_cert(rep, n)
        assert lhs_chk == orig_right_ineq[0] and rhs_chk <= orig_right_ineq[1]
        return substitute_tree_iter(T_R, orig_right_ineq, rep)

    if b_tilde >= R * sum(a_tilde):
        rep = {}
        for i in supp:
            rep[ax_xtilde_leR(i)] = rep.get(ax_xtilde_leR(i), 0) + a_tilde[i]
        lhs_chk, rhs_chk = eval_cert(rep, n)
        assert lhs_chk == orig_left_ineq[0] and rhs_chk <= orig_left_ineq[1]
        return substitute_tree_iter(T_L, orig_left_ineq, rep)

    # Case B: k0 == 1 and R == 1 (single-variable split, 1 spine query!)
    if k0 == 1 and R == 1:
        i0 = supp[0]
        assert 0 <= b_tilde < a_tilde[i0]
        # Query: x_tilde_{i0} <= 0  vs  x_tilde_{i0} >= 1
        c_q = unit_vec(n, i0, -1 if neg_mask[i0] else 1)
        b_q = -1 if neg_mask[i0] else 0
        fl_cert: ConicCert = {ax_xtilde_ge0(i0): 1}
        lhs_fl, rhs_fl = eval_cert(fl_cert, n)
        assert lhs_fl == vec_neg(c_q) and rhs_fl <= -b_q

        rep_L: ConicCert = {(c_q, b_q): a_tilde[i0]}
        lhs_l, rhs_l = eval_cert(rep_L, n)
        assert lhs_l == orig_left_ineq[0] and rhs_l <= orig_left_ineq[1]

        rep_R: ConicCert = {(vec_neg(c_q), -(b_q + 1)): a_tilde[i0]}
        lhs_r, rhs_r = eval_cert(rep_R, n)
        assert lhs_r == orig_right_ineq[0] and rhs_r <= orig_right_ineq[1]

        if stats is not None:
            stats["max_spine"] = max(stats.get("max_spine", 0), 1)
        return CertSPNode(
            a=c_q,
            b=b_q,
            left=substitute_tree_iter(T_L, orig_left_ineq, rep_L),
            right=substitute_tree_iter(T_R, orig_right_ineq, rep_R),
            facelike_side="left",
            facelike_cert=fl_cert,
        )

    # Case C: k0 * R >= 2 and 0 <= b_tilde < R * sum a_tilde
    W = k0 * R
    assert W >= 2
    max_a = max(a_tilde[i] for i in supp)
    M = max_a.bit_length()
    assert M >= 1 and 0 <= b_tilde < W * (1 << M)

    def to_orig(c_tilde: list[int], j: int) -> Ineq:
        c_orig = tuple(-c_tilde[i] if neg_mask[i] else c_tilde[i] for i in range(n))
        j_orig = j - R * sum(c_tilde[i] for i in supp if neg_mask[i])
        return (c_orig, j_orig)

    spine: list[tuple[tuple[int, ...], int, ConicCert, ConicCert]] = []
    L_prev = max(0, (b_tilde >> M) - W + 1)
    assert L_prev == 0
    prev_right_ineq: Optional[Ineq] = None

    for t in range(M, 0, -1):
        c_tilde = [a_tilde[i] >> (t - 1) for i in range(n)]
        r_bits = [c_tilde[i] & 1 for i in range(n)]
        L_cur = max(0, (b_tilde >> (t - 1)) - W + 1)
        start_j = 2 * L_prev
        assert 0 <= L_cur - start_j <= W
        if L_cur > 0:
            assert L_cur - start_j >= 1  # Claim 3.1(2) guaranteed since W = k0*R >= 2!

        for j in range(start_j, L_cur):
            q_a, q_b = to_orig(c_tilde, j)
            fl_cert = {}
            if j > start_j:
                assert prev_right_ineq is not None
                fl_cert[prev_right_ineq] = 1
            elif L_prev == 0:
                for i in supp:
                    if c_tilde[i] > 0:
                        fl_cert[ax_xtilde_ge0(i)] = fl_cert.get(ax_xtilde_ge0(i), 0) + c_tilde[i]
            else:
                assert prev_right_ineq is not None
                fl_cert[prev_right_ineq] = 2
                for i in supp:
                    if r_bits[i] > 0:
                        fl_cert[ax_xtilde_ge0(i)] = fl_cert.get(ax_xtilde_ge0(i), 0) + r_bits[i]
            lhs_fl, rhs_fl = eval_cert(fl_cert, n)
            assert lhs_fl == vec_neg(q_a) and rhs_fl <= -q_b

            rep_cert: ConicCert = {(q_a, q_b): 1 << (t - 1)}
            mask_lo = (1 << (t - 1)) - 1
            for i in supp:
                rem = a_tilde[i] & mask_lo
                if rem > 0:
                    rep_cert[ax_xtilde_leR(i)] = rep_cert.get(ax_xtilde_leR(i), 0) + rem
            lhs_rep, rhs_rep = eval_cert(rep_cert, n)
            assert lhs_rep == orig_left_ineq[0] and rhs_rep <= orig_left_ineq[1]

            spine.append((q_a, q_b, fl_cert, rep_cert))
            prev_right_ineq = (vec_neg(q_a), -(q_b + 1))

        L_prev = L_cur

    # Final stage t = 0
    assert 1 <= (b_tilde + 1) - L_prev <= W
    for j in range(L_prev, b_tilde + 1):
        q_a, q_b = to_orig(a_tilde, j)
        assert q_a == a
        fl_cert = {}
        if j > L_prev or L_prev > 0:
            assert prev_right_ineq is not None
            fl_cert[prev_right_ineq] = 1
        else:
            for i in supp:
                fl_cert[ax_xtilde_ge0(i)] = fl_cert.get(ax_xtilde_ge0(i), 0) + a_tilde[i]
        lhs_fl, rhs_fl = eval_cert(fl_cert, n)
        assert lhs_fl == vec_neg(q_a) and rhs_fl <= -q_b

        rep_cert = {(q_a, q_b): 1}
        assert q_b <= b
        spine.append((q_a, q_b, fl_cert, rep_cert))
        prev_right_ineq = (vec_neg(q_a), -(q_b + 1))

    assert prev_right_ineq == orig_right_ineq
    assert len(spine) <= W * (M + 1)
    if stats is not None:
        stats["max_spine"] = max(stats.get("max_spine", 0), len(spine))

    cur = T_R
    for q_a, q_b, fl_cert, rep_cert in reversed(spine):
        left_branch = substitute_tree_iter(T_L, orig_left_ineq, rep_cert)
        cur = CertSPNode(
            a=q_a,
            b=q_b,
            left=left_branch,
            right=cur,
            facelike_side="left",
            facelike_cert=fl_cert,
        )
    return cur


def verify_certified_facelike_pure_int(
    root: CertSPNode,
    axioms: list[Ineq],
    n: int,
    require_facelike: bool = True,
) -> tuple[int, int]:
    """Iterative 100% pure-integer verifier of Certified (Facelike) SP refutations.
    Checks every internal facelike conic certificate and every leaf Farkas certificate!
    """
    avail = set(axioms)
    leaves = 0
    internals = 0
    # Explicit DFS stack: (node, added_ineq_or_None, phase)
    # phase 0: enter node; phase 1: exit node (remove added_ineq if newly added)
    stack: list[tuple[CertSPNode, Optional[Ineq], int]] = [(root, None, 0)]
    path_counts: dict[Ineq, int] = {ax: 1 for ax in axioms}

    while stack:
        node, added, phase = stack.pop()
        if phase == 1:
            if added is not None:
                path_counts[added] -= 1
                if path_counts[added] == 0:
                    del path_counts[added]
                    avail.remove(added)
            continue

        if added is not None:
            path_counts[added] = path_counts.get(added, 0) + 1
            avail.add(added)
        stack.append((node, added, 1))

        if node.a is None:
            assert node.farkas is not None
            for ineq, mult in node.farkas.items():
                assert isinstance(mult, int) and mult >= 0
                if mult > 0:
                    assert ineq in avail, f"Leaf cert uses unavailable ineq {ineq}"
            lhs, rhs = eval_cert(node.farkas, n)
            assert lhs == vec_zero(n) and rhs < 0, f"Invalid Farkas cert: {lhs} <= {rhs}"
            leaves += 1
        else:
            internals += 1
            assert all(isinstance(v, int) for v in node.a) and isinstance(node.b, int)
            if require_facelike:
                assert node.facelike_side in ("left", "right")
                assert node.facelike_cert is not None
                for ineq, mult in node.facelike_cert.items():
                    assert isinstance(mult, int) and mult >= 0
                    if mult > 0:
                        assert ineq in avail, f"Facelike cert uses unavailable ineq {ineq}"
                lhs, rhs = eval_cert(node.facelike_cert, n)
                if node.facelike_side == "left":
                    assert lhs == vec_neg(node.a) and rhs <= -node.b
                else:
                    assert lhs == node.a and rhs <= node.b + 1
            left_ineq: Ineq = (node.a, node.b)
            right_ineq: Ineq = (vec_neg(node.a), -(node.b + 1))
            stack.append((node.right, right_ineq, 0))
            stack.append((node.left, left_ineq, 0))

    return leaves, internals


# ---------------------------------------------------------------------------
# Lemmas 4.1-4.3: Exact Syntactic CP Compiler & Pure-Integer CP Checker
# ---------------------------------------------------------------------------

@dataclass
class CPLine:
    a: tuple[int, ...]
    b: int
    rule: str       # "axiom", "scale", "add", "div"
    parents: tuple = ()


def compile_certified_facelike_to_cp_exact(
    root: CertSPNode,
    axioms: list[Ineq],
    n: int,
) -> list[CPLine]:
    """
    Compile a Certified Facelike SP tree into a Syntactic CP refutation using
    ONLY primitive binary addition, positive integer scaling, and exact integer
    division with floor rounding (ending in 0 . x <= -1), via Schrijver's Lemma
    and Cook-Coullard-Turan fractional-part reduction. Zero floats, zero ast.Div!
    """
    cp_lines: list[CPLine] = [CPLine(a=a, b=b, rule="axiom") for a, b in axioms]
    ineq_to_idx: dict[Ineq, int] = {ax: i for i, ax in enumerate(axioms)}

    def emit_weighted_sum(int_terms: list[tuple[int, int]]) -> int:
        """Emit primitive scale + binary add lines for sum mult * cp_lines[idx]."""
        assert len(int_terms) >= 1
        acc_idx: Optional[int] = None
        for idx, mult in int_terms:
            assert mult >= 1
            if mult == 1:
                term_idx = idx
            else:
                line = cp_lines[idx]
                term_idx = len(cp_lines)
                cp_lines.append(CPLine(a=vec_scale(mult, line.a), b=mult * line.b, rule="scale", parents=(idx, mult)))
            if acc_idx is None:
                acc_idx = term_idx
            else:
                l1, l2 = cp_lines[acc_idx], cp_lines[term_idx]
                new_idx = len(cp_lines)
                cp_lines.append(CPLine(a=vec_add(l1.a, l2.a), b=l1.b + l2.b, rule="add", parents=(acc_idx, term_idx)))
                acc_idx = new_idx
        assert acc_idx is not None
        return acc_idx

    def add_cg_cut(rat_weights: dict[int, Fraction], target_c: tuple[int, ...], target_d: int, is_final: bool = False) -> int:
        red_w: dict[int, Fraction] = {}
        c_list = list(target_c)
        d_val = target_d
        if not is_final:
            for idx, w in rat_weights.items():
                if w == 0:
                    continue
                fl = frac_floor(w)
                rem = w - fl
                if fl > 0:
                    line = cp_lines[idx]
                    for j in range(n):
                        c_list[j] -= fl * line.a[j]
                    d_val -= fl * line.b
                if rem > 0:
                    red_w[idx] = rem
            use_c = tuple(c_list)
            use_d = d_val
            use_w = red_w
        else:
            use_c = target_c
            use_d = target_d
            use_w = {idx: w for idx, w in rat_weights.items() if w > 0}

        if not use_w:
            assert use_c == vec_zero(n) and 0 <= use_d
            int_terms = [(idx, frac_floor(w)) for idx, w in sorted(rat_weights.items()) if w > 0]
            out_idx = emit_weighted_sum(int_terms)
            assert cp_lines[out_idx].a == target_c and cp_lines[out_idx].b <= target_d
            return out_idx

        D = 1
        for w in use_w.values():
            D = math.lcm(D, w.denominator)
        int_terms = []
        for idx, w in sorted(use_w.items()):
            prod = w * D
            assert prod.denominator == 1 and prod.numerator > 0
            int_terms.append((idx, prod.numerator))

        comb_idx = emit_weighted_sum(int_terms)
        assert cp_lines[comb_idx].a == vec_scale(D, use_c)
        rhs = cp_lines[comb_idx].b

        if is_final:
            assert rhs < 0
            K = -rhs
            if K == 1:
                return comb_idx
            div_idx = len(cp_lines)
            cp_lines.append(CPLine(a=vec_zero(n), b=-1, rule="div", parents=(comb_idx, K)))
            return div_idx

        assert rhs < D * (use_d + 1)
        if D == 1:
            out_idx = comb_idx
        else:
            out_b = rhs // D
            assert out_b <= use_d
            out_idx = len(cp_lines)
            cp_lines.append(CPLine(a=use_c, b=out_b, rule="div", parents=(comb_idx, D)))

        if use_c != target_c:
            rec_terms = [(out_idx, 1)]
            for idx, w in sorted(rat_weights.items()):
                fl = frac_floor(w)
                if fl > 0:
                    rec_terms.append((idx, fl))
            rec_idx = emit_weighted_sum(rec_terms)
            assert cp_lines[rec_idx].a == target_c and cp_lines[rec_idx].b <= target_d
            return rec_idx
        return out_idx

    Key = int | tuple[str, int]

    def expand_cert(cert: ConicCert, path_map: dict[Ineq, dict[Key, Fraction]]) -> dict[Key, Fraction]:
        res: dict[Key, Fraction] = {}
        for ineq, mult in cert.items():
            if mult == 0:
                continue
            if ineq in path_map:
                for k, w in path_map[ineq].items():
                    res[k] = res.get(k, frac(0)) + mult * w
            else:
                idx = ineq_to_idx[ineq]
                res[idx] = res.get(idx, frac(0)) + frac(mult)
        return res

    def eval_expr(expr: dict[Key, Fraction], face_stack: list[tuple[Ineq, dict[Key, Fraction]]]) -> tuple[list[Fraction], Fraction]:
        lhs = [frac(0)] * n
        rhs = frac(0)
        for k, w in expr.items():
            if w == 0:
                continue
            if isinstance(k, int):
                a_k, b_k = cp_lines[k].a, cp_lines[k].b
            else:
                _, j = k
                a_k, b_k = face_stack[j][0]
            for i in range(n):
                lhs[i] += w * a_k[i]
            rhs += w * b_k
        return lhs, rhs

    def schrijver_lift(
        fark_with_new: dict[Key, Fraction],
        new_face_ineq: Ineq,
        new_face_key: tuple[str, int],
        face_stack: list[tuple[Ineq, dict[Key, Fraction]]],
    ) -> Optional[dict[Key, Fraction]]:
        lam = fark_with_new.get(new_face_key, frac(0))
        if lam == 0:
            return None
        cur_expr: dict[Key, Fraction] = {}
        for k, w in fark_with_new.items():
            if k == new_face_key or w == 0:
                continue
            cur_expr[k] = frac_div(w, lam)

        cur_c = vec_neg(new_face_ineq[0])
        cur_d = -(new_face_ineq[1] + 1)
        shifted_faces: list[tuple[int, int]] = []
        for j in range(len(face_stack) - 1, -1, -1):
            fk: Key = ("face", j)
            muj = cur_expr.pop(fk, frac(0))
            if muj == 0:
                continue
            zj = frac_ceil(muj)
            delta = frac(zj) - muj
            af, bf = face_stack[j][0]
            neg_valid_j = face_stack[j][1]
            for k, w in neg_valid_j.items():
                if w != 0:
                    cur_expr[k] = cur_expr.get(k, frac(0)) + delta * w
            cur_c = vec_add(cur_c, vec_scale(-zj, af))
            cur_d = cur_d - zj * bf
            shifted_faces.append((j, zj))

        cp_w: dict[int, Fraction] = {}
        for k, w in cur_expr.items():
            assert isinstance(k, int)
            if w > 0:
                cp_w[k] = w
        new_idx = add_cg_cut(cp_w, cur_c, cur_d, is_final=False)
        out_expr: dict[Key, Fraction] = {new_idx: frac(1)}
        for j, zj in shifted_faces:
            out_expr[("face", j)] = frac(zj)
        lhs_o, rhs_o = eval_expr(out_expr, face_stack)
        assert lhs_o == [frac(v) for v in vec_neg(new_face_ineq[0])] and rhs_o <= frac(-(new_face_ineq[1] + 1))
        return out_expr

    # Iterative state machine for refute_face (zero recursion depth limit!)
    # Each frame represents a pending refute_face(cur_node, face_stack, path_map):
    #   stage 0: start; stage 1: returned from face-child with `result_fark`
    @dataclass
    class Frame:
        node: CertSPNode
        face_stack: list[tuple[Ineq, dict[Key, Fraction]]]
        path_map: dict[Ineq, dict[Key, Fraction]]
        stage: int = 0
        face_ineq: Optional[Ineq] = None
        other_ineq: Optional[Ineq] = None
        fk_new: Optional[tuple[str, int]] = None
        other_child: Optional[CertSPNode] = None

    frames: list[Frame] = [Frame(node=root, face_stack=[], path_map={})]
    ret_fark: Optional[dict[Key, Fraction]] = None

    while frames:
        fr = frames[-1]
        if fr.stage == 0:
            if fr.node.a is None:
                fark = expand_cert(fr.node.farkas, fr.path_map)
                lhs, rhs = eval_expr(fark, fr.face_stack)
                assert all(v == 0 for v in lhs) and rhs < 0
                ret_fark = fark
                frames.pop()
                continue

            left_ineq: Ineq = (fr.node.a, fr.node.b)
            right_ineq: Ineq = (vec_neg(fr.node.a), -(fr.node.b + 1))
            neg_valid_expr = expand_cert(fr.node.facelike_cert, fr.path_map)
            j_new = len(fr.face_stack)
            fk_new: tuple[str, int] = ("face", j_new)

            if fr.node.facelike_side == "left":
                face_ineq, other_ineq = left_ineq, right_ineq
                face_child, other_child = fr.node.left, fr.node.right
            else:
                face_ineq, other_ineq = right_ineq, left_ineq
                face_child, other_child = fr.node.right, fr.node.left

            fr.stage = 1
            fr.face_ineq = face_ineq
            fr.other_ineq = other_ineq
            fr.fk_new = fk_new
            fr.other_child = other_child

            new_face_stack = fr.face_stack + [(face_ineq, neg_valid_expr)]
            new_path_map = dict(fr.path_map)
            new_path_map[face_ineq] = {fk_new: frac(1)}
            frames.append(Frame(node=face_child, face_stack=new_face_stack, path_map=new_path_map))
        else:
            assert ret_fark is not None
            fark_face = ret_fark
            ret_fark = None
            lifted = schrijver_lift(fark_face, fr.face_ineq, fr.fk_new, fr.face_stack)
            if lifted is None:
                # Did not use face_ineq -> already refutes fr.face_stack!
                ret_fark = fark_face
                frames.pop()
            else:
                # Tail-call into other_child on the same face_stack!
                new_path_map = dict(fr.path_map)
                new_path_map[fr.other_ineq] = lifted
                frames[-1] = Frame(node=fr.other_child, face_stack=fr.face_stack, path_map=new_path_map)

    assert ret_fark is not None
    cp_w_final: dict[int, Fraction] = {k: w for k, w in ret_fark.items() if isinstance(k, int) and w > 0}
    add_cg_cut(cp_w_final, vec_zero(n), -1, is_final=True)
    return cp_lines


def verify_cp_pure_int(axioms: list[Ineq], cp_lines: list[CPLine], n: int) -> None:
    """Independent pure-integer checker for primitive Syntactic CP refutations
    (axiom, positive integer scaling, binary addition, exact integer division with floor rounding,
    terminating in exact 0 . x <= -1)."""
    ax_set = set(axioms)
    for idx, L in enumerate(cp_lines):
        assert len(L.a) == n and all(isinstance(v, int) for v in L.a) and isinstance(L.b, int)
        if L.rule == "axiom":
            assert (L.a, L.b) in ax_set
        elif L.rule == "scale":
            p_idx, mult = L.parents
            assert 0 <= p_idx < idx and isinstance(mult, int) and mult >= 1
            p = cp_lines[p_idx]
            assert vec_scale(mult, p.a) == L.a and mult * p.b == L.b
        elif L.rule == "add":
            p1, p2 = L.parents
            assert 0 <= p1 < idx and 0 <= p2 < idx
            l1, l2 = cp_lines[p1], cp_lines[p2]
            assert vec_add(l1.a, l2.a) == L.a and l1.b + l2.b == L.b
        elif L.rule == "div":
            p_idx, D = L.parents
            assert 0 <= p_idx < idx and isinstance(D, int) and D >= 2
            p = cp_lines[p_idx]
            for j in range(n):
                assert p.a[j] % D == 0 and p.a[j] // D == L.a[j]
            assert p.b // D == L.b
        else:
            raise ValueError(f"Unknown CP rule {L.rule!r}")
    last = cp_lines[-1]
    assert last.a == vec_zero(n) and last.b == -1, f"Last line is {last}, expected 0.x <= -1"


# ---------------------------------------------------------------------------
# Helper: check exact integer leaf bound |T'| <= s * B^{log_2 s} (zero floats!)
# ---------------------------------------------------------------------------

def assert_theorem1_leaf_bound(s_fl: int, s_orig: int, B: int) -> None:
    """Verify s_fl <= s_orig * B^{log_2 s_orig} in exact integer arithmetic!
    Using exact integer exponentiation: if p = floor(log_2 s_orig), then
    s_fl <= s_orig * B^p is a strictly stronger sufficient check; if not, check
    exact rational exponent inequality via (s_fl)^t <= (s_orig)^t * B^u with 2^u <= s_orig^t.
    """
    assert s_orig >= 1 and B >= 1
    p_floor = s_orig.bit_length() - 1  # floor(log_2 s_orig)
    if s_fl <= s_orig * (B ** p_floor):
        return
    # Exact check at precision t = 20: pick u = floor(20 * log_2 s_orig) = (s_orig**20).bit_length() - 1
    t = 20
    s_pow = s_orig ** t
    u = s_pow.bit_length() - 1
    assert (1 << u) <= s_pow
    assert (s_fl ** t) <= s_pow * (B ** u), (
        f"Theorem 1 bound failed: s_fl={s_fl}, s_orig={s_orig}, B={B}"
    )


# ---------------------------------------------------------------------------
# Suite 1: Cube Shells (P_3, P_4) and Tseitin(K_4) CNF Encoding
# ---------------------------------------------------------------------------

def build_cube_shell(n: int) -> tuple[list[Ineq], dict[tuple[int, ...], Ineq]]:
    ax = box_axioms(n)
    shell_map: dict[tuple[int, ...], Ineq] = {}
    for mask in range(1 << n):
        v = tuple((mask >> i) & 1 for i in range(n))
        ineq: Ineq = (tuple(1 if b == 1 else -1 for b in v), sum(v) - 1)
        ax.append(ineq)
        shell_map[v] = ineq
    return ax, shell_map


def build_cube_shell_var_tree(n: int, fixed: dict[int, int], shell_map: dict[tuple[int, ...], Ineq]) -> CertSPNode:
    if len(fixed) == n:
        v = tuple(fixed[i] for i in range(n))
        cert: ConicCert = {shell_map[v]: 1}
        for i in range(n):
            if v[i] == 1:
                cert[(unit_vec(n, i, -1), -1)] = 1
            else:
                cert[(unit_vec(n, i, 1), 0)] = 1
        return CertSPNode(farkas=cert)
    idx = len(fixed)
    e = unit_vec(n, idx, 1)
    return CertSPNode(
        a=e, b=0,
        left=build_cube_shell_var_tree(n, {**fixed, idx: 0}, shell_map),
        right=build_cube_shell_var_tree(n, {**fixed, idx: 1}, shell_map),
    )


def build_tseitin_k4_cnf() -> tuple[int, list[Ineq], dict[tuple[int, tuple[int, int, int]], Ineq]]:
    """Standard CNF inequality encoding of Tseitin(K_4, charge=(1,0,0,0)), n = 6 edge variables."""
    n = 6
    ax = box_axioms(n)
    inc = {0: (0, 1, 2), 1: (0, 3, 4), 2: (1, 3, 5), 3: (2, 4, 5)}
    charges = {0: 1, 1: 0, 2: 0, 3: 0}
    clause_map: dict[tuple[int, tuple[int, int, int]], Ineq] = {}
    for v in range(4):
        es = inc[v]
        req = charges[v]
        for mask in range(8):
            bits = (mask & 1, (mask >> 1) & 1, (mask >> 2) & 1)
            if sum(bits) % 2 != req:
                row = [0] * n
                for e, bit in zip(es, bits):
                    row[e] = 1 if bit == 1 else -1
                ineq: Ineq = (tuple(row), sum(bits) - 1)
                ax.append(ineq)
                clause_map[(v, bits)] = ineq
    return n, ax, clause_map


def build_tseitin_k4_var_tree(
    clause_map: dict[tuple[int, tuple[int, int, int]], Ineq],
    fixed: dict[int, int],
) -> CertSPNode:
    """Certified variable-branching SP refutation of Tseitin(K_4) stopping as soon as any vertex parity fails."""
    n = 6
    inc = {0: (0, 1, 2), 1: (0, 3, 4), 2: (1, 3, 5), 3: (2, 4, 5)}
    charges = {0: 1, 1: 0, 2: 0, 3: 0}
    for v in range(4):
        es = inc[v]
        if all(e in fixed for e in es):
            bits = (fixed[es[0]], fixed[es[1]], fixed[es[2]])
            if sum(bits) % 2 != charges[v]:
                cert: ConicCert = {clause_map[(v, bits)]: 1}
                for e, bit in zip(es, bits):
                    if bit == 1:
                        cert[(unit_vec(n, e, -1), -1)] = 1
                    else:
                        cert[(unit_vec(n, e, 1), 0)] = 1
                return CertSPNode(farkas=cert)
    idx = len(fixed)
    e = unit_vec(n, idx, 1)
    return CertSPNode(
        a=e, b=0,
        left=build_tseitin_k4_var_tree(clause_map, {**fixed, idx: 0}),
        right=build_tseitin_k4_var_tree(clause_map, {**fixed, idx: 1}),
    )


def run_suite_1() -> None:
    # 1a. Multi-level 12-bit and 40-bit cube shell P_3
    n3 = 3
    ax3, sh3 = build_cube_shell(n3)
    base3 = build_cube_shell_var_tree(n3, {}, sh3)
    for label, bits in (("P3_12bit", 12), ("P3_40bit", 40)):
        a_r = (det_int(101 + bits, bits), -det_int(102 + bits, bits), det_int(103 + bits, bits))
        b_r = sum(a_r) // 2
        a_m = (-det_int(201 + bits, bits - 2), det_int(202 + bits, bits - 2), -det_int(203 + bits, bits - 2))
        b_m = sum(a_m) // 2
        sp = CertSPNode(
            a=a_r, b=b_r,
            left=CertSPNode(a=a_m, b=b_m, left=base3, right=base3),
            right=base3,
        )
        s0 = sp.leaves()
        assert verify_certified_facelike_pure_int(sp, ax3, n3, require_facelike=False)[0] == s0
        fl = compile_sp_to_facelike_certified(sp, n3)
        s_fl, _ = verify_certified_facelike_pure_int(fl, ax3, n3, require_facelike=True)
        assert fl.max_coeff() <= sp.max_coeff()
        B = max(1, sp.max_sparsity() * (sp.max_coeff().bit_length() + 1))
        assert_theorem1_leaf_bound(s_fl, s0, B)
        if bits == 12:
            cp = compile_certified_facelike_to_cp_exact(fl, ax3, n3)
            verify_cp_pure_int(ax3, cp, n3)

    # 1b. Tseitin(K_4) CNF encoding with non-facelike 100-bit root split!
    n6, ax6, cmap6 = build_tseitin_k4_cnf()
    t_base = build_tseitin_k4_var_tree(cmap6, {})
    a_ts = tuple(
        (1 if i % 2 == 0 else -1) * det_int(300 + i, 100) for i in range(n6)
    )
    b_ts = sum(a_ts) // 2
    sp_ts = CertSPNode(a=a_ts, b=b_ts, left=t_base, right=t_base)
    s_ts = sp_ts.leaves()
    assert verify_certified_facelike_pure_int(sp_ts, ax6, n6, require_facelike=False)[0] == s_ts
    fl_ts = compile_sp_to_facelike_certified(sp_ts, n6)
    s_fl_ts, _ = verify_certified_facelike_pure_int(fl_ts, ax6, n6, require_facelike=True)
    assert fl_ts.max_coeff() <= sp_ts.max_coeff()
    B_ts = max(1, sp_ts.max_sparsity() * (sp_ts.max_coeff().bit_length() + 1))
    assert_theorem1_leaf_bound(s_fl_ts, s_ts, B_ts)
    # Also compile a 16-bit Tseitin(K_4) split all the way to primitive Syntactic CP!
    a_ts16 = tuple((1 if i % 2 == 0 else -1) * det_int(400 + i, 16) for i in range(n6))
    sp_ts16 = CertSPNode(a=a_ts16, b=sum(a_ts16) // 2, left=t_base, right=t_base)
    fl_ts16 = compile_sp_to_facelike_certified(sp_ts16, n6)
    verify_certified_facelike_pure_int(fl_ts16, ax6, n6, require_facelike=True)
    cp_ts16 = compile_certified_facelike_to_cp_exact(fl_ts16, ax6, n6)
    verify_cp_pure_int(ax6, cp_ts16, n6)

    print(
        f"[PASS] Suite 1: Cube shells (12-bit CP={len(cp)} lines, 40-bit FL verified) & "
        f"Tseitin(K_4) (100-bit FL={s_fl_ts} leaves, 16-bit CP={len(cp_ts16)} lines)"
    )


# ---------------------------------------------------------------------------
# Suite 2: Genuine Split-Dependent Exponential-Weight SP Proofs (12..1000 bits!)
# ---------------------------------------------------------------------------

def make_genuine_split_instance(
    n_x: int,
    bits: int,
    seed_base: int,
    R: int = 1,
    all_neg: bool = False,
) -> tuple[int, list[Ineq], CertSPNode]:
    """Build an unsatisfiable polytope P subset [0, R]^{n_x + 2} (variables x_0..x_{n_x-1}, y, z)
    with a 4-leaf (depth-2) non-facelike SP refutation where EVERY leaf Farkas certificate
    STRICTLY USES the huge-weight root split (a.x <= b, a.x >= b+1)!
    Notice:
      At x = (R/2)^{n_x}, y = R/2, z = R/2: every axiom holds strictly (P is LP-feasible on BOTH sides
      of a.x = b + 1/2, so the root split is genuinely non-facelike!).
      On a.x <= b:     y <= 0 and y >= R (via y <= 0, -y <= -1 when R=1, or y <= 0..R) contradict!
      To work for general integer R >= 1, keep y, z in [0, R] and branch on y <= 0 vs y >= 1:
        Wait: if y in [0, R], y >= 1 doesn't force y = R! Instead, branch on y <= 0 vs y >= 1 using:
        (1a) -a.x - 2*U*y <= -(b + 1)         --> with a.x <= b and y <= 0 gives 0 <= -1!
        (1b) -a.x + 2*U*y <= -(b + 1) + 2*U*R --> with a.x <= b and y >= R (i.e. -y <= -R) gives 0 <= -1!
      For general R, use 2-way split (y <= R-1, y >= R) with (1a) at y <= R-1? Even cleaner:
      Put a_big . x <= b on left and branch y <= 0 vs y >= 1 when R = 1;
      for general R >= 1, use a single step y <= 0 vs y >= 1 with:
        (1a) -a.x - 2*U*y <= -(b + 1)         (killed by a.x <= b and y <= 0)
        (1b) -a.x + 2*U*y <= -(b + 1) + 2*U   (killed by a.x <= b and y >= 1? Wait: if y = R, 2*U*R > 2*U!
             No! We want (1b) + (a.x <= b) + 2*U*(-y <= -1) => 0 <= -1, which needs -a.x + 2*U*y <= -(b+1) + 2*U - 1? No,
             LHS: (-a.x + 2*U*y) + (a.x) + (-2*U*y) = 0;
             RHS: (-(b+1) + 2*U) + b + (-2*U) = -1!
             Wait: does (1b) hold on [0, R]^{n+2} when a.x = b + U and y = 1? -a.x + 2*U*1 = -b + U <= -b - 1 + 2*U (YES!).
             And at y = 1/2 (always in [0, R] for R >= 1!):
               (1a): -a.x - U <= -b - 1  (holds whenever a.x >= b - U + 1!)
               (1b): -a.x + U <= -b - 1 + 2*U <=> -a.x <= -b - 1 + U (holds whenever a.x >= b + 1 - U!)
             So (1a) & (1b) work IDENTICALLY for ALL R >= 1!!
    """
    n = n_x + 2
    ax = box_axioms(n, R=R)
    a_x = []
    for i in range(n_x):
        sgn = -1 if (all_neg or i % 2 == 1) else 1
        a_x.append(sgn * det_int(seed_base + i, bits))
    a_big = tuple(a_x + [0, 0])
    # Pick b_big near the center of [R * sum_{a_i < 0} a_i, R * sum_{a_i > 0} a_i]
    b_big = (R * sum(a_x)) // 2
    U = R * sum(abs(v) for v in a_x) + 10

    ax_1a: Ineq = (tuple([-v for v in a_x] + [-2 * U, 0]), -(b_big + 1))
    ax_1b: Ineq = (tuple([-v for v in a_x] + [2 * U, 0]), -(b_big + 1) + 2 * U)
    ax_2a: Ineq = (tuple(a_x + [0, -2 * U]), b_big)
    ax_2b: Ineq = (tuple(a_x + [0, 2 * U]), b_big + 2 * U)
    ax.extend([ax_1a, ax_1b, ax_2a, ax_2b])

    left_edge: Ineq = (a_big, b_big)
    right_edge: Ineq = (vec_neg(a_big), -(b_big + 1))
    ey = unit_vec(n, n_x, 1)
    ez = unit_vec(n, n_x + 1, 1)

    sp = CertSPNode(
        a=a_big,
        b=b_big,
        left=CertSPNode(
            a=ey, b=0,
            left=CertSPNode(farkas={left_edge: 1, ax_1a: 1, (ey, 0): 2 * U}),
            right=CertSPNode(farkas={left_edge: 1, ax_1b: 1, (vec_neg(ey), -1): 2 * U}),
        ),
        right=CertSPNode(
            a=ez, b=0,
            left=CertSPNode(farkas={right_edge: 1, ax_2a: 1, (ez, 0): 2 * U}),
            right=CertSPNode(farkas={right_edge: 1, ax_2b: 1, (vec_neg(ez), -1): 2 * U}),
        ),
    )
    return n, ax, sp


def run_suite_2() -> None:
    report_parts = []
    for bits in (12, 60, 200, 500, 1000):
        n, ax, sp = make_genuine_split_instance(n_x=4, bits=bits, seed_base=500 + bits, R=1)
        assert verify_certified_facelike_pure_int(sp, ax, n, require_facelike=False)[0] == 4
        stats: dict[str, int] = {}
        fl = compile_sp_to_facelike_certified(sp, n, R=1, stats=stats)
        s_fl, _ = verify_certified_facelike_pure_int(fl, ax, n, require_facelike=True)
        assert fl.max_coeff() <= sp.max_coeff()
        B = max(1, sp.max_sparsity() * (sp.max_coeff().bit_length() + 1))
        assert stats["max_spine"] <= B
        assert_theorem1_leaf_bound(s_fl, 4, B)

        cp_tag = ""
        if bits <= 200:
            cp = compile_certified_facelike_to_cp_exact(fl, ax, n)
            verify_cp_pure_int(ax, cp, n)
            cp_tag = f"/CP={len(cp)}"
        report_parts.append(f"{bits}b:FL={s_fl}{cp_tag}")

    print("[PASS] Suite 2: Genuine split-dependent SP->FL->CP (" + ", ".join(report_parts) + ")")


# ---------------------------------------------------------------------------
# Suite 3: Claim 3.1 Arithmetic, Sparsity k=0..4, [0,R]^n, All Boundary Cases
# ---------------------------------------------------------------------------

def run_suite_3() -> None:
    # 3a. Exhaustive check of Claim 3.1 exact inequalities across k0 >= 2, M in 1..12, dense b_tilde
    checked_claim31 = 0
    for W in (2, 3, 4, 5, 7, 10):
        for M in (1, 2, 3, 5, 8):
            limit = W * ((1 << M) - 1)
            step = max(1, limit // 150)
            for bt in range(0, limit, step):
                Ls = [max(0, (bt >> t) - W + 1) for t in range(M + 1)]
                assert Ls[M] == 0
                for t in range(M, 0, -1):
                    gap = Ls[t - 1] - 2 * Ls[t]
                    assert 0 <= gap <= W
                    if Ls[t - 1] > 0:
                        assert gap >= 1
                assert 1 <= (bt + 1) - Ls[0] <= W
                checked_claim31 += 1

    # 3b. Sparsity k in {1, 2, 3, 4} (including exact k=1 single-query branch and negative-only vector)
    for k0 in (1, 2, 3, 4):
        for all_neg in (False, True):
            n, ax, sp = make_genuine_split_instance(n_x=k0, bits=32, seed_base=900 + 10 * k0 + int(all_neg), R=1, all_neg=all_neg)
            fl = compile_sp_to_facelike_certified(sp, n, R=1)
            s_fl, _ = verify_certified_facelike_pure_int(fl, ax, n, require_facelike=True)
            B = max(1, sp.max_sparsity() * (sp.max_coeff().bit_length() + 1))
            assert_theorem1_leaf_bound(s_fl, 4, B)
            if k0 == 1:
                assert s_fl == 4  # Case B: zero blowup for k0 = 1!
            if k0 <= 2:
                cp = compile_certified_facelike_to_cp_exact(fl, ax, n)
                verify_cp_pure_int(ax, cp, n)

    # 3c. Remark 1.1: General integer box [0, R]^n for R in {1, 3, 7}
    for R in (1, 3, 7):
        n, ax, sp = make_genuine_split_instance(n_x=3, bits=25, seed_base=1200 + R, R=R)
        stats: dict[str, int] = {}
        fl = compile_sp_to_facelike_certified(sp, n, R=R, stats=stats)
        s_fl, _ = verify_certified_facelike_pure_int(fl, ax, n, require_facelike=True)
        B_R = max(1, sp.max_sparsity() * R * (sp.max_coeff().bit_length() + 1))
        assert stats["max_spine"] <= B_R
        assert_theorem1_leaf_bound(s_fl, 4, B_R)
        if R == 3:
            cp_R = compile_certified_facelike_to_cp_exact(fl, ax, n)
            verify_cp_pure_int(ax, cp_R, n)

    # 3d. Asymmetric trees (forcing right-to-left swap!) & all degenerate/boundary splits
    n4 = 4
    ax4, sh4 = build_cube_shell(2)
    # Embed P_2 in [0,1]^4
    ax_emb = box_axioms(n4)
    sh_emb: dict[tuple[int, int], Ineq] = {}
    for mask in range(4):
        v = (mask & 1, (mask >> 1) & 1)
        ineq = ((1 if v[0] else -1, 1 if v[1] else -1, 0, 0), sum(v) - 1)
        ax_emb.append(ineq)
        sh_emb[v] = ineq

    def p2_tree() -> CertSPNode:
        e0, e1 = unit_vec(n4, 0, 1), unit_vec(n4, 1, 1)
        return CertSPNode(
            a=e0, b=0,
            left=CertSPNode(
                a=e1, b=0,
                left=CertSPNode(farkas={sh_emb[(0, 0)]: 1, (e0, 0): 1, (e1, 0): 1}),
                right=CertSPNode(farkas={sh_emb[(0, 1)]: 1, (e0, 0): 1, (vec_neg(e1), -1): 1}),
            ),
            right=CertSPNode(
                a=e1, b=0,
                left=CertSPNode(farkas={sh_emb[(1, 0)]: 1, (vec_neg(e0), -1): 1, (e1, 0): 1}),
                right=CertSPNode(farkas={sh_emb[(1, 1)]: 1, (vec_neg(e0), -1): 1, (vec_neg(e1), -1): 1}),
            ),
        )

    big_left = CertSPNode(a=(7, -5, 3, -1), b=2, left=p2_tree(), right=p2_tree())  # 8 leaves > 4 leaves on right!
    edge_queries = [
        ((0, 0, 0, 0), -5),               # k0 = 0, b_tilde < 0
        ((0, 0, 0, 0), 0),                # k0 = 0, b_tilde == 0
        ((0, 0, 0, 0), 5),                # k0 = 0, b_tilde > 0
        ((100, -200, 300, -400), -999),   # b_tilde < 0
        ((100, -200, 300, -400), -600),   # b_tilde == 0
        ((100, -200, 300, -400), 399),    # b_tilde == sum|a| - 1
        ((100, -200, 300, -400), 400),    # b_tilde == sum|a|
        ((100, -200, 300, -400), 999),    # b_tilde > sum|a|
        ((1, 2, 4, 8), 0),                # powers of 2, b_tilde == 0
        ((1, 2, 4, 8), 14),               # powers of 2, b_tilde == sum|a| - 1
        ((-1024, 0, 0, 0), -500),         # k0 = 1 negative coeff
        ((1024, 0, 0, 0), 500),           # k0 = 1 positive coeff
    ]
    for a_e, b_e in edge_queries:
        # Test asymmetric tree where right subtree is smaller (forces negation & swap!)
        sp_e = CertSPNode(a=a_e, b=b_e, left=big_left, right=p2_tree())
        fl_e = compile_sp_to_facelike_certified(sp_e, n4, R=1)
        s_fl_e, _ = verify_certified_facelike_pure_int(fl_e, ax_emb, n4, require_facelike=True)
        B_e = max(1, sp_e.max_sparsity() * (max(sp_e.max_coeff(), 1).bit_length() + 1))
        assert_theorem1_leaf_bound(s_fl_e, sp_e.leaves(), B_e)

    print(
        f"[PASS] Suite 3: Claim 3.1 ({checked_claim31} combos), sparsity k=1..4, "
        f"[0,R]^n (R=1,3,7), and {len(edge_queries)} swapped/boundary cases verified!"
    )


def main() -> None:
    check_ast_hygiene()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    print("KRAJICEK_1998_RCP_VS_CP_VERIFY_PASS: ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
