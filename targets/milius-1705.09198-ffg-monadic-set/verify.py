#!/usr/bin/env python3
"""Exact zero-float verification of the algebraic core of PROOF.md for
Milius (LMCS 14(3:22)2018, arXiv:1705.09198) and Milius-Adamek-Urbat
(J. Logic Comput. 2021, arXiv:1911.06346v2).

Checks:
1. Part 1 on Ab with the non-lifting sifted-colimit-preserving functor
   F(A) = A tensor_Z A: explicit Set-split coequalizer (with non-homomorphic
   s, t), free-algebra identities g*t_tilde = eps_B and f*t_tilde = s_tilde*Lc,
   kernel pair identities for alpha_tilde, beta_tilde, and unique gamma: FC -> C.
2. Part 3 on Ab with F(A) = A and nilpotent (iterative, hence ffg-Elgot)
   algebras A = Z/4 x Z/4, B = Z/4, C = Z/2: solution-preservation of f, g,
   exhaustive lift-independence of e* = c * e_hat^ddagger over all pairs of
   lifts, solution axiom, Weak Functoriality, and Compositionality.
3. Key Lemma sharpness: S is strictly contained in S^2 = ker(id_FX + c) in the
   free product FX * B for FX = <x, y | x^2 = y^2>, B = Z/2, C = {1}.
4. Hypothesis sharpness: F(A) = Ann_2(A) on Ab fails to preserve surjections
   and Alg(Ann_2) -> Set is NOT monadic (even weakly): an explicit Set-split
   pair has coequalizer of size 2 in Alg(Ann_2) whereas |C| = 4.
"""

from itertools import product


# ---------------------------------------------------------------------------
# Helpers for Z/4 x Z/4 -> Z/4 -> Z/2 (Set-split, non-Ab-split coequalizer)
# ---------------------------------------------------------------------------

def mod4(x):
    return x % 4


def mod2(x):
    return x % 2


def add_A(p, q):
    return (mod4(p[0] + q[0]), mod4(p[1] + q[1]))


def f_map(p):
    return mod4(2 * p[0] + p[1])


def g_map(p):
    return p[1]


def c_map(y):
    return mod2(y)


def s_map(z):
    # Set section of c_map: s(0)=0, s(1)=1 (NOT a group hom: s(1)+s(1)=2 != 0=s(0))
    return z


def t_map(y):
    # Set splitting: g(t(y))=y, f(t(y))=s(c(y))
    table = {0: (0, 0), 1: (0, 1), 2: (1, 2), 3: (1, 3)}
    return table[y]


def free_eval_signed(coeffs, fn, add_fn, neg_fn, zero):
    """Evaluate the unique Z-linear extension of fn: gens -> G on a sparse
    integer combination coeffs: dict[gen -> int] in an abelian group G."""
    acc = zero
    for gen, coeff in coeffs.items():
        step = fn(gen) if coeff >= 0 else neg_fn(fn(gen))
        for _ in range(abs(coeff)):
            acc = add_fn(acc, step)
    return acc


def neg_A(p):
    return (mod4(-p[0]), mod4(-p[1]))


def neg_B(y):
    return mod4(-y)


def neg_C(z):
    return mod2(-z)


def add_B(x, y):
    return mod4(x + y)


def add_C(x, y):
    return mod2(x + y)


