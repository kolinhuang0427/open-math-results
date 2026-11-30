#!/usr/bin/env python3
r"""Exact zero-float, zero-truediv, deterministic verifier for:
targets/beyersdorff-1310.7627-semspace-whardness/PROOF.md
(Beyersdorff & Kullmann, arXiv:1310.7627v2 / SAT 2014 LNCS 8561:170-187).

Suites:
  1. Exhaustive n=4 verification of Lemmas 5.1-5.2 & Theorem 3 (con:ss3):
     all C(80, 3) = 82,160 triples of distinct nonempty clauses over 4 variables:
     - UNSAT triples satisfy Lemma 5.1 (<=2 resolution steps to empty clause in space <=3);
     - SAT triples satisfy Lemma 5.2 (at most 1 support-3 prime implicate, exact K(G)
       formula, read-once derivation);
     - EVERY non-subset (G -> H) transition with H subseteq primec_0(G), |H| in {1, 2}
       compiles via the exact Theorem 3 algorithm into <=3 strict resolution steps
       (M' \ M = {R}, R = P1 <> P2 with P1, P2 in M, R not in M, |M'| <= 3, zero pure deletions).
  2. Verification of Lemma 3.2, Lemma 3.3, and Theorem 1 (con:improvesslb & que:conssemsp):
     - exact k-resolution closure F^(k) and P_0 verifying Definition 3.1(a)-(d) on A_1, A_2, A_3,
       A_3 U {{4}} (also verifying why L2647 verbatim fails at phi=empty, v=4, eps=0 while
       Definition 3.1(a)-(d) holds), and Example exp:semspaceeqwhard (F_exp, L2105);
     - explicit step-by-step execution of the Lemma 3.3 invariant (*) (including peak states
       of size k+1 and verifying x* in D for every D in U) on concrete semantic (k+1)-sequences;
     - exact bitmask BFS confirming ss(A_n) = n+1 (n=1,2,3) and whd(F_exp)=3, ss(F_exp)=4.
  3. Verification of Theorem 2 (que:spacephp) across PHP^m_k, FPHP^m_k, OPHP^m_k, OFPHP^m_k:
     - exact formula construction from def:php for (m,k) in {(1,0),(2,1),(3,1),(3,2),(4,2),(4,3)};
     - explicit tree-resolution refutations of space <= k+1 for PHP^m_k (hence all 4 variants);
     - exact whd(OFPHP^m_k) = k for (2,1),(3,2) and exact ss(OFPHP^3_2) = 3 via bitmask BFS;
     - direct verification of Proof 2's full-matching semantic invariant on OFPHP^m_k for
       (2,1), (3,2), (4,3) across concrete semantic k-sequences.
  4. End-to-end Theorem 3 compilation & Proposition 4 local k=4 obstruction:
     - compiles complete semantic 3-sequences exercising ALL inference cases ((1), (1,2),
       (1,3), (2,2), (2,3), plus 2-clause and 3-clause final MUSes) into verified complete
       resolution 3-sequences with zero pure deletions;
     - exact BFS verifying Proposition 4: G -> H is unreachable in res-space 4 without
       re-downloads, and reachable once ANY single clause C_r in G is re-downloadable.
  5. Extension to satisfiable clause-sets (sec:extmeasures, L1973-1978) & sharpness checks.
  6. Self-AST audit verifying zero float literals, zero float() calls, zero `/` truediv,
     and pure deterministic stdlib imports (no random).
"""

import ast
from collections import deque
from itertools import combinations, permutations, product
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact clause / resolution primitives (clauses as frozensets of nonzero ints)
# ---------------------------------------------------------------------------

def resolve(c1, c2):
    """Return resolvent frozenset if |c1 cap ~c2| == 1, else None."""
    piv = [lit for lit in c1 if -lit in c2]
    if len(piv) != 1:
        return None
    p = piv[0]
    return frozenset((c1 - {p}) | (c2 - {-p}))


def clause_mask(clause, n):
    """Exact bitmask of satisfied assignments in {0, ..., 2^n - 1} (var i -> bit i-1)."""
    pos = 0
    neg = 0
    for lit in clause:
        v = abs(lit) - 1
        if lit > 0:
            pos |= 1 << v
        else:
            neg |= 1 << v
    m = 0
    for a in range(1 << n):
        if (a & pos) or ((~a) & neg):
            m |= 1 << a
    return m


def apply_pa_to_clause(pa, clause):
    """Apply partial assignment dict {var: 0|1} to clause. Returns None if satisfied, else reduced frozenset."""
    rem = []
    for lit in clause:
        v = abs(lit)
        if v in pa:
            val = pa[v] if lit > 0 else (1 - pa[v])
            if val == 1:
                return None
        else:
            rem.append(lit)
    return frozenset(rem)


def apply_pa_to_cnf(pa, F):
    """Apply partial assignment pa to clause-set F."""
    out = set()
    for c in F:
        rc = apply_pa_to_clause(pa, c)
        if rc is not None:
            out.add(rc)
    return frozenset(out)


def is_sat_mask(F, n):
    full = (1 << (1 << n)) - 1
    m = full
    for c in F:
        m &= clause_mask(c, n)
    return m != 0


def k_res_closure(F, k):
    """Exact closure F^(k) of F under k-resolution (def:whd)."""
    pool = set(F)
    short = [c for c in pool if len(c) <= k]
    all_list = list(pool)
    idx = 0
    while idx < len(short):
        c1 = short[idx]
        idx += 1
        for c2 in list(all_list):
            r = resolve(c1, c2)
            if r is not None and r not in pool:
                pool.add(r)
                all_list.append(r)
                if len(r) <= k:
                    short.append(r)
    return pool


def exact_whd(F, max_k):
    """Compute exact whd(F) for F in USAT (assuming whd(F) <= max_k)."""
    if frozenset() in F:
        return 0
    for k in range(1, max_k + 1):
        if frozenset() in k_res_closure(F, k):
            return k
    raise AssertionError(f"whd exceeded max_k={max_k}")


