"""Exact zero-float, division-free verification for zantema-1008.2590-tl-conjecture.

Pure integer/string/tuple logic (zero floats, zero `/`, `//`, `%`).

Uses exact canonical ultimately-periodic stream representations (prefix, period)
so equality (including equality with 1^omega, 0^omega, 0:1^omega, 0:0:1^omega)
and morphisms phi, phi_fib are 100% EXACT with zero finite-prefix truncation.

Checks:
1. Programmatic verification of all 5 `proper` conditions (LMCS VoR Def. 2.1, p. 6)
   for S (9 rules, tail not in Sigma_s), S_tl (10 rules), and S_0 (5 rules).
2. Reading A (full-stream D^omega-extension models M_{s*} for
   s* in {0^omega, 1^omega, (01)^omega}):
   - Verifies all 9 equations of S and tail(x:s) = s on a comprehensive suite of
     exact ultimately-periodic boolean streams (incl. 1^w, 0^w, 0:1^w,
     0:0:1^w, (01)^w, (001)^w, and 1^m : 0 : v for m = 0..8).
   - Verifies BFS generation of ground terms of S (over {z, c, h, k, k1, g, g1,
     0:, 1:}, depth <= 3): every generated stream contains >= 1 zero (so 1^w is
     never reached), and M_{0^w}, M_{1^w}, M_{(01)^w} agree identically on ALL
     generated ground terms of S.
   - Verifies M_{0^w}, M_{1^w}, M_{(01)^w} produce 3 pairwise distinct exact
     streams on g(tail(c)): 0^w, 1^w, and (01)^w.
3. Reading C (5-rule S_0): in N_2 ([c] = 0:0:1^w), every ground term up to
   depth 3 contains >= 2 zeros (avoiding 0:1^w), and all 5 rules hold on all
   generated ground terms; also checks N_1 ([c] = 0:1^w) satisfies all 5 rules
   and disagrees with N_2 on c.
4. Reading B remark on `Fib` (LMCS VoR Sec. 3 p. 8 / Sec. 8 & Ex. 7 pp. 19-21):
   with [Fib] = 0:1^w, every ground term up to depth 3 contains >= 1 zero
   (avoiding 1^w), and all 4 `Fib` rules hold on all generated ground terms
   (while the standard model has [Fib] = phi_fib-fixpoint != 0:1^w).
"""


def norm(prefix, period):
    """Return unique canonical (prefix, period) for ultimately periodic stream."""
    assert len(period) >= 1
    p = list(prefix)
    q = list(period)
    # Peel matching tail from prefix into cyclic rotation of period.
    while p and p[-1] == q[-1]:
        p.pop()
        q = [q[-1]] + q[:-1]
    # Reduce period to its minimal repeating length (division-free).
    n = len(q)
    for d in range(1, n):
        sub = q[:d]
        rep = []
        while len(rep) < n:
            rep.extend(sub)
        if rep == q:
            q = sub
            break
    return (tuple(p), tuple(q))


S_ZERO = norm((), (0,))
S_ONE = norm((), (1,))
S_ALT = norm((), (0, 1))
S_001 = norm((), (0, 0, 1))


def s_cons(d, s):
    p, q = s
    return norm((d,) + p, q)


def s_hd(s):
    p, q = s
    return p[0] if p else q[0]


def s_tl(s):
    p, q = s
    if p:
        return norm(p[1:], q)
    return norm((), q[1:] + (q[0],))


def apply_morph(s, table):
    p, q = s
    np = []
    for x in p:
        np.extend(table[x])
    nq = []
    for x in q:
        nq.extend(table[x])
    return norm(tuple(np), tuple(nq))


PHI_TABLE = {0: (0, 1), 1: (1,)}
PHI_FIB_TABLE = {0: (0, 1), 1: (0,)}


def s_phi(s):
    return apply_morph(s, PHI_TABLE)