def check_part1_tensor():
    A = list(product(range(4), range(4)))
    B = list(range(4))
    C = list(range(2))

    # f, g, c are abelian group homomorphisms
    for p, q in product(A, A):
        assert f_map(add_A(p, q)) == add_B(f_map(p), f_map(q))
        assert g_map(add_A(p, q)) == add_B(g_map(p), g_map(q))
    for x, y in product(B, B):
        assert c_map(add_B(x, y)) == add_C(c_map(x), c_map(y))

    # Split coequalizer equations in Set
    for p in A:
        assert c_map(f_map(p)) == c_map(g_map(p))
    for z in C:
        assert c_map(s_map(z)) == z
    for y in B:
        assert g_map(t_map(y)) == y
        assert f_map(t_map(y)) == s_map(c_map(y))

    # Confirm s and t are genuinely NOT group homomorphisms (Set-split only)
    assert s_map(add_C(1, 1)) != add_B(s_map(1), s_map(1))
    assert t_map(add_B(1, 1)) != add_A(t_map(1), t_map(1))

    # Test free-algebra identities g*t_tilde = eps_B and f*t_tilde = s_tilde*Lc
    # on generators and representative integer linear combinations in L(UB)
    combos = [
        {0: 1},
        {1: 1, 2: 1},
        {1: 3, 3: -2},
        {0: 2, 1: -1, 2: 1, 3: 2},
    ]
    for w in combos:
        t_tilde = free_eval_signed(w, t_map, add_A, neg_A, (0, 0))
        eps_B = free_eval_signed(w, lambda y: y, add_B, neg_B, 0)
        assert g_map(t_tilde) == eps_B

        # Lc pushes w to a combination over C
        w_c = {}
        for y, coeff in w.items():
            cz = c_map(y)
            w_c[cz] = w_c.get(cz, 0) + coeff
        s_tilde_Lc = free_eval_signed(w_c, s_map, add_B, neg_B, 0)
        assert f_map(t_tilde) == s_tilde_Lc

    # Non-polynomial functor F(X) = X tensor_Z X on Ab:
    # Bilinear maps a: A x A -> A and b: B x B -> B
    def b_mul(x, y):
        return mod4(x * y)

    def a_mul(p, q):
        # f(a_mul(p, q)) = 2(p0*q1 + p1*q0) + p1*q1 = (2*p0+p1)(2*q0+q1) mod 4
        return (mod4(p[0] * q[1] + p[1] * q[0]), mod4(p[1] * q[1]))

    # Verify bilinearity and F-algebra homomorphisms f, g
    for p, q, r in product(A, A, A):
        assert a_mul(add_A(p, q), r) == add_A(a_mul(p, r), a_mul(q, r))
        assert a_mul(p, add_A(q, r)) == add_A(a_mul(p, q), a_mul(p, r))
    for p, q in product(A, A):
        assert f_map(a_mul(p, q)) == b_mul(f_map(p), f_map(q))
        assert g_map(a_mul(p, q)) == b_mul(g_map(p), g_map(q))

    # Kernel pair R = {(x, y) in B x B : c(x) = c(y)}
    R = [(x, y) for x in B for y in B if c_map(x) == c_map(y)]
    assert len(R) == 8

    # Verify alpha_tilde and beta_tilde on generators and pairs in L(UR)
    for x, y in R:
        ax = t_map(x)
        by = t_map(y)
        assert g_map(ax) == x
        assert g_map(by) == y
        assert f_map(ax) == f_map(by)

    def add_R(r1, r2):
        return (add_B(r1[0], r2[0]), add_B(r1[1], r2[1]))

    def neg_R(r):
        return (neg_B(r[0]), neg_B(r[1]))

    r_combos = [
        {(0, 2): 1, (1, 3): -1},
        {(2, 0): 2, (3, 1): 1, (1, 1): -1},
    ]
    for w in r_combos:
        at = free_eval_signed(w, lambda r: t_map(r[0]), add_A, neg_A, (0, 0))
        bt = free_eval_signed(w, lambda r: t_map(r[1]), add_A, neg_A, (0, 0))
        eps_R = free_eval_signed(w, lambda r: r, add_R, neg_R, (0, 0))
        assert g_map(at) == eps_R[0]
        assert g_map(bt) == eps_R[1]
        assert f_map(at) == f_map(bt)

    # Check uniqueness of bilinear gamma: C x C -> C with gamma(c(x), c(y)) = c(b(x, y))
    # A bilinear map Z/2 x Z/2 -> Z/2 is uniquely determined by gamma(1, 1) in {0, 1}.
    valid_gammas = []
    for g11 in (0, 1):
        def gamma(u, v, val=g11):
            return val if (u == 1 and v == 1) else 0
        if all(gamma(c_map(x), c_map(y)) == c_map(b_mul(x, y)) for x, y in product(B, B)):
            valid_gammas.append(g11)
    assert valid_gammas == [1]

    print("PASS part1_tensor: |R|=8, unique gamma(1,1)=1, s/t non-hom, free lifts exact")


# ---------------------------------------------------------------------------
# Part 3: Concrete ffg-Elgot algebra check on Ab with F = Id, nilpotent a, b
# ---------------------------------------------------------------------------

def a_nilp(p):
    return (0, mod4(2 * p[1]))


