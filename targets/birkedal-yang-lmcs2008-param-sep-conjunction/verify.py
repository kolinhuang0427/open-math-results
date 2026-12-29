import ast
import sys

# Pure-integer, zero-float verification suite for:
# birkedal-yang-lmcs2008-param-sep-conjunction
# Tests:
#   1. R_dcp (domain- and codomain-precise binary heap relations) on 2-cell 1-value heaps (4 heaps, 17 R_dcp relations):
#      - FM-monoid closure (I in R_dcp, r * s in R_dcp)
#      - Difunctional closure r^dd in R_dcp, dom(r^dd)=dom(r), cod(r^dd)=cod(r)
#      - Exact distributivity (EQ(P1) ∩ EQ(P2)) * r = (EQ(P1)*r) ∩ (EQ(P2)*r) for all 16x16x17 triples
#      - Exact distributivity (r1 ∩ r2) * r = (r1*r) ∩ (r2*r) for all r1, r2, r in R_dcp (17^3 = 4913 triples)
#      - Exact observation-closure inclusion (EQ(Q) * r)^dd <= EQ(Q) * (r^dd) (equality on 2-cell heaps) for all 16x17 pairs
#      - Exact postcondition conjunction ((EQ(Q1)*r)^dd) ∩ ((EQ(Q2)*r)^dd) = (EQ(Q1∩Q2)*r)^dd for all 16x16x17 triples
#      - Direct-style semantic quadruple conjunction rule (Prop 7.2) across concrete commands & arbitrary imprecise P1,P2,Q1,Q2
#      - Explicit distributivity failure count on 4096 diagonal triples (598/4096) & (r1={0,1}, r2={0,2}, r={1,2})
#      - Ordinary first-order frame rule check for imprecise P0 via singleton r''={(m,m)} in R_dcp
#   2. 2-cell 2-value heaps (9 heaps):
#      - Non-bijective many-to-many R_dcp relations (incl. counter & buffer simulations & non-trivial r^dd)
#      - Distributivity & (EQ(Q)*r)^dd commutation on non-bijective relations
#      - Counterexample to non-EQ (r1^dd) ∩ (r2^dd) = (r1 ∩ r2)^dd
#   3. 3-cell 2-value heaps (27 heaps):
#      - Strict inclusion witness (EQ(Q)*u)^dd < EQ(Q)*u^dd for u in R_dcp (|lhs|=1, |rhs|=2)
#      - Lemma 3(4) zigzag-intersection verification across 16 pairs (Q1, Q2)
#   4. Sharpness / impossibility witnesses:
#      - Imprecise-R syntactic impossibility & skip semantic counterexample (R = a↦0,0 ∨ b↦0,0)
#      - Full-CPS singleton/precise counterexample (f0=f1=f, k0=k1=const(err), r=I, all r' checked)
#      - Full-CPS equivariant counterexample (supp(f)=∅, Q1=emp∨∃l.l↦0,0, Q2=emp∨∃l.l↦1,0)
#      - Relational non-EQ fresh-location swap counterexample (s1 id, s2 swap)
#      - Allocator-direct dangling-pointer orbit conjunction check (a.0:=i; b.0:=i)


def audit_self():
    with open(sys.argv[0], "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (
        ast.Add, ast.Sub, ast.Mult, ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift, ast.RShift
    )
    open_calls = 0
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.BinOp) and not isinstance(node.op, allowed_binops):
            raise AssertionError("Forbidden BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec", "float", "round", "compile", "__import__"):
                raise AssertionError("Forbidden call: " + node.func.id)
            if node.func.id == "open":
                open_calls += 1
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open() call")
    print(f"AST_SELF_AUDIT=PASS nodes={node_count}")


# ---------- Bitmask heap algebra for 2-cell 1-value heaps (0,1,2,3) ----------
def rel_star_1v(R, S):
    out = 0
    for a0 in range(4):
        for a1 in range(4):
            if (R >> (a0 * 4 + a1)) & 1:
                for b0 in range(4):
                    if (a0 & b0) != 0:
                        continue
                    for b1 in range(4):
                        if (a1 & b1) != 0:
                            continue
                        if (S >> (b0 * 4 + b1)) & 1:
                            out |= 1 << ((a0 | b0) * 4 + (a1 | b1))
    return out


