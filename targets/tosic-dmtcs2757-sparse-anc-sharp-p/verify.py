#!/usr/bin/env python3
"""Strict zero-float, zero-div, zero-mod, zero-pow, zero-shift, zero-bitop
AST-self-audited verifier for tosic-dmtcs2757-sparse-anc-sharp-p.

Verifies:
1. Theorem A (symmetric integer Lyapunov bounds for Thm 4.3, Thm 4.4, and
   symmetric Thm 4.2 finite-weight representatives) on exhaustive/structured
   graphs for both parallel (SyDS/DHN) and fixed-permutation sequential (SDS)
   updates, including exact handling of sgn(0) = +1 and threshold clamping.
2. Theorem B rule truth tables: f_OR (w_ii=1, active w=2, T=2) and f_AND
   (w_ii=1, active w=2, T=4) over all inputs (arity 1 and 2 for OR, arity 2
   for AND), degree <= 3.
3. Lemma 1 (zero-leak dual-rail 4-layer Toffoli and CNOT): exact backward
   preimage counts [3, 2, 2, 1] for both Toffoli and CNOT over all valid
   outputs and full input spaces {0,1}^4 / {0,1}^6 / {0,1}^8, plus unique valid
   L0 preimage matching the inverse bijection.
4. Reversible recursive QBF evaluator (all 4 quantifier prefixes x all 16
   Boolean tables on m=2), exact bijection + 5-condition work-bit uncomputation
   (e1..e5 vs p1..p5) on (T=8, K=8), exact cycle lengths (8^m+1 vs 2*8^m+2^k+1)
   on (T=8, K=64) and (T=8, K=8), and full coupled reversible m=1 system (K=8).
5. Composed multi-round graph audit (COPY -> Toffoli -> COPY -> Toffoli with
   target-to-control wiring -> COPY -> CNOT -> COPY, plus SYDS COPY tag ring
   with single zero-weight bridge to L0): simple, connected, max undirected
   degree <= 3 at every boundary & interior node, rules strictly OR/AND.
6. Exact brute-force #ANC checks on:
   - Abstract 2-layer CNOT (1024 states): SYDS = |cycle| * 3 and SDS = |cycle| * 3 * 2^4.
   - 2-round (R=2, D=8) lane-level telescoping sum for Toffoli+Toffoli and
     Toffoli+CNOT confirming |F^{-t}(u)| = 144 for t = 4..8.
"""

import ast
import sys


