"""Exact zero-float standalone verifier for the counterexample to
communication-krw-strict-support-tree-r1 (Conjecture #16).

Verifies all hypotheses, exact exponent inequalities, complete truth-table
and support-split enumerations (Lemma 3 & Lemma 4), all 1,152 main-case strict
join trees under verbatim Definition 3 (Lemma 5), exact Fraction per-node and
full-tree probability bounds (Lemma 6), live verbatim Definition 2 & 4 sampling
checks, and strict AST zero-float self-audit.

Prints PASS on success (exit 0) or FAIL on error (exit 1).
"""

import ast
from fractions import Fraction
import pathlib
import random
import sys

sys.set_int_max_str_digits(0)


# ============================================================================
# Verbatim Definitions from TARGET.md (CONJECTURE.md commit ad26abff)
# ============================================================================

def eval_tt_ac0(node, k: int, H_mask: int) -> int:
    all_inputs = (1 << (1 << k)) - 1
    kind = node[0]
    if kind == "const":
        return all_inputs if node[1] == 1 else 0
    if kind == "lit":
        idx, sign = node[1], node[2]
        if not ((H_mask >> idx) & 1):
            return 0 if sign == 1 else all_inputs
        mask = 0
        for y in range(1 << k):
            bit = (y >> idx) & 1
            val = bit if sign == 1 else (1 - bit)
            if val:
                mask |= 1 << y
        return mask
    op, children = node[1], node[2]
    res = all_inputs if op == "AND" else 0
    for ch in children:
        t = eval_tt_ac0(ch, k, H_mask)
        res = (res & t) if op == "AND" else (res | t)
    return res


def eval_tt_bin(node, k: int, H_mask: int) -> int:
    all_inputs = (1 << (1 << k)) - 1
    kind = node[0]
    if kind == "const":
        return all_inputs if node[1] == 1 else 0
    if kind == "lit":
        idx, sign = node[1], node[2]
        if not ((H_mask >> idx) & 1):
            return 0 if sign == 1 else all_inputs
        mask = 0
        for y in range(1 << k):
            bit = (y >> idx) & 1
            val = bit if sign == 1 else (1 - bit)
            if val:
                mask |= 1 << y
        return mask
    _, op, l, r = node
    tl = eval_tt_bin(l, k, H_mask)
    tr = eval_tt_bin(r, k, H_mask)
    return (tl & tr) if op == "AND" else (tl | tr)


def supp_mask(tt: int, k: int) -> int:
    s = 0
    for i in range(k):
        step = 1 << i
        for y in range(1 << k):
            if not (y & step):
                if ((tt >> y) & 1) != ((tt >> (y | step)) & 1):
                    s |= 1 << i
                    break
    return s


def restrict_bin(node, H_mask: int):
    kind = node[0]
    if kind == "const":
        return node
    if kind == "lit":
        idx, sign = node[1], node[2]
        if (H_mask >> idx) & 1:
            return node
        return ("const", 0 if sign == 1 else 1)
    _, op, l, r = node
    return ("gate", op, restrict_bin(l, H_mask), restrict_bin(r, H_mask))


def support_tree_raw(node, k: int):
    kind = node[0]
    if kind == "const":
        return ("leaf", 0)
    if kind == "lit":
        return ("leaf", 1 << node[1])
    _, _, l, r = node
    H = supp_mask(eval_tt_bin(node, k, (1 << k) - 1), k)
    t1 = support_tree_raw(restrict_bin(l, H), k)
    t2 = support_tree_raw(restrict_bin(r, H), k)
    return ("node", H, t1, t2)


def strictify(T):
    if T[0] == "leaf":
        return T
    _, G, t1, t2 = T
    if t1[1] == G:
        return strictify(t1)
    if t2[1] == G:
        return strictify(t2)
    return ("node", G, strictify(t1), strictify(t2))