def s_phi_fib(s):
    return apply_morph(s, PHI_FIB_TABLE)


def count_zeros_at_least(s, k):
    """Exact check whether stream s contains at least k occurrences of 0."""
    p, q = s
    if 0 in q:
        return True
    return p.count(0) >= k


def check_proper(sig_s, rules, require_no_tl=False):
    """Verify all 5 bullets of `proper` (LMCS VoR Def. 2.1, p. 6) on boolean spec (D={0,1})."""
    if require_no_tl:
        assert "tl" not in sig_s
    by_fn = {f: [] for f in sig_s}
    for f, args, _rhs in rules:
        assert f in sig_s
        n_d, m_s = sig_s[f]
        assert len(args) == n_d + m_s
        seen_vars = set()
        for i in range(n_d):
            tag, val = args[i]
            assert tag == "d" and val in (0, 1)
        for i in range(n_d, n_d + m_s):
            arg = args[i]
            if arg[0] == "sv":
                assert arg[1] not in seen_vars, "Non-left-linear!"
                seen_vars.add(arg[1])
            elif arg[0] == "cons":
                assert arg[1] not in seen_vars and arg[2] not in seen_vars
                assert arg[1] != arg[2]
                seen_vars.add(arg[1])
                seen_vars.add(arg[2])
            else:
                raise AssertionError(f"Bad stream arg pattern: {arg}")
        by_fn[f].append(args)

    for f, (n_d, m_s) in sig_s.items():
        rargs = by_fn[f]
        for i in range(len(rargs)):
            for j in range(i + 1, len(rargs)):
                overlap = True
                for k in range(n_d):
                    if rargs[i][k][1] != rargs[j][k][1]:
                        overlap = False
                        break
                assert not overlap, f"Overlapping rules for {f}: {rargs[i]} vs {rargs[j]}"
        if n_d == 0:
            assert len(rargs) == 1, f"Expected 1 rule for {f}"
        elif n_d == 1:
            covered = {ra[0][1] for ra in rargs}
            assert covered == {0, 1}, f"Not exhaustive for {f}: {covered}"
        else:
            raise AssertionError("Unexpected n_d > 1")


def make_model(g_on_ones):
    z = S_ZERO
    c = s_cons(0, S_ONE)
    k = s_phi

    def k1(d, s):
        return s_cons(0, s_cons(1, s_phi(s))) if d == 0 else s_cons(1, s_phi(s))

    def h(s):
        return s_cons(0, s_cons(1, s_phi(s_tl(s))))

    def g(s):
        return g_on_ones if s == S_ONE else z

    def g1(d, s):
        return z if d == 0 else g(s)

    return {"z": z, "c": c, "k": k, "k1": k1, "h": h, "g": g, "g1": g1, "tl": s_tl}


def test_properness():
    sig_s = {"z": (0, 0), "c": (0, 0), "h": (0, 1), "k": (0, 1), "k1": (1, 1), "g": (0, 1), "g1": (1, 1)}
    rules_s = [
        ("z", (), "0:z"),
        ("c", (), "h(c)"),
        ("h", (("cons", "x", "s"),), "0:1:k(s)"),
        ("k", (("cons", "x", "s"),), "k1(x,s)"),
        ("k1", (("d", 0), ("sv", "s")), "0:1:k(s)"),
        ("k1", (("d", 1), ("sv", "s")), "1:k(s)"),
        ("g", (("cons", "x", "s"),), "g1(x,s)"),
        ("g1", (("d", 0), ("sv", "s")), "0:z"),
        ("g1", (("d", 1), ("sv", "s")), "g(s)"),
    ]
    check_proper(sig_s, rules_s, require_no_tl=True)
    sig_tl = dict(sig_s)
    sig_tl["tl"] = (0, 1)
    rules_tl = rules_s + [("tl", (("cons", "x", "s"),), "s")]
    check_proper(sig_tl, rules_tl, require_no_tl=False)

    sig_0 = {"c": (0, 0), "h": (0, 1), "k": (0, 1), "k1": (1, 1)}
    rules_0 = [r for r in rules_s if r[0] in sig_0]
    check_proper(sig_0, rules_0, require_no_tl=True)
    print("PASS properness checks (S: 9 rules, S_tl: 10 rules, S_0: 5 rules; orthogonal & exhaustive)")


