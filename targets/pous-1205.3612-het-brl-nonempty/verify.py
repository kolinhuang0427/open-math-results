"""Exact zero-float verifier for targets/pous-1205.3612-het-brl-nonempty/.

Verifies:
  1. Theorem 1 counterexample L(x, z) = 0 (and 1-variable z = top_{A,B}):
     - Holds on ALL homogeneous binary relations over |X| = 0, 1, 2 (exhaustive).
     - Verifies top_X \\ 1_X == empty for |X| = 2, 3, 4, 5 (and tests 512 rels at |X| = 3).
     - Fails on non-empty heterogeneous A={0}, B={0,1}, x=z={(0,0)} (and z=top_{A,B}),
       producing {(0,0),(0,1)} != empty.
  2. Corollary (0-free variant L'(x, y, z) <= top_{A,B} . y):
     - Holds on ALL (x, y, z) over |X| = 0 (1), |X| = 1 (8), |X| = 2 (4,096).
     - Fails on A={0}, B={0,1}, x=z={(0,0)}, y=empty.
  3. Theorem 2 (1-free Cartesian-product lift):
     - Verifies exact preservation of 0, top, join, meet, comp, lres, rres, conv
       and injectivity on A={0}, B={0,1}, C={0,1,2}.
     - Verifies lift_{A,A}(1_A) != 1_X (pinpointing 1 as the exact boundary).
"""

from itertools import combinations


def bot():
    return frozenset()


def top(A, B):
    return frozenset((a, b) for a in A for b in B)


def one(A):
    return frozenset((a, a) for a in A)


def comp(R, S):
    return frozenset((a, c) for (a, b) in R for (b2, c) in S if b == b2)


def conv(R):
    return frozenset((b, a) for (a, b) in R)


def lres(T, R, A, B, C):
    """T subset A x B, R subset A x C => T \\ R subset B x C (Pous 2012, p. 16)."""
    return frozenset(
        (b, c) for b in B for c in C if all((a, c) in R for a in A if (a, b) in T)
    )


def rres(R, T, A, B, C):
    """R subset A x C, T subset B x C => R / T subset A x B."""
    return frozenset(
        (a, b) for a in A for b in B if all((a, c) in R for c in C if (b, c) in T)
    )


def eval_L(A, B, x, z):
    """(top_{A,A} \\ 1_A) . z . (x /\\ 1_B) . top_{B,B} . ((x /\\ 1_B) \\ 0_{B,B})."""
    dA = lres(top(A, A), one(A), A, A, A)
    u = x & one(B)
    u0 = lres(u, bot(), B, B, B)
    return comp(comp(comp(comp(dA, z), u), top(B, B)), u0)


def eval_L_prime(A, B, x, y, z):
    """0-free variant: (top_{A,A} \\ 1_A) . z . (x /\\ 1_B) . top_{B,B} . ((x /\\ 1_B) \\ y)."""
    dA = lres(top(A, A), one(A), A, A, A)
    u = x & one(B)
    uy = lres(u, y, B, B, B)
    return comp(comp(comp(comp(dA, z), u), top(B, B)), uy)


def all_rels(A, B):
    pairs = [(a, b) for a in A for b in B]
    out = []
    for r in range(len(pairs) + 1):
        for c in combinations(pairs, r):
            out.append(frozenset(c))
    return out