def strict_support_tree_direct(node, k: int, H_mask: int):
    kind = node[0]
    if kind == "const":
        return ("leaf", 0)
    if kind == "lit":
        return ("leaf", (1 << node[1]) if ((H_mask >> node[1]) & 1) else 0)
    _, _, l, r = node
    H_new = supp_mask(eval_tt_bin(node, k, H_mask), k)
    if H_new == 0:
        return ("leaf", 0)
    if H_new.bit_count() == 1:
        return ("leaf", H_new)
    t1 = strict_support_tree_direct(l, k, H_new)
    if t1[1] == H_new:
        return t1
    t2 = strict_support_tree_direct(r, k, H_new)
    if t2[1] == H_new:
        return t2
    return ("node", H_new, t1, t2)


def bal(op: str, items):
    n = len(items)
    if n == 1:
        return items[0]
    mid = n // 2
    return ("gate", op, bal(op, items[:mid]), bal(op, items[mid:]))


def sample_dt(ac0, t: int, rng: random.Random):
    kind = ac0[0]
    if kind in ("const", "lit"):
        return ac0
    _, op, children = ac0
    m = len(children)
    gs = [sample_dt(ch, t, rng) for ch in children]
    seq = [gs[rng.randrange(m)] for _ in range(t * m)]
    return bal(op, seq)


_decomps_memo = {}
_depth_memo = {}


def decomps(T):
    if T in _decomps_memo:
        return _decomps_memo[T]
    if T[0] == "leaf":
        _decomps_memo[T] = ()
        return ()
    _, _, L, R = T
    res = [(L, R)]
    dl = decomps(L)
    dr = decomps(R)
    for tl in dl:
        for tr in dr:
            if len(tl) == len(tr) and tl[:-1] == tr[:-1]:
                res.append(tl + (tr[-1],))
    out = tuple(res)
    _decomps_memo[T] = out
    return out


def depth_bracket(T) -> int:
    if T in _depth_memo:
        return _depth_memo[T]
    if T[0] == "leaf":
        _depth_memo[T] = 0
        return 0
    best = 10 ** 9
    for tup in decomps(T):
        mx = max(depth_bracket(ch) for ch in tup)
        if 1 + mx < best:
            best = 1 + mx
    _depth_memo[T] = best
    return best


def rational_dec_str(p: Fraction, places: int = 6) -> str:
    scale = 10 ** places
    val = (p.numerator * scale) // p.denominator
    whole = val // scale
    frac = val % scale
    return f"{whole}.{frac:0{places}d}"


# ============================================================================
# Clause Definitions for Counterexample G
# ============================================================================

C1 = ("ac0", "OR", [("lit", 0, 1), ("lit", 1, 1), ("lit", 2, 1)])
C2 = ("ac0", "OR", [("lit", 0, 1), ("lit", 2, 1)])
C3 = ("ac0", "OR", [("lit", 1, 1), ("lit", 3, 1)])
C4 = ("lit", 4, 1)
CLAUSES = [C1, C2, C3, C4]


def make_G(A: int, B: int, C: int, D: int):
    return ("ac0", "AND", [C1] * A + [C2] * B + [C3] * C + [C4] * D)


# ============================================================================
# Suite 1: Exact Parameter, Ceiling-Log2, and Exponent-Arithmetic Verification
# ============================================================================

