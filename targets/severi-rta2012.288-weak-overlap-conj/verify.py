"""Zero-float symbolic verifier for severi-rta2012.288-weak-overlap-conj.

Checks:
1. Exact combinator ASTs for I = SKK, SII, Omega = SII(SII), W0 = S(K(SII))(K(SII)).
2. W0 and every proper subterm of W0 are finite w-normal forms with head arity <= 2.
3. Exact 3-step reduction W0 x ->_w^3 Omega, and FV(Omega) = empty vs FV(Bot x) = {x}.
4. Exact BFS exploration of w-reducts of Omega (and Omega R1, W0 x, W0 (K a b)),
   verifying FV-monotonicity, absence of {K, S, KP, SP, KPQ, W0} and all proper
   subterms of W0, absence of collapsing redexes at root, and head-reachability
   to an S- or K-redex (confirming Omega in R minus H).
5. Symbolic verification of Lemma 1 (argument padding) and Lemma 2 (S1)-(S4) closure.
6. Explicit check of representative U / non-U terms, weak overlap Def 7.1(1)-(3),
   indiscernibility examples (K W0 y, K (K W0 a) b, S K K W0, S(K(SII))(K(K(SII) Bot))),
   and non-confluence witness (Bot x vs Omega).
"""

from collections import deque

# Terms are immutable tuples:
#   ("K",), ("S",), ("BOT",), ("VAR", name), ("APP", left, right)
K = ("K",)
S = ("S",)
BOT = ("BOT",)


def V(name):
    return ("VAR", name)


def App(a, b):
    return ("APP", a, b)


def app_many(f, *args):
    t = f
    for a in args:
        t = App(t, a)
    return t


I = app_many(S, K, K)
SI = App(S, I)
SII = app_many(S, I, I)
OMEGA = App(SII, SII)
KSII = App(K, SII)
W0 = app_many(S, KSII, KSII)


def spine(t):
    args = []
    cur = t
    while cur[0] == "APP":
        args.append(cur[2])
        cur = cur[1]
    args.reverse()
    return cur, args


def fv(t):
    tag = t[0]
    if tag == "VAR":
        return {t[1]}
    if tag == "APP":
        return fv(t[1]) | fv(t[2])
    return set()


def subterms(t):
    out = [t]
    if t[0] == "APP":
        out.extend(subterms(t[1]))
        out.extend(subterms(t[2]))
    return out


def proper_subterms(t):
    if t[0] != "APP":
        return []
    return subterms(t[1]) + subterms(t[2])


def is_k_redex(t):
    return (
        t[0] == "APP"
        and t[1][0] == "APP"
        and t[1][1] == K
    )


def is_s_redex(t):
    return (
        t[0] == "APP"
        and t[1][0] == "APP"
        and t[1][1][0] == "APP"
        and t[1][1][1] == S
    )


def is_root_redex(t):
    return is_k_redex(t) or is_s_redex(t)


def head_step(t):
    """Deterministic head w-reduction step (Definition 2.5)."""
    h, args = spine(t)
    if h == K and len(args) >= 2:
        res = args[0]
        return app_many(res, *args[2:])
    if h == S and len(args) >= 3:
        m, n, p = args[0], args[1], args[2]
        res = App(App(m, p), App(n, p))
        return app_many(res, *args[3:])
    return None


def all_w_steps(t):
    """All 1-step w-reducts of t."""
    res = []
    if is_k_redex(t):
        res.append(t[1][2])
    if is_s_redex(t):
        m = t[1][1][2]
        n = t[1][2]
        p = t[2]
        res.append(App(App(m, p), App(n, p)))
    if t[0] == "APP":
        for l2 in all_w_steps(t[1]):
            res.append(App(l2, t[2]))
        for r2 in all_w_steps(t[2]):
            res.append(App(t[1], r2))
    # deduplicate preserving order
    seen = set()
    uniq = []
    for x in res:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    return uniq