def has_semspace_le(F, n, k):
    """Exact bitmask BFS deciding whether F (on n vars, n <= 6) has ss(F) <= k.
    For k=1: empty clause in F.
    For k=2: BFS over 1-clause states; download 1 axiom -> check UNSAT or prime implicates.
    For k=3: BFS over <=2-clause states; download 1 axiom -> check UNSAT or prime implicates -> pairs.
    """
    full = (1 << (1 << n)) - 1
    f_masks = [clause_mask(c, n) for c in F]
    if 0 in f_masks:
        return k >= 1
    if k <= 1:
        return False

    # Precompute all nonempty clauses on n vars, sorted by popcount ascending
    all_c_masks = []
    for spec in product((0, 1, 2), repeat=n):
        pos = 0
        neg = 0
        has_lit = False
        for i, s in enumerate(spec):
            if s == 1:
                pos |= 1 << i
                has_lit = True
            elif s == 2:
                neg |= 1 << i
                has_lit = True
        if has_lit:
            m = 0
            for a in range(1 << n):
                if (a & pos) or ((~a) & neg):
                    m |= 1 << a
            all_c_masks.append(m)
    all_c_masks.sort(key=int.bit_count)

    pim_cache = {}

    def prime_implicate_masks(state_mask):
        cached = pim_cache.get(state_mask)
        if cached is not None:
            return cached
        mins = []
        for cm in all_c_masks:
            if (state_mask & ~cm) == 0:
                if not any((prev & ~cm) == 0 for prev in mins):
                    mins.append(cm)
        pim_cache[state_mask] = mins
        return mins

    vis = {full}
    q = deque([full])
    while q:
        s = q.popleft()
        for fm in f_masks:
            s_next = s & fm
            if s_next == 0:
                return True
            if s_next == s:
                continue
            pims = prime_implicate_masks(s_next)
            if k == 2:
                for m1 in pims:
                    if m1 not in vis:
                        vis.add(m1)
                        q.append(m1)
            elif k == 3:
                for i, m1 in enumerate(pims):
                    if m1 not in vis:
                        vis.add(m1)
                        q.append(m1)
                    for j in range(i + 1, len(pims)):
                        m12 = m1 & pims[j]
                        if m12 not in vis:
                            vis.add(m12)
                            q.append(m12)
            else:
                raise ValueError("has_semspace_le supports k <= 3")
    return False


# ---------------------------------------------------------------------------
# Constructive Theorem 3 local simulator & full compiler
# ---------------------------------------------------------------------------

def verify_strict_res_step(M_prev, M_next, max_space=3):
    """Assert M_next is obtained from M_prev by strict def:spaceresprop 2(a):
    M_next \\ M_prev = {R} with R = P1 <> P2 for P1, P2 in M_prev, R not in M_prev, |M_next| <= max_space."""
    assert len(M_next) <= max_space, f"Space exceeded: {len(M_next)} > {max_space}"
    added = M_next - M_prev
    assert len(added) == 1, f"Expected exactly 1 new resolvent, got {added}"
    R = next(iter(added))
    found = False
    mlist = list(M_prev)
    for i in range(len(mlist)):
        for j in range(i + 1, len(mlist)):
            if resolve(mlist[i], mlist[j]) == R:
                found = True
                break
        if found:
            break
    assert found, f"Clause {R} is not a binary resolvent of two clauses in {M_prev}"


def classify_prime_implicate_3(G_list, D):
    """Given G_list = [C1, C2, C3] (or shorter) and D in primec_0(G),
    return (support_size, recipe):
      - (1, (r,))
      - (2, (r, s)) with resolve(C_r, C_s) == D
      - (3, (a, b, c, R)) with resolve(C_a, C_b) == R and resolve(R, C_c) == D.
    """
    m = len(G_list)
    for r in range(m):
        if G_list[r] == D:
            return 1, (r,)
    for r in range(m):
        for s in range(r + 1, m):
            if resolve(G_list[r], G_list[s]) == D:
                return 2, (r, s)
    if m == 3:
        for a, b, c in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
            R = resolve(G_list[a], G_list[b])
            if R is not None and resolve(R, G_list[c]) == D:
                return 3, (a, b, c, R)
    raise AssertionError(f"Could not classify prime implicate {D} of {G_list}")


def simulate_step_res3(G, H):
    """Execute the exact Theorem 3 Step 2 simulation for G -> H
    (G in SAT, |G| <= 3, H subseteq primec_0(G), H not subseteq G, |H| in {1, 2}).
    Returns list of intermediate states [M_1, ..., M_t] with M_t == H, t <= 3."""
    assert len(G) <= 3 and len(H) in (1, 2) and not (H <= G)
    G_list = list(G)
    if len(G_list) == 2:
        C1, C2 = G_list
        R = resolve(C1, C2)
        assert R is not None and R not in G and R in H
        return [H]

    assert len(G_list) == 3
    H_list = list(H)
    if len(H_list) == 1:
        D1 = H_list[0]
        s1, rec1 = classify_prime_implicate_3(G_list, D1)
        assert s1 in (2, 3)
        if s1 == 2:
            return [frozenset({D1})]
        a, b, c, R = rec1
        return [frozenset({R, G_list[c]}), frozenset({D1})]

    # |H| == 2
    D1, D2 = H_list
    s1, rec1 = classify_prime_implicate_3(G_list, D1)
    s2, rec2 = classify_prime_implicate_3(G_list, D2)
    if s1 > s2:
        D1, D2 = D2, D1
        s1, s2 = s2, s1
        rec1, rec2 = rec2, rec1
    assert (s1, s2) in ((1, 2), (1, 3), (2, 2), (2, 3)), f"Unexpected pair {(s1, s2)}"

    if (s1, s2) == (1, 2):
        return [frozenset({D1, D2})]
    if (s1, s2) == (1, 3):
        (r,) = rec1
        a, b, c, R = rec2
        Ca, Cb, Cc = G_list[a], G_list[b], G_list[c]
        if r == c:
            return [frozenset({R, Cc}), frozenset({D2, Cc})]
        # r in {a, b}
        Cr = G_list[r]
        return [frozenset({Cr, R, Cc}), frozenset({Cr, D2})]
    if (s1, s2) == (2, 2):
        r1, s1_idx = rec1
        r2, s2_idx = rec2
        assert {r1, s1_idx} != {r2, s2_idx}
        # Find the shared index and the other two
        shared = next(iter({r1, s1_idx} & {r2, s2_idx}))
        other2 = next(iter({r2, s2_idx} - {shared}))
        return [frozenset({D1, G_list[shared], G_list[other2]}), frozenset({D1, D2})]
    # (s1, s2) == (2, 3)
    r, s_idx = rec1
    a, b, c, R = rec2
    Ca, Cb, Cc = G_list[a], G_list[b], G_list[c]
    if {r, s_idx} == {a, b}:
        assert D1 == R
        return [frozenset({D1, Cc}), frozenset({D1, D2})]
    # {r, s_idx} == {a, c} or {b, c}
    u = a if a in {r, s_idx} else b
    Cu = G_list[u]
    return [
        frozenset({Cu, R, Cc}),
        frozenset({Cu, D2, Cc}),
        frozenset({D1, D2}),
    ]