def suite1_exact_parameter_inequalities():
    print("Suite 1: Exact Parameter, Ceiling-Log2, and Exponent Inequalities")
    k = 5
    d = 2
    target_exp = 1 << (3 * d * k)  # 2^30 = 1,073,741,824
    assert target_exp == (1 << 30)

    K_B = 1 << 32
    K_m = (1 << 34) - 2
    R = K_m - K_B
    assert K_m > K_B + 1, "A > 2^(K_m - 1) > 0 requires K_m > K_B + 1"
    assert R == 3 * (1 << 32) - 2
    assert R >= 3, "1 - p_1 < 2^(1 - R) <= 1/4 requires R >= 3"

    # |G| + 2 = 3 * 2^(K_m) - 2^(K_B) - 1
    # Check 2^(K_m + 1) < |G| + 2 < 2^(K_m + 2):
    #   Left:  |G| + 2 - 2^(K_m + 1) = 2^(K_m) - 2^(K_B) - 1 > 0  <=>  K_m > K_B (since K_B >= 1)
    #   Right: 2^(K_m + 2) - (|G| + 2) = 2^(K_m) + 2^(K_B) + 1 > 0
    assert K_m > K_B and K_B >= 1
    ceil_log2_G_plus_2 = K_m + 2
    assert ceil_log2_G_plus_2 == (1 << 34)

    # Minimal threshold t = 2^k * ceil(log2(|G| + 2))
    t = (1 << k) * ceil_log2_G_plus_2
    assert t == (1 << 39)
    t_exp = 39
    assert (1 << t_exp) == t

    # N = t * m = 2^(t_exp + K_m) = 2^H
    H = t_exp + K_m
    assert H == (1 << 34) + 37
    assert H - 1 > R

    # Lemma 2(2): (2/3)^3 = 8/27 < 1/2
    assert Fraction(2, 3) ** 3 < Fraction(1, 2)
    # Pr[~E_equiv] < 2^(2 + K_m - t)
    neg_exp_equiv = t - (K_m + 2)
    assert neg_exp_equiv == 31 * (1 << 34)
    assert neg_exp_equiv > target_exp + 2

    # Lemma 6 (B1): 40 < 2^6, Pr[B1] < 40 * t / B < 2^(6 + t_exp - K_B)
    assert 40 < (1 << 6)
    neg_exp_B1 = K_B - (6 + t_exp)
    assert neg_exp_B1 == (1 << 32) - 45
    assert neg_exp_B1 > target_exp + 2

    # Lemma 6 (B2): Pr[B2] < 2 * t * B / m = 2^(1 + t_exp + K_B - K_m) = 2^(1 + t_exp - R)
    neg_exp_B2 = R - (1 + t_exp)
    assert neg_exp_B2 == 3 * (1 << 32) - 42
    assert neg_exp_B2 > target_exp + 2

    # Total bound: Pr[~E_equiv] + Pr[B1] + Pr[B2] < 3 * 2^(-(target_exp + 2)) = (3/4) * 2^(-2^30) < 2^(-2^30)
    assert Fraction(3, 4) < Fraction(1, 1)

    print(f"  k={k}, d={d}, target threshold = 2^(-2^{3*d*k}) = 2^(-{target_exp})")
    print(f"  K_B={K_B}, K_m={K_m}, ceil(log2(|G|+2))={ceil_log2_G_plus_2}, t=2^{t_exp}, N=2^{H}")
    print(f"  Neg-exponents: E_equiv>{neg_exp_equiv}, B1>{neg_exp_B1}, B2>{neg_exp_B2} (all > {target_exp + 2})")
    print("  Total Pr[g==G & depth<=2] < (3/4)*2^(-2^30) < 2^(-2^30): PASS")


# ============================================================================
# Suite 2: Exact Truth Tables, Witness Pairs, and Exhaustive Split Audits
# ============================================================================

