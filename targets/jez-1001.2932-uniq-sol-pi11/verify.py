"""Zero-float exact verification script for jez-1001.2932-uniq-sol-pi11.

Verifies all finite combinatorial, number-theoretic, and encoding lemmas used in PROOF.md:
1. Pairing bijection `pair(a, b)` and zigzag bijection `zeta(z)`.
2. Finite triple representation (d, p, F) of ultimately periodic subsets of Z and N,
   including the periodicity preservation bound d' = 16*(d + p + 1), p' = 16*p for sigma(C)
   and (d, p) = (12, 16) for the Lemma 10 right-hand side.
3. Lemma 10 (good_encoding_lemma): exact mod-16 residue forcing, k=0 corner, and
   exhaustive finite-window checks.
4. Lemma 11 (transforming_single_equation_lemma): full Z-track coverage (15/16 tracks),
   target-track isolation (track 11 for +, track 13 for union), and exhaustive testing
   over all 1024 pairs of subsets Y, Z of {-2, -1, 0, 1, 2} (including empty sets).
5. The B in {empty, {0}} reduction gadget for M1 (2^N with {+, dotminus, union}) and
   M2 (2^Z with {+, union}): exact solution-count relation |Sol(E')| = 1 + |Sol(E)| on
   solvable, unsolvable, variable-free, and empty-constant test systems.
6. Explicit derivation-tree evaluator for Mem(e, t, z, X) on test equations, including
   empty constants and truncated subtraction.
"""

from itertools import product

TRACKS_FIXED = frozenset({6, 8, 9, 12})
SHIFT_L10 = frozenset({0, 4, 11})
RHS_TRACKS_L10 = frozenset({0, 1, 3, 4, 6, 7, 8, 9, 10, 12, 13})


def pair(a: int, b: int) -> int:
    assert a >= 0 and b >= 0
    return ((a + b) * (a + b + 1)) // 2 + b


def zeta(z: int) -> int:
    return 2 * z if z >= 0 else -2 * z - 1


def unzeta(n: int) -> int:
    assert n >= 0
    return n // 2 if n % 2 == 0 else -(n + 1) // 2


def mem_up_z(triple: tuple[int, int, frozenset[int]], z: int) -> bool:
    d, p, F = triple
    if -d <= z <= d + p - 1:
        return z in F
    if z >= d + p:
        k = (z - d) // p
        zp = z - k * p
        assert d <= zp <= d + p - 1
        return zp in F
    k = (-d - z + p - 1) // p  # exact ceil((-d - z) / p)
    zp = z + k * p
    assert -d <= zp <= -d + p - 1
    assert zp <= d + p - 1
    return zp in F


def check_bijections() -> None:
    seen = {}
    for a in range(20):
        for b in range(20):
            v = pair(a, b)
            assert v not in seen, f"collision at {v}"
            seen[v] = (a, b)
    # Must cover {0, ..., N-1} without gaps up to diagonal sum 19
    max_diag = 19
    expected = (max_diag + 1) * (max_diag + 2) // 2
    assert set(range(expected)).issubset(seen.keys())
    for z in range(-100, 101):
        n = zeta(z)
        assert n >= 0 and unzeta(n) == z
    for n in range(201):
        assert zeta(unzeta(n)) == n
    print("CHECK 1 (pair & zeta bijections): PASS")