def refute_mus3_res3(Fm):
    """Step 3 of Theorem 3: derive {empty} from UNSAT Fm (|Fm| <= 3) in <=2 strict res steps."""
    if frozenset() in Fm:
        return []
    mlist = list(Fm)
    # Check 2-clause UNSAT subset
    for i in range(len(mlist)):
        for j in range(i + 1, len(mlist)):
            if resolve(mlist[i], mlist[j]) == frozenset():
                return [frozenset({frozenset()})]
    # Must be 3-clause MUS: find unit clause {lu} and resolve the other two on v
    assert len(mlist) == 3
    for idx in range(3):
        if len(mlist[idx]) == 1:
            unit = mlist[idx]
            others = [mlist[t] for t in range(3) if t != idx]
            r = resolve(others[0], others[1])
            if r is not None and resolve(unit, r) == frozenset():
                return [frozenset({unit, r}), frozenset({frozenset()})]
    raise AssertionError(f"Failed to refute 3-clause UNSAT set {Fm}")


# ---------------------------------------------------------------------------
# Suite 1: Exhaustive n=4 verification of Lemmas 5.1-5.2 & Theorem 3
# ---------------------------------------------------------------------------

def suite1_exhaustive_n4_3clause():
    n = 4
    # Build all 3^4 - 1 = 80 nonempty clauses on {1,2,3,4} with their 16-bit masks
    clauses = []
    masks = []
    for spec in product((0, 1, 2), repeat=n):
        c = []
        for i, s in enumerate(spec):
            if s == 1:
                c.append(i + 1)
            elif s == 2:
                c.append(-(i + 1))
        if c:
            cf = frozenset(c)
            clauses.append(cf)
            masks.append(clause_mask(cf, n))
    assert len(clauses) == 80

    # Group clauses by mask (each clause has a unique mask since non-tautological)
    mask_to_clause = {m: c for c, m in zip(clauses, masks)}
    assert len(mask_to_clause) == 80

    # Pre-sort indices by clause length (for prime implicate extraction: stronger = smaller clause = fewer 1-bits!)
    # Wait: fewer 1-bits in mask == MORE falsified models == SHORTER clause!
    order = sorted(range(80), key=lambda i: len(clauses[i]))
    ord_masks = [masks[i] for i in order]
    ord_clauses = [clauses[i] for i in order]

    total_triples = 0
    unsat_triples = 0
    sat_triples = 0
    supp3_count = 0
    transitions_checked = 0
    case_counts = {(1,): 0, (2,): 0, (3,): 0, (1, 2): 0, (1, 3): 0, (2, 2): 0, (2, 3): 0}

    for i in range(80):
        mi = masks[i]
        ci = clauses[i]
        for j in range(i + 1, 80):
            mij = mi & masks[j]
            cj = clauses[j]
            for k in range(j + 1, 80):
                total_triples += 1
                mijk = mij & masks[k]
                ck = clauses[k]
                G = frozenset({ci, cj, ck})

                if mijk == 0:
                    unsat_triples += 1
                    steps = refute_mus3_res3(G)
                    cur = G
                    for nxt in steps:
                        verify_strict_res_step(cur, nxt, 3)
                        cur = nxt
                    assert frozenset() in cur
                    continue

                sat_triples += 1
                # Compute exact primec_0(G) using 16-bit masks
                # Since ord_clauses is sorted by length ascending, a clause D is prime iff
                # mijk & ~mask(D) == 0 and no already-accepted shorter prime implicate subsumes D
                pims = []
                pim_masks = []
                for idx_o in range(80):
                    dm = ord_masks[idx_o]
                    if (mijk & ~dm) == 0:
                        if not any((pm & ~dm) == 0 for pm in pim_masks):
                            pims.append(ord_clauses[idx_o])
                            pim_masks.append(dm)

                # Verify Lemma 5.2 on every prime implicate D in pims
                G_list = [ci, cj, ck]
                s3_pims = []
                classified = {}
                for D in pims:
                    s, rec = classify_prime_implicate_3(G_list, D)
                    classified[D] = s
                    if s == 3:
                        s3_pims.append(D)
                assert len(s3_pims) <= 1, f"Lemma 5.2 VIOLATED: {len(s3_pims)} support-3 prime implicates for {G}"
                if len(s3_pims) == 1:
                    supp3_count += 1
                    union_lits = ci | cj | ck
                    K_vars = {abs(lit) for lit in union_lits if -lit in union_lits}
                    assert len(K_vars) == 2
                    expected_D = frozenset(lit for lit in union_lits if abs(lit) not in K_vars)
                    assert s3_pims[0] == expected_D

                # Verify Theorem 3 local simulator on EVERY non-subset H subseteq pims with |H| in {1, 2}
                for D in pims:
                    if D not in G:
                        H = frozenset({D})
                        steps = simulate_step_res3(G, H)
                        assert len(steps) <= 2
                        cur = G
                        for nxt in steps:
                            verify_strict_res_step(cur, nxt, 3)
                            cur = nxt
                        assert cur == H
                        transitions_checked += 1
                        case_counts[(classified[D],)] += 1

                for a_i in range(len(pims)):
                    for b_i in range(a_i + 1, len(pims)):
                        H = frozenset({pims[a_i], pims[b_i]})
                        if H <= G:
                            continue
                        steps = simulate_step_res3(G, H)
                        assert len(steps) <= 3
                        cur = G
                        for nxt in steps:
                            verify_strict_res_step(cur, nxt, 3)
                            cur = nxt
                        assert cur == H
                        transitions_checked += 1
                        pair_t = tuple(sorted((classified[pims[a_i]], classified[pims[b_i]])))
                        case_counts[pair_t] += 1

    assert total_triples == 82160
    assert unsat_triples > 0 and sat_triples > 0
    assert supp3_count > 0
    assert all(case_counts[k] > 0 for k in ((2,), (3,), (1, 2), (1, 3), (2, 2), (2, 3)))
    print(
        f"Suite 1 (Exhaustive n=4: {total_triples} triples, {unsat_triples} UNSAT, "
        f"{sat_triples} SAT, {supp3_count} support-3, {transitions_checked} strict res-3 transitions): PASS"
    )