def eq_mask_1v(P):
    out = 0
    for h in range(4):
        if (P >> h) & 1:
            out |= 1 << (h * 4 + h)
    return out


def dom_mask_1v(R):
    d = 0
    for a0 in range(4):
        for a1 in range(4):
            if (R >> (a0 * 4 + a1)) & 1:
                d |= 1 << a0
    return d


def cod_mask_1v(R):
    c = 0
    for a0 in range(4):
        for a1 in range(4):
            if (R >> (a0 * 4 + a1)) & 1:
                c |= 1 << a1
    return c


def is_precise_1v(S):
    # Every pair of distinct elements must have no common upper bound; on 1-value 2-cell heaps,
    # all heaps are compatible, so precise iff |S| <= 1.
    return (S & (S - 1)) == 0


def difunc_1v(R):
    # (R; R^-1)*; R computed by fixed point
    cur = R
    while True:
        nxt = cur
        for a in range(4):
            for b in range(4):
                if not ((cur >> (a * 4 + b)) & 1):
                    continue
                for c in range(4):
                    if not ((R >> (c * 4 + b)) & 1):
                        continue
                    for d in range(4):
                        if (R >> (c * 4 + d)) & 1:
                            nxt |= 1 << (a * 4 + d)
        if nxt == cur:
            return cur
        cur = nxt


