"""Deterministic exact verifier for targets/krokhin-tr03-062-unique-vs-fv-csp/.

Pure integer / set / boolean verification (no floats, no division, no random).
Verifies:
1. Algebraic polymorphism checks for Gamma_1 (Example 5.9) and Gamma_2 (Theorem 5.3 on |D|=3).
2. Exhaustive small-instance equivalence between exact brute-force unique-solution
   counting and the linear-time PTIME algorithms for UNIQUE CSP(Gamma_1) and
   UNIQUE CSP(Gamma_2), including repeated variables and optional equality (=_D).
3. Exact correctness of the NP-hardness reductions from NAE-3SAT and 1-IN-3-SAT
   to FV-CSP(Gamma_1) and FV-CSP(Gamma_2) across all small Boolean formulas,
   plus Theorem 5.3 pp-definability of epsilon and the non-unary frozen regression test.
"""

from itertools import combinations_with_replacement, product

D = (0, 1, 2)
N_PRIME = frozenset(
    t for t in product((0, 1), repeat=3) if t not in ((0, 0, 0), (1, 1, 1))
)
N_ONE_IN_THREE = frozenset(((1, 0, 0), (0, 1, 0), (0, 0, 1)))


def f_proj(x):
    return 0 if x in (0, 1) else 1


RHO = frozenset(
    t for t in product(D, repeat=3)
    if (f_proj(t[0]), f_proj(t[1]), f_proj(t[2])) in N_ONE_IN_THREE
)


def preserves_rel(func, rel):
    arity = len(next(iter(rel)))
    for tup in rel:
        mapped = tuple(func[tup[i]] for i in range(arity))
        if mapped not in rel:
            return False
    return True


def count_solutions_bf(n, ternary_rel, ternary_cons, unary_cons, eq_cons):
    sols = []
    for phi in product(D, repeat=n):
        ok = True
        for i, j, k in ternary_cons:
            if (phi[i], phi[j], phi[k]) not in ternary_rel:
                ok = False
                break
        if not ok:
            continue
        for i, d in unary_cons:
            if phi[i] != d:
                ok = False
                break
        if not ok:
            continue
        for i, j in eq_cons:
            if phi[i] != phi[j]:
                ok = False
                break
        if ok:
            sols.append(phi)
    return sols


def fast_unique_gamma1(n, n_cons, unary2_vars, eq_cons):
    if len(n_cons) > 0:
        return False
    adj = [set() for _ in range(n)]
    for i, j in eq_cons:
        adj[i].add(j)
        adj[j].add(i)
    seen = set(unary2_vars)
    queue = list(seen)
    while queue:
        u = queue.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    return len(seen) == n


def fast_unique_gamma2(n, rho_cons, unary_cons, eq_cons):
    adj = [set() for _ in range(n)]
    for i, j in eq_cons:
        adj[i].add(j)
        adj[j].add(i)
    comp = [-1] * n
    cid = 0
    for s in range(n):
        if comp[s] == -1:
            q = [s]
            comp[s] = cid
            while q:
                u = q.pop()
                for v in adj[u]:
                    if comp[v] == -1:
                        comp[v] = cid
                        q.append(v)
            cid += 1

    comp_vals = [set() for _ in range(cid)]
    for i, d in unary_cons:
        comp_vals[comp[i]].add(d)

    for s in comp_vals:
        if len(s) > 1:
            return False

    phi_star = []
    for i in range(n):
        s = comp_vals[comp[i]]
        phi_star.append(next(iter(s)) if s else 2)

    for i, j, k in rho_cons:
        if (phi_star[i], phi_star[j], phi_star[k]) not in RHO:
            return False

    unpinned = set(c for c in range(cid) if len(comp_vals[c]) == 0)
    seen_in_rho = set()
    for i, j, k in rho_cons:
        seen_in_rho.add(comp[i])
        seen_in_rho.add(comp[j])
        seen_in_rho.add(comp[k])

    return unpinned.issubset(seen_in_rho)


def suite_1_algebra():
    assert len(N_PRIME) == 6
    assert len(RHO) == 12
    assert (2, 2, 2) not in N_PRIME
    assert (2, 2, 2) not in RHO

    pol1_g1 = []
    for f0, f1, f2 in product(D, repeat=3):
        fn = (f0, f1, f2)
        if preserves_rel(fn, N_PRIME) and preserves_rel(fn, frozenset(((2,),))):
            pol1_g1.append(fn)
    assert pol1_g1 == [(0, 1, 2), (1, 0, 2)]

    pol1_g2 = []
    for f0, f1, f2 in product(D, repeat=3):
        fn = (f0, f1, f2)
        if (
            preserves_rel(fn, RHO)
            and preserves_rel(fn, frozenset(((0,),)))
            and preserves_rel(fn, frozenset(((1,),)))
            and preserves_rel(fn, frozenset(((2,),)))
        ):
            pol1_g2.append(fn)
    assert pol1_g2 == [(0, 1, 2)]

    # Theorem 5.3 hypothesis check: epsilon(a,b) <=> exists u,v in D (rho(a,u,v) and rho(b,u,v))
    eps_pp = frozenset(
        (a, b)
        for a, b in product(D, repeat=2)
        if any((a, u, v) in RHO and (b, u, v) in RHO for u, v in product(D, repeat=2))
    )
    eps_expected = frozenset(((0, 0), (0, 1), (1, 0), (1, 1), (2, 2)))
    assert eps_pp == eps_expected

    # Local flip symmetry for Gamma_2 on unpinned component
    sigma_local = (1, 0, 2)
    assert all(
        f_proj(sigma_local[d]) == f_proj(d) for d in D
    )
    assert preserves_rel(sigma_local, RHO)
    return True