def suite2_truth_tables_and_splits():
    print("Suite 2: Exact Truth Tables, Support Table (Lemma 3), and Split Audit (Lemma 4)")
    k = 5
    all5 = (1 << k) - 1
    G_base = make_G(1, 1, 1, 1)
    tt_G = eval_tt_ac0(G_base, k, all5)
    assert supp_mask(tt_G, k) == all5

    # Check the 5 explicit witness pairs (y, y^(1<<i)) in Section 2.3
    # Encoding: bit i (0-indexed) corresponds to variable x_{i+1}.
    witnesses = [
        (0, (0, 1, 0, 0, 1)),
        (1, (1, 0, 0, 0, 1)),
        (2, (0, 1, 0, 0, 1)),
        (3, (1, 0, 0, 0, 1)),
        (4, (1, 1, 0, 0, 0)),
    ]
    for i, bits in witnesses:
        y = sum(b << j for j, b in enumerate(bits))
        v0 = (tt_G >> y) & 1
        v1 = (tt_G >> (y ^ (1 << i))) & 1
        assert v0 == 0 and v1 == 1, f"Witness failed for x_{i+1}"

    # Verify complete 15-subset support table (Lemma 3)
    cl_tts = [eval_tt_ac0(c, k, all5) for c in CLAUSES]
    expected_full = {
        0b0001: 0b00111,  # {C1} -> {1,2,3}
        0b0010: 0b00101,  # {C2} -> {1,3}
        0b0011: 0b00101,  # {C1,C2} -> {1,3}
        0b0100: 0b01010,  # {C3} -> {2,4}
        0b0101: 0b01111,  # {C1,C3} -> {1,2,3,4}
        0b0110: 0b01111,  # {C2,C3} -> {1,2,3,4}
        0b0111: 0b01111,  # {C1,C2,C3} -> {1,2,3,4}
        0b1000: 0b10000,  # {C4} -> {5}
        0b1001: 0b10111,  # {C1,C4} -> {1,2,3,5}
        0b1010: 0b10101,  # {C2,C4} -> {1,3,5}
        0b1011: 0b10101,  # {C1,C2,C4} -> {1,3,5}
        0b1100: 0b11010,  # {C3,C4} -> {2,4,5}
        0b1101: 0b11111,  # {C1,C3,C4} -> {1,2,3,4,5}
        0b1110: 0b11111,  # {C2,C3,C4} -> {1,2,3,4,5}
        0b1111: 0b11111,  # {C1,C2,C3,C4} -> {1,2,3,4,5}
    }
    sub_supp = {}
    for mask in range(1, 16):
        tt = (1 << (1 << k)) - 1
        for i in range(4):
            if (mask >> i) & 1:
                tt &= cl_tts[i]
        sp = supp_mask(tt, k)
        assert sp == expected_full[mask], f"Support mismatch for mask {bin(mask)}"
        sub_supp[mask] = sp

    # Verify complete 7-subset restricted support table on H2 = {1,3,5} (0b10101)
    H2 = 0b10101
    cl_tts_H2 = [eval_tt_ac0(c, k, H2) for c in CLAUSES]
    assert cl_tts_H2[0] == cl_tts_H2[1], "C1|H2 must equal C2|H2 (both x1|x3)"
    for mask in (0b0001, 0b0010, 0b0011, 0b1000, 0b1001, 0b1010, 0b1011):
        tt = (1 << (1 << k)) - 1
        for i in range(4):
            if (mask >> i) & 1:
                tt &= cl_tts_H2[i]
        sp = supp_mask(tt, k)
        if mask in (0b0001, 0b0010, 0b0011):
            assert sp == 0b00101
        elif mask == 0b1000:
            assert sp == 0b10000
        else:
            assert sp == 0b10101

    # Exhaustive check of ALL 225 root pairs (M_L, M_R) at [5]
    root_valid_non_b1 = []
    for ml in range(1, 16):
        for mr in range(1, 16):
            sl, sr = sub_supp[ml], sub_supp[mr]
            if sl != all5 and sr != all5 and (sl | sr) == all5:
                mm = ml | mr
                assert (mm & 4) and (mm & 8), "Union support [5] must contain both C3 and C4"
                triggers_b1 = ((ml & 3) != 3) or ((mr & 3) != 3)
                if not triggers_b1:
                    root_valid_non_b1.append((ml, mr))
    assert set(root_valid_non_b1) == {(0b0111, 0b1011), (0b1011, 0b0111)}

    # Exhaustive check of ALL 49 left-child pairs (M_L, M_R) of {C1,C2,C3} at H1 = {1,2,3,4}
    H1 = 0b01111
    left_valid_non_b2 = []
    for ml in range(1, 8):
        for mr in range(1, 8):
            sl, sr = sub_supp[ml], sub_supp[mr]
            if sl != H1 and sr != H1 and (sl | sr) == H1:
                triggers_b2 = (
                    (bool(ml & 2) and bool(mr & 4) and not bool(mr & 1))
                    or (bool(mr & 2) and bool(ml & 4) and not bool(ml & 1))
                )
                if not triggers_b2:
                    left_valid_non_b2.append((ml, mr))
    assert set(left_valid_non_b2) == {(0b0001, 0b0100), (0b0100, 0b0001)}

    print("  All 5 witness pairs, 15 full + 7 restricted supports, 225 root splits, 49 left splits: PASS")