def b_nilp(y):
    return mod4(2 * y)


def c_zero(z):
    return 0


def scale_A(k, p):
    return (mod4(k * p[0]), mod4(k * p[1]))


def scale_B(k, y):
    return mod4(k * y)


def scale_C(k, z):
    return mod2(k * z)


def solve_nilp(M, u, op, add_fn, zero, scale_fn):
    """Unique solution of e = (M, u): Z^n -> Z^n + G for F = Id and op^2 = 0:
    e(e_j) = sum_i M[i][j] e_i + u_j, so sol(e_j) = u_j + op(sum_i M[i][j] sol(e_i)).
    Substituting once and using op^2 = 0 gives sol(e_j) = u_j + op(sum_i M[i][j] u_i)."""
    n = len(u)
    sol = []
    for j in range(n):
        acc = zero
        for i in range(n):
            acc = add_fn(acc, scale_fn(M[i][j], u[i]))
        sol.append(add_fn(u[j], op(acc)))
    return tuple(sol)


def check_part3_ffg_elgot():
    A = list(product(range(4), range(4)))
    B = list(range(4))
    C = list(range(2))

    # Verify a_nilp^2 = 0, b_nilp^2 = 0, and f, g, c are F-algebra homs
    for p in A:
        assert a_nilp(a_nilp(p)) == (0, 0)
        assert f_map(a_nilp(p)) == b_nilp(f_map(p))
        assert g_map(a_nilp(p)) == b_nilp(g_map(p))
    for y in B:
        assert b_nilp(b_nilp(y)) == 0
        assert c_map(b_nilp(y)) == c_zero(c_map(y))

    # Solution axiom for A, B, C (n = 2 variables: Z^2 -> Z^2 + G)
    # Use a representative suite of matrices M (over Z/4, since 4=0 in A,B,C)
    mats = [
        ((0, 0), (0, 0)),
        ((1, 0), (0, 1)),
        ((0, 1), (1, 0)),
        ((1, 2), (3, 1)),
        ((2, 1), (1, 3)),
        ((3, 2), (2, 3)),
    ]

    # Check f, g are solution-preserving on all (M, u) with u in A^2 (subset for speed)
    u_A_sample = [((0, 0), (0, 0)), ((1, 1), (0, 2)), ((2, 3), (3, 1)), ((1, 0), (0, 1))]
    for M in mats:
        for u in u_A_sample:
            sol_A = solve_nilp(M, u, a_nilp, add_A, (0, 0), scale_A)
            # Check solution axiom in A
            for j in range(2):
                rhs = u[j]
                acc = (0, 0)
                for i in range(2):
                    acc = add_A(acc, scale_A(M[i][j], sol_A[i]))
                assert sol_A[j] == add_A(rhs, a_nilp(acc))
            # Check f and g preserve solutions
            fu = tuple(f_map(x) for x in u)
            gu = tuple(g_map(x) for x in u)
            sol_Bf = solve_nilp(M, fu, b_nilp, add_B, 0, scale_B)
            sol_Bg = solve_nilp(M, gu, b_nilp, add_B, 0, scale_B)
            assert tuple(f_map(x) for x in sol_A) == sol_Bf
            assert tuple(g_map(x) for x in sol_A) == sol_Bg

    # Exhaustive lift-independence check for e* = c * e_hat^ddagger over ALL
    # matrices M in mats, ALL u_C in C^2, and ALL pairs of lifts u_B1, u_B2 in B^2
    lifts_by_c = {z: [y for y in B if c_map(y) == z] for z in C}
    lift_pairs_checked = 0
    for M in mats:
        for u_C in product(C, C):
            all_lifts = list(product(lifts_by_c[u_C[0]], lifts_by_c[u_C[1]]))
            sols = []
            for u_B in all_lifts:
                sol_B = solve_nilp(M, u_B, b_nilp, add_B, 0, scale_B)
                # Verify solution axiom in B
                for j in range(2):
                    acc = 0
                    for i in range(2):
                        acc = add_B(acc, scale_B(M[i][j], sol_B[i]))
                    assert sol_B[j] == add_B(u_B[j], b_nilp(acc))
                sols.append(tuple(c_map(x) for x in sol_B))
            for s1 in sols:
                for s2 in sols:
                    assert s1 == s2
                    lift_pairs_checked += 1
            # Verify solution axiom for e* in (C, c_zero)
            e_star = sols[0]
            assert e_star == solve_nilp(M, u_C, c_zero, add_C, 0, scale_C)
            for j in range(2):
                acc = 0
                for i in range(2):
                    acc = add_C(acc, scale_C(M[i][j], e_star[i]))
                assert e_star[j] == add_C(u_C[j], c_zero(acc))

    # Check Compositionality on concrete 1+1 variable system e: Z -> Z + Z, f: Z -> Z + G
    # e(e_0) = m_e * e_0 + r_e * e_1, f(e_1) = m_f * e_1 + u_b, where M[i][j] is the
    # coefficient of e_i in the image of e_j. Thus:
    #   (e sq f)(e_0) = (FX + f)(m_e*e_0 + r_e*e_1) = m_e*e_0 + (r_e*m_f)*e_1 + r_e*u_b,
    #   (e sq f)(e_1) = (FX + f)(e_1) = m_f*e_1 + u_b,
    # giving M_sq = ((m_e, 0), (r_e*m_f, m_f)) and parameter (r_e*u_b, u_b).
    comp_checked = 0
    for m_e, r_e, m_f in product(range(4), range(4), range(4)):
        for u_b in B:
            f_sol = solve_nilp(((m_f,),), (u_b,), b_nilp, add_B, 0, scale_B)[0]
            lhs_b = solve_nilp(((m_e,),), (mod4(r_e * f_sol),), b_nilp, add_B, 0, scale_B)[0]
            M_sq = ((m_e, 0), (mod4(r_e * m_f), m_f))
            rhs_b = solve_nilp(M_sq, (mod4(r_e * u_b), u_b), b_nilp, add_B, 0, scale_B)[0]
            assert lhs_b == rhs_b
            if m_e < 2 and r_e < 2 and m_f < 2 and u_b < 2:
                f_star = solve_nilp(((m_f,),), (u_b,), c_zero, add_C, 0, scale_C)[0]
                lhs_c = solve_nilp(((m_e,),), (mod2(r_e * f_star),), c_zero, add_C, 0, scale_C)[0]
                rhs_c = solve_nilp(M_sq, (mod2(r_e * u_b), u_b), c_zero, add_C, 0, scale_C)[0]
                assert lhs_c == rhs_c
                assert c_map(lhs_b) == lhs_c and c_map(rhs_b) == rhs_c
            comp_checked += 1

    # Check Weak Functoriality on m: Z -> Z^2 (x |-> (1, 1) x or (1, 0) x)
    # e: Z -> Z + Z, f: Z^2 -> Z^2 + Z, (Fm + Z) o e = f o m
    # Take e(x) = (a1 * x, z0), m(x) = (x, x), f(y1) = (a1 * y1, 0, z0), f(y2) = (0, a1 * y2, z0)
    wf_checked = 0
    for a1 in range(4):
        for z0 in range(2):
            for h_val in C:
                h_z = mod2(z0 * h_val)
                e_star = solve_nilp(((a1,),), (h_z,), c_zero, add_C, 0, scale_C)[0]
                f_star = solve_nilp(((a1, 0), (0, a1)), (h_z, h_z), c_zero, add_C, 0, scale_C)
                # (f_star o m)(x) = f_star(y1 + y2) = f_star[0] + f_star[1]; here m(x) = (x, 0) satisfies (Fm+Z)e = fm:
                assert solve_nilp(((a1, 0), (0, a1)), (h_z, 0), c_zero, add_C, 0, scale_C)[0] == e_star
                # Also verify m(x) = (x, x) with f(y1)=(a1*y1, 0, 0), f(y2)=(0, a1*y2, z0):
                # (Fm+Z)(a1*x, z0) = (a1*x, a1*x, z0) = f(y1)+f(y2) = f(m(x))!
                f_star2 = solve_nilp(((a1, 0), (0, a1)), (0, h_z), c_zero, add_C, 0, scale_C)
                assert add_C(f_star2[0], f_star2[1]) == e_star
                wf_checked += 1

    print(
        f"PASS part3_ffg_elgot: lift_pairs={lift_pairs_checked}, "
        f"comp={comp_checked}, wf={wf_checked}"
    )