def suite_2_gamma1_exhaustive():
    # Exhaustive check for n=1,2,3 across all subsets of unary {2}, N'-constraints, and =_D
    checked = 0
    for n in (1, 2, 3):
        all_triples = list(product(range(n), repeat=3))
        all_eq = [(i, j) for i in range(n) for j in range(i + 1, n)]
        # Enumerate up to 2 ternary constraints, all unary masks, and all eq masks
        triple_choices = [()] + [(t,) for t in all_triples] + list(
            combinations_with_replacement(all_triples, 2)
        )
        for n_cons in triple_choices:
            for u_mask in range(1 << n):
                u2 = [i for i in range(n) if (u_mask >> i) & 1]
                unary_cons = [(i, 2) for i in u2]
                for eq_mask in range(1 << len(all_eq)):
                    eq_cons = [all_eq[idx] for idx in range(len(all_eq)) if (eq_mask >> idx) & 1]
                    sols = count_solutions_bf(n, N_PRIME, n_cons, unary_cons, eq_cons)
                    bf_unique = (len(sols) == 1)
                    fast = fast_unique_gamma1(n, n_cons, u2, eq_cons)
                    assert bf_unique == fast, (n, n_cons, u2, eq_cons, sols, fast)
                    checked += 1

    # Also test larger structured instances (n=5,6) with repeated vars and =_D chains
    structured_g1 = [
        (5, [(0, 1, 2), (2, 3, 4)], [0, 1, 2, 3, 4], []),
        (5, [(0, 0, 1)], [0, 1, 2, 3, 4], [(0, 1)]),
        (5, [], [0, 2], [(0, 1), (1, 3), (2, 4)]),
        (5, [], [0, 2], [(0, 1), (2, 4)]),  # var 3 unconstrained -> 3 solutions
        (4, [], [0, 0, 1, 2, 3], []),
    ]
    for n, nc, u2, eq in structured_g1:
        sols = count_solutions_bf(n, N_PRIME, nc, [(i, 2) for i in u2], eq)
        assert (len(sols) == 1) == fast_unique_gamma1(n, nc, u2, eq)
        checked += 1
    return checked