# ============================================================================
# Suite 3: Exhaustive Verification of Lemma 5 Across All 1,152 Strict Trees
# ============================================================================

def all_strict_trees(mask: int):
    if mask.bit_count() == 1:
        return [("leaf", mask)]
    subs = []
    sub = (mask - 1) & mask
    while sub > 0:
        subs.append(sub)
        sub = (sub - 1) & mask
    res = []
    for s1 in subs:
        for s2 in subs:
            if (s1 | s2) == mask:
                for t1 in all_strict_trees(s1):
                    for t2 in all_strict_trees(s2):
                        res.append(("node", mask, t1, t2))
    return res


def suite3_exhaustive_depth_lower_bound():
    print("Suite 3: Exhaustive Lemma 5 Check Across All 1,152 Main-Case Strict Trees")
    T123 = all_strict_trees(0b00111)
    T24 = all_strict_trees(0b01010)
    T13 = all_strict_trees(0b00101)
    T5 = all_strict_trees(0b10000)
    assert len(T123) == 36 and len(T24) == 2 and len(T13) == 2 and len(T5) == 1

    TLs = []
    for a in T123:
        for b in T24:
            TLs.append(("node", 0b01111, a, b))
            TLs.append(("node", 0b01111, b, a))
    TRs = []
    for a in T13:
        for b in T5:
            TRs.append(("node", 0b10101, a, b))
            TRs.append(("node", 0b10101, b, a))

    total = 0
    min_d = 10 ** 9
    le2 = 0
    for tl in TLs:
        for tr in TRs:
            for root in (("node", 0b11111, tl, tr), ("node", 0b11111, tr, tl)):
                total += 1
                d = depth_bracket(root)
                if d < min_d:
                    min_d = d
                if d <= 2:
                    le2 += 1
    assert total == 1152 and min_d == 3 and le2 == 0
    print(f"  Checked all {total} strict trees: min depth_[[.]] = {min_d}, count(depth <= 2) = {le2}: PASS")


# ============================================================================
# Suite 4: Exact Fraction Checks of Lemma 6 Inequalities & Per-Node/Union Bounds
# ============================================================================

def exact_subset_dist(p1: Fraction, p2: Fraction, p3: Fraction, p4: Fraction, s: int):
    ps = [p1, p2, p3, p4]
    f = [Fraction(0)] * 16
    for mask in range(16):
        q = sum((ps[i] for i in range(4) if (mask >> i) & 1), Fraction(0))
        f[mask] = q ** s
    exact = [Fraction(0)] * 16
    for mask in range(16):
        tot = Fraction(0)
        for sub in range(16):
            if (sub & mask) == sub:
                sign = -1 if ((mask ^ sub).bit_count() % 2 == 1) else 1
                tot += sign * f[sub]
        exact[mask] = tot
    assert sum(exact) == 1 and all(x >= 0 for x in exact)
    return exact


