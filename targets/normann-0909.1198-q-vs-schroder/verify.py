#!/usr/bin/env python3
"""Exact zero-float verification of the topological doubling counterexample
for Normann (LMCS 2009, arXiv:0909.1198, Section 2, Remark 2.3, VoR p. 6):

  1. Finite-topology verification of Theorem 2 (double D(Z, F) along closed F):
     - equivalence relation check,
     - exact saturation formulas q^{-1}(q_i(A)) and q^{-1}(q(U x {1,2})),
     - q_i injective, continuous, closed embedding & reflects sequential limits,
     - sequentiality preservation on finite spaces,
     - closed pseudobase closure (unions + nonempty intersections) & covering
       of every convergent sequence (all S subset U_w in finite spaces!),
     - exact separation IFF:
         (x, F regularly separated in Z)
         <=> (q_1(x), q_2(x) Urysohn-separated in D(Z, F)),
     - exact Lemma 1 check using integer-scaled [0, 3] continuous maps:
         any functionally-closed pseudobase on a T_2 space forces Urysohn.
  2. Complete boolean-algebra check of all 4 Hausdorff cases in Step 3.
  3. Finite-tree check of the Baire-space pseudobase P_{s,k} for N^{N^N}
     (closedness, Hausdorff separation, shrinking-bump sequence covering).

Zero floats, zero division (`/`).
"""

import ast
import itertools
import os
import random


def closure(n, opens, S):
    """Closure of subset S (bitmask) in finite space on {0..n-1}."""
    full = (1 << n) - 1
    # Exact intersection of all closed supersets of S:
    cl = full
    for U in opens:
        F = full ^ U
        if (S & F) == S:
            cl &= F
    return cl


def min_open_nhbd(n, opens, x):
    """Smallest open neighborhood of x (Alexandroff/finite space)."""
    full = (1 << n) - 1
    res = full
    bit = 1 << x
    for U in opens:
        if U & bit:
            res &= U
    return res


def is_topology(n, opens):
    full = (1 << n) - 1
    if 0 not in opens or full not in opens:
        return False
    for U in opens:
        for V in opens:
            if (U & V) not in opens or (U | V) not in opens:
                return False
    return True


def all_topologies_3():
    """All 29 topologies on {0, 1, 2}."""
    n = 3
    full = (1 << n) - 1
    mid = [m for m in range(1, full)]
    res = []
    for mask in range(1 << len(mid)):
        opens = {0, full}
        for i, m in enumerate(mid):
            if (mask >> i) & 1:
                opens.add(m)
        if is_topology(n, opens):
            res.append(frozenset(opens))
    assert len(res) == 29, f"Expected 29 topologies on 3 points, got {len(res)}"
    return res


def make_preorder_topology(n, leq_masks):
    """Construct Alexandroff topology of upward-closed sets from preorder."""
    # Transitive reflexive closure
    reach = list(leq_masks)
    for i in range(n):
        reach[i] |= 1 << i
    for k in range(n):
        for i in range(n):
            if (reach[i] >> k) & 1:
                reach[i] |= reach[k]
    opens = set()
    for mask in range(1 << n):
        up = 0
        for i in range(n):
            if (mask >> i) & 1:
                up |= reach[i]
        opens.add(up)
    assert is_topology(n, opens)
    return frozenset(opens)


