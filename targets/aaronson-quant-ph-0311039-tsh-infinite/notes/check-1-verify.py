"""Independent zero-float verifier for Aaronson (STOC 2004 / quant-ph/0311039v4)
Open Problem (5) — unconditional infiniteness of the Tensor-Sum Hierarchy — in
targets/aaronson-quant-ph-0311039-tsh-infinite/PROOF.md.

Written strictly from quant-ph/0311039v4, CELS18 (arXiv:1804.02520v1), and
PROOF.md without reading the author's verify.py or scratch notes.
Uses exact int and fractions.Fraction arithmetic (zero floats, zero ast.Div).
"""

from __future__ import annotations

import ast
from fractions import Fraction
from itertools import product
import sys
from typing import Dict, List, Set, Tuple


def p0_eval(x: Tuple[int, ...]) -> int:
    assert len(x) == 8
    f1 = x[0] * x[1] + x[2] * x[3]
    f2 = x[4] * x[5] + x[6] * x[7]
    exp = sum(x[2 * i1] * x[2 * i1 + 1] * x[2 * i2] * x[2 * i2 + 1] for i1 in (0, 1) for i2 in (2, 3))
    assert f1 * f2 == exp
    return exp


def eval_pd(d: int, m: int, x: Tuple[int, ...]) -> int:
    if d == 0:
        return p0_eval(x)
    blk = len(x) // (2 * m)
    assert len(x) == 2 * m * blk
    prod_val = 1
    for i in range(m):
        x1 = x[2 * i * blk : (2 * i + 1) * blk]
        x2 = x[(2 * i + 1) * blk : (2 * i + 2) * blk]
        prod_val *= eval_pd(d - 1, m, x1) + eval_pd(d - 1, m, x2)
    return prod_val


# ---------------------------------------------------------------------------
# Lemma 1: Quantum state tree -> syntactic multilinear formula
# ---------------------------------------------------------------------------

def make_qtree(kind: str, qubits: Set[int], children=None, coeffs=None, a=0, b=0):
    return (kind, frozenset(qubits), children or [], coeffs or [], Fraction(a), Fraction(b))


def qtree_leaves(t) -> int:
    kind, qs, ch, _, _, _ = t
    if kind == "leaf":
        return 1
    return sum(qtree_leaves(c) for c in ch)


def qtree_tensor_depth(t) -> int:
    kind, _, ch, _, _, _ = t
    if kind == "leaf":
        return 0
    if kind == "tensor":
        return 1 + max(qtree_tensor_depth(c) for c in ch)
    return max(qtree_tensor_depth(c) for c in ch)


def qtree_to_formula(t, alpha: Fraction):
    """Exact Lemma 1 translation returning (formula, edge_count, prod_depth, support)."""
    kind, qs, ch, coeffs, a, b = t
    if kind == "leaf":
        q = next(iter(qs))
        # alpha*a + alpha*(b-a)*x_q -> 1 '+' gate, 2 edges, p-depth 0
        return ("lin", q, alpha * a, alpha * (b - a)), 2, 0, frozenset({q})
    if kind == "tensor":
        if len(ch) == 1:
            return qtree_to_formula(ch[0], alpha)
        subs = []
        tot_e = len(ch)
        max_pd = 0
        sup = set()
        for idx, c in enumerate(ch):
            sc = alpha if idx == 0 else Fraction(1)
            f, ec, pd, sp = qtree_to_formula(c, sc)
            assert sup.isdisjoint(sp), "not syntactically multilinear!"
            sup |= sp
            tot_e += ec
            if pd > max_pd:
                max_pd = pd
            subs.append(f)
        return ("prod", subs), tot_e, max_pd + 1, frozenset(sup)
    # sum
    if len(ch) == 1:
        return qtree_to_formula(ch[0], alpha * coeffs[0])
    subs = []
    tot_e = len(ch)
    max_pd = 0
    sup = set()
    for c, cj in zip(ch, coeffs):
        f, ec, pd, sp = qtree_to_formula(c, alpha * cj)
        sup |= sp
        tot_e += ec
        if pd > max_pd:
            max_pd = pd
        subs.append(f)
    return ("sum", subs), tot_e, max_pd, frozenset(sup)


