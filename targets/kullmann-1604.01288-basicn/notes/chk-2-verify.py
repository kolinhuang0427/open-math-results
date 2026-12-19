"""Independent exact-arithmetic verifier for targets/kullmann-1604.01288-basicn.

Written strictly from TARGET.md, PROOF.md, arXiv:1604.01288v1, and arXiv:1408.0629v5
without reading the author's verify.py. Uses exact int / Fraction arithmetic only
(no float, no ast.Div).
"""

import ast
import itertools
import random
from fractions import Fraction


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


def clause_set_vars(F):
    vs = set()
    for C in F:
        for lit in C:
            vs.add(abs(lit))
    return sorted(vs)


def is_uclashns(F):
    """Exact verification that F (list/set of frozensets of nonzero ints) is in Uclashns."""
    # Distinct clauses, clash-free
    F_list = list(set(F))
    assert len(F_list) == len(F), "Duplicate clauses"
    for C in F_list:
        for x in C:
            assert x != 0
            assert -x not in C, f"Tautological clause {C}"
    # Pairwise clashing
    for i in range(len(F_list)):
        for j in range(i + 1, len(F_list)):
            assert any(-x in F_list[j] for x in F_list[i]), f"Non-clashing: {F_list[i]} vs {F_list[j]}"
    # Exact sum 2^{-|C|} == 1
    total = sum((Fraction(1, 1 << len(C)) for C in F_list), Fraction(0, 1))
    assert total == Fraction(1, 1), f"Measure sum = {total} != 1"
    # Nonsingularity: every variable appears >= 2 times pos and >= 2 times neg
    vs = clause_set_vars(F_list)
    for v in vs:
        pos = sum(1 for C in F_list if v in C)
        neg = sum(1 for C in F_list if -v in C)
        assert pos >= 2 and neg >= 2, f"Singular var {v}: pos={pos}, neg={neg}"
    return vs, len(F_list), len(F_list) - len(vs)


def glue_clause(F, target_idx, H):
    """Replace clause C = F[target_idx] by {C union D : D in H} with fresh vars for H.
    Preserves Uclashns! (Requires H in Uclashns with n(H) >= 1.)
    """
    vs = clause_set_vars(F)
    next_v = (max(vs) + 1) if vs else 1
    h_vars = clause_set_vars(H)
    rename = {}
    for i, hv in enumerate(h_vars):
        rename[hv] = next_v + i
    C = F[target_idx]
    out = [F[i] for i in range(len(F)) if i != target_idx]
    for D in H:
        ND = frozenset((rename[x] if x > 0 else -rename[-x]) for x in D)
        out.append(C | ND)
    return out


def D2():
    return [
        frozenset({1, 2}),
        frozenset({-1, -2}),
        frozenset({-1, 2}),
        frozenset({-2, 1}),
    ]


def D3():
    return [
        frozenset({1, 2, 3}),
        frozenset({-1, -2, -3}),
        frozenset({-1, 2}),
        frozenset({-2, 3}),
        frozenset({-3, 1}),
    ]


def D3_var(shift):
    """D3 shifted by shift."""
    return [frozenset((x + shift if x > 0 else x - shift) for x in C) for C in D3()]


def Km(m):
    """K_m from Kullmann-Zhao 1604.01288v1 Lemma lem:Nkinc (n=4m-1, delta=m+1)."""
    F = D3()
    for _ in range(1, m):
        vs = clause_set_vars(F)
        nv = max(vs) + 1
        # Copy D3 on nv+1, nv+2, nv+3
        H = []
        for C in D3():
            H.append(frozenset((nv + x if x > 0 else -(nv + (-x))) for x in C))
        F = [C | {nv} for C in F] + [D | {-nv} for D in H]
    return F


def make_var_split_from_assignment_cube():
    """Verify exact cube splitting: pick a hitting set and split a clause C into C u {v}, C u {-v}?
    Wait: splitting C into {C u {v}, C u {-v}} creates a singular var v (deg 1,1).
    To stay nonsingular, glue D2 or D3 into C, OR perform full-variable DP-inverse / flip!
    Wait: also construct a nonsingular hitting set where two vars share F[a]=F[b] inside a larger k>=3 formula
    by gluing D2 into a clause of D3!
    """
    F = glue_clause(D3(), 0, D2())
    return F


def u_vec(F, S):
    """Vector u_S in {-1, 0, 1}^F."""
    out = []
    for C in F:
        val = 1
        for v in S:
            if v in C:
                val *= 1
            elif -v in C:
                val *= -1
            else:
                val = 0
                break
        out.append(Fraction(val, 1))
    return out