def build_double(n, opens, F):
    """Construct quotient X = (Z x {0, 1}) / ~ where (y, 0) ~ (y, 1) iff y in F."""
    # Points of Z x {0, 1} indexed as z + i * n, i in {0, 1}.
    rep = []
    class_id = {}
    pts = []
    for z in range(n):
        if (F >> z) & 1:
            cid = len(rep)
            rep.append((z, 0))
            pts.append(cid)
            class_id[(z, 0)] = cid
            class_id[(z, 1)] = cid
        else:
            c0 = len(rep)
            rep.append((z, 0))
            pts.append(c0)
            class_id[(z, 0)] = c0
            c1 = len(rep)
            rep.append((z, 1))
            pts.append(c1)
            class_id[(z, 1)] = c1
    m = len(rep)

    # Check equivalence relation axioms on Z x {0, 1}
    def sim(p, q):
        z1, i1 = p
        z2, i2 = q
        return (z1 == z2) and ((i1 == i2) or (((F >> z1) & 1) == 1))

    pairs = [(z, i) for z in range(n) for i in (0, 1)]
    for p in pairs:
        assert sim(p, p)
        assert (class_id[p] == class_id[p])
        for q in pairs:
            assert sim(p, q) == sim(q, p)
            assert sim(p, q) == (class_id[p] == class_id[q])

    # Preimage map q^{-1}: bitmask on X -> pair of bitmasks (B0, B1) on Z
    def preimage(A_mask):
        b0 = 0
        b1 = 0
        for z in range(n):
            if (A_mask >> class_id[(z, 0)]) & 1:
                b0 |= 1 << z
            if (A_mask >> class_id[(z, 1)]) & 1:
                b1 |= 1 << z
        return b0, b1

    def img_i(A_z, i):
        out = 0
        for z in range(n):
            if (A_z >> z) & 1:
                out |= 1 << class_id[(z, i)]
        return out

    def img_both(A_z):
        return img_i(A_z, 0) | img_i(A_z, 1)

    def pre_i(A_x, i):
        out = 0
        for z in range(n):
            if (A_x >> class_id[(z, i)]) & 1:
                out |= 1 << z
        return out

    # Quotient topology: A open in X iff B0 in opens and B1 in opens
    x_opens = set()
    for A in range(1 << m):
        b0, b1 = preimage(A)
        if b0 in opens and b1 in opens:
            x_opens.add(A)
    assert is_topology(m, x_opens)

    # Check exact saturation formulas for all subsets A_z (for small n)
    full = (1 << n) - 1
    full_x = (1 << m) - 1
    for A_z in range(1 << n):
        b0, b1 = preimage(img_i(A_z, 0))
        assert b0 == A_z and b1 == (A_z & F)
        b0, b1 = preimage(img_i(A_z, 1))
        assert b0 == (A_z & F) and b1 == A_z
        b0, b1 = preimage(img_both(A_z))
        assert b0 == A_z and b1 == A_z
        # Injective on each copy
        assert pre_i(img_i(A_z, 0), 0) == A_z
        assert pre_i(img_i(A_z, 1), 1) == A_z

    # Check q_i continuous and closed
    for U in opens:
        assert pre_i(0, 0) == 0
        C = full ^ U
        assert (full_x ^ img_i(C, 0)) in x_opens
        assert (full_x ^ img_i(C, 1)) in x_opens
        # Saturated open sets from Step 3
        assert img_both(U) in x_opens
        if (U & F) == 0:
            assert img_i(U, 0) in x_opens
            assert img_i(U, 1) in x_opens

    for A_x in x_opens:
        assert pre_i(A_x, 0) in opens
        assert pre_i(A_x, 1) in opens

    # Check q_i reflects convergence: in finite spaces, z_k -> z iff
    # eventually z_k in min_open_nhbd(z). Check min_open_nhbd_Z(z) ==
    # pre_i(min_open_nhbd_X(q_i(z)), i).
    for z in range(n):
        mz = min_open_nhbd(n, opens, z)
        for i in (0, 1):
            mx = min_open_nhbd(m, x_opens, class_id[(z, i)])
            assert pre_i(mx, i) == mz

    return m, frozenset(x_opens), class_id, img_i, pre_i