def test_reading_a():
    models = [
        ("0^w", make_model(S_ZERO)),
        ("1^w", make_model(S_ONE)),
        ("(01)^w", make_model(S_ALT)),
    ]
    streams = [
        S_ZERO,
        S_ONE,
        S_ALT,
        S_001,
        s_cons(0, S_ONE),
        s_cons(0, s_cons(0, S_ONE)),
    ]
    for m in range(0, 9):
        cur = s_cons(0, S_ONE)
        cur2 = s_cons(0, S_ALT)
        for _ in range(m):
            cur = s_cons(1, cur)
            cur2 = s_cons(1, cur2)
        streams.append(cur)
        streams.append(cur2)

    for _mname, md in models:
        assert md["z"] == s_cons(0, md["z"])
        assert md["c"] == md["h"](md["c"])
        for s in streams:
            assert s_cons(s_hd(s), s_tl(s)) == s
            for d in (0, 1):
                ds = s_cons(d, s)
                assert s_tl(ds) == s
                assert md["h"](ds) == s_cons(0, s_cons(1, md["k"](s)))
                assert md["k"](ds) == md["k1"](d, s)
                assert md["g"](ds) == md["g1"](d, s)
                assert md["tl"](ds) == s
            assert md["k1"](0, s) == s_cons(0, s_cons(1, md["k"](s)))
            assert md["k1"](1, s) == s_cons(1, md["k"](s))
            assert md["g1"](0, s) == s_cons(0, md["z"])
            assert md["g1"](1, s) == md["g"](s)

    # Exact ground-term evaluation closure of S up to depth 3.
    def gen_ground_evals(md, depth, include_tl=False):
        cur = {md["z"], md["c"]}
        for _ in range(depth):
            nxt = set(cur)
            for s in cur:
                nxt.add(s_cons(0, s))
                nxt.add(s_cons(1, s))
                nxt.add(md["h"](s))
                nxt.add(md["k"](s))
                nxt.add(md["k1"](0, s))
                nxt.add(md["k1"](1, s))
                nxt.add(md["g"](s))
                nxt.add(md["g1"](0, s))
                nxt.add(md["g1"](1, s))
                if include_tl:
                    nxt.add(md["tl"](s))
            cur = nxt
        return cur

    sets_s = [gen_ground_evals(md, 3, include_tl=False) for _, md in models]
    for idx, st in enumerate(sets_s):
        assert all(count_zeros_at_least(s, 1) for s in st), f"Model {idx} produced 1^w in S!"
        assert S_ONE not in st
    assert sets_s[0] == sets_s[1] == sets_s[2]

    vals = [md["g"](md["tl"](md["c"])) for _, md in models]
    assert vals == [S_ZERO, S_ONE, S_ALT]
    assert len(set(vals)) == 3
    print(f"PASS Reading A (exact periodic streams; 10 eqs x {len(streams)} streams x 3 models; |S|@depth3={len(sets_s[0])}, all contain 0; g(tl(c))={{0^w, 1^w, (01)^w}})")