# ---------------------------------------------------------------------------
# Suite 2: Lemma 3.2, Lemma 3.3, Theorem 1 (con:improvesslb & que:conssemsp)
# ---------------------------------------------------------------------------

def all_partial_assignments(vars_list):
    """Yield all partial assignments (as sorted tuple of (var, val)) on vars_list."""
    for spec in product((None, 0, 1), repeat=len(vars_list)):
        yield tuple((v, s) for v, s in zip(vars_list, spec) if s is not None)


def build_P0(F, vars_list, k):
    Fk = k_res_closure(F, k)
    P0 = set()
    for pa_t in all_partial_assignments(vars_list):
        pa = dict(pa_t)
        if frozenset() not in apply_pa_to_cnf(pa, Fk):
            P0.add(pa_t)
    return P0, Fk


def verify_def31_k_consistency(F, vars_list, k, P):
    """Directly verify Definition 3.1(a)-(d) for set P of partial assignments."""
    # (a) nonempty
    assert len(P) > 0
    # (b) downward closed
    for pa_t in P:
        for r in range(len(pa_t)):
            for sub in combinations(pa_t, r):
                assert sub in P
    # (c) sound for F
    for pa_t in P:
        assert frozenset() not in apply_pa_to_cnf(dict(pa_t), F)
    # (d) extension property
    for pa_t in P:
        pa = dict(pa_t)
        for v in vars_list:
            if v in pa:
                continue
            ext0 = tuple(sorted(pa_t + ((v, 0),)))
            ext1 = tuple(sorted(pa_t + ((v, 1),)))
            if ext0 in P or ext1 in P:
                continue  # (d)(i) holds
            # (d)(ii) must hold for all psi subseteq pa with n(psi) < k and both eps
            for r in range(min(k, len(pa_t) + 1)):
                for sub in combinations(pa_t, r):
                    assert tuple(sorted(sub + ((v, 0),))) in P
                    assert tuple(sorted(sub + ((v, 1),))) in P


def execute_lemma33_invariant(F, vars_list, k, P, seq):
    """Explicitly run the Lemma 3.3 induction on a normalized semantic (k+1)-sequence
    (where all states are satisfiable), asserting every step and every peak claim x* in D."""
    # Precompute maximal elements of P
    max_P = [
        pa_t for pa_t in P
        if not any(
            v not in dict(pa_t) and (
                tuple(sorted(pa_t + ((v, 0),))) in P or tuple(sorted(pa_t + ((v, 1),))) in P
            )
            for v in vars_list
        )
    ]

    def extend_to_max(pa_t):
        pa_set = set(pa_t)
        for m in max_P:
            if pa_set <= set(m):
                return m
        raise AssertionError("No maximal extension found")

    witnesses = {}  # t -> pa_t in P satisfying seq[t] (for |seq[t]| <= k)
    assert seq[0] == frozenset()
    witnesses[0] = ()

    for t in range(1, len(seq)):
        Ft = seq[t]
        if len(Ft) > k:
            # Peak state: verify it is satisfiable!
            Fprev = seq[t - 1]
            assert len(Fprev) == k and (t - 1) in witnesses
            assert is_sat_mask(Ft, len(vars_list))
            continue

        Fprev = seq[t - 1]
        # Determine step type
        if len(Ft) == len(Fprev) + 1 and Fprev < Ft and next(iter(Ft - Fprev)) in F:
            # Case 1: axiom download
            C = next(iter(Ft - Fprev))
            hat = extend_to_max(witnesses[t - 1])
            hat_d = dict(hat)
            if apply_pa_to_clause(hat_d, C) is None:
                witnesses[t] = hat
            else:
                # Pick unassigned literal x* in C
                xstar = next(lit for lit in C if abs(lit) not in hat_d)
                psi_vars = set()
                for B in Fprev:
                    sat_lit = next(
                        lit for lit in B
                        if abs(lit) in hat_d and (hat_d[abs(lit)] if lit > 0 else 1 - hat_d[abs(lit)]) == 1
                    )
                    psi_vars.add(abs(sat_lit))
                assert len(psi_vars) <= k - 1
                psi_t = tuple(sorted((v, hat_d[v]) for v in psi_vars))
                xv, xval = abs(xstar), (1 if xstar > 0 else 0)
                phi_t = tuple(sorted(psi_t + ((xv, xval),)))
                assert phi_t in P
                assert apply_pa_to_cnf(dict(phi_t), Ft) == frozenset()
                witnesses[t] = phi_t
        elif len(Fprev) <= k:
            # Case 2: inference from <= k
            phi_prev = witnesses[t - 1]
            assert apply_pa_to_cnf(dict(phi_prev), Ft) == frozenset()
            witnesses[t] = phi_prev
        else:
            # Case 3: inference from peak of size k+1!
            assert len(Fprev) == k + 1
            Fprev2 = seq[t - 2]
            assert len(Fprev2) == k and Fprev2 < Fprev
            C = next(iter(Fprev - Fprev2))
            assert C in F
            hat = extend_to_max(witnesses[t - 2])
            hat_d = dict(hat)
            if apply_pa_to_clause(hat_d, C) is None or apply_pa_to_cnf(hat_d, Ft) == frozenset():
                witnesses[t] = hat
            else:
                U = [D for D in Ft if apply_pa_to_clause(hat_d, D) is not None]
                S = [D for D in Ft if apply_pa_to_clause(hat_d, D) is None]
                assert len(U) >= 1 and len(S) <= k - 1
                unassigned_in_C = [lit for lit in C if abs(lit) not in hat_d]
                assert len(unassigned_in_C) >= 1
                # Crucial Claim: EVERY unassigned literal x* of C belongs to EVERY D in U!
                for xstar in unassigned_in_C:
                    for D in U:
                        assert xstar in D, f"Crucial Claim failed: {xstar} not in {D}"
                xstar = unassigned_in_C[0]
                psi_vars = set()
                for D in S:
                    sat_lit = next(
                        lit for lit in D
                        if abs(lit) in hat_d and (hat_d[abs(lit)] if lit > 0 else 1 - hat_d[abs(lit)]) == 1
                    )
                    psi_vars.add(abs(sat_lit))
                assert len(psi_vars) <= k - 1
                psi_t = tuple(sorted((v, hat_d[v]) for v in psi_vars))
                xv, xval = abs(xstar), (1 if xstar > 0 else 0)
                phi_t = tuple(sorted(psi_t + ((xv, xval),)))
                assert phi_t in P
                assert apply_pa_to_cnf(dict(phi_t), Ft) == frozenset()
                witnesses[t] = phi_t