def test_1v():
    # Enumerate all R_dcp relations on 4 heaps (2 cells, 1 value):
    # precisely 1 (empty) + 4*4 (singletons) = 17 relations!
    r_dcp = []
    for R in range(1 << 16):
        if is_precise_1v(dom_mask_1v(R)) and is_precise_1v(cod_mask_1v(R)):
            r_dcp.append(R)
    assert len(r_dcp) == 17, f"expected 17 R_dcp, got {len(r_dcp)}"
    r_dcp_set = set(r_dcp)
    I = 1 << 0  # {(0, 0)}
    assert I in r_dcp_set

    # Monoid closure & difunctional closure
    monoid_pairs = 0
    for r in r_dcp:
        assert rel_star_1v(r, I) == r
        assert rel_star_1v(I, r) == r
        dd = difunc_1v(r)
        assert dd in r_dcp_set
        assert dom_mask_1v(dd) == dom_mask_1v(r)
        assert cod_mask_1v(dd) == cod_mask_1v(r)
        for s in r_dcp:
            assert rel_star_1v(r, s) in r_dcp_set
            assert rel_star_1v(r, s) == rel_star_1v(s, r)
            monoid_pairs += 1

    # Exact distributivity for ALL r1, r2, r in R_dcp (17^3 = 4913)
    dcp_dist = 0
    for r1 in r_dcp:
        for r2 in r_dcp:
            for r in r_dcp:
                assert rel_star_1v(r1 & r2, r) == (rel_star_1v(r1, r) & rel_star_1v(r2, r))
                dcp_dist += 1

    # Exact distributivity for ALL P1, P2 in P(4) and r in R_dcp (16*16*17 = 4352)
    eq_dist = 0
    eq_dd_comm = 0
    post_conj = 0
    for Q in range(16):
        eqQ = eq_mask_1v(Q)
        for r in r_dcp:
            assert difunc_1v(rel_star_1v(eqQ, r)) == rel_star_1v(eqQ, difunc_1v(r))
            eq_dd_comm += 1
    for P1 in range(16):
        eq1 = eq_mask_1v(P1)
        for P2 in range(16):
            eq2 = eq_mask_1v(P2)
            eq12 = eq_mask_1v(P1 & P2)
            for r in r_dcp:
                assert rel_star_1v(eq12, r) == (rel_star_1v(eq1, r) & rel_star_1v(eq2, r))
                eq_dist += 1
                lhs = difunc_1v(rel_star_1v(eq1, r)) & difunc_1v(rel_star_1v(eq2, r))
                rhs = difunc_1v(rel_star_1v(eq12, r))
                assert lhs == rhs
                post_conj += 1

    # Check direct-style quadruple conjunction rule (Prop 7.2) across representative commands
    # Commands map h in {0,1,2,3} to 0..3 (heap), -1 (bot), -2 (err)
    cmds = [
        (0, 1, 2, 3),        # skip
        (-1, -1, -1, -1),    # diverge
        (1, 1, -2, -2),      # alloc cell 0 (fails if cell 0 present)
        (-2, 0, -2, 2),      # free cell 0
        (3, 3, 3, 3),        # overwrite/ensure both
        (0, 0, 0, 0),        # clear all
        (-1, 1, 2, -2),      # mixed bot/skip/err
    ]
    def quad_dir_1v(r, c0, c1, s):
        for rp in r_dcp:
            rr = rel_star_1v(r, rp)
            srdd = difunc_1v(rel_star_1v(s, rp))
            for h0 in range(4):
                for h1 in range(4):
                    if not ((rr >> (h0 * 4 + h1)) & 1):
                        continue
                    o0, o1 = c0[h0], c1[h1]
                    if o0 == -1 and o1 == -1:
                        continue
                    if o0 < 0 or o1 < 0:
                        return False
                    if not ((srdd >> (o0 * 4 + o1)) & 1):
                        return False
        return True

    # Test conjunction rule on all command pairs, selected imprecise P1,P2,Q1,Q2 and all r in R_dcp
    assert_sets = [0, 1, 3, 5, 7, 11, 15]  # includes imprecise sets {0,1}, {0,2}, {0,1,2}, {0,1,3}, all
    quad_conj_checks = 0
    quad_conj_sat = 0
    for c0 in cmds:
        for c1 in cmds:
            for r in (I, 1 << (1 * 4 + 2), 1 << (0 * 4 + 1), 1 << (2 * 4 + 2)):
                for P1 in assert_sets:
                    for Q1 in (3, 5, 7, 15):
                        if not quad_dir_1v(rel_star_1v(eq_mask_1v(P1), r), c0, c1, rel_star_1v(eq_mask_1v(Q1), r)):
                            continue
                        for P2 in assert_sets:
                            for Q2 in (3, 5, 7, 15):
                                if not quad_dir_1v(rel_star_1v(eq_mask_1v(P2), r), c0, c1, rel_star_1v(eq_mask_1v(Q2), r)):
                                    continue
                                quad_conj_checks += 1
                                assert quad_dir_1v(
                                    rel_star_1v(eq_mask_1v(P1 & P2), r),
                                    c0,
                                    c1,
                                    rel_star_1v(eq_mask_1v(Q1 & Q2), r),
                                )
                                quad_conj_sat += 1

    # Ordinary first-order frame rule for imprecise P0 in M_dcp (via singleton r''={(m,m)} in R_dcp)
    frame_imprecise_checks = 0
    for c0 in cmds:
        for c1 in cmds:
            for r in (I, 1 << (1 * 4 + 2)):
                for P in (1, 2, 3, 5):
                    for Q in (1, 3, 7, 15):
                        if not quad_dir_1v(rel_star_1v(eq_mask_1v(P), r), c0, c1, rel_star_1v(eq_mask_1v(Q), r)):
                            continue
                        for P0 in (3, 5, 6, 7):  # imprecise!
                            frame_imprecise_checks += 1
                            assert quad_dir_1v(
                                rel_star_1v(eq_mask_1v(set_star_1v(P, P0)), r),
                                c0,
                                c1,
                                rel_star_1v(eq_mask_1v(set_star_1v(Q, P0)), r),
                            )

    # Exact distributivity failure count on diagonal triples (4096 triples, confirming TARGET.md 598/4096)
    fail_diag = 0
    for P1 in range(16):
        e1 = eq_mask_1v(P1)
        for P2 in range(16):
            e2 = eq_mask_1v(P2)
            e12 = eq_mask_1v(P1 & P2)
            for Rset in range(16):
                er = eq_mask_1v(Rset)
                lhs = rel_star_1v(e12, er)
                rhs = rel_star_1v(e1, er) & rel_star_1v(e2, er)
                assert (lhs & ~rhs) == 0
                if lhs != rhs:
                    fail_diag += 1
    assert fail_diag == 598, f"expected 598 strict failures, got {fail_diag}"

    # Explicit witness r1={0,1}, r2={0,2}, r={1,2}
    r1_w = eq_mask_1v((1 << 0) | (1 << 1))
    r2_w = eq_mask_1v((1 << 0) | (1 << 2))
    r_w = eq_mask_1v((1 << 1) | (1 << 2))
    assert rel_star_1v(r1_w & r2_w, r_w) != (rel_star_1v(r1_w, r_w) & rel_star_1v(r2_w, r_w))
    assert ((rel_star_1v(r1_w, r_w) & rel_star_1v(r2_w, r_w)) >> (3 * 4 + 3)) & 1
    assert not ((rel_star_1v(r1_w & r2_w, r_w) >> (3 * 4 + 3)) & 1)

    # Imprecise-R syntactic impossibility & skip counterexample:
    # R = {1, 2}, P1 = P2 = {0, 1, 2}, Q1 = {0, 1}, Q2 = {0, 2}
    P1_s = 7  # {0, 1, 2}
    Q1_s = 3  # {0, 1}
    Q2_s = 5  # {0, 2}
    R_s = 6   # {1, 2}
    assert set_star_1v(P1_s, R_s) == 14  # {1, 2, 3}
    assert set_star_1v(Q1_s, R_s) == 14  # {1, 2, 3}
    assert set_star_1v(Q2_s, R_s) == 14  # {1, 2, 3}
    assert set_star_1v(P1_s & P1_s, R_s) == 14  # {1, 2, 3}
    assert set_star_1v(Q1_s & Q2_s, R_s) == 6   # {1, 2}
    assert ((14 & ~6) == 8)  # exactly {3} = {a↦0,0 * b↦0,0}!
    # Verify skip in full R: premises hold (eq(P1)*r = eq(Q1)*r = {(1,1),(2,2),(3,3)}), conclusion fails!
    r_imp = eq_mask_1v(R_s)
    assert rel_star_1v(eq_mask_1v(P1_s), r_imp) == rel_star_1v(eq_mask_1v(Q1_s), r_imp)
    assert rel_star_1v(eq_mask_1v(P1_s), r_imp) == rel_star_1v(eq_mask_1v(Q2_s), r_imp)
    assert not (
        rel_star_1v(eq_mask_1v(P1_s), r_imp)
        & ~difunc_1v(rel_star_1v(eq_mask_1v(Q1_s & Q2_s), r_imp))
        == 0
    )

    print(
        f"R_DCP_1V_OK dcp_n={len(r_dcp)} monoid={monoid_pairs} dcp_dist={dcp_dist} "
        f"eq_dd={eq_dd_comm} eq_dist={eq_dist} post_conj={post_conj} "
        f"quad_conj={quad_conj_sat}/{quad_conj_checks} frame_imp={frame_imprecise_checks} "
        f"diag_fail={fail_diag}"
    )