def test_reading_c_and_fib_reading_b():
    # Reading C: S_0 = {c=h(c), h(x:s)=0:1:k(s), k(x:s)=k1(x,s), k1(0,s)=0:1:k(s), k1(1,s)=1:k(s)}
    # Model N_1: [c] = 0:1^w, [h](d:s) = 0:1:phi(s)
    c1 = s_cons(0, S_ONE)
    h1 = lambda s: s_cons(0, s_cons(1, s_phi(s_tl(s))))
    assert c1 == h1(c1)
    # Model N_2: [c] = 0:0:1^w, [h](0:0:1^w) = 0:0:1^w, else 0:1:phi(tl(s))
    c2 = s_cons(0, s_cons(0, S_ONE))
    assert c1 != c2

    def h2(s):
        return c2 if s == c2 else s_cons(0, s_cons(1, s_phi(s_tl(s))))

    def k1_2(d, s):
        return s_cons(0, s_cons(1, s_phi(s))) if d == 0 else s_cons(1, s_phi(s))

    cur = {c2}
    for _ in range(3):
        nxt = set(cur)
        for s in cur:
            nxt.add(s_cons(0, s))
            nxt.add(s_cons(1, s))
            nxt.add(h2(s))
            nxt.add(s_phi(s))
            nxt.add(k1_2(0, s))
            nxt.add(k1_2(1, s))
        cur = nxt
    for s in cur:
        assert count_zeros_at_least(s, 2), f"N_2 term has <2 zeros: {s}"
    assert c1 not in cur
    assert c2 == h2(c2)
    for s in cur:
        for d in (0, 1):
            ds = s_cons(d, s)
            assert ds != c2
            assert h2(ds) == s_cons(0, s_cons(1, s_phi(s)))
            assert s_phi(ds) == k1_2(d, s)
        assert k1_2(0, s) == s_cons(0, s_cons(1, s_phi(s)))
        assert k1_2(1, s) == s_cons(1, s_phi(s))
    print(f"PASS Reading C (S_0 N_1 [c]=0:1^w != N_2 [c]=0:0:1^w; {len(cur)} depth-3 terms in N_2 all have >=2 zeros, avoiding 0:1^w)")

    # Reading B remark on `Fib` (LMCS VoR Sec. 3 p. 8 / Sec. 8 & Ex. 7 pp. 19-21):
    # fib = f(fib), f(x:s) = g(x,s), g(0,s) = 0:1:f(s), g(1,s) = 0:f(s)
    # Coinductive f_fib2: f(0:1^w)=0:1^w, f(0:s)=0:1:f(s) (s!=1^w), f(1:s)=0:f(s).
    fib2 = s_cons(0, S_ONE)

    def f_fib2(s):
        p, q = s
        if q == (1,):
            if not p:
                return S_ZERO  # 1^w -> 0^w
            assert p[-1] == 0  # guaranteed by norm()
            return norm(
                tuple(x for sym in p[:-1] for x in PHI_FIB_TABLE[sym]) + (0,),
                (1,),
            )
        return s_phi_fib(s)

    def g_fib2(d, s):
        return s_cons(0, s_cons(1, f_fib2(s))) if d == 0 else s_cons(0, f_fib2(s))

    curf = {fib2}
    for _ in range(3):
        nxt = set(curf)
        for s in curf:
            nxt.add(s_cons(0, s))
            nxt.add(s_cons(1, s))
            nxt.add(f_fib2(s))
            nxt.add(g_fib2(0, s))
            nxt.add(g_fib2(1, s))
        curf = nxt
    for s in curf:
        assert count_zeros_at_least(s, 1), f"fib2 term has no zero: {s}"
    assert S_ONE not in curf
    assert fib2 == f_fib2(fib2)
    for s in curf:
        for d in (0, 1):
            ds = s_cons(d, s)
            assert ds != fib2
            assert f_fib2(ds) == g_fib2(d, s)
        assert g_fib2(0, s) == s_cons(0, s_cons(1, f_fib2(s)))
        assert g_fib2(1, s) == s_cons(0, f_fib2(s))
    print(f"PASS Reading B remark on fib ([fib]=0:1^w satisfies all 4 rules on {len(curf)} depth-3 ground terms, all containing 0)")


def main():
    test_properness()
    test_reading_a()
    test_reading_c_and_fib_reading_b()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