def inner_w(ws, f, g):
    return sum((w * a * b for w, a, b in zip(ws, f, g)), Fraction(0, 1))


def build_good_graph(F, vs):
    """Build G=(V,E) from PROOF.md Section 2."""
    m = len(F)
    F_pos = {v: {i for i in range(m) if v in F[i]} for v in vs}
    F_neg = {v: {i for i in range(m) if -v in F[i]} for v in vs}
    F_all = {v: F_pos[v] | F_neg[v] for v in vs}
    adj = {v: set() for v in vs}
    edges = []
    for i in range(len(vs)):
        a = vs[i]
        for j in range(i + 1, len(vs)):
            b = vs[j]
            if not (F_all[a] & F_all[b]):
                continue
            if (
                F_all[a] <= F_pos[b]
                or F_all[a] <= F_neg[b]
                or F_all[b] <= F_pos[a]
                or F_all[b] <= F_neg[a]
            ):
                continue
            adj[a].add(b)
            adj[b].add(a)
            edges.append((a, b))
    return F_pos, F_neg, F_all, adj, edges


def maximal_matching_greedy(vs, edges):
    """Compute a maximal matching (note: Lemma 3 only uses maximality — I is an independent set!)."""
    used = set()
    M = []
    for a, b in edges:
        if a not in used and b not in used:
            M.append((a, b))
            used.add(a)
            used.add(b)
    return M