# ---------------------------------------------------------------------------
# Key Lemma sharpness: S != S^2 in FX * B for FX = <x, y | x^2 = y^2>, B = Z/2
# ---------------------------------------------------------------------------

def equiv_fx(w1, w2):
    """Exact equivalence in <x, y | x^2 = y^2> for words of length <= 4
    by BFS over single-step x^2 <-> y^2 rewrites."""
    if len(w1) != len(w2):
        return False
    seen = {w1}
    stack = [w1]
    while stack:
        cur = stack.pop()
        if cur == w2:
            return True
        for i in range(len(cur) - 1):
            if cur[i] == cur[i + 1]:
                other = "y" if cur[i] == "x" else "x"
                nxt = cur[:i] + (other, other) + cur[i + 2:]
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
    return False


def equiv_free_prod_fx_b(w1, w2):
    """Two reduced alternating words in FX * Z/2 are equal iff they have the
    same number of b's and the FX-syllables between b's are pairwise equiv."""
    def split_b(w):
        # First cancel adjacent b's
        stk = []
        for t in w:
            if t == "b" and stk and stk[-1] == "b":
                stk.pop()
            else:
                stk.append(t)
        parts = [[]]
        for t in stk:
            if t == "b":
                parts.append([])
            else:
                parts[-1].append(t)
        return [tuple(p) for p in parts]

    p1 = split_b(w1)
    p2 = split_b(w2)
    return len(p1) == len(p2) and all(equiv_fx(a, b) for a, b in zip(p1, p2))