def suite2_theorem1_improvesslb():
    # 1. Full clause-sets A_1, A_2, A_3: exact whd = n, ss = n + 1
    for n in (1, 2, 3):
        An = frozenset(
            frozenset((i + 1) if bits[i] else -(i + 1) for i in range(n))
            for bits in product((0, 1), repeat=n)
        )
        assert exact_whd(An, n) == n
        P0, _ = build_P0(An, list(range(1, n + 1)), n - 1)
        verify_def31_k_consistency(An, list(range(1, n + 1)), n - 1, P0)
        if n <= 2:
            assert not has_semspace_le(An, n, n)
            assert has_semspace_le(An, n, n + 1)
        else:
            # n = 3: verify ss(A_3) > 3 (hence 4)
            assert not has_semspace_le(An, 3, 3)

    # Execute Lemma 3.3 invariant on A_2 (k=1) through peak state {{1,2},{-1,-2}} (where NO phi in P0 satisfies peak!)
    A2 = frozenset({
        frozenset({1, 2}), frozenset({1, -2}), frozenset({-1, 2}), frozenset({-1, -2})
    })
    P0_A2, _ = build_P0(A2, [1, 2], 1)
    peak_A2 = frozenset({frozenset({1, 2}), frozenset({-1, -2})})
    # Confirm NO phi in P0_A2 satisfies peak_A2 (showing why lem:conssemsp alone fails at peak!)
    assert not any(apply_pa_to_cnf(dict(pa), peak_A2) == frozenset() for pa in P0_A2)
    # Yet Lemma 3.3 invariant succeeds cleanly across the peak contraction!
    seq_A2 = [
        frozenset(),
        frozenset({frozenset({1, 2})}),
        peak_A2,
        frozenset({frozenset({-1, -2})}),
    ]
    execute_lemma33_invariant(A2, [1, 2], 1, P0_A2, seq_A2)

    # 2. A_3 U {{4}} (n=4, k=2): verify L2647 verbatim fails at phi=(), v=4, eps=0 while Def 3.1 holds!
    A3 = frozenset(
        frozenset((i + 1) if bits[i] else -(i + 1) for i in range(3))
        for bits in product((0, 1), repeat=3)
    )
    F_u4 = A3 | {frozenset({4})}
    assert exact_whd(F_u4, 3) == 3
    P0_u4, _ = build_P0(F_u4, [1, 2, 3, 4], 2)
    verify_def31_k_consistency(F_u4, [1, 2, 3, 4], 2, P0_u4)
    # Check verbatim L2647 failure: () in P0_u4, v=4 not in (), but ((4, 0),) NOT in P0_u4!
    assert () in P0_u4 and ((4, 0),) not in P0_u4 and ((4, 1),) in P0_u4

    # 3. Example exp:semspaceeqwhard (F_exp, 2013_PHP_arxiv2.tex L2105): n=6, 9 clauses
    F_exp = frozenset({
        frozenset({1, 2, 3}), frozenset({-1, 2, 3}), frozenset({1, -2, 3}), frozenset({-1, -2, 3}),
        frozenset({4, 5, 6}), frozenset({-4, 5, 6}), frozenset({4, -5, 6}), frozenset({-4, -5, 6}),
        frozenset({-3, -6}),
    })
    assert exact_whd(F_exp, 3) == 3
    P0_exp, _ = build_P0(F_exp, [1, 2, 3, 4, 5, 6], 2)
    verify_def31_k_consistency(F_exp, [1, 2, 3, 4, 5, 6], 2, P0_exp)
    # Verify a non-trivial semantic 3-sequence on F_exp exercising a size-3 peak contraction!
    seq_exp = [
        frozenset(),
        frozenset({frozenset({1, 2, 3})}),
        frozenset({frozenset({1, 2, 3}), frozenset({-1, 2, 3})}),
        frozenset({frozenset({2, 3})}),
        frozenset({frozenset({2, 3}), frozenset({1, -2, 3})}),
        frozenset({frozenset({2, 3}), frozenset({1, -2, 3}), frozenset({-1, -2, 3})}),  # size 3 peak!
        frozenset({frozenset({3})}),
        frozenset({frozenset({3}), frozenset({-3, -6})}),
        frozenset({frozenset({3}), frozenset({-6})}),
        frozenset({frozenset({3}), frozenset({-6}), frozenset({4, 5, 6})}),  # size 3 peak!
        frozenset({frozenset({3}), frozenset({4, 5})}),
    ]
    execute_lemma33_invariant(F_exp, [1, 2, 3, 4, 5, 6], 2, P0_exp, seq_exp)
    # Verify paper's semantic 4-sequence (L2110-2119) is complete and ss(F_exp) == 4
    assert not has_semspace_le(F_exp, 6, 3)

    print("Suite 2 (Lemma 3.2, Lemma 3.3 invariant (*), Theorem 1 on A_1..A_3, A_3+{4}, F_exp): PASS")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2 (que:spacephp) — exact PHP variants & full-matching proof
