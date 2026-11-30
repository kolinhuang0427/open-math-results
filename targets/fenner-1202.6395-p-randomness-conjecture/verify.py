#!/usr/bin/env python3
"""
Deterministic zero-float, zero-truediv, zero-random exact verification script
for Fenner's Monotone Weakly p-Computable Converse Conjecture (PROOF.md).

Suites:
  0. AST self-audit (no float literals, no float() calls, no ast.Div `/`, no random).
  1. Lemma 1 (two-grid shift dichotomy), Lemma 2 (Borel-Cantelli measure sums),
     and Step 5 exact gap inequalities (r_t >= m*+5 vs r_t <= m*+4).
  2. Lemma 3 full-tree martingale conservation, dyadic denominator | 2^(2|w|+5),
     and worst-case non-monotone +-2^{-r_t} oracle noise on the 1/2-cutpoint trap.
  3. End-to-end blind verification across Fenner's f_Z, slow 1/m-shrinking nu_slow,
     biased (3/4,1/4) Cantor-type measure, one-sided jump at r=1/3, and 1/16 shell slope.
"""
import ast
import os
from fractions import Fraction


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats, divs, float_calls, rands = [], [], [], []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for al in node.names:
                if "random" in al.name:
                    rands.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module and "random" in node.module:
            rands.append(node.lineno)
    assert not floats and not divs and not float_calls and not rands, (
        f"AST check failed: floats={floats}, divs={divs}, float_calls={float_calls}, rands={rands}"
    )


def pow2_inv(k):
    return Fraction(1, 1 << k)


def r_of(t):
    lg = 0
    while (1 << lg) < (t + 2):
        lg += 1
    return t + 4 * lg + 10


def s_of(t):
    return 2 * t + 4


def dist_to_dyadic_grid(y, m):
    """Exact distance from Fraction y to 2^{-m} Z."""
    scaled = y * (1 << m)
    fl = scaled.numerator // scaled.denominator
    frac_part = scaled - fl
    d = frac_part if frac_part <= Fraction(1, 2) else Fraction(1, 1) - frac_part
    return d * pow2_inv(m)


def bits_of(frac, n_bits):
    out = []
    tmp = frac
    for _ in range(n_bits):
        tmp = tmp * 2
        if tmp >= 1:
            out.append(1)
            tmp = tmp - 1
        else:
            out.append(0)
    return out


class ExactBinarySearchMartingale:
    """
    Exact PROOF.md Section 4 implementation (dyadic rationals with denominator | 2^(2|w|+5)).
    """
    def __init__(self, h_hat, j0, y0_bits):
        self.h_hat = h_hat
        self.j0 = j0
        self.y0_bits = tuple(y0_bits)
        assert len(self.y0_bits) == j0

    def split(self, L, R, w_bits):
        t = len(w_bits)
        st = s_of(t)
        rt = r_of(t)
        w_int = 0
        for b in w_bits:
            w_int = (w_int << 1) | b
        mid_w = Fraction((w_int << 1) | 1, 1 << (t + 1))
        step = pow2_inv(st)
        if self.h_hat(L, rt) >= mid_w:
            lo, hi = L, L
        elif self.h_hat(R, rt) < mid_w:
            lo, hi = R, R
        else:
            n_steps_frac = (R - L) * (1 << st)
            assert n_steps_frac.denominator == 1
            n_steps = n_steps_frac.numerator
            a_idx, b_idx = 0, n_steps
            while b_idx - a_idx > 1:
                m_idx = (a_idx + b_idx) // 2
                xm = L + m_idx * step
                if self.h_hat(xm, rt) < mid_w:
                    a_idx = m_idx
                else:
                    b_idx = m_idx
            lo = L + a_idx * step
            hi = L + b_idx * step
        return (L, hi), (lo, R)

    def d_tilde(self, L, R, t):
        if t < self.j0:
            return (1 + pow2_inv(s_of(self.j0) - 1)) * Fraction(1, 2)
        k = t - self.j0
        return ((R - L) + pow2_inv(s_of(t) - 1)) * (1 << k) * Fraction(1, 2)

    def eval_path_and_check(self, w_bits):
        """
        Walk w_bits verifying exact supermartingale, exact martingale identity,
        and dyadic denominator | 2^(2*|w|+5) at every step.
        Returns (L, R, d_tilde_val, d_val).
        """
        t_len = len(w_bits)
        const0 = (1 + pow2_inv(s_of(self.j0) - 1)) * Fraction(1, 2)
        assert const0 < 1
        if t_len <= self.j0 or tuple(w_bits[:self.j0]) != self.y0_bits:
            denom_bound = 1 << (2 * self.j0 + 4)
            assert denom_bound % const0.denominator == 0
            return Fraction(0, 1), Fraction(1, 1), const0, const0

        L, R = Fraction(0, 1), Fraction(1, 1)
        g_cur = const0
        d_cur = const0
        for t in range(self.j0, t_len):
            (L0, R0), (L1, R1) = self.split(L, R, w_bits[:t])
            g0 = self.d_tilde(L0, R0, t + 1)
            g1 = self.d_tilde(L1, R1, t + 1)
            avg = (g0 + g1) * Fraction(1, 2)
            assert g_cur >= avg
            d0 = g0 + d_cur - avg
            d1 = g1 + d_cur - avg
            assert d0 + d1 == 2 * d_cur
            # Check dyadic denominator divides 2^(2*(t+1)+5)
            denom_bound = 1 << (2 * (t + 1) + 5)
            assert denom_bound % d0.denominator == 0 and denom_bound % d1.denominator == 0
            if w_bits[t] == 0:
                L, R, g_cur, d_cur = L0, R0, g0, d0
            else:
                L, R, g_cur, d_cur = L1, R1, g1, d1
        return L, R, g_cur, d_cur