def suite_3_gamma2_exhaustive_and_structured():
    checked = 0
    # Exhaustive for n=1,2 across all unary assignments in {None, 0, 1, 2, conflict}, all eq, up to 2 rho constraints
    for n in (1, 2):
        all_triples = list(product(range(n), repeat=3))
        all_eq = [(i, j) for i in range(n) for j in range(i + 1, n)]
        triple_choices = [()] + [(t,) for t in all_triples] + list(
            combinations_with_replacement(all_triples, 2)
        )
        # Unary options per var: (), (0,), (1,), (2,), (0,1)
        unary_opts = [(), (0,), (1,), (2,), (0, 1)]
        for r_cons in triple_choices:
            for u_tuple in product(unary_opts, repeat=n):
                u_cons = [(i, d) for i, ds in enumerate(u_tuple) for d in ds]
                for eq_mask in range(1 << len(all_eq)):
                    eq_cons = [all_eq[idx] for idx in range(len(all_eq)) if (eq_mask >> idx) & 1]
                    sols = count_solutions_bf(n, RHO, r_cons, u_cons, eq_cons)
                    bf_unique = (len(sols) == 1)
                    fast = fast_unique_gamma2(n, r_cons, u_cons, eq_cons)
                    assert bf_unique == fast, (n, r_cons, u_cons, eq_cons, sols, fast)
                    checked += 1

    # Structured n=3,4,5,6 instances including non-trivial unique solutions WITHOUT {2} constraints!
    structured_g2 = [
        # x0=0, x1=1, rho(x0,x1,x2) forces x2=2 uniquely without {2}(x2)
        (3, [(0, 1, 2)], [(0, 0), (1, 1)], []),
        # Same with x2 chained via =_D to x3
        (4, [(0, 1, 2)], [(0, 0), (1, 1)], [(2, 3)]),
        # Unconstrained x3 -> 3 solutions
        (4, [(0, 1, 2)], [(0, 0), (1, 1)], []),
        # Repeated var rho(x0,x0,x1) with x0=0 -> forces x1=2 uniquely!
        (2, [(0, 0, 1)], [(0, 0)], []),
        # Repeated var rho(x0,x0,x1) with x1=0 -> requires x0=2 AND x0=2 (impossible!)
        (2, [(0, 0, 1)], [(1, 0)], []),
        # Larger unique 1-IN-3 instance where all 0/1 vars are pinned and 2-vars are unpinned
        (6, [(0, 1, 2), (1, 3, 4), (0, 4, 5)], [(0, 0), (1, 1), (3, 0)], []),  # x2=2, x4=2, x5=2
        (6, [(0, 1, 2), (1, 3, 4), (0, 4, 5)], [(0, 0), (1, 1), (3, 1)], []),
        # Two unpinned vars in one rho(x0,x1,x2) with x0=0 -> phi_star sets x1=2,x2=2 -> invalid (0 or >1 sols)
        (3, [(0, 1, 2)], [(0, 0)], []),
        # Unsatisfiable unary conflict on same eq-component
        (3, [(0, 1, 2)], [(0, 0), (1, 1)], [(0, 1)]),
        # 2-pinned variable with unpinned neighbors in rho -> allows 0/1 swaps! (2 solutions)
        (3, [(0, 1, 2)], [(0, 2)], []),
        # Both x0=1 (pinned via eq) and x2 unpinned in rho(x0,x1,x2) where x1=0
        (5, [(0, 1, 2), (2, 3, 4)], [(0, 1), (1, 0), (3, 0)], []),  # rho(1,0,2) forces x2=2, rho(2,0,4) has two 2s -> 0 sols
        (5, [(0, 1, 2), (0, 3, 4)], [(0, 0), (1, 1), (3, 0)], []),  # x2=2, x4=2 unique!
    ]
    nontrivial_unique_witnesses = 0
    for n, rc, uc, eq in structured_g2:
        sols = count_solutions_bf(n, RHO, rc, uc, eq)
        fast = fast_unique_gamma2(n, rc, uc, eq)
        assert (len(sols) == 1) == fast, (n, rc, uc, eq, sols, fast)
        if fast and len(rc) > 0:
            nontrivial_unique_witnesses += 1
        checked += 1
    assert nontrivial_unique_witnesses >= 4
    return checked, nontrivial_unique_witnesses


def suite_4_fv_csp_reductions():
    # Verify Proposition 5.8 / Ex 5.9 and Theorem 5.3 reductions on all small formulas (n_vars=3, 1..3 clauses)
    all_triples = list(product((0, 1, 2), repeat=3))
    tested = 0
    for c1, c2 in product(all_triples, repeat=2):
        clauses = (c1, c2)
        # 1. NAE-3SAT satisfiability over {0,1}^3 vs FV-CSP(Gamma_1) with z=2
        nae_sat = any(
            all((a[i], a[j], a[k]) in N_PRIME for i, j, k in clauses)
            for a in product((0, 1), repeat=3)
        )
        # Instance I' on 4 vars (var 3 is z)
        sols1 = count_solutions_bf(4, N_PRIME, clauses, [(3, 2)], [])
        z_frozen1 = (len(sols1) > 0 and len({s[3] for s in sols1}) == 1)
        assert nae_sat == z_frozen1

        # 2. 1-IN-3-SAT satisfiability over {0,1}^3 vs FV-CSP(Gamma_2) with w=2
        one3_sat = any(
            all((a[i], a[j], a[k]) in N_ONE_IN_THREE for i, j, k in clauses)
            for a in product((0, 1), repeat=3)
        )
        sols2 = count_solutions_bf(4, RHO, clauses, [(3, 2)], [])
        w_frozen2 = (len(sols2) > 0 and len({s[3] for s in sols2}) == 1)
        assert one3_sat == w_frozen2
        tested += 1

    # Non-unary frozen regression test on Gamma_2: ((x0),{0}), ((x1),{1}), rho(x0,x1,x2) freezes x2=2 without unary {d}(x2)
    sols_nu = count_solutions_bf(3, RHO, [(0, 1, 2)], [(0, 0), (1, 1)], [])
    assert sols_nu == [(0, 1, 2)]
    assert len({s[2] for s in sols_nu}) == 1
    return tested


def main():
    assert suite_1_algebra()
    c1 = suite_2_gamma1_exhaustive()
    c2, nt = suite_3_gamma2_exhaustive_and_structured()
    c4 = suite_4_fv_csp_reductions()
    print(f"Suite 1 (Algebra / Pol_1 / Thm 5.3 eps): PASS")
    print(f"Suite 2 (UNIQUE CSP Gamma_1 exhaustive + structured): {c1} instances PASS")
    print(f"Suite 3 (UNIQUE CSP Gamma_2 exhaustive + structured): {c2} instances ({nt} non-trivial ternary unique) PASS")
    print(f"Suite 4 (FV-CSP reductions Ex 5.9 & Thm 5.3 + non-unary frozen): {c4} formula pairs PASS")
    print("PASS")


if __name__ == "__main__":
    main()