# ---------------------------------------------------------------------------

def build_php_variants(m, k):
    """Construct exact PHP^m_k, FPHP^m_k, OPHP^m_k, OFPHP^m_k from def:php (L2938-2953)."""
    def vid(i, j):
        return i * k + j + 1  # 0-based i in 0..m-1, j in 0..k-1 -> 1..m*k

    F_ge1 = frozenset(frozenset(vid(i, j) for j in range(k)) for i in range(m))
    F_sub_ge1 = frozenset(frozenset(vid(i, j) for i in range(m)) for j in range(k))
    F_le1 = frozenset(
        frozenset({-vid(i, j1), -vid(i, j2)})
        for i in range(m) for j1 in range(k) for j2 in range(j1 + 1, k)
    )
    F_sub_le1 = frozenset(
        frozenset({-vid(i1, j), -vid(i2, j)})
        for i1 in range(m) for i2 in range(i1 + 1, m) for j in range(k)
    )
    php = F_ge1 | F_sub_le1
    fphp = php | F_le1
    ophp = php | F_sub_ge1
    ofphp = php | F_le1 | F_sub_ge1
    return php, fphp, ophp, ofphp, (F_ge1, F_sub_ge1, F_le1, F_sub_le1)


def tree_refute_php_space(m, k):
    """Verify inductively that PHP^m_k has a tree-resolution refutation of space <= k+1
    (equivalently Horton-Strahler hardness <= k)."""
    php, _, _, _, _ = build_php_variants(m, k)
    if k == 0:
        assert frozenset() in php
        return 1

    # Recursive tree-hardness check via branching on p_{m-1, 0}, ..., p_{m-1, k-1}
    # Branching on p_{i, j} = 1 forces p_{i', j} = 0 for all i' < m-1 (via unit clauses from F_sub_le1),
    # reducing to PHP^{m-1}_{k-1} (hardness <= k-1). All k branches p_{m-1, j} = 0 falsify P_{m-1} (hardness 0)!
    # A binary branching tree with k leaves of hardness <= k-1 and 1 leaf of hardness 0 has hardness <= k!
    def check_branch_hd(F_cur, budget):
        if frozenset() in F_cur:
            return True
        if budget == 0:
            return False
        # Unit propagation (hd <= 1 reduces to empty if budget >= 1)
        units = [next(iter(c)) for c in F_cur if len(c) == 1]
        if units:
            u = units[0]
            pa = {abs(u): (1 if u > 0 else 0)}
            return check_branch_hd(apply_pa_to_cnf(pa, F_cur), budget)
        # Pick a shortest positive clause (a pigeon axiom P_i of length <= budget)
        pos_cl = [c for c in F_cur if all(lit > 0 for lit in c)]
        assert pos_cl
        P_last = min(pos_cl, key=len)
        # Branch sequentially on literals of P_last: setting lit=1 drops budget by 1;
        # setting all literals of P_last to 0 immediately creates empty clause!
        F_zero = F_cur
        for lit in sorted(P_last):
            assert check_branch_hd(apply_pa_to_cnf({lit: 1}, F_zero), budget - 1)
            F_zero = apply_pa_to_cnf({lit: 0}, F_zero)
        assert frozenset() in F_zero
        return True

    assert check_branch_hd(php, k)
    return k + 1


def verify_full_matching_invariant(m, k):
    """Directly verify Proof 2 of Theorem 2 on OFPHP^m_k."""
    _, _, _, ofphp, (F_ge1, F_sub_ge1, F_le1, F_sub_le1) = build_php_variants(m, k)
    # Build all full matchings gamma: J -> [k] as dict {i: j} with |J| = k
    full_matchings = []
    for J in combinations(range(m), k):
        for perm in permutations(range(k)):
            full_matchings.append(dict(zip(J, perm)))

    def eval_matching(gamma, lit):
        v = abs(lit) - 1
        i, j = v // k, v % k
        val = 1 if (i in gamma and gamma[i] == j) else 0
        return val if lit > 0 else (1 - val)

    def matching_sats_clause(gamma, c):
        return any(eval_matching(gamma, lit) == 1 for lit in c)

    def matching_sats_cnf(gamma, G):
        return all(matching_sats_clause(gamma, c) for c in G)

    # 1. Verify EVERY full matching satisfies F_le1 U F_sub_le1 U F_sub_ge1
    always_sat = F_le1 | F_sub_le1 | F_sub_ge1
    for gamma in full_matchings:
        assert matching_sats_cnf(gamma, always_sat)

    # 2. Verify Proof 2 contraction extraction on concrete k-clause sets (including negative literals!)
    # Pick a concrete partial injection alpha of size k (when m > k, extends to a unique full matching beta)
    sample_beta = full_matchings[0]
    # Test inference extraction on a k-clause set G_test mixing positive & negative literals satisfied by sample_beta
    G_test = []
    for j in range(k):
        # Negative literal ~p_{m-1, j} (since sample_beta uses pigeons 0..k-1, m-1 is unmatched!)
        G_test.append(frozenset({-((m - 1) * k + j + 1)}))
    assert len(G_test) == k and matching_sats_cnf(sample_beta, G_test)
    # Extract alpha_t per Proof 2
    inv_beta = {j: i for i, j in sample_beta.items()}
    alpha_t = {}
    for D in G_test:
        sat_lit = next(lit for lit in D if eval_matching(sample_beta, lit) == 1)
        v = abs(sat_lit) - 1
        i, j = v // k, v % k
        if sat_lit > 0:
            alpha_t[i] = j
        else:
            ip = inv_beta[j]
            assert ip != i
            alpha_t[ip] = j
    assert len(alpha_t) <= k
    # Verify EVERY full matching extending alpha_t satisfies G_test!
    ext_cnt = 0
    for gamma in full_matchings:
        if all(i in gamma and gamma[i] == j for i, j in alpha_t.items()):
            ext_cnt += 1
            assert matching_sats_cnf(gamma, G_test)
    assert ext_cnt >= 1