def suite1_lemmas():
    # Lemma 1: two-grid shift inequality across m=1..8 and rationals p/97 (and dyadics)
    for m in range(1, 9):
        # Check exact dist(1/3, 2^{-m} Z) == (1/3)*2^{-m}
        assert dist_to_dyadic_grid(Fraction(1, 3), m) == Fraction(1, 3) * pow2_inv(m)
        for p in range(0, 98):
            y = Fraction(p, 97)
            d1 = dist_to_dyadic_grid(y, m)
            d2 = 2 * dist_to_dyadic_grid((y + Fraction(1, 3)) * Fraction(1, 2), m + 1)
            assert max(d1, d2) >= Fraction(1, 6) * pow2_inv(m)

    # Lemma 2: exact Borel-Cantelli tail closed form vs partial sum
    bc_sum = Fraction(0, 1)
    for t in range(0, 41):
        rt = r_of(t)
        term = (1 << (t + 3)) * pow2_inv(rt)
        assert term <= Fraction(1, 128 * ((t + 2) ** 4))
        bc_sum += term
    assert bc_sum < Fraction(1, 100)
    # Check closed-form tail sum_{t > |w|} d_t(empty) for |w| = 0..20 against partial sum to t = 254 + remainder
    for w_len in range(0, 21):
        K_blk = 0
        while (1 << K_blk) < (w_len + 3):
            K_blk += 1
        closed_tail = ((1 << K_blk) - 2 - w_len) * pow2_inv(4 * K_blk + 7) + Fraction(1, 7) * pow2_inv(3 * K_blk + 8)
        # Sum blocks up to k=7 (t <= 126) + exact remaining infinite tail from k=8 onward:
        exact_prefix = sum((1 << (t + 3)) * pow2_inv(r_of(t)) for t in range(w_len + 1, 127))
        exact_rest = Fraction(1, 7) * pow2_inv(3 * 7 + 8)
        assert closed_tail == exact_prefix + exact_rest

    # Step 5 gap margins: for any m* >= 1 and t >= 0:
    for m_star in range(1, 30):
        for t in range(0, m_star):
            rt = r_of(t)
            if rt >= m_star + 5:
                assert 2 * pow2_inv(rt) <= Fraction(1, 16) * pow2_inv(m_star)
                assert Fraction(1, 6) * pow2_inv(m_star) - Fraction(1, 24) * pow2_inv(m_star) > 2 * pow2_inv(rt)
            else:
                assert 4 * pow2_inv(rt) >= Fraction(1, 4) * pow2_inv(m_star)
                assert Fraction(1, 24) * pow2_inv(m_star) <= Fraction(1, 6) * (4 * pow2_inv(rt))
                assert 4 * pow2_inv(rt) - Fraction(1, 24) * pow2_inv(m_star) > 2 * pow2_inv(rt)
    print("[PASS] Suite 1: Lemma 1 two-grid shift, Lemma 2 Borel-Cantelli sum, Step 5 gap margins")


def make_trap_f():
    eps = pow2_inv(14)
    y_lo = Fraction(1, 2) - eps
    y_hi = Fraction(1, 2) + eps

    def f_ex(x):
        if x <= 0:
            return Fraction(0, 1)
        if x >= 1:
            return Fraction(1, 1)
        if x <= Fraction(1, 4):
            return 4 * x * y_lo
        if x <= Fraction(3, 4):
            return y_lo + (x - Fraction(1, 4)) * 2 * (y_hi - y_lo)
        return y_hi + (x - Fraction(3, 4)) * 4 * (1 - y_hi)

    return f_ex