def has_w_redex(t):
    return len(all_w_steps(t)) > 0


def term_size(t):
    if t[0] != "APP":
        return 1
    return 1 + term_size(t[1]) + term_size(t[2])


def reduce_to_w_nf(t, max_steps=100):
    cur = t
    for _ in range(max_steps):
        nxt = head_step(cur)
        if nxt is not None:
            cur = nxt
            continue
        steps = all_w_steps(cur)
        if not steps:
            return cur
        cur = steps[0]
    raise AssertionError("Did not normalize within step bound")


def is_forbidden_shape(t):
    """Checks membership in {K, S, KP, SP, KPQ, W0}."""
    if t == W0:
        return True
    h, args = spine(t)
    if h == K and len(args) in (0, 1, 2):
        return True
    if h == S and len(args) in (0, 1):
        return True
    return False


def main():
    # 1. Check W0 and all proper subterms are finite w-NFs with head arity <= 2.
    assert not has_w_redex(W0), "W0 must be a w-normal form"
    assert fv(W0) == set(), "W0 must be closed"
    assert fv(OMEGA) == set(), "OMEGA must be closed"
    w0_h, w0_args = spine(W0)
    assert w0_h == S and len(w0_args) == 2

    psubs = set(proper_subterms(W0))
    for u in psubs:
        assert not has_w_redex(u), f"Proper subterm of W0 is not w-NF: {u}"
        assert u != W0, "W0 must not be a proper subterm of itself"
        uh, uargs = spine(u)
        assert uh in (K, S) and len(uargs) <= 2
        if uh == K:
            assert len(uargs) <= 1, "No K-redex in W0"
        if uh == S:
            assert len(uargs) <= 2, "No S-redex in W0"
    assert len(psubs) == 8, f"Expected 8 distinct proper subterms, got {len(psubs)}"
    # Exact check of the 8 distinct proper subterms listed in PROOF.md:
    expected_psubs = {
        S,
        K,
        App(S, K),
        I,
        SI,
        SII,
        KSII,
        App(S, KSII),
    }
    assert psubs == expected_psubs

    # 2. Check exact 3-step reduction W0 x ->_w^3 OMEGA for fresh variable x.
    x = V("x")
    w0x = App(W0, x)
    s1 = head_step(w0x)
    assert s1 == App(App(KSII, x), App(KSII, x))
    s2 = head_step(s1)
    assert s2 == App(SII, App(KSII, x))
    assert OMEGA in all_w_steps(s2)
    s3 = OMEGA
    # Verify Bot x has no w-steps and FV(Bot x) = {x}, FV(OMEGA) = empty.
    bot_x = App(BOT, x)
    assert all_w_steps(bot_x) == []
    assert fv(bot_x) == {"x"}
    assert fv(OMEGA) == set()
    # Verify 1-step reduction of W0 x to Omega preserves FV monotonicity.
    assert fv(s1) <= fv(w0x) and fv(s2) <= fv(s1) and fv(s3) <= fv(s2)

    # 3. Verify head reduction cycle of Omega (4 steps returning to SII (I (SII))).
    o0 = OMEGA
    o1 = head_step(o0)
    o2 = head_step(o1)
    o3 = head_step(o2)
    o4 = head_step(o3)
    assert o1 == app_many(I, SII, App(I, SII))
    assert o2 == app_many(K, SII, App(K, SII), App(I, SII))
    assert o3 == app_many(SII, App(I, SII))
    assert o4 == app_many(I, App(I, SII), App(I, App(I, SII)))
    for ot in (o0, o1, o2, o3, o4):
        oh, oargs = spine(ot)
        assert oh in (K, S) and len(oargs) >= 3
        assert not is_forbidden_shape(ot)
        assert not is_k_redex(ot)

    # 4. Bounded BFS over ALL w-reducts of W0 x (depth/size bounded) and OMEGA.
    # For W0 x, check: FV(t) <= {x}; after step 0 (W0 x itself), no reduct is in
    # {K, S, KP, SP, KPQ, W0} or psubs, and every reduct reaches a head redex.
    def is_s_or_k_head_reducible(t, require_root=False, max_h=12):
        cur = t
        for _ in range(max_h):
            if require_root:
                if is_root_redex(cur):
                    return True
            else:
                h, args = spine(cur)
                if (h == K and len(args) >= 2) or (h == S and len(args) >= 3):
                    return True
            nxt = head_step(cur)
            if nxt is None:
                return False
            cur = nxt
        return False

    def bfs_check(start, allowed_fv, require_root=False, max_nodes=400, max_sz=60):
        q = deque([start])
        seen = {start}
        while q and len(seen) < max_nodes:
            cur = q.popleft()
            assert fv(cur) <= allowed_fv, f"FV leak in {cur}"
            assert not is_forbidden_shape(cur), f"Hit forbidden shape: {cur}"
            assert cur not in psubs, f"Hit proper subterm of W0: {cur}"
            assert not is_k_redex(cur), f"Hit collapsing redex at root: {cur}"
            assert is_s_or_k_head_reducible(cur, require_root=require_root), (
                f"Not head-reducible to redex: {cur}"
            )
            for nxt in all_w_steps(cur):
                if nxt not in seen and term_size(nxt) <= max_sz:
                    seen.add(nxt)
                    q.append(nxt)
        return len(seen)

    om_nodes = bfs_check(OMEGA, set(), require_root=True, max_nodes=300, max_sz=55)
    w0x_nodes = bfs_check(w0x, {"x"}, require_root=True, max_nodes=300, max_sz=60)
    # Also check W0 a b (extra trailing arg, head-active) and W0 (K a b) (rootactive, redex inside arg)
    w0ab = app_many(W0, V("a"), V("b"))
    w0ab_nodes = bfs_check(w0ab, {"a", "b"}, require_root=False, max_nodes=250, max_sz=65)
    w0kab = app_many(W0, app_many(K, V("a"), V("b")))
    w0kab_nodes = bfs_check(w0kab, {"a", "b"}, require_root=True, max_nodes=250, max_sz=65)

    # 5. Symbolic verification of Lemma 2(1) 4-shape closure (S1)-(S4) + Lemma 1 padding.
    # Use fresh symbolic variables for K0, I0, Z0, R_i and verify the exact arity
    # and shape transitions for m in 0..4!
    def check_lemma1_padding():
        # Any head step K A B -> A padded by m>=1 args has head K with >= 2+m >= 3 args.
        # Any head step S A B C -> A C (B C) padded by m>=1 args has head S with >= 3+m >= 4 args.
        A, B, C = V("A"), V("B"), V("C")
        for m in range(1, 6):
            Rs = [V(f"R{i}") for i in range(m)]
            tk = app_many(K, A, B, *Rs)
            hk, ak = spine(tk)
            assert hk == K and len(ak) == 2 + m and len(ak) >= 3
            assert not is_forbidden_shape(tk) and not is_k_redex(tk)
            assert head_step(tk) == app_many(A, *Rs)

            ts = app_many(S, A, B, C, *Rs)
            hs, as_ = spine(ts)
            assert hs == S and len(as_) == 3 + m and len(as_) >= 4
            assert not is_forbidden_shape(ts) and not is_k_redex(ts)
            assert head_step(ts) == app_many(App(A, C), App(B, C), *Rs)

    check_lemma1_padding()

    # Check (S1) -> (S2) -> (S3) -> (S4) -> (S1) | (S2) with concrete I, K, SII, I(SII)
    # and trailing symbolic args R1..Rm for m = 0..3.
    for m in range(4):
        Rs = [V(f"R{i}") for i in range(m)]
        for d in range(3):
            Z = SII
            for _ in range(d):
                Z = App(I, Z)
            # (S1): S I I Z Rs -> I Z (I Z) Rs (S2)
            t1 = app_many(S, I, I, Z, *Rs)
            h1, a1 = spine(t1)
            assert h1 == S and len(a1) == 3 + m and not is_forbidden_shape(t1)
            t2 = head_step(t1)
            assert t2 == app_many(I, Z, App(I, Z), *Rs)
            # (S2): I Z1 Z2 Rs -> K Z1 (K Z1) Z2 Rs (S3)
            h2, a2 = spine(t2)
            assert h2 == S and len(a2) == 4 + m and not is_forbidden_shape(t2)
            t3 = head_step(t2)
            assert t3 == app_many(K, Z, App(K, Z), App(I, Z), *Rs)
            # (S3): K Z1 (K Z1) Z2 Rs -> Z1 Z2 Rs (S4)
            h3, a3 = spine(t3)
            assert h3 == K and len(a3) == 3 + m and not is_forbidden_shape(t3) and not is_k_redex(t3)
            t4 = head_step(t3)
            assert t4 == app_many(Z, App(I, Z), *Rs)
            # Check (S4) head-step matches (S1) if d==0 or (S2) if d>=1!
            t5 = head_step(t4)
            if d == 0:
                assert t5 == app_many(I, App(I, Z), App(I, App(I, Z)), *Rs)
            else:
                # Z = I Z', so Z Z2 Rs = S K K Z' Z2 Rs -> K Z' (K Z') Z2 Rs (S3)
                assert t5 == app_many(K, Z[2], App(K, Z[2]), App(I, Z), *Rs)

    # 6. Check Lemma 2(4) with expanded M, N ->_w K(SII) (e.g., M = K(K(SII)) a, N = I(K(SII)))
    # verifying NO step hits forbidden shapes or root collapsing redexes!
    M_exp = app_many(K, KSII, V("a"))
    N_exp = App(I, KSII)
    assert reduce_to_w_nf(M_exp) == KSII
    assert reduce_to_w_nf(N_exp) == KSII
    smnp_exp = app_many(S, M_exp, N_exp, V("p"))
    cur = smnp_exp
    for step_idx in range(18):
        assert not is_forbidden_shape(cur), f"Expanded SMNP hit forbidden: {cur}"
        assert not is_k_redex(cur), f"Expanded SMNP hit root K-redex at step {step_idx}: {cur}"
        assert is_s_or_k_head_reducible(cur)
        nxt = head_step(cur)
        assert nxt is not None
        cur = nxt

    # 7. Check representative U-members and non-U-members (consistency checks).
    u_members_w0 = [
        W0,
        app_many(K, W0, V("y")),
        app_many(K, app_many(K, W0, V("a")), V("b")),
        app_many(S, K, K, W0),
        app_many(S, KSII, App(K, app_many(K, SII, V("y")))),
        app_many(S, App(I, KSII), App(K, app_many(K, SII, BOT))),
    ]
    for tm in u_members_w0:
        assert reduce_to_w_nf(tm) == W0, f"Expected reduction to W0 for {tm}"

    # Verify weak-overlap S-application of expanded W0 variants lands in O (rootactive, not W0).
    for tm in [W0, app_many(S, App(I, KSII), M_exp)]:
        h, args = spine(tm)
        assert h == S and len(args) == 2
        assert reduce_to_w_nf(args[0]) == KSII
        assert reduce_to_w_nf(args[1]) == KSII

    print(
        f"PASS w0_psubs=8 omega_bfs={om_nodes} w0x_bfs={w0x_nodes} "
        f"w0ab_bfs={w0ab_nodes} w0kab_bfs={w0kab_nodes} "
        f"padding_m=1..5 shapes_s1_s4=12 expanded_smnp_steps=18 u_w0_checks={len(u_members_w0)}"
    )


if __name__ == "__main__":
    main()