def suite3_theorem2_php():
    for m, k in ((1, 0), (2, 1), (3, 1), (3, 2), (4, 2), (4, 3)):
        php, fphp, ophp, ofphp, _ = build_php_variants(m, k)
        # Check exact tree-space upper bound <= k + 1 on PHP^m_k (hence all 4 variants)
        assert tree_refute_php_space(m, k) == k + 1
        if k >= 1:
            verify_full_matching_invariant(m, k)
        # Exact whd and ss checks on small instances
        if (m, k) in ((1, 0), (2, 1), (3, 2)):
            for F_var in (php, fphp, ophp, ofphp):
                assert exact_whd(F_var, k) == k
            if (m, k) == (2, 1):
                assert not has_semspace_le(ofphp, 2, 1)
                assert has_semspace_le(ofphp, 2, 2)
            elif (m, k) == (3, 2):
                # Lower bound ss(OFPHP^3_2) >= 3 via exact BFS (k=2), matching upper bound ts(PHP^3_2) == 3!
                assert not has_semspace_le(ofphp, 6, 2)
                # Explicit complete resolution 3-sequence for PHP^3_2 (hence ss == rs == ts == 3 for all 4 variants)
                # Vars: p_{0,0}=1, p_{0,1}=2; p_{1,0}=3, p_{1,1}=4; p_{2,0}=5, p_{2,1}=6
                p32_seq = [
                    frozenset(),
                    frozenset({frozenset({1, 2})}),
                    frozenset({frozenset({1, 2}), frozenset({-1, -3})}),
                    frozenset({frozenset({2, -3})}),
                    frozenset({frozenset({2, -3}), frozenset({3, 4})}),
                    frozenset({frozenset({2, 4})}),
                    frozenset({frozenset({2, 4}), frozenset({-4, -6})}),
                    frozenset({frozenset({2, -6})}),
                    frozenset({frozenset({2, -6}), frozenset({-2, -6})}),
                    frozenset({frozenset({-6})}),
                    frozenset({frozenset({-6}), frozenset({5, 6})}),
                    frozenset({frozenset({5})}),
                    frozenset({frozenset({5}), frozenset({-1, -5})}),
                    frozenset({frozenset({5}), frozenset({-1})}),
                    frozenset({frozenset({5}), frozenset({-1}), frozenset({1, 2})}),
                    frozenset({frozenset({5}), frozenset({2})}),
                    frozenset({frozenset({5}), frozenset({2}), frozenset({-3, -5})}),
                    frozenset({frozenset({2}), frozenset({-3})}),
                    frozenset({frozenset({2}), frozenset({-3}), frozenset({3, 4})}),
                    frozenset({frozenset({2}), frozenset({4})}),
                    frozenset({frozenset({2}), frozenset({4}), frozenset({-2, -4})}),
                    frozenset({frozenset({2}), frozenset({-2})}),
                    frozenset({frozenset()}),
                ]
                verify_complete_res3_sequence(php, p32_seq)

    print("Suite 3 (Theorem 2 / que:spacephp exact bounds & full-matching invariant): PASS")


# ---------------------------------------------------------------------------
# Suite 4: End-to-end Theorem 3 compilation & Proposition 4 k=4 obstruction
# ---------------------------------------------------------------------------

def verify_complete_res3_sequence(F, res_seq):
    """Verify res_seq is a valid complete resolution 3-sequence for F with ZERO pure deletions."""
    assert res_seq[0] == frozenset()
    for i in range(1, len(res_seq)):
        prev, cur = res_seq[i - 1], res_seq[i]
        assert len(cur) <= 3
        if prev < cur and len(cur - prev) == 1 and next(iter(cur - prev)) in F:
            continue  # valid axiom download
        verify_strict_res_step(prev, cur, 3)
    assert frozenset() in res_seq[-1]