def main():
    # 1. Exhaustive check of Theorem 1 on homogeneous |X| = 0, 1, 2
    for n in (0, 1, 2):
        X = tuple(range(n))
        rels = all_rels(X, X)
        cnt = 0
        for x in rels:
            for z in rels:
                assert eval_L(X, X, x, z) == bot(), (n, x, z)
                cnt += 1
            # 1-variable version (z = top_{X,X})
            assert eval_L(X, X, x, top(X, X)) == bot(), (n, x)
        print(f"OK hom |X|={n}: L(x,z)=0 holds for all {cnt} (x,z) pairs (and z=top).")

    # Verify top_X \ 1_X == empty for |X| = 2, 3, 4, 5, plus all 512 rels at |X| = 3
    for n in (2, 3, 4, 5):
        X = tuple(range(n))
        assert lres(top(X, X), one(X), X, X, X) == bot(), n
    X3 = (0, 1, 2)
    r3_all = all_rels(X3, X3)
    assert len(r3_all) == 512
    for x in r3_all:
        assert eval_L(X3, X3, x, top(X3, X3)) == bot(), x
    print("OK hom |X|=2..5: top_X\\1_X == empty; all 512 x at |X|=3 satisfy L(x,top)=0.")

    # Non-empty heterogeneous counterexample: A={0}, B={0,1}, x={(0,0)}, z={(0,0)} or top_{A,B}
    A, B = (0,), (0, 1)
    assert len(A) >= 1 and len(B) >= 1
    x0 = frozenset([(0, 0)])
    z0 = frozenset([(0, 0)])
    res_2var = eval_L(A, B, x0, z0)
    res_1var = eval_L(A, B, x0, top(A, B))
    expected = frozenset([(0, 0), (0, 1)])
    assert res_2var == expected and res_2var != bot()
    assert res_1var == expected and res_1var != bot()
    # Also check each intermediate step explicitly
    assert lres(top(A, A), one(A), A, A, A) == frozenset([(0, 0)])
    assert comp(frozenset([(0, 0)]), z0) == frozenset([(0, 0)])
    assert (x0 & one(B)) == frozenset([(0, 0)])
    assert comp(x0 & one(B), top(B, B)) == frozenset([(0, 0), (0, 1)])
    assert lres(x0 & one(B), bot(), B, B, B) == frozenset([(1, 0), (1, 1)])
    print(f"OK het (|A|=1, |B|=2): L(x0,z0) = L(x0,top) = {sorted(res_2var)} != empty.")

    # 2. Exhaustive check of 0-free Corollary on |X| = 0, 1, 2
    for n in (0, 1, 2):
        X = tuple(range(n))
        rels = all_rels(X, X)
        cnt = 0
        tXX = top(X, X)
        for x in rels:
            for y in rels:
                rhs = comp(tXX, y)
                for z in rels:
                    assert eval_L_prime(X, X, x, y, z) <= rhs, (n, x, y, z)
                    cnt += 1
        print(f"OK 0-free hom |X|={n}: L'(x,y,z) <= top.y holds for all {cnt} triples.")
    assert not (eval_L_prime(A, B, x0, bot(), z0) <= comp(top(A, B), bot()))
    print("OK 0-free het (|A|=1, |B|=2): L'(x0,empty,z0) not <= top.empty.")

    # 3. Theorem 2: 1-free Cartesian-product lift on A={0}, B={0,1}, C={0,1,2}
    sets = ((0,), (0, 1), (0, 1, 2))
    X = tuple((a, b, c) for a in sets[0] for b in sets[1] for c in sets[2])
    assert len(X) == 6

    def lift(R, i, j):
        return frozenset((p, q) for p in X for q in X if (p[i], q[j]) in R)

    R_ab = frozenset([(0, 1)])
    S_ab = frozenset([(0, 0)])
    T_bc = frozenset([(0, 2), (1, 0)])
    U_ac = frozenset([(0, 0), (0, 1)])
    # Constants 0 and top
    for i in range(3):
        for j in range(3):
            assert lift(bot(), i, j) == bot()
            assert lift(top(sets[i], sets[j]), i, j) == top(X, X)
    # Join, meet, composition, residuals, converse
    assert lift(R_ab | S_ab, 0, 1) == (lift(R_ab, 0, 1) | lift(S_ab, 0, 1))
    assert lift(R_ab & S_ab, 0, 1) == (lift(R_ab, 0, 1) & lift(S_ab, 0, 1))
    assert lift(comp(R_ab, T_bc), 0, 2) == comp(lift(R_ab, 0, 1), lift(T_bc, 1, 2))
    assert lift(lres(R_ab, U_ac, sets[0], sets[1], sets[2]), 1, 2) == lres(
        lift(R_ab, 0, 1), lift(U_ac, 0, 2), X, X, X
    )
    assert lift(rres(U_ac, T_bc, sets[0], sets[1], sets[2]), 0, 1) == rres(
        lift(U_ac, 0, 2), lift(T_bc, 1, 2), X, X, X
    )
    assert lift(conv(T_bc), 2, 1) == conv(lift(T_bc, 1, 2))
    # Injectivity (check on all 4 subsets of A x B)
    lifted = {lift(r, 0, 1) for r in all_rels(sets[0], sets[1])}
    assert len(lifted) == 4
    # Boundary check: 1_A does NOT lift to 1_X (since |X| = 6 > 1 = |A|)
    assert lift(one(sets[0]), 0, 0) == top(X, X) != one(X)
    print("OK Thm 2: 1-free lift preserves all ops {0,top,join,meet,comp,lres,rres,conv}; lift(1_A) != 1_X.")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