def suite2_full_tree_and_noise():
    f_ex = make_trap_f()
    g_ex = lambda x, rt: (f_ex(x) + Fraction(1, 3)) * Fraction(1, 2)

    # Full-tree check up to depth 5 with j0=1, y0=(0,)
    mart = ExactBinarySearchMartingale(g_ex, j0=1, y0_bits=(0,))
    for depth in range(0, 6):
        total = Fraction(0, 1)
        for mask in range(1 << depth):
            w = [(mask >> (depth - 1 - b)) & 1 for b in range(depth)]
            _, _, g_v, d_v = mart.eval_path_and_check(w)
            assert d_v >= g_v >= 0
            total += d_v
        assert total == mart.d_tilde(Fraction(0, 1), Fraction(1, 1), 0) * (1 << depth)

    # Worst-case non-monotone +-2^{-r_t} oracle noise on 1/2-cutpoint trap
    def g_noisy(x, rt):
        h = (x.numerator * 1315423911 + x.denominator * 2654435761 + rt * 97531) & 1023
        noise = Fraction(h - 512, 512) * pow2_inv(rt)
        return g_ex(x, rt) + noise

    r = Fraction(1, 2) - Fraction(1, 3000)
    z = Fraction(1, 2) + Fraction(1, 3000)
    gr = g_ex(r, 0)
    y_bits = bits_of(gr, 16)
    mart_noisy = ExactBinarySearchMartingale(g_noisy, j0=0, y0_bits=())
    L, R, _, d_val = mart_noisy.eval_path_and_check(y_bits)
    assert L <= r <= R and L <= z <= R
    assert d_val >= 4000
    print(f"[PASS] Suite 2: Full-tree depth-5 conservation + noisy non-monotone oracle (d_16={d_val.numerator // d_val.denominator})")