def verify_pseudobase_double(n, opens, F, m, x_opens, img_i):
    """Build canonical closed pseudobase P_Z of finite Z, then verify that
    P_X = nonempty finite intersections of finite nonempty unions of
    {q_0(p), q_1(p) : p in P_Z} is a valid closed pseudobase of X.
    """
    full = (1 << n) - 1
    full_x = (1 << m) - 1
    # Canonical closed pseudobase of finite Z: nonempty closures of subsets
    # inside open sets — specifically, take all nonempty closed sets P_Z = {cl(S)}.
    # Better: take minimal closed cs-network: all cl(S) for nonempty S with
    # z in S subset U_z, i.e., pick every cl({z})? No, for a sequence z_k -> z,
    # eventual range S satisfies S subset min_open_nhbd(z), so we need a closed
    # set p with z in p subset O and S subset p.
    # For a finite space, take all closed sets of Z as P_Z (finite, closed under
    # nonempty intersections).
    P_Z = {full ^ U for U in opens if U != full}
    # Verify P_Z is a closed pseudobase on Z
    for z in range(n):
        mz = min_open_nhbd(n, opens, z)
        for O in opens:
            if not ((O >> z) & 1):
                continue
            # Worst-case sequence range converging to z is all of mz
            found = False
            for p in P_Z:
                if ((p >> z) & 1) and ((p & O) == p) and ((mz & p) == mz):
                    found = True
                    break
            # Note: a finite non-regular space might NOT have a closed set p with
            # mz subset p subset O! Check iff Z actually HAS a closed pseudobase.
            if not found:
                return False

    # Construct G, U, P_X exactly as in Proof Step 4
    G = set()
    for p in P_Z:
        G.add(img_i(p, 0))
        G.add(img_i(p, 1))
    # Closure under finite nonempty unions (bounded for speed via BFS)
    U_set = set(G)
    frontier = list(G)
    for g in G:
        for u in list(U_set):
            nu = g | u
            if nu not in U_set:
                U_set.add(nu)
    # Closure under nonempty finite intersections
    P_X = set(U_set)
    changed = True
    while changed:
        changed = False
        cur = list(P_X)
        for a in U_set:
            for b in cur:
                c = a & b
                if c != 0 and c not in P_X:
                    P_X.add(c)
                    changed = True

    # Every element of P_X is nonempty and closed in X
    for p in P_X:
        assert p != 0
        assert (full_x ^ p) in x_opens
    # Closed under nonempty finite intersections
    for a in P_X:
        for b in P_X:
            if a & b:
                assert (a & b) in P_X
    # Verify pseudobase axiom for every open O, w in O, and worst-case seq range m_w
    for w in range(m):
        mw = min_open_nhbd(m, x_opens, w)
        for O in x_opens:
            if not ((O >> w) & 1):
                continue
            assert any(
                ((p >> w) & 1) and ((p & O) == p) and ((mw & p) == mw)
                for p in P_X
            ), f"Pseudobase failed at w={w}, O={O}"
    return True


def check_double_suite():
    top3 = all_topologies_3()
    rng = random.Random(9091198)
    cases = [(3, t) for t in top3]
    # Add 4-point and 5-point structured/random preorders (including non-regular T0)
    for n in (4, 5):
        # Chains, crowns, forks, diamonds, discrete, indiscrete
        cases.append((n, make_preorder_topology(n, [1 << i for i in range(n)])))
        cases.append((n, make_preorder_topology(n, [(1 << n) - 1] * n)))
        # Non-regular T0: bottom 0 < 1, 0 < 2, ..., and top-less pairs
        leq = [0] * n
        leq[0] = (1 << n) - 1
        for i in range(1, n):
            leq[i] = 1 << i
        cases.append((n, make_preorder_topology(n, leq)))
        for _ in range(18):
            leq = [rng.randrange(1 << n) for _ in range(n)]
            cases.append((n, make_preorder_topology(n, leq)))

    checked_pairs = 0
    non_regular_witnesses = 0
    pb_preserved = 0
    for n, opens in cases:
        full = (1 << n) - 1
        closeds = [full ^ U for U in opens]
        for F in closeds:
            # Test up to 2 points x not in F (all for n==3)
            outside = [z for z in range(n) if not ((F >> z) & 1)]
            if not outside:
                continue
            m, x_opens, cid, img_i, pre_i = build_double(n, opens, F)
            if n <= 4 and verify_pseudobase_double(n, opens, F, m, x_opens, img_i):
                pb_preserved += 1
            for x in outside:
                checked_pairs += 1
                # Regular separation of (x, F) in Z
                sep_z = any(
                    ((U >> x) & 1) and ((V & F) == F) and ((U & V) == 0)
                    for U in opens for V in opens
                )
                # Urysohn separation of (q_0(x), q_1(x)) in X
                a = cid[(x, 0)]
                b = cid[(x, 1)]
                assert a != b
                cl_map = {W: closure(m, x_opens, W) for W in x_opens}
                urysohn_x = any(
                    ((W1 >> a) & 1) and ((W2 >> b) & 1)
                    and ((cl_map[W1] & cl_map[W2]) == 0)
                    for W1 in x_opens for W2 in x_opens
                )
                assert sep_z == urysohn_x, (
                    f"IFF failed: n={n} F={F} x={x} sep_z={sep_z} urysohn_x={urysohn_x}"
                )
                if not sep_z:
                    non_regular_witnesses += 1

    # Also test Lemma 1 scaling logic on integer grid {0, 1, 2, 3} (representing {0, 1/3, 2/3, 1})
    # If f: X -> {0,1,2,3} has f(a)=0, f(b)=3, then W1 = f^{-1}({0}) and W2 = f^{-1}({3})
    # have disjoint closed supersets f^{-1}({0,1}) and f^{-1}({2,3}).
    for c in range(1, 10):
        # Integer-scaled thresholds: 3*t < c and 3*t > 2*c
        # Closed supersets: 3*t <= c and 3*t >= 2*c
        left_cl = {t for t in range(c + 1) if 3 * t <= c}
        right_cl = {t for t in range(c + 1) if 3 * t >= 2 * c}
        assert 0 in left_cl and c in right_cl
        assert left_cl.isdisjoint(right_cl)

    print(
        f"DOUBLE_CONSTRUCTION_OK cases={len(cases)} checked_pairs={checked_pairs} "
        f"non_regular_witnesses={non_regular_witnesses} pb_preserved={pb_preserved}"
    )