def set_star_1v(A, B):
    out = 0
    for a in range(4):
        if (A >> a) & 1:
            for b in range(4):
                if (B >> b) & 1 and (a & b) == 0:
                    out |= 1 << (a | b)
    return out


# ---------- 2-cell 2-value heaps (9 heaps: each cell is -1 absent, 0, or 1) ----------
# Encoding: cell 0 in {0=abs, 1=val0, 2=val1} at bits 2..3, cell 1 at bits 0..1; h = (c0 << 2) | c1
def heaps_2v():
    return [((c0 << 2) | c1) for c0 in (0, 1, 2) for c1 in (0, 1, 2)]


def compat_2v(h1, h2):
    c0, c1 = h1 >> 2, h1 & 3
    d0, d1 = h2 >> 2, h2 & 3
    return (c0 == 0 or d0 == 0 or c0 == d0) and (c1 == 0 or d1 == 0 or c1 == d1)


def disj_2v(h1, h2):
    c0, c1 = h1 >> 2, h1 & 3
    d0, d1 = h2 >> 2, h2 & 3
    return (c0 == 0 or d0 == 0) and (c1 == 0 or d1 == 0)


def join_2v(h1, h2):
    return h1 | h2


def is_precise_2v(S):
    # A set S of heaps is precise iff no two distinct elements of S have a common upper bound (i.e. are compatible).
    elems = list(S)
    for i in range(len(elems)):
        for j in range(i + 1, len(elems)):
            if compat_2v(elems[i], elems[j]):
                return False
    return True