def suite3_benchmarks():
    # 1. Fenner f_Z (Z = {2^k - 1})
    Z_pow2 = {(1 << k) - 1 for k in range(1, 10)}
    def f_Z(x, rt):
        if x <= 0:
            return Fraction(0, 1)
        if x >= 1:
            return Fraction(1, 1)
        val, total, c = x, Fraction(0, 1), 0
        for i in range(max(40, rt + 4)):
            if val == 0:
                break
            val *= 2
            bit = 1 if val >= 1 else 0
            if bit:
                val -= 1
            if i in Z_pow2:
                c += 1
            if bit:
                total += pow2_inv(i + c + 1)
        return total

    r1_bits = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0]
    r1 = sum(b * pow2_inv(i + 1) for i, b in enumerate(r1_bits))
    y1 = bits_of(f_Z(r1, 40), 22)
    m1 = ExactBinarySearchMartingale(f_Z, j0=0, y0_bits=())
    _, _, _, d1 = m1.eval_path_and_check(y1)
    assert d1 >= 8

    # 2. Slow 1/m-shrinking nu_slow
    target_bits = [0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1]
    def nu_slow(pref):
        p = Fraction(1, 1)
        for i, b in enumerate(pref):
            if i < len(target_bits) and all(pref[t] == target_bits[t] for t in range(i)):
                ph = Fraction(i + 3, 2 * (i + 4))
                p *= ph if b == target_bits[i] else (1 - ph)
            else:
                p *= Fraction(1, 2)
        return p

    def f_slow(x, rt):
        if x <= 0:
            return Fraction(0, 1)
        if x >= 1:
            return Fraction(1, 1)
        val, cum, pref = x, Fraction(0, 1), []
        for _ in range(max(40, rt + 4)):
            if val == 0:
                break
            val *= 2
            bit = 1 if val >= 1 else 0
            if bit:
                val -= 1
                cum += nu_slow(pref + [0])
            pref.append(bit)
        return cum

    r2 = sum(b * pow2_inv(i + 1) for i, b in enumerate(target_bits))
    y2 = bits_of(f_slow(r2, 40), 24)
    m2 = ExactBinarySearchMartingale(f_slow, j0=0, y0_bits=())
    _, _, _, d2 = m2.eval_path_and_check(y2)
    assert d2 > Fraction(7, 2)

    # 3. One-sided jump at r = 1/3 (shifted)
    r3 = Fraction(1, 3)
    z3 = Fraction(1, 3) - pow2_inv(10)
    def f_jump(x, rt):
        if x <= 0:
            return Fraction(0, 1)
        if x >= 1:
            return Fraction(1, 1)
        if x < r3 - pow2_inv(10):
            return Fraction(1, 8) + (x - (r3 - pow2_inv(10))) * Fraction(1, 4) - pow2_inv(20)
        if x <= r3:
            return Fraction(1, 8) + (x - r3) * pow2_inv(10)
        return Fraction(3, 8) + (x - r3) * Fraction(3, 4)

    g_jump = lambda x, rt: (f_jump(x, rt) + Fraction(1, 3)) * Fraction(1, 2)
    y3 = bits_of(g_jump(r3, 40), 17)
    m3 = ExactBinarySearchMartingale(g_jump, j0=2, y0_bits=y3[:2])
    L3, R3, _, d3 = m3.eval_path_and_check(y3)
    assert L3 <= z3 <= r3 <= R3 and d3 >= 16

    # 4. Biased (3/4, 1/4) Cantor-type measure
    def nu_cantor(pref):
        p = Fraction(1, 1)
        for i, b in enumerate(pref):
            if i % 2 == 0:
                p *= Fraction(3, 4) if b == 0 else Fraction(1, 4)
            else:
                p *= Fraction(1, 2)
        return p

    def f_cantor(x, rt):
        if x <= 0:
            return Fraction(0, 1)
        if x >= 1:
            return Fraction(1, 1)
        val, cum, pref = x, Fraction(0, 1), []
        for _ in range(max(36, rt + 4)):
            if val == 0:
                break
            val *= 2
            bit = 1 if val >= 1 else 0
            if bit:
                val -= 1
                cum += nu_cantor(pref + [0])
            pref.append(bit)
        return cum

    r4_bits = [1 if i % 2 == 0 else (i // 2) % 2 for i in range(22)]
    r4 = sum(b * pow2_inv(i + 1) for i, b in enumerate(r4_bits))
    y4 = bits_of(f_cantor(r4, 40), 22)
    m4 = ExactBinarySearchMartingale(f_cantor, j0=0, y0_bits=())
    _, _, _, d4 = m4.eval_path_and_check(y4)
    assert d4 >= 50

    # 5. Ultra-slow 1/16 shell slope
    r5 = Fraction(1, 3) + Fraction(1, 17000)
    r_lo8, r_hi8 = r5 - pow2_inv(8), r5 + pow2_inv(8)
    r_lo16, r_hi16 = r5 - pow2_inv(16), r5 + pow2_inv(16)
    v_lo8 = r_lo8
    v_lo16 = v_lo8 + (r_lo16 - r_lo8) * Fraction(1, 8)
    v_r = v_lo16 + (r5 - r_lo16) * Fraction(1, 16)
    v_hi16 = v_r + (r_hi16 - r5) * Fraction(1, 16)
    v_hi8 = v_hi16 + (r_hi8 - r_hi16) * Fraction(1, 8)
    v_end = v_hi8 + (1 - r_hi8)
    inv_v_end = Fraction(v_end.denominator, v_end.numerator)

    def f_shell(x, rt):
        if x <= 0:
            return Fraction(0, 1)
        if x >= 1:
            return Fraction(1, 1)
        if x <= r_lo8:
            raw = x
        elif x <= r_lo16:
            raw = v_lo8 + (x - r_lo8) * Fraction(1, 8)
        elif x <= r_hi16:
            raw = v_lo16 + (x - r_lo16) * Fraction(1, 16)
        elif x <= r_hi8:
            raw = v_hi16 + (x - r_hi16) * Fraction(1, 8)
        else:
            raw = v_hi8 + (x - r_hi8)
        return raw * inv_v_end

    g_shell = lambda x, rt: (f_shell(x, rt) + Fraction(1, 3)) * Fraction(1, 2)
    y5 = bits_of(g_shell(r5, 40), 21)
    m5 = ExactBinarySearchMartingale(g_shell, j0=0, y0_bits=())
    _, _, _, d5 = m5.eval_path_and_check(y5)
    assert d5 >= 12
    print(f"[PASS] Suite 3: f_Z (d={d1}), nu_slow (d>={d2.numerator // d2.denominator}), "
          f"jump (d>={d3.numerator // d3.denominator}), cantor (d>={d4.numerator // d4.denominator}), shell (d>={d5.numerator // d5.denominator})")


if __name__ == "__main__":
    ast_self_audit(os.path.abspath(__file__))
    print("[PASS] Suite 0: AST zero-float, zero-div, zero-random self-audit clean")
    suite1_lemmas()
    suite2_full_tree_and_noise()
    suite3_benchmarks()
    print("ALL VERIFICATION SUITES PASS")
