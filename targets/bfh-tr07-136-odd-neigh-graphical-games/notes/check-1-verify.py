"""Independent from-scratch exact-arithmetic verifier for ECCC TR07-136 §6:
NP-completeness and #P-hardness of pure NE in strongly anonymous (self-symmetric)
2-action, 2-payoff graphical games for every fixed odd neighborhood size d >= 5.

Written directly from TR07-136 Def. 2-3 and PROOF.md without reading verify.py.
Strictly zero floating point: pure Python int arithmetic.
"""

from __future__ import annotations

import itertools
from typing import Dict, List, Sequence, Set, Tuple


def payoff_pd(d: int) -> List[int]:
    assert d >= 5 and d % 2 == 1
    k = (d - 5) // 2
    if d % 4 == 1:
        mid = [0, 1, 1, 0, 1, 1, 0]
    else:
        mid = [1, 0, 0, 1, 0, 0, 1]
    p = []
    for s in range(d + 2):
        if k <= s <= k + 6:
            p.append(mid[s - k])
        else:
            p.append(s & 1)
    # Check palindromic and boundary properties
    assert p == list(reversed(p)), (d, p)
    assert p[0] == 0 and p[1] == 1 and p[d] == 1 and p[d + 1] == 0
    return p


def br_set(p: Sequence[int], w: int) -> Set[int]:
    if p[w + 1] > p[w]:
        return {1}
    if p[w] > p[w + 1]:
        return {0}
    return {0, 1}


def all_pure_ne(n: int, nu: Sequence[Sequence[int]], p: Sequence[int]) -> List[Tuple[int, ...]]:
    d = len(p) - 2
    for i in range(n):
        assert len(nu[i]) == d
        assert len(set(nu[i])) == d
        assert i not in nu[i]
        assert all(0 <= j < n for j in nu[i])
    eqs = []
    for mask in range(1 << n):
        s = tuple((mask >> i) & 1 for i in range(n))
        ok = True
        for i in range(n):
            w = sum(s[j] for j in nu[i])
            if s[i] not in br_set(p, w):
                ok = False
                break
        if ok:
            eqs.append(s)
    return eqs


def test_payoffs_cloning_nae() -> None:
    for d in range(5, 30, 2):
        p = payoff_pd(d)
        k = (d - 5) // 2
        ties = [w for w in range(d + 1) if len(br_set(p, w)) == 2]
        assert ties == [k + 1, k + 4], (d, ties)
        q = (d - 1) // 4 if d % 4 == 1 else (d - 3) // 4
        # Lemma 1: cloning and negation
        if d % 4 == 1:
            assert br_set(p, 2 * q) == {0} and br_set(p, 2 * q + 1) == {1}
            px = 2 * q
        else:
            assert br_set(p, 2 * q + 2) == {0} and br_set(p, 2 * q + 1) == {1}
            px = 2 * q + 1
        assert 2 * px == d - 1 and 2 * k == d - 5
        # Lemma 2: exhaustive 2^3 extensions for each Sigma in {0,1,2,3}
        for sig in (0, 1, 2, 3):
            valid = []
            for sx, sxp, sy in itertools.product((0, 1), repeat=3):
                wx = px + sy
                wxp = px + sy
                wy = k + sx + sxp + sig
                if sx in br_set(p, wx) and sxp in br_set(p, wxp) and sy in br_set(p, wy):
                    valid.append((sx, sxp, sy))
            if sig in (0, 3):
                assert len(valid) == 0, (d, sig, valid)
            else:
                assert len(valid) == 2, (d, sig, valid)
    print("  [OK] Payoffs p_d, Lemma 1 (cloning), Lemma 2 (NAE gadget) exact for odd d=5..29")