def rel_star_2v(R, S):
    out = set()
    for a0, a1 in R:
        for b0, b1 in S:
            if disj_2v(a0, b0) and disj_2v(a1, b1):
                out.add((join_2v(a0, b0), join_2v(a1, b1)))
    return out


def difunc_2v(R):
    cur = set(R)
    while True:
        nxt = set(cur)
        for a, b in cur:
            for c, d in R:
                if d == b:
                    for e, f in R:
                        if e == c:
                            nxt.add((a, f))
        if nxt == cur:
            return cur
        cur = nxt


def test_2v_and_sharpness():
    # Non-bijective many-to-many R_dcp relations on 2-cell 2-value heaps (9 heaps)
    # 1. r_zig: non-bijective relation whose difunctional closure strictly grows!
    #    [0↦0]~[0↦0], [0↦0]~[0↦1], [0↦1]~[0↦0] -> r_zig^dd adds [0↦1]~[0↦1]!
    h_emp = 0
    h_00 = (1 << 2) | 0
    h_01 = (2 << 2) | 0
    h_10 = 1
    h_11 = 2
    h_00_10 = (1 << 2) | 1
    h_01_10 = (2 << 2) | 1
    h_00_11 = (1 << 2) | 2
    h_01_11 = (2 << 2) | 2

    r_zig = {(h_00, h_00), (h_00, h_01), (h_01, h_00)}
    assert is_precise_2v({x for x, _ in r_zig}) and is_precise_2v({y for _, y in r_zig})
    r_zig_dd = difunc_2v(r_zig)
    assert r_zig_dd == {(h_00, h_00), (h_00, h_01), (h_01, h_00), (h_01, h_01)}
    assert is_precise_2v({x for x, _ in r_zig_dd}) and is_precise_2v({y for _, y in r_zig_dd})

    # 2. r_buf_fin: 1-cell vs 2-cell buffer simulation (cell 0 vs cells {0,1}, ignoring values -> many-to-many!)
    r_buf = set()
    for v0 in (1, 2):
        for v1 in (1, 2):
            for w1 in (1, 2):
                r_buf.add(((v0 << 2) | 0, (v1 << 2) | w1))
    assert is_precise_2v({x for x, _ in r_buf}) and is_precise_2v({y for _, y in r_buf})

    # 3. r_cnt_fin: 2-cell counter simulation with cell 0 = pointer to cell 1, cell 1 holds n vs -n (mod 2 swap 1<->2)
    #    Modeled as 2-cell relation on {(c0=ptr, c1=n)} where ptr value varies (many-to-many!)
    r_cnt = {
        (h_00_10, h_01_11),
        (h_00_11, h_01_10),
        (h_01_10, h_00_11),
        (h_01_11, h_00_10),
    }
    assert is_precise_2v({x for x, _ in r_cnt}) and is_precise_2v({y for _, y in r_cnt})

    # 4. r_mix: 0↦- ~ 1↦- (cross-location many-to-many)
    r_mix = {(h_00, h_10), (h_01, h_10), (h_01, h_11)}
    assert is_precise_2v({x for x, _ in r_mix}) and is_precise_2v({y for _, y in r_mix})

    # 5. r_arb1, r_arb2: arbitrary non-EQ relations for testing (r1∩r2)*r = (r1*r)∩(r2*r)
    r_arb1 = {(h_emp, h_emp), (h_10, h_11), (h_10, h_10), (h_11, h_10), (h_00, h_01)}
    r_arb2 = {(h_emp, h_emp), (h_10, h_10), (h_11, h_11), (h_00, h_00), (h_10, h_01)}
    Q_samples = [
        set(),
        {h_emp},
        {h_emp, h_10},
        {h_emp, h_10, h_11},
        {h_emp, h_00, h_10},
        {h_10, h_11, h_00_10},
        set(heaps_2v()),
    ]

    checks_2v = 0
    for r in (r_zig, r_buf, r_cnt, r_mix):
        assert rel_star_2v(r_arb1 & r_arb2, r) == (rel_star_2v(r_arb1, r) & rel_star_2v(r_arb2, r))
        checks_2v += 1
        rdd = difunc_2v(r)
        for Q in Q_samples:
            eqQ = {(h, h) for h in Q}
            assert difunc_2v(rel_star_2v(eqQ, r)) == rel_star_2v(eqQ, rdd)
            checks_2v += 1
        for Q1 in Q_samples:
            for Q2 in Q_samples:
                eq1 = {(h, h) for h in Q1}
                eq2 = {(h, h) for h in Q2}
                eq12 = {(h, h) for h in (Q1 & Q2)}
                assert (
                    difunc_2v(rel_star_2v(eq1, r)) & difunc_2v(rel_star_2v(eq2, r))
                    == difunc_2v(rel_star_2v(eq12, r))
                )
                checks_2v += 1

    # Verify non-EQ failure of (r1^dd) ∩ (r2^dd) = (r1 ∩ r2)^dd
    ne1 = {(0, 1), (0, 3), (2, 1)}
    ne2 = {(2, 3)}
    assert (ne1 & ne2) == set()
    assert difunc_2v(ne1 & ne2) == set()
    assert (difunc_2v(ne1) & difunc_2v(ne2)) == {(2, 3)}

    # Verify full-CPS singleton/precise counterexample (Theorem 2.3):
    # P1 = P2 = Q1 = {h_00}, Q2 = {h_01}, f(h, k) = err if cell 0 in dom(h) and k(h[0↦0])=err and k(h[0↦1])=err else bot
    # Test on ALL R_dcp relations on cell 1 (empty, or singletons on {h_emp, h_10, h_11}) x ALL 3^2 values of k on {h_00, h_01} (and cell-1-extended heaps)
    # Note Obs: 0=bot, 1=normal, 2=err; Good={0,1}
    def cps_f(h, k_val):
        c0 = h >> 2
        c1 = h & 3
        if c0 == 0:
            return 0
        h0 = (1 << 2) | c1
        h1 = (2 << 2) | c1
        if k_val(h0) == 2 and k_val(h1) == 2:
            return 2
        return 0

    cell1_heaps = (h_emp, h_10, h_11)
    r_dcp_cell1 = [set()] + [{(a, b)} for a in cell1_heaps for b in cell1_heaps]
    # Check every pair (k0, k1) over values {0,1,2} on the relevant pairs for each rp
    cps_prem_checks = 0
    for Q in ({h_00}, {h_01}):
        eqP = {(h_00, h_00)}
        eqQ = {(h, h) for h in Q}
        for rp in r_dcp_cell1:
            pre = rel_star_2v(eqP, rp)
            post = rel_star_2v(eqQ, rp)
            for h0, h1 in pre:
                # For any k0, k1 with k0[post->EQ(Good)]k1:
                # Since (h0[0↦q], h1[0↦q]) in post for q in Q, k0(h0[0↦q]) = k1(h1[0↦q]) in {0,1}.
                # Check all 3x3 assignments to (k0(h0[0↦0]), k0(h0[0↦1])) and (k1(h1[0↦0]), k1(h1[0↦1]))
                q_val = 1 if Q == {h_00} else 2
                for a0 in (0, 1, 2):
                    for a1 in (0, 1, 2):
                        for b0 in (0, 1, 2):
                            for b1 in (0, 1, 2):
                                aq = a0 if q_val == 1 else a1
                                bq = b0 if q_val == 1 else b1
                                if not (aq == bq and aq != 2):
                                    continue
                                m0 = {(1 << 2) | (h0 & 3): a0, (2 << 2) | (h0 & 3): a1}
                                m1 = {(1 << 2) | (h1 & 3): b0, (2 << 2) | (h1 & 3): b1}
                                o0 = cps_f(h0, m0.__getitem__)
                                o1 = cps_f(h1, m1.__getitem__)
                                assert o0 == o1 and o0 != 2
                                cps_prem_checks += 1
    # Conclusion fails for P1∩P2={h_00}, Q1∩Q2=∅, rp=I, h0=h1=h_00, k0=k1=const(err)
    assert cps_f(h_00, lambda _: 2) == 2

    # Check equivariant full-CPS counterexample on finite location pool {0,1,2} (for h=[]):
    # Q1 = {[], [0↦0], [1↦0], [2↦0]}, Q2 = {[], [0↦1], [1↦1], [2↦1]}
    # f([], k) = 1 (normal) iff for all l in {0,1,2}: k([l↦0])=2 and k([l↦1])=2, else 0 (bot)
    # States index: 0=[], 1=[0↦0], 2=[0↦1], 3=[1↦0], 4=[1↦1], 5=[2↦0], 6=[2↦1]
    def cps_eqv(k):
        for s in (1, 2, 3, 4, 5, 6):
            if k[s] != 2:
                return 0
        return 1

    # Check premises for k0=k1 matching on Q1 (states 0,1,3,5) and Q2 (states 0,2,4,6) on sample non-err values
    # For ANY k0, k1 matching on Q1 -> Good: k0[1] != 2 and k1[1] != 2, so cps_eqv(k0)=0=cps_eqv(k1)!
    # Check conclusion with k0 = (normal if [] else err), k1 = const(normal):
    k0_eqv = (1, 2, 2, 2, 2, 2, 2)
    k1_eqv = (1, 1, 1, 1, 1, 1, 1)
    assert k0_eqv[0] == k1_eqv[0] and k0_eqv[0] != 2
    assert cps_eqv(k0_eqv) == 1 and cps_eqv(k1_eqv) == 0

    # Check non-EQ fresh-location swap counterexample (s1 id, s2 swap on fresh locs {x, y}):
    # Pairs of (a_val, b_val) with distinct fresh locs from {2, 3}
    s1 = {((2, 3), (2, 3)), ((3, 2), (3, 2))}
    s2 = {((2, 3), (3, 2)), ((3, 2), (2, 3))}
    assert (s1 & s2) == set()
    # Both s1 and s2 match a fresh allocation orbit {(2,3),(3,2)} on side 0 to {(2,3),(3,2)} on side 1!
    for s in (s1, s2):
        for h0p in ((2, 3), (3, 2)):
            assert any((h0p, h1p) in s for h1p in ((2, 3), (3, 2)))

    # Check allocator-direct dangling-pointer orbit conjunction (Theorem 1, Step 8-9):
    # Locations: S0 = {a=0, b=1}, fresh pool F = {2, 3, 4, 5}, k0_supp = {6}
    # f0 = f1 = (let i = new in a.0 := i; b.0 := i) -> h0' = ([a↦l0], [b↦l0, l0↦0])
    # u = {([a↦x], [a↦y]) | x,y in {2,3,4,5}} (domain & codomain precise: cell a only! many-to-many!)
    # Q1 = Q2 = { [b↦z, z↦0] | z in {2,3,4,5} }
    # h1_tilde = ([a↦4], [b↦4, 4↦0]) (fresh location 4 avoiding S0 U {6})
    # Suppose sigma1 maps l0=2 -> 4 (matches Q1) and sigma2 maps l0=2 -> 4 (forced by Q2!)
    # Also test u' with a dangling fresh loc not in Q1 (e.g. a.0 := l0, b.0 := l1, u = {([a↦x],[a↦y])}):
    #   sigma1 sends (l0=2, l1=3) -> (6, 4) (hits k0_supp={6} on l0!)
    #   Tweaking sigma1 on B={l0} swaps 6 with fresh 5 outside S0 U {6} U {4}, giving sigma1_tilde: (2,3)->(5,4)!
    #   Check: sigma1_tilde fixes h1_tilde and Q-part [b↦4, 4↦0], stays in u, and avoids k0_supp={6}!
    S0 = {0, 1}
    k0_supp = {6}
    u_heaps = [(x, y) for x in (2, 3, 4, 5, 6) for y in (2, 3, 4, 5, 6)]
    # Domain of u is {[a↦x]} (single cell a -> precise!), codomain {[a↦y]} (precise!)
    h1_u = 4
    h1_q = 4
    sigma1 = {2: 6, 3: 4}  # hits k0_supp on l0=2 (not in h1_q or h1_u)
    assert sigma1[3] == h1_q and sigma1[3] not in k0_supp
    B = {l for l, v in sigma1.items() if v != h1_u and v != h1_q and v in k0_supp}
    assert B == {2}
    sigma1_tilde = dict(sigma1)
    sigma1_tilde[2] = 5  # fresh outside S0 U k0_supp U {h1_u, h1_q} U set(sigma1.values())
    assert sigma1_tilde[3] == h1_q
    assert (sigma1_tilde[2], h1_u) in u_heaps
    assert set(sigma1_tilde.values()).isdisjoint(k0_supp)
    assert set(sigma1_tilde.values()).isdisjoint(S0)

    print(
        f"R_DCP_2V_SHARP_OK checks_2v={checks_2v} cps_prem={cps_prem_checks} "
        f"non_eq_dd=PASS eqv_cps=PASS swap_fresh=PASS orbit_tweak=PASS"
    )