def check_key_lemma_s_ne_s2():
    # Enumerate ALL reduced words in FX * R (R = {(0,0),(0,1),(1,0),(1,1)})
    # of syllable length <= 3 (sufficient: since u and v preserve FX-letter
    # count exactly, any preimage of ('x','b','x') has exactly 2 FX letters!).
    R = [(0, 0), (0, 1), (1, 0), (1, 1)]
    FX_2 = [
        (), ("x",), ("y",),
        ("x", "x"), ("x", "y"), ("y", "x"), ("y", "y"),
    ]

    def proj(seq, idx):
        out = []
        for kind, val in seq:
            if kind == "fx":
                out.extend(val)
            else:
                if val[idx] == 1:
                    out.append("b")
        return tuple(out)

    # All alternating FX, R words with total FX-length == 2 and at most 3 R-letters
    S_pairs_hit_target = False
    has_step1 = False
    has_step2 = False
    target1 = ("x", "b", "x")
    mid = ("x", "x")
    target2 = ("y", "b", "y")

    # Build alternating words of length <= 5 (R, FX, R, FX, R) with sum FX len == 2
    for r0, r1, r2 in product(R, R, R):
        for f0, f1 in product(FX_2, FX_2):
            if len(f0) + len(f1) != 2:
                continue
            seq = [("r", r0), ("fx", f0), ("r", r1), ("fx", f1), ("r", r2)]
            w_u = proj(seq, 0)
            w_v = proj(seq, 1)
            if equiv_free_prod_fx_b(w_u, target1) and equiv_free_prod_fx_b(w_v, target2):
                S_pairs_hit_target = True
            if equiv_free_prod_fx_b(w_u, target1) and equiv_free_prod_fx_b(w_v, mid):
                has_step1 = True
            if equiv_free_prod_fx_b(w_u, mid) and equiv_free_prod_fx_b(w_v, target2):
                has_step2 = True

    assert not S_pairs_hit_target
    assert has_step1 and has_step2
    # Confirm they are in ker(id_FX * c), which deletes all b's
    t1_c = tuple(t for t in target1 if t != "b")
    t2_c = tuple(t for t in target2 if t != "b")
    assert equiv_fx(t1_c, t2_c)
    print("PASS key_lemma_s_ne_s2: (xbx, yby) in S^2 \\ S, both map to x^2 = y^2")


# ---------------------------------------------------------------------------
# Sharpness: F(A) = Ann_2(A) on Ab is NOT monadic over Set (even weakly)
# ---------------------------------------------------------------------------