def suite4_exact_probability_bounds():
    print("Suite 4: Exact Fraction Checks of Lemma 6 Inequalities and Union Sums")

    # 4a. Bernoulli fact: (1 - 1/M)^M < 1/2 for M = 2..100
    for M in range(2, 101):
        assert Fraction(M - 1, M) ** M < Fraction(1, 2)

    # 4b. Series induction: 2^(r-1) - r >= r - 2 for r = 3..60, and exact partial sum for r = 1..12
    for r in range(3, 61):
        assert (1 << (r - 1)) - r >= r - 2
    partial = Fraction(0)
    for r in range(1, 13):
        exp = r - (1 << (r - 1))
        term = Fraction(1 << exp, 1) if exp >= 0 else Fraction(1, 1 << (-exp))
        partial += term
    # Tail for r >= 13 is bounded by sum_{r>=13} 2^{-(r-2)} = 2^{-10}
    assert partial + Fraction(1, 1 << 10) < Fraction(3, 1)

    # 4c. Exact per-node Fraction checks for s in {1, 2, 4, 8, 16, 32, 64}
    for (A, B, C, D) in [(10, 4, 1, 1), (1000, 32, 1, 1), (65022, 512, 1, 1)]:
        m = A + B + C + D
        p1, p2, p3, p4 = Fraction(A, m), Fraction(B, m), Fraction(C, m), Fraction(D, m)
        for s in (1, 2, 4, 8, 16, 32, 64):
            d = exact_subset_dist(p1, p2, p3, p4, s)
            eb1 = Fraction(0)
            eb2 = Fraction(0)
            for m1 in range(1, 16):
                for m2 in range(1, 16):
                    p = d[m1] * d[m2]
                    mm = m1 | m2
                    if (mm & 4) and (mm & 8) and (((m1 & 3) != 3) or ((m2 & 3) != 3)):
                        eb1 += p
                    if (
                        ((m1 & 2) and (m2 & 4) and not (m2 & 1))
                        or ((m2 & 2) and (m1 & 4) and not (m1 & 1))
                    ):
                        eb2 += p
            ub1 = 16 * (s * s) * p3 * p4 * ((1 - p2) ** max(s - 2, 0))
            ub2 = 2 * (s * s) * p2 * p3 * ((1 - p1) ** (s - 1))
            assert eb1 <= ub1, f"Per-node B1 failed at s={s}"
            assert eb2 <= ub2, f"Per-node B2 failed at s={s}"

    # 4d. Exact full-tree union sums across all H levels vs analytical bounds 40*t*C*D/B and 2*t*B*C/m
    for (K_m, K_B, t) in [(8, 4, 2), (10, 5, 2), (12, 6, 2)]:
        m = 1 << K_m
        B = 1 << K_B
        C, D = 1, 1
        A = m - B - C - D
        N = t * m
        H = N.bit_length() - 1
        assert (1 << H) == N
        p1, p2, p3, p4 = Fraction(A, m), Fraction(B, m), Fraction(C, m), Fraction(D, m)
        sum_b1 = Fraction(0)
        sum_b2 = Fraction(0)
        for j in range(H):
            s = 1 << j
            nodes = N // (2 * s)
            d = exact_subset_dist(p1, p2, p3, p4, s)
            eb1 = Fraction(0)
            eb2 = Fraction(0)
            for m1 in range(1, 16):
                for m2 in range(1, 16):
                    p = d[m1] * d[m2]
                    mm = m1 | m2
                    if (mm & 4) and (mm & 8) and (((m1 & 3) != 3) or ((m2 & 3) != 3)):
                        eb1 += p
                    if (
                        ((m1 & 2) and (m2 & 4) and not (m2 & 1))
                        or ((m2 & 2) and (m1 & 4) and not (m1 & 1))
                    ):
                        eb2 += p
            sum_b1 += nodes * eb1
            sum_b2 += nodes * eb2
        an_b1 = Fraction(40 * t * C * D, B)
        an_b2 = Fraction(2 * t * B * C, m)
        assert sum_b1 < an_b1 and sum_b2 < an_b2
        print(
            f"  m=2^{K_m:2d}, B=2^{K_B:2d}, t={t}: "
            f"union_B1={rational_dec_str(sum_b1)} < {rational_dec_str(an_b1)}, "
            f"union_B2={rational_dec_str(sum_b2)} < {rational_dec_str(an_b2)}: PASS"
        )


# ============================================================================
# Suite 5: Live Verbatim Definition 2 & 4 End-to-End Sampling Cross-Check
# ============================================================================