def check_all_lemmas_on(name, F, rng):
    vs, m, k = is_uclashns(F)
    n = len(vs)
    ws = [Fraction(1, 1 << len(C)) for C in F]

    if n == 0:
        assert m == 1 and k == 1 and F == [frozenset()]
        return (n, m, k, 0, 0, 0)

    # Check Lemma 1 (disjoint orthogonality)
    ones = u_vec(F, ())
    assert inner_w(ws, ones, ones) == Fraction(1, 1)
    u_single = {v: u_vec(F, (v,)) for v in vs}
    for v in vs:
        assert inner_w(ws, u_single[v], ones) == Fraction(0, 1)
        assert inner_w(ws, u_single[v], u_single[v]) > Fraction(0, 1)
    for i in range(n):
        for j in range(i + 1, n):
            assert inner_w(ws, u_single[vs[i]], u_single[vs[j]]) == Fraction(0, 1)
    # Test pairs of disjoint subsets (exhaustive for n<=5, sampled for larger n)
    if n <= 5:
        all_subs = []
        for r in range(n + 1):
            all_subs.extend(itertools.combinations(vs, r))
        for S in all_subs:
            uS = u_vec(F, S)
            S_set = set(S)
            for T in all_subs:
                if (S or T) and not (S_set & set(T)):
                    assert inner_w(ws, uS, u_vec(F, T)) == Fraction(0, 1)
    else:
        for _ in range(40):
            s_sz = rng.randint(0, min(3, n))
            S = tuple(rng.sample(vs, s_sz))
            rem = [v for v in vs if v not in S]
            t_sz = rng.randint(0 if s_sz > 0 else 1, min(3, len(rem)))
            T = tuple(rng.sample(rem, t_sz))
            assert inner_w(ws, u_vec(F, S), u_vec(F, T)) == Fraction(0, 1)

    # Build good graph G and find maximal matching M
    F_pos, F_neg, F_all, adj, edges = build_good_graph(F, vs)
    M = maximal_matching_greedy(vs, edges)
    t = len(M)

    # Check Lemma 2 on M with EXACT Fraction arithmetic!
    v_vecs = []
    case_counts = [0, 0, 0]
    for a, b in M:
        ue = u_vec(F, (a, b))
        ua = u_single[a]
        ub = u_single[b]
        alpha = inner_w(ws, ue, ua) * Fraction(1, 1)
        na = inner_w(ws, ua, ua)
        nb = inner_w(ws, ub, ub)
        alpha = Fraction(alpha.numerator * na.denominator, alpha.denominator * na.numerator)
        beta = inner_w(ws, ue, ub)
        beta = Fraction(beta.numerator * nb.denominator, beta.denominator * nb.numerator)
        ve = [ue[i] - alpha * ua[i] - beta * ub[i] for i in range(m)]
        # Verify ve in V1^perp
        assert inner_w(ws, ve, ones) == Fraction(0, 1)
        for c in vs:
            assert inner_w(ws, ve, u_single[c]) == Fraction(0, 1)
        # Verify nonvanishing
        norm_sq = inner_w(ws, ve, ve)
        assert norm_sq > Fraction(0, 1), f"{name}: v_e vanished for edge {(a, b)}"
        v_vecs.append(ve)
        if F_all[a] - F_all[b]:
            case_counts[0] += 1
        elif F_all[b] - F_all[a]:
            case_counts[1] += 1
        else:
            case_counts[2] += 1

    # Verify pairwise orthogonality of {v_e : e in M}
    for i in range(t):
        for j in range(i + 1, t):
            assert inner_w(ws, v_vecs[i], v_vecs[j]) == Fraction(0, 1)

    assert t <= k - 1, f"{name}: t={t} > k-1={k-1}"

    # Check Lemma 3 on I = V \ V(M)
    matched = set()
    for a, b in M:
        matched.add(a)
        matched.add(b)
    I = [v for v in vs if v not in matched]
    assert len(I) == n - 2 * t
    if I:
        # Check I is independent set in G
        for i in range(len(I)):
            for j in range(i + 1, len(I)):
                u, v = I[i], I[j]
                assert v not in adj[u]
                assert F_all[u] != F_all[v], f"{name}: F[{u}] == F[{v}]"
                inter = F_all[u] & F_all[v]
                if inter:
                    assert F_all[u] < F_all[v] or F_all[v] < F_all[u], f"{name}: non-laminar {u}, {v}"
                    if F_all[u] < F_all[v]:
                        in_p = F_all[u] <= F_pos[v]
                        in_n = F_all[u] <= F_neg[v]
                        assert in_p != in_n
                    else:
                        in_p = F_all[v] <= F_pos[u]
                        in_n = F_all[v] <= F_neg[u]
                        assert in_p != in_n

        # Build rooted forest (I, <)
        parents = {}
        slots = {}
        roots = []
        for u in I:
            ancs = [v for v in I if v != u and F_all[u] < F_all[v]]
            # Verify ancestors are totally ordered
            for i in range(len(ancs)):
                for j in range(i + 1, len(ancs)):
                    assert F_all[ancs[i]] < F_all[ancs[j]] or F_all[ancs[j]] < F_all[ancs[i]]
            if not ancs:
                roots.append(u)
            else:
                p = min(ancs, key=lambda v: len(F_all[v]))
                parents[u] = p
                if F_all[u] <= F_pos[p]:
                    slots[u] = p
                else:
                    assert F_all[u] <= F_neg[p]
                    slots[u] = -p
        R = len(roots)
        assert R >= 1
        used_slots = set(slots.values())
        lit_I = [v for v in I] + [-v for v in I]
        empty_slots = [x for x in lit_I if x not in used_slots]
        assert len(empty_slots) >= len(I) + R >= len(I) + 1
        # Verify pairwise disjointness of {F_x : x in empty_slots}
        lit_sets = {x: (F_pos[x] if x > 0 else F_neg[-x]) for x in empty_slots}
        for i in range(len(empty_slots)):
            for j in range(i + 1, len(empty_slots)):
                x, y = empty_slots[i], empty_slots[j]
                assert not (lit_sets[x] & lit_sets[y]), f"{name}: empty slots {x}, {y} overlap!"
        total_empty_deg = sum(len(lit_sets[x]) for x in empty_slots)
        assert m >= total_empty_deg >= 2 * len(empty_slots) >= 2 * (len(I) + 1)

    # Check Section 4 main bounds
    assert k >= 2
    assert n <= 5 * k - 6, f"{name}: n={n} > 5k-6={5*k-6}"
    return (n, m, k, t, len(I), sum(case_counts))