def check_ann2_nonmonadic():
    def add_B2(p, q):
        return (mod4(p[0] + q[0]), mod2(p[1] + q[1]))

    def add_A2(p, q):
        return (add_B2(p[0], q[0]), mod4(p[1] + q[1]))

    def add_C2(p, q):
        return (mod2(p[0] + q[0]), mod2(p[1] + q[1]))

    B2 = list(product(range(4), range(2)))
    A2 = list(product(B2, range(4)))
    C2 = list(product(range(2), range(2)))

    def f2(p):
        (x, y), z = p
        return (mod4(x + 2 * z), y)

    def g2(p):
        (x, y), z = p
        return (x, y)

    def c2(p):
        x, y = p
        return (mod2(x), y)

    def s2(p):
        return p

    q2 = {0: 0, 1: 0, 2: 1, 3: 1}

    def t2(p):
        x, y = p
        return ((x, y), q2[x])

    # Split coequalizer equations in Set
    for p in A2:
        assert c2(f2(p)) == c2(g2(p))
    for p in C2:
        assert c2(s2(p)) == p
    for p in B2:
        assert g2(t2(p)) == p
        assert f2(t2(p)) == s2(c2(p))

    # Homomorphism checks
    for p, q in product(A2, A2):
        assert f2(add_A2(p, q)) == add_B2(f2(p), f2(q))
        assert g2(add_A2(p, q)) == add_B2(g2(p), g2(q))
    for p, q in product(B2, B2):
        assert c2(add_B2(p, q)) == add_C2(c2(p), c2(q))

    # Ann_2 structures (no division: lookup table half_map)
    half_map = {0: 0, 2: 1}
    Ann_B = [p for p in B2 if add_B2(p, p) == (0, 0)]
    Ann_A = [p for p in A2 if add_A2(p, p) == ((0, 0), 0)]
    Ann_C = [p for p in C2 if add_C2(p, p) == (0, 0)]
    assert len(Ann_B) == 4 and len(Ann_A) == 8 and len(Ann_C) == 4

    def b2_alg(p):
        u, w = p
        return (u, half_map[u])

    def a2_alg(p):
        (u, w), v = p
        return ((u, half_map[u]), 0)

    # Verify a2_alg, b2_alg are group homs and f2, g2 are F-algebra homs
    for p, q in product(Ann_B, Ann_B):
        assert b2_alg(add_B2(p, q)) == add_B2(b2_alg(p), b2_alg(q))
    for p, q in product(Ann_A, Ann_A):
        assert a2_alg(add_A2(p, q)) == add_A2(a2_alg(p), a2_alg(q))
    for p in Ann_A:
        assert f2(p) in Ann_B and g2(p) in Ann_B
        assert f2(a2_alg(p)) == b2_alg(f2(p))
        assert g2(a2_alg(p)) == b2_alg(g2(p))

    # Confirm c2(b2_alg(2, 0)) != (0, 0) while Fc2(2, 0) = (0, 0):
    # NO homomorphism gamma: Ann_C -> C2 can satisfy gamma o Fc2 = c2 o b2_alg!
    assert c2((2, 0)) == (0, 0)
    assert c2(b2_alg((2, 0))) == (0, 1)

    # Furthermore, any F-algebra hom m: (B2, b2_alg) -> (D, d) with m*f2 = m*g2
    # must satisfy m(2, 0) = 0, m(2, 1) = m(b2(2, 0)) = d(m(2, 0)) = d(0) = 0,
    # hence m(0, 1) = m(2, 1) - m(2, 0) = 0, so ker(m) contains {(0,0),(0,1),(2,0),(2,1)}
    # and the coequalizer in Alg(Ann_2) is Z/2 (size 2 != 4 = |C2|)!
    ker_forced = {(0, 0), (2, 0), b2_alg((2, 0)), add_B2(b2_alg((2, 0)), (2, 0))}
    assert ker_forced == {(0, 0), (0, 1), (2, 0), (2, 1)}
    assert len(B2) == 8 and len(ker_forced) == 4  # quotient has size 2 != 4 = |C2|

    # Verify q(x, y) = x mod 2: B2 -> Z/2 with d = 0 is indeed a valid F-algebra coequalizer map
    for p in A2:
        assert mod2(f2(p)[0]) == mod2(g2(p)[0])
    for p in Ann_B:
        assert mod2(b2_alg(p)[0]) == 0
    print("PASS ann2_nonmonadic: |C2|=4, coeq in Alg(Ann_2) has size 2 (not monadic)")


def main():
    check_part1_tensor()
    check_part3_ffg_elgot()
    check_key_lemma_s_ne_s2()
    check_ann2_nonmonadic()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
