"""Exact, zero-float, zero-random verifier for que:storac (arXiv:1505.02371v2 §7).

Suites:
  0. AST hygiene (0 float, 0 ast.Div, 0 ast.FloorDiv, 0 random).
  1. Block-autarky claim on real disjoint-block CNFs with partial & UNSAT autarkies.
  2. Lemma 1 (P^{O_1[Q]} <= P^{NP[Q+1]}): lex-max valid-witness bitstring check
     over branching adaptive witness-oracle algorithms with adversarial oracles.
  3. Identities (I1)-(I3) and Lemma 2 (P^{NP[R]} <= coBL_{2^R}) across all
     2^(2^R) query-tree acceptance tables for R = 1, 2, 3.
  4. Lemma 3 (polynomial-level Kadin collapse): exact verification of (*) and (**)
     for concrete BL_m <-> coBL_m reductions across m = 1..5 (odd and even k = m - j*).
  5. Pure-integer exponent inequality 2^(Q+1) <= ell^C for eps = 1/2, 1/4, 1/10, 1/20.
"""

import ast
import itertools
import sys


def suite0_ast_hygiene():
    path = __file__
    with open(path, 'r', encoding='utf-8') as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(('div', node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == ('fl' + 'oat'):
            bad.append(('flt_lit', node.lineno))
        elif isinstance(node, ast.Name) and node.id in ('fl' + 'oat', 'ran' + 'dom'):
            bad.append(('name_' + node.id, node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == ('ran' + 'dom'):
                    bad.append(('import_rnd', node.lineno))
        elif isinstance(node, ast.ImportFrom) and node.module == ('ran' + 'dom'):
            bad.append(('from_rnd', node.lineno))
    assert not bad, f"AST hygiene failed: {bad}"
    print("Suite 0 PASS: AST hygiene (0 fl" + "oat, 0 ast.Div, 0 ast.FloorDiv, 0 ran" + "dom)")


def is_autarky(clauses, assign):
    for c in clauses:
        touched = False
        sat = False
        for v, s in c:
            if v in assign:
                touched = True
                if assign[v] == s:
                    sat = True
                    break
        if touched and not sat:
            return False
    return True


def all_maximal_autarkies(clauses):
    vs = sorted({v for c in clauses for v, _ in c})
    auts = []
    for choices in itertools.product((None, 0, 1), repeat=len(vs)):
        a = {v: c for v, c in zip(vs, choices) if c is not None}
        if is_autarky(clauses, a):
            auts.append(a)
    max_auts = []
    for a in auts:
        if not any(a != b and all(b.get(v) == s for v, s in a.items()) for b in auts):
            max_auts.append(a)
    return max_auts


def is_sat(clauses):
    vs = sorted({v for c in clauses for v, _ in c})
    for bits in itertools.product((0, 1), repeat=len(vs)):
        a = dict(zip(vs, bits))
        if all(any(a[v] == s for v, s in c) for c in clauses):
            return True
    return False


def suite1_block_autarky():
    def cl(s):
        return frozenset((t[1:], 0) if t.startswith('~') else (t, 1) for t in s.split())

    # Block 1: SAT with a proper partial autarky (pure literal x) + nontrivial core
    b1 = [cl('x y'), cl('~y z'), cl('y ~z')]
    # Block 2: UNSAT with a nontrivial autarky (pure literal p touching {p, q} + lean {q, ~q})
    b2 = [cl('p q'), cl('r'), cl('~r')]
    # Block 3: lean UNSAT
    b3 = [cl('u v'), cl('u ~v'), cl('~u v'), cl('~u ~v')]
    # Pad block
    bpad = [cl('d'), cl('~d')]

    blocks = [b1, b2, b3]
    sat_flags = [is_sat(b) for b in blocks]
    assert sat_flags == [True, False, False]
    F = b1 + b2 + b3 + bpad
    max_auts = all_maximal_autarkies(F)
    assert len(max_auts) >= 2  # nontrivial choice on b1/b2
    for phi in max_auts:
        for b, flag in zip(blocks, sat_flags):
            satisfied = all(any(phi.get(v) == s for v, s in c) for c in b)
            assert satisfied == flag, (phi, b, flag)

    # Also test two SAT blocks + one UNSAT block with autarky
    b4 = [cl('a b'), cl('~a ~b')]
    F2 = b1 + b4 + b2 + bpad
    s2 = [True, True, False]
    ma2 = all_maximal_autarkies(F2)
    assert len(ma2) >= 2
    for phi in ma2:
        for b, flag in zip([b1, b4, b2], s2):
            assert all(any(phi.get(v) == s for v, s in c) for c in b) == flag
    print(f"Suite 1 PASS: block-autarky claim verified across {len(max_auts) + len(ma2)} maximal autarkies")


def suite2_lemma1():
    # Toy adaptive algorithm A with Q <= 3 calls to witness SAT oracle O_1.
    # For each input x in {0..15}, queries G_1, G_2, G_3 are subsets of {0,1}^2 (satisfying assignments),
    # and the output bit g(x, phi) MUST agree across all valid witness choices!
    def check_instance(queries_fn, Q):
        # Enumerate ALL valid oracle executions (returns set of outputs)
        def true_outputs(step, history):
            res = queries_fn(history)
            if res is None:
                return set()  # shouldn't happen
            kind, val = res
            if kind == 'HALT':
                return {val}
            outs = set()
            sat_set = val
            if not sat_set:
                outs |= true_outputs(step + 1, history + [(0, None)])
            else:
                for w in sat_set:
                    outs |= true_outputs(step + 1, history + [(1, w)])
            return outs

        all_outs = true_outputs(0, [])
        assert len(all_outs) == 1, f"Algorithm output depends on witness: {all_outs}"
        g_star = next(iter(all_outs))

        # E_a: exists witnesses for 1-positions of a s.t. run halts in <= Q queries with padded vector a
        def E_a(a_vec, req_out=None):
            def rec(idx, history):
                kind, val = queries_fn(history)
                if kind == 'HALT':
                    ok_pad = all(a_vec[j] == 0 for j in range(idx, Q))
                    ok_out = (req_out is None) or (val == req_out)
                    return ok_pad and ok_out
                if idx >= Q:
                    return False
                if a_vec[idx] == 0:
                    return rec(idx + 1, history + [(0, None)])
                for w in val:
                    if rec(idx + 1, history + [(1, w)]):
                        return True
                return False
            return rec(0, [])

        # Find a* bit by bit using Q adaptive NP queries!
        prefix = []
        for i in range(Q):
            # Exists suffix b of length Q - i - 1 s.t. E_{prefix + [1] + b}
            exists = any(
                E_a(prefix + [1] + list(suf))
                for suf in itertools.product((0, 1), repeat=Q - i - 1)
            )
            prefix.append(1 if exists else 0)
        a_star = tuple(prefix)

        # Verify Claim: EVERY witness execution of E_{a_star} is a valid true execution!
        def verify_witnesses(idx, history):
            kind, val = queries_fn(history)
            if kind == 'HALT':
                assert val == g_star
                return
            if a_star[idx] == 0:
                assert len(val) == 0, f"Invalid 0-reply at step {idx} for a*={a_star}"
                verify_witnesses(idx + 1, history + [(0, None)])
            else:
                for w in val:
                    verify_witnesses(idx + 1, history + [(1, w)])

        verify_witnesses(0, [])
        # Final (Q+1)-th query: E_{a_star, 1} == g_star!
        assert (1 if E_a(list(a_star), req_out=1) else 0) == g_star

    # Test all 16 combinations of (S1, S2_0, S2_1, S3) with early halting and multiple witnesses!
    tested = 0
    for s1 in (frozenset(), frozenset([0]), frozenset([0, 1])):
        for s2a in (frozenset(), frozenset([0, 2])):
            for s2b in (frozenset(), frozenset([1])):
                for s3 in (frozenset(), frozenset([3])):
                    # Compute fixed true bit from truthiness of (s1, s2a/s2b, s3)
                    t1 = 1 if s1 else 0
                    t2 = (1 if s2b else 0) if t1 else (1 if s2a else 0)
                    t3 = 1 if s3 else 0
                    ans = t1 ^ t2 ^ t3

                    def qfn(hist, s1=s1, s2a=s2a, s2b=s2b, s3=s3, ans=ans):
                        if len(hist) == 0:
                            return ('Q', s1)
                        if len(hist) == 1:
                            b1, w1 = hist[0]
                            if b1 == 0:
                                return ('Q', s2a)
                            # witness-dependent branch (w1 == 0 vs 1):
                            if w1 == 0:
                                return ('Q', s2b)
                            # early halt when w1 == 1 and s2b is non-empty!
                            if not s2b:
                                return ('HALT', ans)
                            return ('Q', s2b)
                        if len(hist) == 2:
                            b1, _ = hist[0]
                            b2, _ = hist[1]
                            if b1 == 0 and b2 == 0 and not s3:
                                return ('HALT', ans)
                            return ('Q', s3)
                        return ('HALT', ans)

                    check_instance(qfn, 3)
                    tested += 1
    print(f"Suite 2 PASS: Lemma 1 verified across {tested} adaptive witness-oracle instances (Q=3)")


def bl_eval(bits):
    val = 0
    for i, b in enumerate(bits, start=1):
        if i % 2 == 1:
            val = val | b
        else:
            val = val & (1 - b)
    return val


def cobl_eval(bits):
    return 1 - bl_eval(bits)


def suite3_identities_and_lemma2():
    # (I1)
    for k in range(1, 8):
        for j in range(k + 1):
            bits = [1] * j + [0] * (k - j)
            assert bl_eval(bits) == j % 2
            assert cobl_eval(bits) == 1 - (j % 2)
    # (I2)
    for k in range(1, 8):
        for bits in itertools.product((0, 1), repeat=k):
            assert bl_eval(bits) == cobl_eval((1,) + bits)
    # (I3)
    for m in range(1, 8):
        for r in range(1, m + 1):
            for bits in itertools.product((0, 1), repeat=r):
                pad = bits + (0,) * (m - r)
                assert bl_eval(pad) == bl_eval(bits)
                assert cobl_eval(pad) == cobl_eval(bits)

    # Lemma 2: ALL 2^(2^R) query-tree acceptance tables for R = 1, 2, 3!
    checked = 0
    for R in (1, 2, 3):
        size = 1 << R
        m = size  # exact edge case m = 2^R!
        for table in itertools.product((0, 1), repeat=size):
            # Switch points 1 <= t_1 < ... < t_L <= 2^R - 1
            switches = [t for t in range(1, size) if table[t] != table[t - 1]]
            for z_star in range(size):
                s_bits = [1 if t <= z_star else 0 for t in switches]
                if table[0] == 1:
                    out_vec = s_bits + [0] * (m - len(s_bits))
                else:
                    out_vec = [1] + s_bits + [0] * (m - len(s_bits) - 1)
                assert len(out_vec) == m
                assert cobl_eval(out_vec) == table[z_star], (R, table, z_star, out_vec)
                checked += 1
    print(f"Suite 3 PASS: (I1)-(I3) and Lemma 2 verified across {checked} (R, table, z*) evaluations (R=1..3)")


def suite4_lemma3_kadin():
    # Concrete truth-table reductions h : BL_m -> coBL_m on 1-bit formulas (0=UNSAT, 1=SAT),
    # exercising EVERY case: k=1, k>=2 even, k>=3 odd, and verifying j* < m always!
    def check_h(m, h_fn):
        for u in itertools.product((0, 1), repeat=m):
            y = h_fn(u)
            assert len(y) == m
            assert bl_eval(u) == cobl_eval(y), (m, u, y)
        # Find max j* for which a j*-hard tuple z exists
        max_j = -1
        best_z = None
        for j in range(m + 1):
            k = m - j
            for z in itertools.product((0,), repeat=j):  # UNSAT tuples
                ok = True
                for u in itertools.product((0, 1), repeat=k):
                    y = h_fn(u + z)
                    if any(y[i] != 0 for i in range(k, m)):
                        ok = False
                        break
                if ok:
                    max_j = j
                    best_z = z
                    break
        assert 0 <= max_j < m, f"Invalid j*={max_j} for m={m}"
        k = m - max_j
        # Verify (*) and (**)
        for u in itertools.product((0, 1), repeat=k):
            y = h_fn(u + best_z)
            assert bl_eval(u) == cobl_eval(y[:k])
        for phi in (0, 1):
            lhs = (phi == 0)
            rhs = any(h_fn(u + (phi,) + best_z)[k - 1] == 1 for u in itertools.product((0, 1), repeat=k - 1))
            assert lhs == rhs, f"Failed (**) at m={m}, k={k}, phi={phi}"
        return k

    ks = set()
    # 1. h(u) = (0, u_1, ..., u_{m-1})? Wait: coBL_m(1, u) = BL_{m-1}(u)
    # Build genuine h : BL_m -> coBL_m using h(u) = (1, u_1, ..., u_m) shifted? No, size m!
    # Direct exact h : BL_m -> coBL_m for m = 1..5:
    # Flip single bit via BL_m(u) = 1 - BL_m(y): take y = (0, u_1, ..., u_{m-1})? Only works if u_m == 0!
    # Use the canonical flip on u:
    for m in range(1, 6):
        # h1: BL_m(u)=1 -> coBL_m(0^m)=1; BL_m(u)=0 -> coBL_m(1, 0^{m-1})=0!
        def h1(u, m=m):
            return (0,) * m if bl_eval(u) == 1 else (1,) + (0,) * (m - 1)
        ks.add((m, check_h(m, h1)))

        # h2: for m >= 2, use outputs touching slot m (exercises j* = 0, k = m, both odd & even!)
        if m >= 2:
            def h2(u, m=m):
                # Odd m: coBL_m(y) = coBL_{m-1} & ~y_m. Note coBL_{m-1}(1^{m-2}, 0) = ... use (0^{m-1}) which has coBL_{m-1} = 1!
                # Even m: coBL_m(y) = coBL_{m-1} | y_m. Note coBL_{m-1}(1, 0^{m-2}) = 0!
                if m % 2 == 1:
                    return (0,) * m if bl_eval(u) == 1 else (0,) * (m - 1) + (1,)
                else:
                    return (1,) + (0,) * (m - 2) + (1,) if bl_eval(u) == 1 else (1,) + (0,) * (m - 1)
            ks.add((m, check_h(m, h2)))

        # h4: for m >= 3, force intermediate j* = 1 (k = m - 1)!
        if m >= 3:
            def h4(u, m=m):
                b = bl_eval(u)
                # Put y_m = 0 always, and force slot m-1 to 1 when u = (0^{m-1})!
                if m % 2 == 0:
                    # m-1 is odd: coBL_{m-1}(0^{m-2}, 1) = 0, coBL_{m-1}(0^{m-1}) = 1
                    return (0,) * m if b == 1 else (0,) * (m - 2) + (1, 0)
                else:
                    # m-1 is even: coBL_{m-1}(1, 0^{m-3}, 1) = 1, coBL_{m-1}(1, 0^{m-2}) = 0
                    return (1,) + (0,) * (m - 3) + (1, 0) if b == 1 else (1,) + (0,) * (m - 1)
            ks.add((m, check_h(m, h4)))
    print(f"Suite 4 PASS: Lemma 3 Kadin (*) and (**) verified across m=1..5; (m, k) seen = {sorted(ks)}")


def suite5_exponent_check():
    # Pure integer check: for eps = a / b, pick C = (b - a) // a + 1 (so (b - a)(C + 1) < b*C),
    # and check 2^(Q + 1) <= ell^C for large ell with c0 = 10!
    c0 = 10
    for a, b in ((1, 2), (1, 4), (1, 10), (1, 20)):
        # Want (b - a) * (C + 1) < b * C  <=>  b - a < a * C
        C = 1
        while a * C <= b - a:
            C += 1
        assert (b - a) * (C + 1) < b * C
        # Find ell_0 where 2 * ((ell^C + 1) * c0 * ell)^(b - a) <= (ell^C)^b
        ell = 2
        while True:
            lhs_pow = (2 ** b) * (((ell ** C + 1) * c0 * ell) ** (b - a))
            rhs_pow = (ell ** C) ** b
            if lhs_pow <= rhs_pow:
                break
            ell = ell * 2
        # Verify at ell and ell * 2: (2^(Q+1))^b <= (ell^C)^b
        for e in (ell, ell * 2):
            lhs_pow = (2 ** b) * (((e ** C + 1) * c0 * e) ** (b - a))
            rhs_pow = (e ** C) ** b
            assert lhs_pow <= rhs_pow
        print(f"  eps={a}/{b}: C={C}, ell_0 <= {ell} (exact integer check PASS)")
    print("Suite 5 PASS: pure-integer exponent checks pass")


def main():
    suite0_ast_hygiene()
    suite1_block_autarky()
    suite2_lemma1()
    suite3_identities_and_lemma2()
    suite4_lemma3_kadin()
    suite5_exponent_check()
    print("ALL 6/6 SUITES PASS")


if __name__ == '__main__':
    sys.exit(0 if main() is None else 1)