def check_bad_events_seq(seq_types):
    b1 = False
    b2 = False

    def rec(l: int, r: int) -> int:
        nonlocal b1, b2
        if r - l == 1:
            return 1 << seq_types[l]
        mid = l + (r - l) // 2
        ml = rec(l, mid)
        mr = rec(mid, r)
        mm = ml | mr
        if (mm & 4) and (mm & 8) and (((ml & 3) != 3) or ((mr & 3) != 3)):
            b1 = True
        if (
            ((ml & 2) and (mr & 4) and not (mr & 1))
            or ((mr & 2) and (ml & 4) and not (ml & 1))
        ):
            b2 = True
        return mm

    rec(0, len(seq_types))
    return b1, b2


def suite5_live_verbatim_crosscheck():
    print("Suite 5: Live Verbatim Definition 2 & 4 End-to-End Cross-Check")
    k = 5
    all5 = (1 << k) - 1
    cl_tts = [eval_tt_ac0(c, k, all5) for c in CLAUSES]
    tt_G = eval_tt_ac0(make_G(1, 1, 1, 1), k, all5)
    rng = random.Random(20261202)

    for (A, B, C, D, t, trials) in [
        (1, 1, 1, 1, 6, 30),
        (5, 2, 1, 1, 6, 30),
        (20, 4, 1, 1, 5, 25),
    ]:
        G = make_G(A, B, C, D)
        m = A + B + C + D
        eq_cnt = 0
        le2_cnt = 0
        escapes = 0
        for trial in range(trials):
            gs = [sample_dt(ch, t, rng) for ch in G[2]]
            e_equiv = True
            for idx, g_i in enumerate(gs):
                c_idx = 0 if idx < A else (1 if idx < A + B else (2 if idx < A + B + C else 3))
                if eval_tt_bin(g_i, k, all5) != cl_tts[c_idx]:
                    e_equiv = False
                    break
            idxs = [rng.randrange(m) for _ in range(t * m)]
            seq_types = [
                0 if idx < A else (1 if idx < A + B else (2 if idx < A + B + C else 3))
                for idx in idxs
            ]
            g = bal("AND", [gs[idx] for idx in idxs])
            if eval_tt_bin(g, k, all5) != tt_G:
                continue
            eq_cnt += 1
            T = strict_support_tree_direct(g, k, all5)
            if eq_cnt <= 3:
                T_raw = strictify(support_tree_raw(g, k))
                assert T == T_raw, "Mismatch between verbatim support_tree_raw and direct strict walk"
            d = depth_bracket(T)
            if d <= 2:
                le2_cnt += 1
                b1, b2 = check_bad_events_seq(seq_types)
                if e_equiv and not b1 and not b2:
                    escapes += 1
        assert escapes == 0, f"Escape outside (~E_equiv U B1 U B2) at (A={A}, B={B})"
        print(f"  (A={A:2d}, B={B}, C={C}, D={D}, t={t}): eq={eq_cnt}/{trials}, depth<=2={le2_cnt}/{trials}, escapes={escapes}: PASS")


# ============================================================================
# Suite 6: Strict AST Zero-Float Self-Audit
# ============================================================================

def suite6_ast_zero_float_audit():
    src_path = pathlib.Path(__file__)
    tree = ast.parse(src_path.read_text(), filename=str(src_path))
    float_lits = 0
    bad_calls = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            bad_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "cmath", "numpy", "scipy"):
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module in ("math", "cmath", "numpy", "scipy"):
                bad_imports += 1
    assert float_lits == 0 and bad_calls == 0 and bad_imports == 0
    print(f"Suite 6: AST Zero-Float Audit: float_lits={float_lits}, bad_calls={bad_calls}, bad_imports={bad_imports}: PASS")


def main():
    try:
        suite1_exact_parameter_inequalities()
        suite2_truth_tables_and_splits()
        suite3_exhaustive_depth_lower_bound()
        suite4_exact_probability_bounds()
        suite5_live_verbatim_crosscheck()
        suite6_ast_zero_float_audit()
        print("PASS")
    except Exception as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