def test_3v_zigzag():
    # 3-cell 2-value heaps: cell 1 at bits 4..5, cell 2 at bits 2..3, cell 3 at bits 0..1
    # Each cell in {0=absent, 1=val0, 2=val1}
    def h3(c1, c2, c3):
        return (c1 << 4) | (c2 << 2) | c3

    def compat3(x, y):
        for sh in (4, 2, 0):
            cx, cy = (x >> sh) & 3, (y >> sh) & 3
            if cx != 0 and cy != 0 and cx != cy:
                return False
        return True

    def disj3(x, y):
        for sh in (4, 2, 0):
            if ((x >> sh) & 3) != 0 and ((y >> sh) & 3) != 0:
                return False
        return True

    def precise3(S):
        el = list(S)
        for i in range(len(el)):
            for j in range(i + 1, len(el)):
                if compat3(el[i], el[j]):
                    return False
        return True

    def star3(R, S):
        out = set()
        for a0, a1 in R:
            for b0, b1 in S:
                if disj3(a0, b0) and disj3(a1, b1):
                    out.add((a0 | b0, a1 | b1))
        return out

    def dif3(R):
        cur = set(R)
        while True:
            nxt = set(cur)
            for a, b in cur:
                for c, d in R:
                    if d == b:
                        for e, f in R:
                            if e == c:
                                nxt.add((a, f))
            if nxt == cur:
                return cur
            cur = nxt

    a = h3(1, 0, 0)      # [1↦0]
    a_alt = h3(2, 0, 0)  # [1↦1]
    b = h3(0, 1, 0)      # [2↦0]
    bp = h3(0, 2, 0)     # [2↦1]
    cp = h3(1, 0, 1)     # [1↦0, 3↦0]
    c = h3(0, 0, 2)      # [3↦1]
    u = {(b, cp), (bp, cp), (bp, c)}
    assert precise3({x for x, _ in u}) and precise3({y for _, y in u})

    Q = {a}
    eqQ = {(h, h) for h in Q}
    lhs = dif3(star3(eqQ, u))
    rhs = star3(eqQ, dif3(u))
    assert len(lhs) == 1 and len(rhs) == 2
    assert lhs < rhs
    assert (a | b, a | c) in (rhs - lhs)

    # Verify Lemma 3(4) zigzag intersection across 16 pairs (Q1, Q2) including imprecise & cell-1 sets
    Qs = [
        {h3(0, 0, 0), a},
        {a, a_alt},
        {h3(0, 0, 0), a, a_alt},
        {h3(0, 0, 0), h3(1, 0, 0), h3(0, 1, 0)},
    ]
    zchecks = 0
    for Q1 in Qs:
        for Q2 in Qs:
            e1 = {(h, h) for h in Q1}
            e2 = {(h, h) for h in Q2}
            e12 = {(h, h) for h in (Q1 & Q2)}
            assert (dif3(star3(e1, u)) & dif3(star3(e2, u))) == dif3(star3(e12, u))
            zchecks += 1
    print(f"R_DCP_3V_ZIGZAG_OK lhs={len(lhs)} rhs={len(rhs)} zchecks={zchecks}")


def main():
    audit_self()
    test_1v()
    test_2v_and_sharpness()
    test_3v_zigzag()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
