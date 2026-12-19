"""Zero-float, zero-Div standalone verifier for targets/kullmann-1408.0629-extrSED.

Verifies Theorem 1 and the infinite family {F_s}_{s >= 0} refuting Question que:extrSED
(arXiv:1408.0629v5, L4072-4074): at k = 6 (where mnM(6) = mnM_h(6) = 8 by thm:supminvdegk6),
F_0 is in UHIT' cap SMU' cap MU' cap VMU with n = 5, c = 11, delta = 6, minvdeg = 8,
and surp(F_0) = 5 < 6 (witness U = {3, 4, 5}), hence F_0 is NOT in SED.
"""

from itertools import combinations


def build_Fs(s):
    n = 5 + s
    clauses = [
        frozenset({1, 2}),
        frozenset({-1, 2}),
        frozenset({1, -2}),
    ]
    for j in range(1, s + 1):
        w = 5 + j
        prev_neg = {- (5 + t) for t in range(1, j)}
        clauses.append(frozenset({w, -1, -2} | prev_neg))
    pad = {-1, -2} | {-(5 + t) for t in range(1, s + 1)}
    for mask in range(8):
        d = {(3 + b) if (mask & (1 << b)) else -(3 + b) for b in range(3)}
        clauses.append(frozenset(d | pad))
    return n, clauses


def eval_clause(cl, mask):
    for lit in cl:
        bit = (mask >> (abs(lit) - 1)) & 1
        if (lit > 0 and bit == 1) or (lit < 0 and bit == 0):
            return True
    return False


def verify_Fs(s):
    n, cls = build_Fs(s)
    c = len(cls)
    assert c == 11 + s
    assert len(set(cls)) == c
    assert c - n == 6

    # 1. Clash-free clauses covering exactly {1..n}
    used = set()
    for cl in cls:
        vs = {abs(lit) for lit in cl}
        assert len(vs) == len(cl) and len(cl) >= 2
        used |= vs
    assert used == set(range(1, n + 1))

    # 2. Pairwise clashing (hitting)
    for i in range(c):
        for j in range(i + 1, c):
            assert any(-lit in cls[j] for lit in cls[i]), f"not hitting: {cls[i]} vs {cls[j]}"

    # 3. Exhaustive check over all 2^n assignments: each falsifies a UNIQUE clause,
    #    and every clause is falsified by at least one assignment (=> UHIT & MU & SMU).
    falsified_counts = [0] * c
    for mask in range(1 << n):
        bad = [i for i, cl in enumerate(cls) if not eval_clause(cl, mask)]
        assert len(bad) == 1, f"s={s}, mask={mask}: bad={bad}"
        falsified_counts[bad[0]] += 1
    assert all(cnt >= 1 for cnt in falsified_counts)

    # 4. Exact weight sum check (multiplied by 2^n)
    assert sum(1 << (n - len(cl)) for cl in cls) == (1 << n)

    # 5. Saturation check (adding any literal of unused variable gives a model)
    for i, cl in enumerate(cls):
        cl_vars = {abs(lit) for lit in cl}
        # Pick an assignment falsifying cl
        bad_mask = next(m for m in range(1 << n) if not eval_clause(cl, m))
        for v in range(1, n + 1):
            if v in cl_vars:
                continue
            for lit in (v, -v):
                # Flip bit v-1 if needed to satisfy lit; since F is hitting, all other clauses remain satisfied!
                bit = 1 if lit > 0 else 0
                m2 = (bad_mask & ~(1 << (v - 1))) | (bit << (v - 1))
                assert eval_clause(cl | {lit}, m2)
                for j, other in enumerate(cls):
                    if j != i:
                        assert eval_clause(other, m2)

    # 6. Degrees and nonsingularity (for s = 0)
    vdegs = [sum(1 for cl in cls if v in cl or -v in cl) for v in range(1, n + 1)]
    ldegs = [(sum(1 for cl in cls if v in cl), sum(1 for cl in cls if -v in cl)) for v in range(1, n + 1)]
    assert min(vdegs) == 8
    assert vdegs[0] == 11 + s and vdegs[1] == 11 + s
    assert vdegs[2] == 8 and vdegs[3] == 8 and vdegs[4] == 8
    if s == 0:
        assert all(p >= 2 and ng >= 2 for p, ng in ldegs)
        assert vdegs == [11, 11, 8, 8, 8]
        assert ldegs == [(2, 9), (2, 9), (4, 4), (4, 4), (4, 4)]

    # 7. VMU check (removing all clauses containing any single variable v leaves SAT)
    for v in range(1, n + 1):
        rem = [cl for cl in cls if v not in cl and -v not in cl]
        assert any(all(eval_clause(cl, m) for cl in rem) for m in range(1 << n))

    # 8. Exact surplus via multi-clause-set restriction F[V'] (def:surp, L2578-2583)
    surp = min(
        sum(1 for cl in cls if any(abs(lit) in sub for lit in cl)) - len(sub)
        for r in range(1, n + 1)
        for sub in combinations(range(1, n + 1), r)
    )
    witness_u = {3, 4, 5}
    d_u = sum(1 for cl in cls if any(abs(lit) in witness_u for lit in cl)) - len(witness_u)
    assert d_u == 5
    assert surp == 5 < 6

    print(
        f"[PASS] F_{s}: n={n}, c={c}, delta=6, minvdeg=8=mnM(6), "
        f"surp={surp} < 6 (witness U={{3,4,5}}), vdegs={vdegs}, nonsing={s == 0}"
    )


def main():
    for s in range(0, 5):
        verify_Fs(s)
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