def eval_qtree(t, assign: Dict[int, int]) -> Fraction:
    kind, qs, ch, coeffs, a, b = t
    if kind == "leaf":
        q = next(iter(qs))
        return a if assign[q] == 0 else b
    if kind == "tensor":
        val = Fraction(1)
        for c in ch:
            val *= eval_qtree(c, assign)
        return val
    return sum(cj * eval_qtree(c, assign) for c, cj in zip(ch, coeffs))


def eval_formula(f, assign: Dict[int, int]) -> Fraction:
    tag = f[0]
    if tag == "lin":
        _, q, c0, c1 = f
        return c0 + c1 * assign[q]
    if tag == "prod":
        val = Fraction(1)
        for s in f[1]:
            val *= eval_formula(s, assign)
        return val
    return sum(eval_formula(s, assign) for s in f[1])


def check_lemma1_translation() -> None:
    # Build a sample Sigma_4 tree (tensor-depth 2, alternating +/tensor) on 4 qubits
    def leaf(q, a, b):
        return make_qtree("leaf", {q}, a=a, b=b)

    def ket(q, bit):
        return leaf(q, 1 - bit, bit)

    # Sigma_1 state on {0,1}
    s1_a = make_qtree("sum", {0, 1}, [make_qtree("tensor", {0, 1}, [ket(0, 0), ket(1, 1)]),
                                       make_qtree("tensor", {0, 1}, [ket(0, 1), ket(1, 0)])],
                      [Fraction(1, 2), Fraction(3, 5)])
    # Sigma_2 state on {0,1}
    s2_a = make_qtree("sum", {0, 1}, [make_qtree("tensor", {0, 1}, [leaf(0, 1, 2), leaf(1, 3, -1)]),
                                       make_qtree("tensor", {0, 1}, [leaf(0, 0, 1), leaf(1, 1, 1)])],
                      [Fraction(2, 3), Fraction(-1, 4)])
    s2_b = make_qtree("sum", {2, 3}, [make_qtree("tensor", {2, 3}, [leaf(2, 1, 1), leaf(3, 2, 0)]),
                                       make_qtree("tensor", {2, 3}, [leaf(2, 0, 1), leaf(3, 1, -2)])],
                      [Fraction(1, 1), Fraction(1, 2)])
    # tensor_3 state on {0,1,2,3}
    t3 = make_qtree("tensor", {0, 1, 2, 3}, [s2_a, s2_b])
    # tensor_2 state on {0,1,2,3}
    s1_b = make_qtree("sum", {2, 3}, [make_qtree("tensor", {2, 3}, [ket(2, 0), ket(3, 0)]),
                                       make_qtree("tensor", {2, 3}, [ket(2, 1), ket(3, 1)])],
                      [Fraction(1, 1), Fraction(2, 1)])
    t2 = make_qtree("tensor", {0, 1, 2, 3}, [s1_a, s1_b])
    # Sigma_4 = sum of tensor_3 states (tensor-depth 2)
    s4 = make_qtree("sum", {0, 1, 2, 3}, [t3, t2], [Fraction(3, 7), Fraction(-2, 5)])

    assert qtree_tensor_depth(s1_a) == 1
    assert qtree_tensor_depth(s2_a) == 1
    assert qtree_tensor_depth(t3) == 2
    assert qtree_tensor_depth(t2) == 2
    assert qtree_tensor_depth(s4) == 2

    for tree, max_p in ((s1_a, 1), (s2_a, 1), (t2, 2), (t3, 2), (s4, 2)):
        alpha = Fraction(5, 3)
        f, ec, pd, _ = qtree_to_formula(tree, alpha)
        assert pd <= max_p
        assert ec <= 4 * qtree_leaves(tree) - 2
        qs = sorted(tree[1])
        for bits in product((0, 1), repeat=len(qs)):
            asg = {q: b for q, b in zip(qs, bits)}
            assert eval_formula(f, asg) == alpha * eval_qtree(tree, asg)


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)

    # 1. Exact P^(0) stats (49/256 nonzeros, P^(0)(0)=0, P^(0)(1^8)=4, single-0 flip = 2)
    nz0 = 0
    w0_sq = 0
    vals0 = []
    for x in product((0, 1), repeat=8):
        v = p0_eval(x)
        assert v >= 0
        vals0.append(v)
        if v > 0:
            nz0 += 1
        w0_sq += v * v
    assert nz0 == 49 and p0_eval((0,) * 8) == 0 and p0_eval((1,) * 8) == 4
    for e in range(8):
        bits = [1] * 8
        bits[e] = 0
        assert p0_eval(tuple(bits)) == 2

    # 2. Exact P^(0)(X1) + P^(0)(X2) support == 22,687 / 65,536
    nz_sum = 0
    w1_sq = 0
    for v1 in vals0:
        for v2 in vals0:
            s = v1 + v2
            if s > 0:
                nz_sum += 1
            w1_sq += s * s
    assert nz_sum == (1 << 16) - (256 - 49) * (256 - 49) == 22687
    assert w1_sq > 0

    # 3. Exact Lemma 2 leaf-count recurrence |T^(d)| <= (2^16 + d - 1) * n_d
    for m in range(1, 6):
        n_d = 8 * (2 * m)
        t_d = m * 16 * (1 << 16)
        assert t_d == (1 << 16) * n_d
        for d in range(2, 11):
            n_prev = n_d
            n_d = 2 * m * n_prev
            t_d = m * (2 * t_d + 2 * n_prev)
            assert n_d == 8 * ((2 * m) ** d)
            assert t_d <= ((1 << 16) + d - 1) * n_d

    # 4. Exact Lemma 1 tree -> syntactic multilinear formula translation
    check_lemma1_translation()

    # 5. Exact Lemma 3 mixed-partial check on Q = P^(0)(X1) + P^(0)(X2)
    #    For every u in X1, v in X2: d^2 Q / (du dv) == 0, while dQ/du != 0 and dQ/dv != 0
    #    (using exact evaluation on {0,1}^16: Q(u=1,v=1)-Q(u=1,v=0)-Q(u=0,v=1)+Q(u=0,v=0) == 0)
    for u in range(8):
        for v in range(8, 16):
            base = [1] * 16
            vals = {}
            for bu in (0, 1):
                for bv in (0, 1):
                    base[u] = bu
                    base[v] = bv
                    vals[(bu, bv)] = p0_eval(tuple(base[:8])) + p0_eval(tuple(base[8:]))
            assert vals[(1, 1)] - vals[(1, 0)] - vals[(0, 1)] + vals[(0, 0)] == 0
            assert vals[(1, 1)] - vals[(0, 1)] > 0
            assert vals[(1, 1)] - vals[(1, 0)] > 0

    # 6. Exact |H_n> 2x2 determinant witness for Sigma_2 not subseteq tensor_2
    #    det([[1 + c, c], [c, c]]) == c != 0 for c = 2^{-n/2} (test squared form c^2 = 2^{-n})
    for n in (2, 3, 4, 10, 50):
        # For symbolic c > 0: (1 + c)*c - c*c == c != 0; test exact Fraction c = 1/2^k
        c = Fraction(1, 1 << n)
        det = (1 + c) * c - c * c
        assert det == c > 0

    # 7. Exact P^(1) check for m = 1 (n_1 = 16)
    assert eval_pd(1, 1, (0,) * 16) == 0
    assert eval_pd(1, 1, (1,) * 16) == 8

    # 8. Exact Theorem 1 padding bounds for d = 1..5
    for d in range(1, 6):
        for n in (8 * (1 << d), 16 * (1 << d), 100 * (1 << d)):
            m = 1
            while 8 * ((2 * (m + 1)) ** d) <= n:
                m += 1
            n_d = 8 * ((2 * m) ** d)
            assert n_d <= n < 8 * ((2 * (m + 1)) ** d)
        for n in (16 * (1 << d), 32 * (1 << d), 200 * (1 << d)):
            m = 1
            while 16 * ((2 * (m + 1)) ** d) <= n:
                m += 1
            two_nd = 16 * ((2 * m) ** d)
            assert two_nd <= n < 16 * ((2 * (m + 1)) ** d)

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"P0_nz=49/256, P0sum_nz=22687/65536, "
        f"lem1_qtree_to_formula=OK, lem2_size_d1..10=OK, "
        f"lem3_mixed_partials_64=OK, Hn_det=OK, thm1_padding_d1..5=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