def test_d5_gadget() -> None:
    d = 5
    p = payoff_pd(d)
    nu: List[List[int]] = [[] for _ in range(10)]
    for i in range(5):
        nu[2 * i] = [2 * ((i + j) % 5) + 1 for j in range(4)] + [2 * ((i + 1) % 5)]
        nu[2 * i + 1] = [2 * ((i + j) % 5) for j in range(4)] + [2 * ((i + 1) % 5) + 1]
    eqs = all_pure_ne(10, nu, p)
    assert sorted(eqs) == [(0, 1, 0, 1, 0, 1, 0, 1, 0, 1), (1, 0, 1, 0, 1, 0, 1, 0, 1, 0)]
    print("  [OK] d=5 10-player gadget exhaustive 2^10 check: exactly {alt0, alt1}")


def test_4q3_circulants_and_debruijn() -> None:
    # Full brute force for q=1 (d=7, n=10) and q=2 (d=11, n=14)
    for q in (1, 2):
        d = 4 * q + 3
        n = d + 3
        p = payoff_pd(d)
        nu = [[(i + j) % n for j in range(1, d + 1)] for i in range(n)]
        eqs = all_pure_ne(n, nu, p)
        alt0 = tuple(i & 1 for i in range(n))
        alt1 = tuple(1 - (i & 1) for i in range(n))
        assert sorted(eqs) == sorted([alt0, alt1]), (d, eqs)

    # Exact de Bruijn transition check for q=1..8 and delta=0..3
    want_edges = {
        3: {((0, 1), (1, 0)), ((0, 1), (1, 1)), ((1, 0), (0, 0)), ((1, 0), (0, 1)), ((1, 1), (1, 1))},
        2: {((0, 0), (0, 0)), ((0, 0), (0, 1)), ((0, 1), (1, 1)), ((1, 1), (1, 0)), ((1, 0), (0, 1))},
        1: {((0, 0), (0, 1)), ((0, 1), (1, 0)), ((1, 0), (0, 0)), ((1, 1), (1, 0)), ((1, 1), (1, 1))},
        0: {((0, 0), (0, 0)), ((0, 1), (1, 0)), ((0, 1), (1, 1)), ((1, 0), (0, 0)), ((1, 0), (0, 1)), ((1, 1), (1, 1))},
    }
    for q in range(1, 9):
        d = 4 * q + 3
        p = payoff_pd(d)
        for delta in (0, 1, 2, 3):
            edges = set()
            for a, b, c in itertools.product((0, 1), repeat=3):
                if q == 1 and delta == 3 and (a, b, c) == (0, 0, 0):
                    # Impossible since W = 8 in n = 10 leaves only 2 zeros
                    continue
                w = 2 * q + 3 + delta - (a + b + c)
                assert 0 <= w <= d, (q, delta, a, b, c, w)
                if c in br_set(p, w):
                    edges.add(((a, b), (b, c)))
            assert edges == want_edges[delta], (q, delta, edges, want_edges[delta])
    print("  [OK] d=4q+3: exhaustive brute force d=7 (2^10), d=11 (2^14) + de Bruijn exact q=1..8")