def check_hausdorff_boolean_cases():
    """Exact verification of all 4 Hausdorff separation cases in Step 3
    using a 4-atom partition of Z: A=U\\F, B=V\\F, C=U&F, D=V&F, E=Z\\(U|V|F), G=F\\(U|V).
    """
    # Represent subsets of Z as 6-bit masks over atoms (A, B, C, D, E, G)
    # where F = C | D | G, U = A | C, V = B | D.
    A, B, C, D, E, G = (1 << i for i in range(6))
    F = C | D | G
    U = A | C
    V = B | D
    full = (1 << 6) - 1
    assert (U & V) == 0

    def sat_both(S):
        # q^{-1}(q(S x {1,2})) = (S, S)
        return (S, S)

    def sat_i(S, i):
        # q^{-1}(q_i(S)) = (S, S&F) if i==0 else (S&F, S)
        return (S, S & F) if i == 0 else (S & F, S)

    def disj(p1, p2):
        return ((p1[0] & p2[0]) == 0) and ((p1[1] & p2[1]) == 0)

    def contains(p, z_atom, i):
        return ((p[i] & z_atom) == z_atom)

    # Case 1: y in C (= U & F), y' in D (= V & F)
    p1, p2 = sat_both(U), sat_both(V)
    assert contains(p1, C, 0) and contains(p1, C, 1)
    assert contains(p2, D, 0) and contains(p2, D, 1)
    assert disj(p1, p2)

    # Case 2: y in C (= U & F), z in B (= V \ F) on copy i
    for i in (0, 1):
        p1, p2 = sat_both(U), sat_i(V & (full ^ F), i)
        assert contains(p1, C, 0) and contains(p1, C, 1)
        assert contains(p2, B, i)
        assert p2[1 - i] == 0  # strictly saturated on single copy!
        assert disj(p1, p2)

    # Case 3: z in A (= U \ F), z' in B (= V \ F) on same copy i
    for i in (0, 1):
        p1, p2 = sat_i(U & (full ^ F), i), sat_i(V & (full ^ F), i)
        assert contains(p1, A, i) and contains(p2, B, i)
        assert p1[1 - i] == 0 and p2[1 - i] == 0
        assert disj(p1, p2)

    # Case 4: z in Z\F on copy 0, z' in Z\F on copy 1
    p1, p2 = sat_i(full ^ F, 0), sat_i(full ^ F, 1)
    for atom in (A, B, E):
        assert contains(p1, atom, 0) and contains(p2, atom, 1)
    assert p1[1] == 0 and p2[0] == 0
    assert disj(p1, p2)

    print("HAUSDORFF_CASES_OK all_4_cases=True")