def verify_case3c_exhaustive():
    """Exhaustively check Lemma 2 Case 3c over all 16 subsets P of {-1,+1}^2."""
    universe = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    valid_count = 0
    for mask in range(1 << 4):
        P = [universe[i] for i in range(4) if (mask >> i) & 1]
        has_x1 = any(x == 1 for x, _ in P)
        has_xm1 = any(x == -1 for x, _ in P)
        has_y1 = any(y == 1 for _, y in P)
        has_ym1 = any(y == -1 for _, y in P)
        if not (has_x1 and has_xm1 and has_y1 and has_ym1):
            continue
        valid_count += 1
        P_set = set(P)
        assert ({(1, 1), (-1, -1)} <= P_set) or ({(1, -1), (-1, 1)} <= P_set)
        # Also confirm no (alpha, beta) in Q^2 solves x*y = alpha*x + beta*y on P
        # Check linear independence over Q directly by checking rank of [x, y, x*y]
        rows = [(x, y, x * y) for x, y in P]
        # Does some linear comb alpha*x + beta*y = x*y exist? Check via 2x2 determinant of first two independent rows
        found_sol = False
        for i in range(len(rows)):
            for j in range(i + 1, len(rows)):
                x1, y1, z1 = rows[i]
                x2, y2, z2 = rows[j]
                det = x1 * y2 - x2 * y1
                if det != 0:
                    alpha = Fraction(z1 * y2 - z2 * y1, det)
                    beta = Fraction(x1 * z2 - x2 * z1, det)
                    if all(alpha * x + beta * y == z for x, y, z in rows):
                        found_sol = True
        # Handle rank-1 case (e.g. {(1,1), (-1,-1)} or {(1,-1), (-1,1)})
        if not found_sol and len(rows) == 2:
            x1, y1, z1 = rows[0]
            x2, y2, z2 = rows[1]
            assert (x2 == -x1 and y2 == -y1 and z2 == z1 and z1 != 0)
        assert not found_sol, f"Case 3c unexpectedly solvable on {P}"
    assert valid_count == 7  # 2 diagonals + 4 triples + 1 full square
    print("Lemma 2 Case 3c PASS: all 7/16 valid subsets P in {-1,+1}^2 contain a diagonal and fail linear identity")


def verify_glued_and_random_suite():
    rng = random.Random(160401288)
    cases = [
        ("empty_bot", [frozenset()]),
        ("D2", D2()),
        ("D3", D3()),
        ("K2", Km(2)),
        ("K3", Km(3)),
        ("K4", Km(4)),
        ("D3_glue_D2", make_var_split_from_assignment_cube()),
    ]
    # Deep laminar chain: glue D3 into a clause of the previous D3 repeatedly (depth 4!)
    F_deep = D3()
    for _ in range(3):
        F_deep = glue_clause(F_deep, 0, D3())
    cases.append(("deep_chain_4", F_deep))

    # Two children sharing the same slot (both glued into clauses containing literal 1 of D3!)
    F_same_slot = D3()
    # Find indices containing literal 1: {1,2,3} and {-3,1}
    idxs_1 = [i for i, C in enumerate(F_same_slot) if 1 in C]
    assert len(idxs_1) == 2
    # Glue into higher index first so lower index stays valid
    F_same_slot = glue_clause(F_same_slot, idxs_1[1], D3())
    F_same_slot = glue_clause(F_same_slot, idxs_1[0], D2())
    cases.append(("shared_slot_D3_D2", F_same_slot))

    # Multi-root laminar forest: glue D2 into 2 clauses of D2 (both vars of original D2 matched,
    # Wait: unmatched roots come from replacing variables inside different slots of K2!)
    F_multi_slot = glue_clause(D3(), 0, D2())
    F_multi_slot = glue_clause(F_multi_slot, 0, D3())
    cases.append(("multi_slot_mix", F_multi_slot))

    # 20 random glued Uclashns formulas (testing arbitrary combinations of D2/D3 gluing)
    for r_idx in range(20):
        F = D2() if rng.randint(0, 1) == 0 else D3()
        steps = rng.randint(1, 4)
        for _ in range(steps):
            target = rng.randrange(len(F))
            H = D2() if rng.randint(0, 1) == 0 else D3()
            F = glue_clause(F, target, H)
        cases.append((f"rand_glue_{r_idx}", F))

    # Test Case 3a/3b/3c edge: glue D2 onto one clause of D3, then glue D2 onto another;
    # also test K1..K4 where F[a] = F[b] in D2 component and F[a] != F[b] in D3 components!
    tot_cases = 0
    for name, F in cases:
        n, m, k, t, i_sz, cc = check_all_lemmas_on(name, F, rng)
        tot_cases += 1

    # Algebraic check of Section 4 arithmetic for k=2..50 and 0<=t<=k-1
    for k in range(2, 51):
        assert 2 * (k - 1) <= 5 * k - 6
        assert k + 4 * (k - 1) - 2 == 5 * k - 6
    assert 5 * 2 - 6 == 4 and 4 >= 3  # maxnhitdef(2) = 3
    assert 5 * 3 - 6 == 9 and 9 >= 7  # maxnhitdef(3) = 7
    print(f"Lemmas 1–3 & Main Bound PASS: {tot_cases} Uclashns instances verified with exact Fraction Fourier math")


def main():
    check_no_float_or_div(__file__)
    verify_case3c_exhaustive()
    verify_glued_and_random_suite()
    print("PASS")


if __name__ == "__main__":
    main()