def test_4q1_balanced_pairs() -> None:
    for q in range(2, 20):
        d = 4 * q + 1
        k = 2 * q - 2
        p = payoff_pd(d)
        # 1. Check K_{d,d} equilibrium weight restriction
        ties = {w for w in range(d + 1) if len(br_set(p, w)) == 2}
        assert ties == {2 * q - 1, 2 * q + 2}
        assert br_set(p, 0) == {1} and br_set(p, d) == {0}
        # Verify survival of (0, d) and (d, 0) for every balanced pair (sigma1=2q, sigma2 in {2q-1, 2q})
        for sig2 in (2 * q - 1, 2 * q):
            valid = [
                (sx, sxp, sy)
                for sx, sxp, sy in itertools.product((0, 1), repeat=3)
                if sx in br_set(p, 2 * q + sy)
                and sxp in br_set(p, 2 * q + sy)
                and sy in br_set(p, sig2 + sx + sxp)
            ]
            assert len(valid) == 2, (q, sig2, valid)  # PROOF.md l. 153 falsely claims unique (1)!
        # 2. Verify all 4 bad pairs (WA, WB) in {2q-1, 2q+2}^2 have feasible killer balanced pairs
        # with sigma1 = 2q, sigma2 in {2q-2, 2q+1} and 0 valid extensions!
        witnesses = [
            ((2 * q - 1, 2 * q - 1), (q, q), (q - 1, q - 1)),
            ((2 * q + 2, 2 * q + 2), (q, q), (q + 1, q)),
            ((2 * q - 1, 2 * q + 2), (q - 1, q + 1), (q - 1, q - 1)),
            ((2 * q + 2, 2 * q - 1), (q + 1, q - 1), (q - 1, q - 1)),
        ]
        for (wa, wb), (o1a, o1b), (o2a, o2b) in witnesses:
            za, zb = d - wa, d - wb
            # Feasibility of S1 (|S1A|=2q, |S1B|=2q) and S2 (|S2A|=2q, |S2B|=2q-1)
            assert 0 <= o1a <= wa and 0 <= 2 * q - o1a <= za
            assert 0 <= o1b <= wb and 0 <= 2 * q - o1b <= zb
            assert 0 <= o2a <= wa and 0 <= 2 * q - o2a <= za
            assert 0 <= o2b <= wb and 0 <= (2 * q - 1) - o2b <= zb
            sig1 = o1a + o1b
            sig2 = o2a + o2b
            assert sig1 == 2 * q and sig2 in (k, k + 3)
            valid = [
                (sx, sxp, sy)
                for sx, sxp, sy in itertools.product((0, 1), repeat=3)
                if sx in br_set(p, sig1 + sy)
                and sxp in br_set(p, sig1 + sy)
                and sy in br_set(p, sig2 + sx + sxp)
            ]
            assert len(valid) == 0, (q, wa, wb, valid)
    print("  [OK] d=4q+1: K_{d,d} restriction, 2-extension survival (l. 153 bug!), and 4 killer witnesses exact for q=2..19 (d=9..77)")