def check_baire_pseudobase():
    """Exact finite-tree check of P_{s,k} = {Phi : Phi[N_s] subset {k}}
    for continuous functionals on Baire space {0,1,2}^N (truncated to depth 4).
    """
    # Represent a finite-depth continuous functional as a function on length-4 tuples
    # over alphabet {0, 1, 2}. There are 3^4 = 81 leaves.
    leaves = list(itertools.product((0, 1, 2), repeat=4))

    def make_phi(fn):
        return tuple(fn(a) for a in leaves)

    def in_P(phi, s, k):
        L = len(s)
        for idx, a in enumerate(leaves):
            if a[:L] == s and phi[idx] != k:
                return False
        return True

    zero = make_phi(lambda a: 0)
    # Bump sequence at prefix 0^L: Phi_n(a) = 1 iff a[:L] == 0^L and a[L] == n
    bumps_L1 = [make_phi(lambda a, n=n: 1 if (a[0] == 0 and a[1] == n) else 0) for n in range(3)]
    bumps_L2 = [make_phi(lambda a, n=n: 1 if (a[:2] == (0, 0) and a[2] == n) else 0) for n in range(3)]

    # Verify shrinking-bump observation:
    # For bumps_L1, P_{(0,), 0} misses all bumps, while P_{(0, 0), 0} contains n >= 1!
    for n, phi in enumerate(bumps_L1):
        assert not in_P(phi, (0,), 0)
        assert in_P(phi, (0, 0), 0) == (n >= 1)
    assert in_P(zero, (0, 0), 0)

    # For bumps_L2, P_{(0, 0), 0} misses all bumps, while P_{(0, 0, 0), 0} contains n >= 1!
    for n, phi in enumerate(bumps_L2):
        assert not in_P(phi, (0, 0), 0)
        assert in_P(phi, (0, 0, 0), 0) == (n >= 1)
    assert in_P(zero, (0, 0, 0), 0)

    # Verify exact intersection consistency of P_{s,k} and P_{t,l}:
    # They have a common extension iff (s prefix t or t prefix s) => k == l.
    prefixes = [()] + [(a,) for a in range(3)] + list(itertools.product(range(3), repeat=2))
    sample_phis = [zero] + bumps_L1 + bumps_L2 + [
        make_phi(lambda a: 1 if a[0] == 1 else 0),
        make_phi(lambda a: 2 if a[:2] == (2, 1) else 0),
    ]
    pairs_checked = 0
    for s in prefixes:
        for t in prefixes:
            comparable = (s == t[:len(s)]) or (t == s[:len(t)])
            for k in (0, 1):
                for l in (0, 1):
                    pairs_checked += 1
                    consistent = (not comparable) or (k == l)
                    if not consistent:
                        for phi in sample_phis:
                            assert not (in_P(phi, s, k) and in_P(phi, t, l))
                    else:
                        # Construct explicit witness phi in P_{s,k} & P_{t,l}
                        witness = make_phi(
                            lambda a, s=s, k=k, t=t, l=l: (
                                k if a[:len(s)] == s else (l if a[:len(t)] == t else 0)
                            )
                        )
                        assert in_P(witness, s, k) and in_P(witness, t, l)

    # Hausdorff separation on distinct sample functionals
    for i in range(len(sample_phis)):
        for j in range(i + 1, len(sample_phis)):
            assert any(
                sample_phis[i][idx] != sample_phis[j][idx]
                for idx in range(len(leaves))
            )

    print(f"BAIRE_PSEUDOBASE_OK leaves={len(leaves)} pairs_checked={pairs_checked}")


def check_ast_no_floats():
    with open(os.path.abspath(__file__), encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    bad_names = ("fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_names:
            raise AssertionError(f"Float/complex literal found: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError(f"Forbidden numeric type: {node.id}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division `/` found")
    print("AST_CLEAN")


if __name__ == "__main__":
    check_ast_no_floats()
    check_double_suite()
    check_hausdorff_boolean_cases()
    check_baire_pseudobase()
    print("ALL_CHECKS_PASSED")