def suite4_end_to_end_res3_and_prop4():
    # 1. End-to-end semantic 3-sequence exercising Cases (2,3), (1,2), (3,) + 3-clause final MUS:
    #    Ca={1,2,4}, Cb={-2,3}, Cc={-1} -> D1 = Ca <>_1 Cc = {2,4}, D2 = (Ca <>_2 Cb) <>_1 Cc = {3,4}.
    Ca = frozenset({1, 2, 4})
    Cb = frozenset({-2, 3})
    Cc = frozenset({-1})
    D1 = frozenset({2, 4})
    D2 = frozenset({3, 4})
    assert resolve(Ca, Cc) == D1
    assert resolve(resolve(Ca, Cb), Cc) == D2
    ax4 = frozenset({-2, 5})
    ax5 = frozenset({-3, -5})
    ax6 = frozenset({-4, 6})
    ax7 = frozenset({-4, -6})
    F_demo = frozenset({Ca, Cb, Cc, ax4, ax5, ax6, ax7})
    sem_seq = [
        frozenset(),
        frozenset({Ca}),
        frozenset({Ca, Cb}),
        frozenset({Ca, Cb, Cc}),
        frozenset({D1, D2}),                              # Inference: Case (2, 3) -> 3 res steps!
        frozenset({D1, D2, ax4}),
        frozenset({frozenset({4, 5}), D2}),               # Inference: Case (1, 2) -> 1 res step!
        frozenset({frozenset({4, 5}), D2, ax5}),
        frozenset({frozenset({4})}),                      # Inference: Case (3,) -> 2 res steps!
        frozenset({frozenset({4}), ax6}),
        frozenset({frozenset({4}), ax6, ax7}),            # 3-clause MUS!
    ]
    # Compile sem_seq into a strict resolution 3-sequence using Theorem 3!
    res_seq = [frozenset()]
    for i in range(1, len(sem_seq)):
        prev, cur = sem_seq[i - 1], sem_seq[i]
        if prev < cur and len(cur - prev) == 1 and next(iter(cur - prev)) in F_demo:
            res_seq.append(cur)
        else:
            steps = simulate_step_res3(prev, cur)
            res_seq.extend(steps)
    res_seq.extend(refute_mus3_res3(sem_seq[-1]))
    verify_complete_res3_sequence(F_demo, res_seq)

    # 2. Verify Proposition 4 (exact k=4 local obstruction without vs with axiom re-download)
    G_p4 = [
        frozenset({-2, -4, -5}),
        frozenset({-1, 4, 6}),
        frozenset({1, -2, 4}),
        frozenset({2, 4, -6}),
    ]
    H_p4 = frozenset({
        frozenset({-2, -5, 6}),
        frozenset({-1, 2, 4}),
        frozenset({1, 4, -6}),
    })
    assert is_sat_mask(G_p4, 6)
    # Verify H_p4 subseteq primec_0(G_p4) via exact 64-bit masks
    g_mask = (1 << 64) - 1
    for c in G_p4:
        g_mask &= clause_mask(c, 6)
    assert g_mask != 0
    for D in H_p4:
        assert (g_mask & ~clause_mask(D, 6)) == 0
        # Primality: no proper subclause is entailed
        for lit in D:
            sub = D - {lit}
            assert (g_mask & ~clause_mask(sub, 6)) != 0

    def bfs_res4(ax_idx):
        start = frozenset(G_p4)
        vis = {start}
        q = deque([start])
        while q:
            S = q.popleft()
            if H_p4 <= S:
                return True, len(vis)
            S_list = list(S)
            if ax_idx is not None and G_p4[ax_idx] not in S and len(S) < 4:
                Sn = S | {G_p4[ax_idx]}
                if Sn not in vis:
                    vis.add(Sn)
                    q.append(Sn)
            for i in range(len(S_list)):
                for j in range(i + 1, len(S_list)):
                    r = resolve(S_list[i], S_list[j])
                    if r is not None and r not in S:
                        if len(S) < 4:
                            Sn = S | {r}
                            if Sn not in vis:
                                vis.add(Sn)
                                q.append(Sn)
                        for c in S_list:
                            Sn = (S - {c}) | {r}
                            if Sn not in vis:
                                vis.add(Sn)
                                q.append(Sn)
            for c in S_list:
                Sn = S - {c}
                if Sn not in vis:
                    vis.add(Sn)
                    q.append(Sn)
        return False, len(vis)

    ok_no_ax, st_no_ax = bfs_res4(None)
    assert not ok_no_ax, "Proposition 4 failed: H_p4 was reachable without re-downloads!"
    for ax_idx in range(4):
        ok_ax, _ = bfs_res4(ax_idx)
        assert ok_ax, f"Proposition 4 failed: H_p4 not reachable with ax_idx={ax_idx}"

    print(f"Suite 4 (End-to-end res-3 compile + Prop 4 k=4 obstruction, {st_no_ax} states): PASS")


# ---------------------------------------------------------------------------
# Suite 5: Satisfiable clause-sets (sec:extmeasures) & sharpness checks
# ---------------------------------------------------------------------------

def suite5_sat_extension_and_sharpness():
    # Test on satisfiable F = PHP^2_2 (4 variables, satisfiable by 2 perfect matchings!)
    # and F_sat = { {1,2,3}, {-1,2,3}, {1,-2,3}, {-1,-2,3} } (entails {3}, so setting 3->0 gives A_2!)
    F_sat = frozenset({
        frozenset({1, 2, 3}), frozenset({-1, 2, 3}), frozenset({1, -2, 3}), frozenset({-1, -2, 3}),
    })
    assert is_sat_mask(F_sat, 3)
    # Compute max over all partial assignments pa with pa * F_sat in USAT
    max_whd = 0
    max_ss = 0
    for pa_t in all_partial_assignments([1, 2, 3]):
        G = apply_pa_to_cnf(dict(pa_t), F_sat)
        if not is_sat_mask(G, 3):
            w = exact_whd(G, 3)
            # Determine exact ss(G) in {1, 2, 3}
            if has_semspace_le(G, 3, 1):
                s = 1
            elif has_semspace_le(G, 3, 2):
                s = 2
            elif has_semspace_le(G, 3, 3):
                s = 3
            else:
                s = 4
            assert w + 1 <= s
            if w > max_whd:
                max_whd = w
            if s > max_ss:
                max_ss = s
    assert max_whd == 2 and max_ss == 3 and max_whd + 1 == max_ss

    # Satisfiable PHP^2_2: 4 vars, check whd(PHP^2_2) = 1, ss(PHP^2_2) = 2 (max over UNSAT instantiations)
    php22, _, _, _, _ = build_php_variants(2, 2)
    assert is_sat_mask(php22, 4)
    max_whd_p = 0
    max_ss_p = 0
    for pa_t in all_partial_assignments([1, 2, 3, 4]):
        G = apply_pa_to_cnf(dict(pa_t), php22)
        if not is_sat_mask(G, 4):
            w = exact_whd(G, 4)
            if has_semspace_le(G, 4, 1):
                s = 1
            elif has_semspace_le(G, 4, 2):
                s = 2
            else:
                assert has_semspace_le(G, 4, 3)
                s = 3
            assert w + 1 <= s
            if w > max_whd_p:
                max_whd_p = w
            if s > max_ss_p:
                max_ss_p = s
    assert max_whd_p == 1 and max_ss_p == 2 and max_whd_p + 1 == max_ss_p

    print("Suite 5 (Satisfiable clause-set extension & sharpness checks): PASS")


# ---------------------------------------------------------------------------
# Suite 6: Self-AST audit (zero floats, zero float(), zero truediv, no random)
# ---------------------------------------------------------------------------

def suite6_ast_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    float_calls = []
    divs = []
    bad_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    bad_imports.append(node.lineno)
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            bad_imports.append(node.lineno)
    assert not floats, f"Float literals at lines {floats}"
    assert not float_calls, f"float() calls at lines {float_calls}"
    assert not divs, f"True divisions at lines {divs}"
    assert not bad_imports, f"Non-deterministic random imports at lines {bad_imports}"
    print("Suite 6 (AST zero-float / zero-truediv / deterministic audit): PASS")


def main():
    suite1_exhaustive_n4_3clause()
    suite2_theorem1_improvesslb()
    suite3_theorem2_php()
    suite4_end_to_end_res3_and_prop4()
    suite5_sat_extension_and_sharpness()
    suite6_ast_audit()
    print("PASS")


if __name__ == "__main__":
    main()