def build_and_count_game_on_assignment_space(d: int, n_vars: int, clauses: Sequence[Tuple[int, int, int]]) -> int:
    """Build the actual full simple d-outregular game (for d=5, 7) and count exact pure NE
    by enumerating all 2^n_vars variable assignments (each uniquely determining clones & V_i)
    and all 2^(3m) clause triple states (testing exact nu(i), |nu(i)|=d, no self-loops/multi-edges)!
    """
    p = payoff_pd(d)
    q = (d - 1) // 4 if d % 4 == 1 else (d - 3) // 4
    k = (d - 5) // 2
    px = 2 * q if d % 4 == 1 else 2 * q + 1
    nu: List[List[int]] = []
    A_sets: List[List[int]] = []
    B_sets: List[List[int]] = []

    def add_var() -> Tuple[int, List[int], List[int]]:
        base = len(nu)
        if d == 5:
            for i in range(5):
                nu.append([base + 2 * ((i + j) % 5) + 1 for j in range(4)] + [base + 2 * ((i + 1) % 5)])
                nu.append([base + 2 * ((i + j) % 5) for j in range(4)] + [base + 2 * ((i + 1) % 5) + 1])
            return base, [base + 2 * i for i in range(5)], [base + 2 * i + 1 for i in range(5)]
        else:
            sz = d + 3
            for i in range(sz):
                nu.append([base + (i + j) % sz for j in range(1, d + 1)])
            return base, [base + 2 * i for i in range(sz // 2)], [base + 2 * i + 1 for i in range(sz // 2)]

    def add_clone(var_idx: int, negate: bool) -> int:
        A, B = A_sets[var_idx], B_sets[var_idx]
        if negate:
            A, B = B, A
        nA = 2 * q + 1
        nB = 2 * q if d % 4 == 1 else 2 * q + 2
        idx = len(nu)
        nu.append(A[:nA] + B[:nB])
        return idx

    var_bases = []
    for _ in range(n_vars):
        b, A, B = add_var()
        var_bases.append(b)
        A_sets.append(A)
        B_sets.append(B)

    clone_specs: List[Tuple[int, int, bool]] = []  # (player_idx, var_idx, negate)
    clause_triples: List[Tuple[int, int, int]] = []
    for ci, cj, cl in clauses:
        a = add_clone(ci, False); clone_specs.append((a, ci, False))
        b = add_clone(cj, False); clone_specs.append((b, cj, False))
        c = add_clone(cl, False); clone_specs.append((c, cl, False))
        Px = []
        for _ in range(px):
            u = add_clone(0, False); clone_specs.append((u, 0, False))
            ub = add_clone(0, True); clone_specs.append((ub, 0, True))
            Px.extend([u, ub])
        Py = []
        for _ in range(k):
            v = add_clone(0, False); clone_specs.append((v, 0, False))
            vb = add_clone(0, True); clone_specs.append((vb, 0, True))
            Py.extend([v, vb])
        x = len(nu); nu.append([])
        xp = len(nu); nu.append([])
        y = len(nu); nu.append([])
        nu[x] = Px + [y]
        nu[xp] = Px + [y]
        nu[y] = Py + [x, xp, a, b, c]
        clause_triples.append((x, xp, y))

    # Strict simple d-outregular graph check
    N = len(nu)
    for i in range(N):
        assert len(nu[i]) == d, (d, i, len(nu[i]))
        assert len(set(nu[i])) == d, (d, i, nu[i])
        assert i not in nu[i]

    # Exact NE count (since V_i and clones are uniquely fixed by z in {0,1}^n_vars)
    total_eq = 0
    for zmask in range(1 << n_vars):
        s = [0] * N
        for vi in range(n_vars):
            zv = (zmask >> vi) & 1
            for a in A_sets[vi]:
                s[a] = zv
            for b in B_sets[vi]:
                s[b] = 1 - zv
        for pl, vi, neg in clone_specs:
            zv = (zmask >> vi) & 1
            s[pl] = (1 - zv) if neg else zv
        # Check all non-clause players
        for vi in range(n_vars):
            for u in A_sets[vi] + B_sets[vi]:
                assert s[u] in br_set(p, sum(s[j] for j in nu[u]))
        for pl, _, _ in clone_specs:
            assert s[pl] in br_set(p, sum(s[j] for j in nu[pl]))
        # Count valid extensions independently per clause (since clauses do not observe each other)
        ways = 1
        for x, xp, y in clause_triples:
            w = 0
            for sx, sxp, sy in itertools.product((0, 1), repeat=3):
                s[x], s[xp], s[y] = sx, sxp, sy
                if (
                    sx in br_set(p, sum(s[j] for j in nu[x]))
                    and sxp in br_set(p, sum(s[j] for j in nu[xp]))
                    and sy in br_set(p, sum(s[j] for j in nu[y]))
                ):
                    w += 1
            ways *= w
        total_eq += ways
    return total_eq


def test_end_to_end_games() -> None:
    for d in (5, 7):
        # 1-clause SAT instance: 6/8 satisfying assignments -> 6 * 2^1 = 12 pure NE
        assert build_and_count_game_on_assignment_space(d, 3, [(0, 1, 2)]) == 12
        # 2-clause instance: {(0,1,2), (0,2,3)}
        # Check brute-force NAE-3-SAT count
        sat2 = sum(
            1
            for z in itertools.product((0, 1), repeat=4)
            if (z[0] + z[1] + z[2] in (1, 2)) and (z[0] + z[2] + z[3] in (1, 2))
        )
        assert build_and_count_game_on_assignment_space(d, 4, [(0, 1, 2), (0, 2, 3)]) == sat2 * 4
        # K_5^(3) complete 3-uniform hypergraph: UNSAT (by pigeonhole, some 3 of 5 have same color) -> 0 NE
        k5_clauses = list(itertools.combinations(range(5), 3))
        assert build_and_count_game_on_assignment_space(d, 5, k5_clauses) == 0
    print("  [OK] End-to-end d=5,7 games exact 2^m-to-1 (1-clause=12, 2-clause, K_5^(3)=0)")


def main() -> None:
    print("Running check-1 independent verifier for ECCC TR07-136 §6...")
    test_payoffs_cloning_nae()
    test_d5_gadget()
    test_4q3_circulants_and_debruijn()
    test_4q1_balanced_pairs()
    test_end_to_end_games()
    print("PASS")


if __name__ == "__main__":
    main()