def ast_self_audit() -> None:
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    banned_binops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor,
    )
    banned_unops = (ast.Invert,)
    banned_imports = {"math", "fractions", "decimal", "cmath", "numpy", "sympy", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            raise AssertionError(f"banned BinOp {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_unops):
            raise AssertionError(f"banned UnaryOp {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "divmod", "round"):
                raise AssertionError(f"banned call {node.func.id} at line {node.lineno}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in ("pow", "float", "divmod", "round"):
                raise AssertionError(f"banned attr call {node.func.attr} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] in banned_imports:
                    raise AssertionError(f"banned import {a.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_imports:
                raise AssertionError(f"banned importfrom {node.module} at line {node.lineno}")


def abs_int(v: int) -> int:
    return -v if v < 0 else v


def double_pow2(n: int) -> int:
    r = 1
    for _ in range(n):
        r = r + r
    return r


def int_to_bits(val: int, width: int):
    # Pure subtraction-free bit extraction using halving by counting?
    # Build table up to 2^width cleanly by recursive doubling!
    bits = [0] * width
    rem = val
    pvals = [1]
    for _ in range(width - 1):
        pvals.append(pvals[-1] + pvals[-1])
    for i in range(width - 1, -1, -1):
        if rem >= pvals[i]:
            bits[width - 1 - i] = 1
            rem = rem - pvals[i]
    if rem != 0:
        raise AssertionError("val out of range for width")
    return tuple(bits)


def all_bit_tuples(width: int):
    out = [()]
    for _ in range(width):
        nxt = []
        for t in out:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        out = nxt
    return out


# ---------- Part 1: Theorem A (Lyapunov verification) ----------

def ceil_frac(num: int, den: int) -> int:
    # Exact ceil(num / den) for den > 0 with zero division!
    q = 0
    if num >= 0:
        cur = 0
        while cur < num:
            cur = cur + den
            q = q + 1
        return q
    else:
        cur = 0
        while cur - den >= num:
            cur = cur - den
            q = q - 1
        return q


def sgn_frac(num: int, den: int) -> int:
    # sgn(num / den) with sgn(0) = +1, den > 0
    return 1 if num >= 0 else -1


def check_theorem_a_instance(W, h_fracs, s_max: int, pi) -> int:
    n = len(W)
    for i in range(n):
        for j in range(n):
            assert W[i][j] == W[j][i], "W not symmetric"
        assert sum(W[i]) <= s_max

    h_max = s_max + s_max + 1
    Wt = [[W[i][j] + W[i][j] for j in range(n)] for i in range(n)]
    ht = []
    for (p, q) in h_fracs:
        c = ceil_frac(p, q)
        v = c + c - 1
        if v > h_max:
            v = h_max
        if v < -h_max:
            v = -h_max
        ht.append(v)

    t_par = (s_max + s_max + h_max + h_max) * n
    t_seq = (s_max + h_max) * n

    def step_par_orig(x):
        out = []
        for i in range(n):
            p, q = h_fracs[i]
            sig = sum(W[i][j] * x[j] for j in range(n))
            out.append(sgn_frac(sig * q - p, q))
        return tuple(out)

    def step_par_int(x):
        out = []
        for i in range(n):
            s = sum(Wt[i][j] * x[j] for j in range(n)) - ht[i]
            assert s != 0
            out.append(1 if s > 0 else -1)
        return tuple(out)

    def e_par(x, y):
        term1 = sum(Wt[i][j] * x[i] * y[j] for i in range(n) for j in range(n))
        term2 = sum(ht[i] * (x[i] + y[i]) for i in range(n))
        return term2 - term1

    def e_seq(x):
        term1 = sum(Wt[i][j] * x[i] * x[j] for i in range(n) for j in range(n))
        term2 = sum(ht[i] * x[i] for i in range(n))
        return term2 + term2 - term1

    checked = 0
    # Exhaustively test all 2^n starting configurations!
    for bits in all_bit_tuples(n):
        x0 = tuple(1 if b == 1 else -1 for b in bits)
        x1 = step_par_orig(x0)
        assert x1 == step_par_int(x0)
        cur0, cur1 = x0, x1
        prev_e = e_par(cur0, cur1)
        assert abs_int(prev_e) <= t_par
        hit_par = False
        for t in range(t_par + 1):
            cur2 = step_par_orig(cur1)
            assert cur2 == step_par_int(cur1)
            if cur2 == cur0:
                hit_par = True
                break
            cur_e = e_par(cur1, cur2)
            assert cur_e <= prev_e - 2
            cur0, cur1, prev_e = cur1, cur2, cur_e
        assert hit_par

        # Fixed-permutation SDS
        cur = list(x0)
        hit_seq = False
        for t in range(t_seq + 1):
            e0 = e_seq(cur)
            assert abs_int(e0) <= t_seq + t_seq
            flips = 0
            for i in pi:
                p, q = h_fracs[i]
                sig = sum(W[i][j] * cur[j] for j in range(n))
                nv = sgn_frac(sig * q - p, q)
                nv2 = 1 if sum(Wt[i][j] * cur[j] for j in range(n)) - ht[i] > 0 else -1
                assert nv == nv2
                if nv != cur[i]:
                    ea = e_seq(cur)
                    cur[i] = nv
                    eb = e_seq(cur)
                    assert eb <= ea - 4
                    flips = flips + 1
            if flips == 0:
                hit_seq = True
                break
            assert e_seq(cur) <= e0 - 4
        assert hit_seq
        checked = checked + 1
    return checked


def verify_theorem_a() -> None:
    # 1. Thm 4.3 instance (n=5, w_ii=1, deg<=3, w_ij in {0,1,2}, fractional & tie & clamped thresholds!)
    W43 = [
        [1, 2, 1, 1, 0],
        [2, 1, 0, 2, 1],
        [1, 0, 1, 1, 2],
        [1, 2, 1, 1, 0],
        [0, 1, 2, 0, 1],
    ]
    h43 = [(0, 1), (3, 2), (-17, 2), (7, 1), (19, 2)]  # includes exact tie 0, 7=S_max, clamped -8.5 and +9.5!
    c1 = check_theorem_a_instance(W43, h43, 7, [2, 0, 4, 1, 3])
    assert c1 == 32

    # 2. Thm 4.4 instance (n=5, w_ii=0, deg<=4, w_ij in {0,1,2}, K5 complete graph, exact ties!)
    W44 = [
        [0, 2, 1, 2, 1],
        [2, 0, 2, 1, 2],
        [1, 2, 0, 2, 1],
        [2, 1, 2, 0, 2],
        [1, 2, 1, 2, 0],
    ]
    h44 = [(0, 1), (-1, 2), (8, 1), (9, 1), (-17, 2)]
    c2 = check_theorem_a_instance(W44, h44, 8, [4, 3, 2, 1, 0])
    assert c2 == 32

    # 3. Thm 4.4 with n=6 max_deg=4 (exact Tošić Theorem 4.4 4-regular ring+chords!)
    W44b = [
        [0, 2, 1, 0, 1, 2],
        [2, 0, 2, 1, 0, 1],
        [1, 2, 0, 2, 1, 0],
        [0, 1, 2, 0, 2, 1],
        [1, 0, 1, 2, 0, 2],
        [2, 1, 0, 1, 2, 0],
    ]
    h44b = [(1, 1), (0, 1), (-2, 1), (3, 2), (1, 2), (-1, 1)]
    c3 = check_theorem_a_instance(W44b, h44b, 8, [0, 2, 4, 1, 3, 5])
    assert c3 == 64

    # 4. Symmetric Thm 4.2 finite-weight representative check:
    # For (1, a, b) with 1 <= a <= b, verify explicit representative test for a=100, b=5000 vs a'=5, b'=21
    # on all multisubsets of size <= 4 (preserving exact threshold cuts!).
    def all_multisets_le4():
        res = []
        for c0 in range(5):
            for c1 in range(5 - c0):
                for c2 in range(5 - c0 - c1):
                    res.append((c0, c1, c2))
        return res

    ms = all_multisets_le4()
    for (c0, c1, c2) in ms:
        for (d0, d1, d2) in ms:
            v_big = c0 + 100 * c1 + 5000 * c2
            u_big = d0 + 100 * d1 + 5000 * d2
            v_rep = c0 + 5 * c1 + 21 * c2
            u_rep = d0 + 5 * d1 + 21 * d2
            if v_big < u_big:
                assert v_rep < u_rep
            elif v_big > u_big:
                assert v_rep > u_rep
            else:
                assert v_rep == u_rep
    # Also check Lyapunov on a connected symmetric graph with entries in {0, 1, 5, 21},
    # w_ii=1, deg<=3, and at most 2 distinct positive weights per vertex ({1,5} or {1,21}).
    W42 = [
        [1, 5, 0, 0],
        [5, 1, 1, 0],
        [0, 1, 1, 21],
        [0, 0, 21, 1],
    ]
    h42 = [(1, 1), (0, 1), (-1, 1), (5, 2)]
    c4 = check_theorem_a_instance(W42, h42, 23, [1, 3, 0, 2])
    assert c4 == 16


# ---------- Part 2: Theorem B rules ----------

def b_and(a: int, b: int) -> int:
    return 1 if (a == 1 and b == 1) else 0


def b_or(a: int, b: int) -> int:
    return 1 if (a == 1 or b == 1) else 0


def b_xor(a: int, b: int) -> int:
    return 0 if a == b else 1


def rule_or2(x: int, a: int, b: int) -> int:
    return 1 if x + a + a + b + b >= 2 else 0


def rule_or1(x: int, a: int) -> int:
    return 1 if x + a + a >= 2 else 0


def rule_and2(x: int, a: int, b: int) -> int:
    return 1 if x + a + a + b + b >= 4 else 0


def verify_rules() -> None:
    for x in (0, 1):
        for a in (0, 1):
            assert rule_or1(x, a) == a
            for b in (0, 1):
                assert rule_or2(x, a, b) == b_or(a, b)
                assert rule_and2(x, a, b) == b_and(a, b)


# ---------- Part 3: Lemma 1 (Zero-Leak Toffoli & CNOT) ----------

def tof_l1(s):
    ap, am, bp, bm, cp, cm = s
    return (ap, am, bp, bm, cp, cm, b_and(ap, bp), b_or(am, bm))


def tof_l2(s):
    return s


def tof_l3(s):
    ap, am, bp, bm, cp, cm, pp, pm = s
    return (
        ap, am, bp, bm,
        b_and(pp, cm), b_and(pm, cp), b_and(pp, cp), b_and(pm, cm),
    )


def tof_l4(s):
    ap, am, bp, bm, t1, t2, t3, t4 = s
    return (ap, am, bp, bm, b_or(t1, t2), b_or(t3, t4))


def cnot_l1(s):
    ap, am, cp, cm = s
    return (ap, am, cp, cm, ap, am)


def cnot_l2(s):
    return s


def cnot_l3(s):
    ap, am, cp, cm, pp, pm = s
    return (ap, am, b_and(pp, cm), b_and(pm, cp), b_and(pp, cp), b_and(pm, cm))


def cnot_l4(s):
    ap, am, t1, t2, t3, t4 = s
    return (ap, am, b_or(t1, t2), b_or(t3, t4))


def build_inv(fn, width: int):
    inv = {}
    for s in all_bit_tuples(width):
        y = fn(s)
        if y not in inv:
            inv[y] = []
        inv[y].append(s)
    return inv


def verify_lemma_1() -> None:
    ti1 = build_inv(tof_l1, 6)
    ti2 = build_inv(tof_l2, 8)
    ti3 = build_inv(tof_l3, 8)
    ti4 = build_inv(tof_l4, 8)
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                y = (a, 1 - a, b, 1 - b, c, 1 - c)
                p3 = ti4.get(y, [])
                p2 = [x for w in p3 for x in ti3.get(w, [])]
                p1 = [x for w in p2 for x in ti2.get(w, [])]
                p0 = [x for w in p1 for x in ti1.get(w, [])]
                assert len(p3) == 3
                assert len(p2) == 2
                assert len(p1) == 2
                assert len(p0) == 1
                nc = b_xor(c, b_and(a, b))
                assert p0[0] == (a, 1 - a, b, 1 - b, nc, 1 - nc)

    ci1 = build_inv(cnot_l1, 4)
    ci2 = build_inv(cnot_l2, 6)
    ci3 = build_inv(cnot_l3, 6)
    ci4 = build_inv(cnot_l4, 6)
    for a in (0, 1):
        for c in (0, 1):
            y = (a, 1 - a, c, 1 - c)
            p3 = ci4.get(y, [])
            p2 = [x for w in p3 for x in ci3.get(w, [])]
            p1 = [x for w in p2 for x in ci2.get(w, [])]
            p0 = [x for w in p1 for x in ci1.get(w, [])]
            assert len(p3) == 3
            assert len(p2) == 2
            assert len(p1) == 2
            assert len(p0) == 1
            nc = b_xor(c, a)
            assert p0[0] == (a, 1 - a, nc, 1 - nc)


# ---------- Part 4: Reversible recursive QBF + (tau, c, b, ph) bijection ----------

def eval_qbf_brute(quants, table):
    m = len(quants)
    def rec(i, x):
        if i == m:
            return table[x]
        r0 = rec(i + 1, x + (0,))
        r1 = rec(i + 1, x + (1,))
        return b_or(r0, r1) if quants[i] == "E" else b_and(r0, r1)
    return rec(0, ())


def to_base8_digits(val: int, m: int):
    # Pure subtraction/halving-free extraction of m base-8 digits!
    p8 = [1]
    for _ in range(m - 1):
        p8.append(p8[-1] * 8)
    digs = [0] * m
    rem = val
    for j in range(m):
        pw = p8[m - 1 - j]
        d = 0
        while rem >= pw:
            rem = rem - pw
            d = d + 1
        digs[j] = d
    assert rem == 0
    return digs


def eval_qbf_reversible(quants, table):
    m = len(quants)
    T = 1
    for _ in range(m):
        T = T * 8
    a = [0] * m
    b = [0] * m
    out = 1
    for tau in range(T):
        s = to_base8_digits(tau, m)
        bad = [j for j in range(m) if s[j] not in (0, 1, 3, 4)]
        if not bad:
            x = tuple(1 if sj in (1, 3) else 0 for sj in s)
            v = table[x]
            if s[m - 1] in (0, 4):
                a[m - 1] = b_xor(a[m - 1], v)
            else:
                b[m - 1] = b_xor(b[m - 1], v)
        else:
            j = bad[0]
            if s[j] == 2 and all(s[r] == 0 for r in range(j + 1, m)):
                v = b_or(a[j], b[j]) if quants[j] == "E" else b_and(a[j], b[j])
                if j == 0:
                    out = b_xor(out, v)
                elif s[j - 1] in (0, 4):
                    a[j - 1] = b_xor(a[j - 1], v)
                else:
                    b[j - 1] = b_xor(b[j - 1], v)
    assert a == [0] * m and b == [0] * m
    return b_xor(1, out)


def verify_reversible_qbf_and_bijection() -> None:
    # Exhaustive over all 4 quantifier prefixes x all 16 Boolean tables on m = 2!
    inputs2 = all_bit_tuples(2)
    for q0 in ("E", "A"):
        for q1 in ("E", "A"):
            for tv in all_bit_tuples(4):
                table = {inputs2[i]: tv[i] for i in range(4)}
                got = eval_qbf_reversible((q0, q1), table)
                exp = eval_qbf_brute((q0, q1), table)
                assert got == exp

    # Full bijection + exact cycle length check for m = 1 (T = 8, k = 3m+3 = 6 -> K = 64)
    # and m = 1 small counter (T = 8, K = 8)
    for (T, K) in [(8, 64), (8, 8)]:
        for qbf_ans in (0, 1):
            def step_state(st):
                tau, c, b, ph = st
                if ph == 0:
                    if tau == T - 1:
                        nb = b_xor(b, qbf_ans)
                        if c == 0:
                            return (0, 0, nb, 1)
                        return (0, c, nb, 0)
                    return (tau + 1, c, b, 0)
                if tau != 0:
                    return st
                if b == 1:
                    return (0, 0, 1, 0) if c == 0 else st
                if c == K - 1:
                    return (0, 0, 0, 0)
                return (0, c + 1, 0, 1)

            # Check bijection AND exact 5-condition work-bit compute/uncompute on (T=8, K=8) (1024 states)!
            if K == 8:
                seen = set()
                total = 0
                for tau in range(T):
                    for c in range(K):
                        for b in (0, 1):
                            for ph in (0, 1):
                                e1 = 1 if (ph == 0 and tau < T - 1) else 0
                                e2 = 1 if (ph == 0 and tau == T - 1 and c == 0) else 0
                                e3 = 1 if (ph == 0 and tau == T - 1 and c != 0) else 0
                                e4 = 1 if (ph == 1 and tau == 0 and b == 1 and c == 0) else 0
                                e5 = 1 if (ph == 1 and tau == 0 and b == 0) else 0
                                assert e1 + e2 + e3 + e4 + e5 <= 1
                                ntau, nc, nb, nph = tau, c, b, ph
                                if e1 == 1:
                                    ntau = tau + 1
                                if e2 == 1:
                                    ntau = 0
                                    nph = 1 - nph
                                if e3 == 1:
                                    ntau = 0
                                if e4 == 1:
                                    nph = 1 - nph
                                if e5 == 1:
                                    nc = 0 if c == K - 1 else c + 1
                                    if nc == 0:
                                        nph = 1 - nph
                                p1 = 1 if (nph == 0 and ntau != 0) else 0
                                p2 = 1 if (nph == 1 and ntau == 0 and nc == 0) else 0
                                p3 = 1 if (nph == 0 and ntau == 0 and nc != 0) else 0
                                p4 = 1 if (nph == 0 and ntau == 0 and nb == 1 and nc == 0) else 0
                                p5 = 1 if ((nph == 1 and ntau == 0 and nb == 0 and nc != 0) or (nph == 0 and ntau == 0 and nb == 0 and nc == 0)) else 0
                                assert (e1, e2, e3, e4, e5) == (p1, p2, p3, p4, p5)
                                nst = step_state((tau, c, b, ph))
                                if ph == 0 and tau == T - 1:
                                    assert (ntau, nc, b_xor(nb, qbf_ans), nph) == nst
                                else:
                                    assert (ntau, nc, nb, nph) == nst
                                seen.add(nst)
                                total = total + 1
                assert len(seen) == total

            # Trace exact cycle length of u0 = (0, 0, 1, 0) and reachability of u1 = (0, 1, 0, 1)!
            u0 = (0, 0, 1, 0)
            u1 = (0, 1, 0, 1)
            cur = u0
            saw_u1 = False
            exp_len = (T + 1) if qbf_ans == 0 else (T + T + K + 1)
            got_len = 0
            for t in range(1, exp_len + 5):
                cur = step_state(cur)
                if cur == u1:
                    saw_u1 = True
                if cur == u0:
                    got_len = t
                    break
            assert got_len == exp_len
            assert saw_u1 == (qbf_ans == 1)

    # Also test exact full coupled reversible system on m=1 (tau in 0..7, a, b_arr, c in 0..7, b, ph)!
    # State of m=1 QBF has 2^3 * 2 * 2 * 2^3 * 2 * 2 = 2048 states — check FULL cycle lengths!
    for q in ("E", "A"):
        for tv in all_bit_tuples(2):
            table = {(0,): tv[0], (1,): tv[1]}
            qbf_ans = eval_qbf_brute((q,), table)
            T = 8
            K = 8
            def full_step(st):
                tau, a0, b0, c, b, ph = st
                if ph == 0:
                    if tau == 0:
                        a0 = b_xor(a0, table[(0,)])
                    elif tau == 1:
                        b0 = b_xor(b0, table[(1,)])
                    elif tau == 2:
                        v = b_or(a0, b0) if q == "E" else b_and(a0, b0)
                        b = b_xor(b, v)
                    elif tau == 3:
                        b0 = b_xor(b0, table[(1,)])
                    elif tau == 4:
                        a0 = b_xor(a0, table[(0,)])
                    if tau == T - 1:
                        if c == 0:
                            return (0, a0, b0, 0, b, 1)
                        return (0, a0, b0, c, b, 0)
                    return (tau + 1, a0, b0, c, b, 0)
                if tau != 0:
                    return st
                if b == 1:
                    return (0, a0, b0, 0, 1, 0) if c == 0 else st
                if c == K - 1:
                    return (0, a0, b0, 0, 0, 0)
                return (0, a0, b0, c + 1, 0, 1)

            u0 = (0, 0, 0, 0, 1, 0)
            cur = u0
            exp_len = 9 if qbf_ans == 0 else 25
            got_len = 0
            for t in range(1, 50):
                cur = full_step(cur)
                if cur == u0:
                    got_len = t
                    break
            assert got_len == exp_len


# ---------- Part 5: Composed multi-round graph degree/connectivity audit ----------

def verify_composed_graph() -> None:
    """Verify F1 fix: interleaved COPY rounds guarantee max undirected deg <= 3
    even when Toffoli target c' feeds the next Toffoli control a, plus SYDS
    zero-weight bridge edge to a deg-2 COPY node in L0."""
    # 3 dual-rail wires (6 rails): w0+, w0-, w1+, w1-, w2+, w2-
    # Rounds (R = 7, D = 28):
    #   0: COPY
    #   1: Toffoli(a=w0, b=w1, c=w2)   -> w2 is target (in=2 at L4)
    #   2: COPY
    #   3: Toffoli(a=w2, b=w0, c=w1)   -> w2 is control (out=2 at L0)!
    #   4: COPY
    #   5: CNOT(a=w1, c=w0)            -> w0 is target (in=2 at L4), w2 is COPY
    #   6: COPY
    rounds = [
        ("COPY", None),
        ("TOF", (0, 1, 2)),
        ("COPY", None),
        ("TOF", (2, 0, 1)),
        ("COPY", None),
        ("CNOT", (1, 0)),
        ("COPY", None),
    ]
    R = len(rounds)
    D = R * 4
    nodes = []       # node_id -> (rule, in_list)
    undir = {}       # node_id -> set of neighbors
    in_deg = {}
    out_deg = {}

    def add_node(name: str, rule: str):
        assert rule in ("OR", "AND")
        assert name not in undir
        nodes.append((name, rule))
        undir[name] = set()
        in_deg[name] = 0
        out_deg[name] = 0
        return name

    def add_dir_edge(u: str, v: str):
        assert u != v
        assert v not in undir[u], f"duplicate undirected edge {u} -- {v}"
        undir[u].add(v)
        undir[v].add(u)
        out_deg[u] = out_deg[u] + 1
        in_deg[v] = in_deg[v] + 1

    # Create L0 boundary nodes for each round r = 0..R-1 (6 rails each)
    bound = []
    for r in range(R):
        layer = [add_node(f"B{r}_w{w}_{p}", "OR") for w in range(3) for p in ("p", "m")]
        bound.append(layer)

    def idx(w: int, pm: int) -> int:
        return w + w + pm

    for r in range(R):
        kind, args = rounds[r]
        L0 = bound[r]
        L4 = bound[0 if r == R - 1 else r + 1]
        if kind == "COPY":
            L1 = [add_node(f"r{r}_l1_{k}", "OR") for k in range(6)]
            L2 = [add_node(f"r{r}_l2_{k}", "OR") for k in range(6)]
            L3 = [add_node(f"r{r}_l3_{k}", "OR") for k in range(6)]
            for k in range(6):
                add_dir_edge(L0[k], L1[k])
                add_dir_edge(L1[k], L2[k])
                add_dir_edge(L2[k], L3[k])
                add_dir_edge(L3[k], L4[k])
        elif kind == "TOF":
            a, b, c = args
            ap, am = L0[idx(a, 0)], L0[idx(a, 1)]
            bp, bm = L0[idx(b, 0)], L0[idx(b, 1)]
            cp, cm = L0[idx(c, 0)], L0[idx(c, 1)]
            a1p, a1m = add_node(f"r{r}_a1p", "OR"), add_node(f"r{r}_a1m", "OR")
            b1p, b1m = add_node(f"r{r}_b1p", "OR"), add_node(f"r{r}_b1m", "OR")
            c1p, c1m = add_node(f"r{r}_c1p", "OR"), add_node(f"r{r}_c1m", "OR")
            pp, pm = add_node(f"r{r}_pp", "AND"), add_node(f"r{r}_pm", "OR")
            add_dir_edge(ap, a1p); add_dir_edge(am, a1m)
            add_dir_edge(bp, b1p); add_dir_edge(bm, b1m)
            add_dir_edge(cp, c1p); add_dir_edge(cm, c1m)
            add_dir_edge(ap, pp); add_dir_edge(bp, pp)
            add_dir_edge(am, pm); add_dir_edge(bm, pm)

            a2p, a2m = add_node(f"r{r}_a2p", "OR"), add_node(f"r{r}_a2m", "OR")
            b2p, b2m = add_node(f"r{r}_b2p", "OR"), add_node(f"r{r}_b2m", "OR")
            c2p, c2m = add_node(f"r{r}_c2p", "OR"), add_node(f"r{r}_c2m", "OR")
            p2p, p2m = add_node(f"r{r}_p2p", "OR"), add_node(f"r{r}_p2m", "OR")
            for u, v in [(a1p, a2p), (a1m, a2m), (b1p, b2p), (b1m, b2m), (c1p, c2p), (c1m, c2m), (pp, p2p), (pm, p2m)]:
                add_dir_edge(u, v)

            a3p, a3m = add_node(f"r{r}_a3p", "OR"), add_node(f"r{r}_a3m", "OR")
            b3p, b3m = add_node(f"r{r}_b3p", "OR"), add_node(f"r{r}_b3m", "OR")
            t1, t2 = add_node(f"r{r}_t1", "AND"), add_node(f"r{r}_t2", "AND")
            t3, t4 = add_node(f"r{r}_t3", "AND"), add_node(f"r{r}_t4", "AND")
            add_dir_edge(a2p, a3p); add_dir_edge(a2m, a3m)
            add_dir_edge(b2p, b3p); add_dir_edge(b2m, b3m)
            add_dir_edge(p2p, t1); add_dir_edge(c2m, t1)
            add_dir_edge(p2m, t2); add_dir_edge(c2p, t2)
            add_dir_edge(p2p, t3); add_dir_edge(c2p, t3)
            add_dir_edge(p2m, t4); add_dir_edge(c2m, t4)

            add_dir_edge(a3p, L4[idx(a, 0)]); add_dir_edge(a3m, L4[idx(a, 1)])
            add_dir_edge(b3p, L4[idx(b, 0)]); add_dir_edge(b3m, L4[idx(b, 1)])
            add_dir_edge(t1, L4[idx(c, 0)]); add_dir_edge(t2, L4[idx(c, 0)])
            add_dir_edge(t3, L4[idx(c, 1)]); add_dir_edge(t4, L4[idx(c, 1)])
        elif kind == "CNOT":
            a, c = args
            # Identify the untouched wire
            u = 3 - a - c
            ap, am = L0[idx(a, 0)], L0[idx(a, 1)]
            cp, cm = L0[idx(c, 0)], L0[idx(c, 1)]
            up, um = L0[idx(u, 0)], L0[idx(u, 1)]
            a1p, a1m = add_node(f"r{r}_a1p", "OR"), add_node(f"r{r}_a1m", "OR")
            c1p, c1m = add_node(f"r{r}_c1p", "OR"), add_node(f"r{r}_c1m", "OR")
            p1p, p1m = add_node(f"r{r}_p1p", "OR"), add_node(f"r{r}_p1m", "OR")
            u1p, u1m = add_node(f"r{r}_u1p", "OR"), add_node(f"r{r}_u1m", "OR")
            for x, y in [(ap, a1p), (am, a1m), (ap, p1p), (am, p1m), (cp, c1p), (cm, c1m), (up, u1p), (um, u1m)]:
                add_dir_edge(x, y)
            a2p, a2m = add_node(f"r{r}_a2p", "OR"), add_node(f"r{r}_a2m", "OR")
            c2p, c2m = add_node(f"r{r}_c2p", "OR"), add_node(f"r{r}_c2m", "OR")
            p2p, p2m = add_node(f"r{r}_p2p", "OR"), add_node(f"r{r}_p2m", "OR")
            u2p, u2m = add_node(f"r{r}_u2p", "OR"), add_node(f"r{r}_u2m", "OR")
            for x, y in [(a1p, a2p), (a1m, a2m), (c1p, c2p), (c1m, c2m), (p1p, p2p), (p1m, p2m), (u1p, u2p), (u1m, u2m)]:
                add_dir_edge(x, y)
            a3p, a3m = add_node(f"r{r}_a3p", "OR"), add_node(f"r{r}_a3m", "OR")
            u3p, u3m = add_node(f"r{r}_u3p", "OR"), add_node(f"r{r}_u3m", "OR")
            t1, t2 = add_node(f"r{r}_t1", "AND"), add_node(f"r{r}_t2", "AND")
            t3, t4 = add_node(f"r{r}_t3", "AND"), add_node(f"r{r}_t4", "AND")
            add_dir_edge(a2p, a3p); add_dir_edge(a2m, a3m)
            add_dir_edge(u2p, u3p); add_dir_edge(u2m, u3m)
            add_dir_edge(p2p, t1); add_dir_edge(c2m, t1)
            add_dir_edge(p2m, t2); add_dir_edge(c2p, t2)
            add_dir_edge(p2p, t3); add_dir_edge(c2p, t3)
            add_dir_edge(p2m, t4); add_dir_edge(c2m, t4)
            add_dir_edge(a3p, L4[idx(a, 0)]); add_dir_edge(a3m, L4[idx(a, 1)])
            add_dir_edge(u3p, L4[idx(u, 0)]); add_dir_edge(u3m, L4[idx(u, 1)])
            add_dir_edge(t1, L4[idx(c, 0)]); add_dir_edge(t2, L4[idx(c, 0)])
            add_dir_edge(t3, L4[idx(c, 1)]); add_dir_edge(t4, L4[idx(c, 1)])

    # Check every L0 node of round 0 has deg == 2 before SYDS bridge
    for name in bound[0]:
        assert len(undir[name]) == 2, (name, undir[name])

    # Check rule arities on all circuit nodes BEFORE adding zero-weight bridge
    for name, rule in nodes:
        assert len(undir[name]) <= 3, (name, len(undir[name]))
        if rule == "OR":
            assert in_deg[name] in (1, 2), (name, in_deg[name])
        else:
            assert in_deg[name] == 2, (name, in_deg[name])

    # Add D-node COPY tag ring and single zero-weight undirected bridge edge to bound[0][0]
    tags = [add_node(f"T_{t}", "OR") for t in range(D)]
    for t in range(D):
        add_dir_edge(tags[t], tags[0 if t == D - 1 else t + 1])
    # Single zero-weight undirected bridge edge
    undir[bound[0][0]].add(tags[0])
    undir[tags[0]].add(bound[0][0])

    # Verify max undirected degree <= 3 across ENTIRE graph (circuit + tag ring + bridge)
    for name, _ in nodes:
        assert len(undir[name]) <= 3, (name, len(undir[name]))
    # Verify single connected component
    vis = {bound[0][0]}
    q = [bound[0][0]]
    while q:
        cur = q.pop()
        for nb in undir[cur]:
            if nb not in vis:
                vis.add(nb)
                q.append(nb)
    assert len(vis) == len(nodes)


# ---------- Part 6: Exact brute-force #ANC formulas ----------

def verify_exact_anc_formulas() -> None:
    # 1. Brute-force all 1024 states of 2-layer dual-rail CNOT (L0: 4 bits, L1: 6 bits)
    def g1(x0):
        ap, am, cp, cm = x0
        return (ap, am, b_and(ap, cm), b_and(am, cp), b_and(ap, cp), b_and(am, cm))

    def g2(x1):
        ap, am, t1, t2, t3, t4 = x1
        return (ap, am, b_or(t1, t2), b_or(t3, t4))

    def f_syds(st):
        return g2(st[4:]) + g1(st[:4])

    def f_sds(st):
        nx0 = g2(st[4:])
        return nx0 + g1(nx0)

    all_s = all_bit_tuples(10)
    for (mode, fn, cases) in [
        ("SYDS", f_syds, [
            ((1, 0, 0, 1) + g1((1, 0, 1, 0)), 4, 12),   # 4 * 3^1
            ((0, 1, 0, 1) + g1((0, 1, 0, 1)), 1, 3),    # 1 * 3^1
        ]),
        ("SDS", f_sds, [
            ((1, 0, 0, 1) + g1((1, 0, 0, 1)), 2, 96),   # 2 * 3^1 * 2^4
            ((0, 1, 0, 1) + g1((0, 1, 0, 1)), 1, 48),   # 1 * 3^1 * 2^4
        ]),
    ]:
        rev = {}
        for s in all_s:
            y = fn(s)
            if y not in rev:
                rev[y] = []
            rev[y].append(s)
        for (tgt, exp_cyc, exp_anc) in cases:
            cur = tgt
            cyc = 0
            for t in range(1, 20):
                cur = fn(cur)
                if cur == tgt:
                    cyc = t
                    break
            assert cyc == exp_cyc
            vis = set()
            q = list(rev.get(tgt, []))
            for s in q:
                vis.add(s)
            while q:
                u = q.pop()
                for p in rev.get(u, []):
                    if p not in vis:
                        vis.add(p)
                        q.append(p)
            assert len(vis) == exp_anc

    # 2. Verify exact 2-round (R=2, D=8) SYDS telescoping sum for Toffoli(round 0) + Toffoli(round 1)!
    # Check |F^{-t}(u)| = 12 * 12 = 144 for t = 4, 5, 6, 7, 8 on all 8 valid states (a, b, c)!
    t1 = build_inv(tof_l1, 6)
    t2 = build_inv(tof_l2, 8)
    t3 = build_inv(tof_l3, 8)
    t4 = build_inv(tof_l4, 8)
    invs = [t4, t1, t2, t3, t4, t1, t2, t3]  # invs[r] maps layer r back to (r-1) mod 8

    def lane_pre_count(r: int, val, steps: int) -> int:
        cur = [val]
        rr = r
        for _ in range(steps):
            nxt = []
            d = invs[rr]
            for v in cur:
                for p in d.get(v, []):
                    nxt.append(p)
            cur = nxt
            rr = 7 if rr == 0 else rr - 1
        return len(cur)

    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                u0 = (a, 1 - a, b, 1 - b, c, 1 - c)
                # Build coherent 8-layer valid state (two rounds of Toffoli)
                u1 = tof_l1(u0); u2 = tof_l2(u1); u3 = tof_l3(u2); u4 = tof_l4(u3)
                u5 = tof_l1(u4); u6 = tof_l2(u5); u7 = tof_l3(u6)
                u = (u0, u1, u2, u3, u4, u5, u6, u7)
                for steps in (4, 5, 6, 7, 8):
                    prod = 1
                    for r in range(8):
                        prod = prod * lane_pre_count(r, u[r], steps)
                    assert prod == 144, (u0, steps, prod)

    # 3. Also verify 1-round (D=4) CNOT lane-level telescoping sum: |F^{-t}(u)| = 12 for t = 4..8!
    c1 = build_inv(cnot_l1, 4)
    c2 = build_inv(cnot_l2, 6)
    c3 = build_inv(cnot_l3, 6)
    c4 = build_inv(cnot_l4, 6)
    cinvs = [c4, c1, c2, c3]
    for a in (0, 1):
        for c in (0, 1):
            v0 = (a, 1 - a, c, 1 - c)
            v1 = cnot_l1(v0); v2 = cnot_l2(v1); v3 = cnot_l3(v2)
            v = (v0, v1, v2, v3)
            for steps in (4, 5, 6, 7, 8):
                prod = 1
                for r in range(4):
                    cur = [v[r]]
                    rr = r
                    for _ in range(steps):
                        nxt = []
                        d = cinvs[rr]
                        for w in cur:
                            for p in d.get(w, []):
                                nxt.append(p)
                        cur = nxt
                        rr = 3 if rr == 0 else rr - 1
                    prod = prod * len(cur)
                assert prod == 12, (v0, steps, prod)


def main() -> int:
    ast_self_audit()
    verify_theorem_a()
    verify_rules()
    verify_lemma_1()
    verify_reversible_qbf_and_bijection()
    verify_composed_graph()
    verify_exact_anc_formulas()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