def check_ultimately_periodic_coding() -> None:
    # Check sigma(C) periodicity bound d' = 16*(d + p + 1), p' = 16*p
    cases = [
        (0, 1, frozenset()),               # empty set
        (0, 1, frozenset({0})),            # Z
        (1, 1, frozenset({0})),            # {0}
        (0, 2, frozenset({0})),            # 2Z
        (2, 3, frozenset({-2, 0, 2, 4})),  # general periodic with defect
        (1, 5, frozenset({-1, 1, 4})),     # p > d + 1 corner (tests z = -16p!)
        (3, 4, frozenset({-3, -1, 0, 3, 5})),
    ]
    for d, p, F in cases:
        # Validate F satisfies |n| >= d => (n in C <=> n + p in C) on [-20, 20]
        # First normalize F from a literal periodic predicate on [-d, d+p-1]:
        # Make sure F(-d) agrees with mem(-d + p) if -d + p in (-d, d+p-1)
        F_norm = set(F)
        if -d + p <= d + p - 1 and -d <= -d + p:
            if (-d + p) in F_norm:
                F_norm.add(-d)
            else:
                F_norm.discard(-d)
        triple = (d, p, frozenset(F_norm))
        for n in range(-120, 121):
            if abs(n) >= d:
                assert mem_up_z(triple, n) == mem_up_z(triple, n + p), (triple, n)

        def in_sigma(z: int) -> bool:
            if z == 0:
                return True
            r = z % 16
            if r in TRACKS_FIXED:
                return True
            if r == 13:
                return mem_up_z(triple, (z - 13) // 16)
            return False

        dp = 16 * (d + p + 1)
        pp = 16 * p
        lo = -(dp + pp + 40)
        hi = dp + pp + 40
        for z in range(lo, hi + 1):
            if abs(z) >= dp:
                assert in_sigma(z) == in_sigma(z + pp), (triple, z, dp, pp)
        # Also verify explicit table representation matches in_sigma everywhere in [lo, hi]
        Fp = frozenset(z for z in range(-dp, dp + pp) if in_sigma(z))
        t_sigma = (dp, pp, Fp)
        for z in range(lo, hi + 1):
            assert mem_up_z(t_sigma, z) == in_sigma(z), (triple, z)

    # Check Lemma 10 RHS periodicity with (d, p) = (12, 16)
    def in_rhs_l10(z: int) -> bool:
        return z == 11 or (z % 16) in RHS_TRACKS_L10

    for z in range(-100, 101):
        if abs(z) >= 12:
            assert in_rhs_l10(z) == in_rhs_l10(z + 16), z
    F_rhs = frozenset(z for z in range(-12, 28) if in_rhs_l10(z))
    for z in range(-100, 101):
        assert mem_up_z((12, 16, F_rhs), z) == in_rhs_l10(z), z
    print("CHECK 2 (ultimately periodic triples, sigma(C), Lemma 10 RHS): PASS")


def check_lemma10() -> None:
    # 1. Forward direction mod 16
    assert {(t + s) % 16 for t in TRACKS_FIXED for s in SHIFT_L10} == RHS_TRACKS_L10
    assert {s % 16 for s in SHIFT_L10} - RHS_TRACKS_L10 == {11}
    assert {0, 4}.issubset(RHS_TRACKS_L10)
    assert {(13 + s) % 16 for s in SHIFT_L10}.issubset(RHS_TRACKS_L10)

    # 2. Disallowed residues: every r not in {0,6,8,9,12,13} produces a residue outside RHS_TRACKS_L10
    allowed_all = {0, 6, 8, 9, 12, 13}
    for r in range(16):
        if r not in allowed_all:
            bad = [s for s in SHIFT_L10 if (r + s) % 16 not in RHS_TRACKS_L10]
            assert bad, f"residue {r} unexpectedly allowed"

    # 3. Residue 0: 16k + 11 in RHS iff k = 0
    assert 11 not in RHS_TRACKS_L10
    assert 11 in SHIFT_L10

    # 4. Unique forcing of 0 (via 11) and tracks {6,8,9,12} (via 6,3,9,7), even including r=0
    for target_mod, unique_pair in [
        (11, (0, 11)),
        (6, (6, 0)),
        (3, (8, 11)),
        (9, (9, 0)),
        (7, (12, 11)),
    ]:
        hits = [(r, s) for r in allowed_all for s in SHIFT_L10 if (r + s) % 16 == target_mod]
        assert hits == [unique_pair], (target_mod, hits)

    # 5. Concrete window check: test exact equality on [-32, 31] for valid sigma(S) and
    # single-bit perturbations (deletions from fixed tracks/{0}, insertions in disallowed residues or 16k).
    def sigma_win(S: set[int], lo: int = -4, hi: int = 4) -> set[int]:
        res = {0}
        for k in range(lo, hi + 1):
            for t in TRACKS_FIXED:
                res.add(16 * k + t)
        for n in S:
            res.add(16 * n + 13)
        return res

    def add_shift_win(X: set[int]) -> set[int]:
        return {x + s for x in X for s in SHIFT_L10}

    rhs_win = {z for z in range(-32, 32) if z == 11 or (z % 16) in RHS_TRACKS_L10}
    base_S = {-2, 0, 1}
    base_X = sigma_win(base_S, lo=-4, hi=4)
    assert ({z for z in add_shift_win(base_X) if -32 <= z < 32}) == rhs_win
    # Every deletion of a fixed element in [-24, 16] breaks equality on [-32, 31]
    for x in sorted(base_X):
        if -24 <= x <= 16 and (x == 0 or (x % 16) in TRACKS_FIXED):
            bad_X = base_X - {x}
            assert {z for z in add_shift_win(bad_X) if -32 <= z < 32} != rhs_win, f"deletion {x} not caught"
    # Every insertion of a disallowed element in [-16, 16] breaks equality on [-32, 31]
    for x in range(-16, 17):
        if x not in base_X and (x % 16) != 13:
            bad_X = base_X | {x}
            assert {z for z in add_shift_win(bad_X) if -32 <= z < 32} != rhs_win, f"insertion {x} not caught"
    print("CHECK 3 (Lemma 10 mod-16 forcing & window perturbations): PASS")


def check_lemma11() -> None:
    # 1. Track coverage on all of Z using fixed+fixed and {0}+fixed (and fixed+{0})
    for name, extra, target in [("ADD", (0, 1), 11), ("UNION", (0, 2), 13)]:
        cov = set()
        for a in TRACKS_FIXED:
            for b in TRACKS_FIXED:
                for e in extra:
                    cov.add((a + b + e) % 16)
            for e in extra:
                cov.add((0 + a + e) % 16)
        assert cov == set(range(16)) - {target}, (name, cov)
        # Ensure nothing else hits target track
        assert all((0 + 0 + e) % 16 != target for e in extra)
        assert all((a + 13 + e) % 16 != target for a in TRACKS_FIXED for e in extra)
        hits_0s = [(0, 13, e) for e in extra if (0 + 13 + e) % 16 == target]
        hits_ss = [(13, 13, e) for e in extra if (13 + 13 + e) % 16 == target]
        if name == "ADD":
            assert hits_0s == [] and hits_ss == [(13, 13, 1)]
        else:
            assert hits_0s == [(0, 13, 0)] and hits_ss == []

    # 2. Exhaustive test over all 32*32 = 1024 pairs Y, Z subset {-2,-1,0,1,2}
    # Check track 11 (for +) on k in [-3, 5] and track 13 (for union) on k in [-2, 2],
    # plus all non-target tracks in [-32, 32] (using window lo=-6, hi=6 so boundary wraps don't leak).
    def sigma_win(S: set[int]) -> set[int]:
        res = {0}
        for k in range(-6, 7):
            for t in TRACKS_FIXED:
                res.add(16 * k + t)
        for n in S:
            res.add(16 * n + 13)
        return res

    def add3(A: set[int], B: set[int], C: tuple[int, ...]) -> set[int]:
        return {a + b + c for a in A for b in B for c in C}

    dom = [-2, -1, 0, 1, 2]
    all_subs = [set(v) for mask in range(1 << len(dom)) for v in [[dom[i] for i in range(len(dom)) if (mask >> i) & 1]]]
    sig_map = {frozenset(S): sigma_win(S) for S in all_subs}
    sig_zero = sig_map[frozenset({0})]
    non_11 = {z for z in range(-48, 80) if (z % 16) != 11}
    non_13 = {z for z in range(-48, 80) if (z % 16) != 13}

    for Y in all_subs:
        sY = sig_map[frozenset(Y)]
        for Z in all_subs:
            sZ = sig_map[frozenset(Z)]
            # Addition encoding
            lhs_add = add3(sY, sZ, (0, 1))
            assert non_11.issubset(lhs_add)
            ext_add = {(z - 11) // 16 - 1 for z in lhs_add if (z % 16) == 11}
            assert ext_add == {y + z for y in Y for z in Z}
            # Union encoding
            lhs_uni = add3(sY, sZ, (0, 2))
            assert non_13.issubset(lhs_uni)
            ext_uni = {(z - 13) // 16 for z in lhs_uni if (z % 16) == 13}
            assert ext_uni == (Y | Z)
    # Check RHS for addition (sigma(X) + sigma({0}) + {0, 1}) and union (sigma(X) + sigma(X) + {0, 2})
    for X in all_subs:
        sX = sig_map[frozenset(X)]
        rhs_add = add3(sX, sig_zero, (0, 1))
        assert non_11.issubset(rhs_add)
        assert {(z - 11) // 16 - 1 for z in rhs_add if (z % 16) == 11} == X
        rhs_uni = add3(sX, sX, (0, 2))
        assert non_13.issubset(rhs_uni)
        assert {(z - 13) // 16 for z in rhs_uni if (z % 16) == 13} == X
    print("CHECK 4 (Lemma 11 coverage & 1024/1024 exhaustive subset pairs): PASS")


def eval_expr(expr, env: dict[str, frozenset[int]], domain: frozenset[int], mode: str) -> frozenset[int]:
    kind = expr[0]
    if kind == "const":
        return expr[1]
    if kind == "var":
        return env[expr[1]]
    if kind == "union":
        return eval_expr(expr[1], env, domain, mode) | eval_expr(expr[2], env, domain, mode)
    if kind == "add":
        A = eval_expr(expr[1], env, domain, mode)
        B = eval_expr(expr[2], env, domain, mode)
        return frozenset(a + b for a in A for b in B if (a + b) in domain)
    if kind == "dotminus":
        assert mode == "N"
        A = eval_expr(expr[1], env, domain, mode)
        B = eval_expr(expr[2], env, domain, mode)
        return frozenset(a - b for a in A for b in B if a >= b and (a - b) in domain)
    raise ValueError(kind)


def transform_expr(expr):
    kind = expr[0]
    if kind == "const":
        return ("add", expr, ("var", "__B__"))
    if kind == "var":
        return expr
    return (kind, transform_expr(expr[1]), transform_expr(expr[2]))


def eval_tree(expr, z: int, env: dict[str, frozenset[int]], domain: frozenset[int], mode: str) -> bool:
    """Explicit membership derivation-tree semantics (matches Mem_M in PROOF.md §1.2)."""
    kind = expr[0]
    if kind == "const":
        return z in expr[1]
    if kind == "var":
        return z in env[expr[1]]
    if kind == "union":
        return eval_tree(expr[1], z, env, domain, mode) or eval_tree(expr[2], z, env, domain, mode)
    if kind == "add":
        return any(
            (z - u) in domain and eval_tree(expr[1], u, env, domain, mode) and eval_tree(expr[2], z - u, env, domain, mode)
            for u in domain
        )
    if kind == "dotminus":
        assert mode == "N"
        return any(
            u >= z and (u - z) in domain and eval_tree(expr[1], u, env, domain, mode) and eval_tree(expr[2], u - z, env, domain, mode)
            for u in domain
        )
    raise ValueError(kind)


def check_reduction_gadget_and_trees() -> None:
    empty = frozenset()
    zero = frozenset({0})

    for mode, dom_list in [("Z", [-1, 0, 1]), ("N", [0, 1, 2])]:
        domain = frozenset(dom_list)
        all_sets = [frozenset(dom_list[i] for i in range(len(dom_list)) if (m >> i) & 1) for m in range(1 << len(dom_list))]

        systems = [
            # (name, vars, eqs)
            ("unsat_const", ["X"], [(("const", zero), ("const", empty))]),
            ("unsat_no_vars", [], [(("const", zero), ("const", empty))]),
            ("sat_no_vars", [], [(("const", zero), ("const", zero))]),
            ("sat_unique", ["X"], [(("var", "X"), ("const", zero))]),
            ("sat_multi", ["X", "Y"], [(("union", ("var", "X"), ("var", "Y")), ("const", zero))]),
            (
                "sat_arith_N" if mode == "N" else "sat_arith_Z",
                ["X"],
                [
                    (
                        ("dotminus", ("var", "X"), ("const", frozenset({1})))
                        if mode == "N"
                        else ("add", ("var", "X"), ("const", frozenset({-1}))),
                        ("const", zero),
                    )
                ],
            ),
            ("unsat_empty_eq", ["X"], [(("union", ("var", "X"), ("const", zero)), ("const", empty))]),
        ]

        for name, vs, eqs in systems:
            # Verify derivation-tree semantics agrees with direct eval_expr on sample env
            sample_env = {v: domain for v in vs}
            for lhs, rhs in eqs:
                for ex in (lhs, rhs):
                    val = eval_expr(ex, sample_env, domain, mode)
                    for z in domain:
                        assert eval_tree(ex, z, sample_env, domain, mode) == (z in val)

            # Count solutions of E
            sol_E = []
            for tup in product(all_sets, repeat=len(vs)):
                env = dict(zip(vs, tup))
                if all(eval_expr(l, env, domain, mode) == eval_expr(r, env, domain, mode) for l, r in eqs):
                    sol_E.append(env)

            # Construct E' with __B__
            eqs_p = [
                (("union", ("var", "__B__"), ("const", zero)), ("const", zero)),
            ]
            for v in vs:
                bu = ("add", ("var", "__B__"), ("const", domain))
                eqs_p.append((("union", ("var", v), bu), bu))
            for l, r in eqs:
                eqs_p.append((transform_expr(l), transform_expr(r)))

            # Count solutions of E'
            sol_Ep = []
            for b in all_sets:
                for tup in product(all_sets, repeat=len(vs)):
                    env = dict(zip(vs, tup))
                    env["__B__"] = b
                    if all(eval_expr(l, env, domain, mode) == eval_expr(r, env, domain, mode) for l, r in eqs_p):
                        sol_Ep.append(env)

            assert len(sol_Ep) == 1 + len(sol_E), (mode, name, len(sol_E), len(sol_Ep))
            # Check unique solution iff E has no solution
            assert (len(sol_Ep) == 1) == (len(sol_E) == 0), (mode, name)
            # Check the extra solution is all-empty
            all_empty_env = {"__B__": empty, **{v: empty for v in vs}}
            assert all_empty_env in sol_Ep
    print("CHECK 5 (B-gadget |Sol(E')| = 1 + |Sol(E)| & derivation trees, M1 & M2): PASS")


def main() -> None:
    check_bijections()
    check_ultimately_periodic_coding()
    check_lemma10()
    check_lemma11()
    check_reduction_gadget_and_trees()
    print("PASS")


if __name__ == "__main__":
    main()
