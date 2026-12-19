"""Independent from-scratch exact-arithmetic verifier for ECCC TR01-092:
Optimality of quantifier alternation depth 3 (Pi_3 \\ Sigma_3) for TRP.

Written directly from TR01-092 pp. 4, 6, 9 and PROOF.md without reading the
author's verify.py. Strictly zero floating point: pure Python int arithmetic.
"""

from __future__ import annotations

import itertools
import random
from collections import deque
from typing import Dict, List, Sequence, Tuple


def bfs_reachable(adj: Sequence[Sequence[bool]], s: int, t: int) -> bool:
    n = len(adj)
    seen = [False] * n
    seen[s] = True
    dq = deque([s])
    while dq:
        u = dq.popleft()
        if u == t:
            return True
        for v in range(n):
            if adj[u][v] and not seen[v]:
                seen[v] = True
                dq.append(v)
    return False


def eval_tantau_original(adj: Sequence[Sequence[bool]], s: int, t: int) -> bool:
    n = len(adj)
    # T(x0, y0)
    for x0 in range(n):
        if not adj[x0][x0]:
            return False
        for y0 in range(n):
            if x0 != y0 and (adj[x0][y0] == adj[y0][x0]):
                return False
    # forall v exists x,y [ (forall z1 A(v,x,z1) and exists z2 B(v,y,z2) and not E(x,y))
    #                     or forall z3 C(v,z3) or exists z4 D(v,z4) ]
    for v in range(n):
        c_ok = all((not adj[v][z3]) or (not adj[z3][s]) for z3 in range(n))
        d_ok = any(adj[v][z4] and adj[z4][t] for z4 in range(n))
        if c_ok or d_ok:
            continue
        found_xy = False
        for x in range(n):
            a_ok = all((not adj[v][z1]) or (not adj[z1][x]) for z1 in range(n))
            if not a_ok:
                continue
            for y in range(n):
                if adj[x][y]:
                    continue
                b_ok = any(adj[v][z2] and adj[z2][y] for z2 in range(n))
                if b_ok:
                    found_xy = True
                    break
            if found_xy:
                break
        if not found_xy:
            return False
    return True


def eval_tantau_prenex_pi3(adj: Sequence[Sequence[bool]], s: int, t: int) -> bool:
    """Literally evaluate the prenex Pi_3 sentence forall (x0,y0,v) exists (x,y,z2,z4) forall (z1,z3)."""
    n = len(adj)
    # Precompute small helper predicates per tuple to keep exact semantics fast
    for x0 in range(n):
        for y0 in range(n):
            T_ok = adj[x0][x0] and (x0 == y0 or (adj[x0][y0] != adj[y0][x0]))
            for v in range(n):
                if not T_ok:
                    return False
                # exists x, y, z2, z4 forall z1, z3: (A and B and ~E(x,y)) or C or D
                # Factor equivalently without changing truth table:
                # exists (z4): if D(v,z4) then True!
                if any(adj[v][z4] and adj[z4][t] for z4 in range(n)):
                    continue
                # Else D is False, so check if forall z3 C(v, z3)
                if all((not adj[v][z3]) or (not adj[z3][s]) for z3 in range(n)):
                    continue
                # Else we need exists x, y, z2 such that forall z1 A(v,x,z1) and B(v,y,z2) and ~E(x,y)
                ok = False
                for x in range(n):
                    if not all((not adj[v][z1]) or (not adj[z1][x]) for z1 in range(n)):
                        continue
                    for y in range(n):
                        if adj[x][y]:
                            continue
                        if any(adj[v][z2] and adj[z2][y] for z2 in range(n)):
                            ok = True
                            break
                    if ok:
                        break
                if not ok:
                    return False
    return True


def test_part1_tantau_formula() -> None:
    # Exhaustive on ALL reflexive tournaments for n=1,2,3,4
    for n in (1, 2, 3, 4):
        pairs = list(itertools.combinations(range(n), 2))
        count = 0
        for mask in range(1 << len(pairs)):
            adj = [[i == j for j in range(n)] for i in range(n)]
            for idx, (u, v) in enumerate(pairs):
                if (mask >> idx) & 1:
                    adj[u][v] = True
                else:
                    adj[v][u] = True
            for s in range(n):
                for t in range(n):
                    want = bfs_reachable(adj, s, t)
                    assert eval_tantau_original(adj, s, t) == want
                    assert eval_tantau_prenex_pi3(adj, s, t) == want
                    count += 1
    # Also test exact literal quantifier nesting on n=3 (exhaustive over all 8 tournaments, s=0, t=2)
    n = 3
    for mask in range(8):
        adj = [[i == j for j in range(n)] for i in range(n)]
        for idx, (u, v) in enumerate([(0, 1), (0, 2), (1, 2)]):
            if (mask >> idx) & 1:
                adj[u][v] = True
            else:
                adj[v][u] = True
        lit = all(
            any(
                all(
                    (adj[x0][x0] and (x0 == y0 or (adj[x0][y0] != adj[y0][x0])))
                    and (
                        (((not adj[v][z1]) or (not adj[z1][x])) and (adj[v][z2] and adj[z2][y]) and (not adj[x][y]))
                        or ((not adj[v][z3]) or (not adj[z3][0]))
                        or (adj[v][z4] and adj[z4][2])
                    )
                    for z1 in range(n) for z3 in range(n)
                )
                for x in range(n) for y in range(n) for z2 in range(n) for z4 in range(n)
            )
            for x0 in range(n) for y0 in range(n) for v in range(n)
        )
        assert lit == bfs_reachable(adj, 0, 2)
    # Test non-tournaments are rejected by both formulas
    bad_graphs = [
        [[False, True], [False, True]],   # missing self-loop at 0
        [[True, True], [True, True]],     # symmetric edge
        [[True, False], [False, True]],   # missing edge
    ]
    for g in bad_graphs:
        assert not eval_tantau_original(g, 0, 1)
        assert not eval_tantau_prenex_pi3(g, 0, 1)
    print("  [OK] Part 1: Tantau original & prenex Pi_3 match BFS on all n<=4 tournaments + literal n=3 + non-tournaments")


def test_lemma1_exact_ineq() -> None:
    # Check exact union bound: N * (3 * s_layer)^m * A * (A - 1)^(s_layer - m) < A^(s_layer - m)
    # Using exact big ints for small m and exact inequality chain for larger m!
    for m in range(1, 7):
        A = 1 << m
        for N in (2, 3, 4, 10, 50, 1000):
            B = N.bit_length() + 6 * m + 10
            s_layer = A * A * B
            e0 = (s_layer - m) // A
            assert e0 == A * B - 1
            b_N = N.bit_length()
            b_3s = (3 * s_layer).bit_length()
            b_B = B.bit_length()
            assert b_N == B - 6 * m - 10
            assert b_3s <= 2 * m + 2 + b_B
            assert 2 * b_B <= B  # exact check of b_B <= B/2!
            assert e0 >= b_N + m * b_3s + m + 1
            if m <= 3 and N <= 10:
                lhs = N * ((3 * s_layer) ** m) * A * ((A - 1) ** (s_layer - m))
                rhs = A ** (s_layer - m)
                assert lhs < rhs
    # Also check b_B <= B/2 for ALL B in 18..10000 and (2^m - 1 - m/2)*B >= 2m^2 - 3m - 8 for m=1..200
    for B in range(18, 10001):
        assert 2 * B.bit_length() <= B
    for m in range(1, 201):
        B_min = 2 + 6 * m + 10  # since N >= 2 => N.bit_length() >= 2
        lhs2 = (2 * (1 << m) - 2 - m) * B_min
        rhs2 = 2 * (2 * m * m - 3 * m - 8)
        assert lhs2 >= rhs2
    print("  [OK] Lemma 1: exact big-int union bound (m<=3, N<=10) & integer inequalities (m<=200, B<=10000)")


def run_embedding(a1: int, b1: int, a2: int, b2: int, S: Sequence[int], q: int) -> Dict[int, int]:
    assert b1 - a1 == 2 * q + 3
    assert b2 - a2 >= 2 * q + 3
    assert len(S) <= q
    S_sorted = sorted(S)
    rho: Dict[int, int] = {a1: a2, b1: b2}
    if not S_sorted:
        return rho
    # Maximal contiguous runs
    runs: List[List[int]] = [[S_sorted[0]]]
    for x in S_sorted[1:]:
        if x == runs[-1][-1] + 1:
            runs[-1].append(x)
        else:
            runs.append([x])
    left_anc = (a1 + 1 == runs[0][0])
    right_anc = (b1 - 1 == runs[-1][-1])
    r = len(runs)

    if not right_anc:
        cur = a2 + 1 if left_anc else a2 + 2
        for R in runs:
            for offset, x in enumerate(R):
                rho[x] = cur + offset
            cur += len(R) + 1
    elif r == 1:
        R = runs[0]
        start = b2 - len(R)
        for offset, x in enumerate(R):
            rho[x] = start + offset
    else:
        cur = a2 + 1 if left_anc else a2 + 2
        for R in runs[:-1]:
            for offset, x in enumerate(R):
                rho[x] = cur + offset
            cur += len(R) + 1
        R_last = runs[-1]
        start = b2 - len(R_last)
        for offset, x in enumerate(R_last):
            rho[x] = start + offset
    return rho


def test_lemma3_exhaustive() -> None:
    for q in (1, 2, 3, 4):
        a1, b1 = 10, 10 + 2 * q + 3
        interior = list(range(a1 + 1, b1))
        for size in range(0, q + 1):
            for S in itertools.combinations(interior, size):
                for extra in (0, 1, 5):
                    a2, b2 = 100, 100 + 2 * q + 3 + extra
                    rho = run_embedding(a1, b1, a2, b2, S, q)
                    dom = [a1] + list(S) + [b1]
                    assert set(rho.keys()) == set(dom)
                    assert rho[a1] == a2 and rho[b1] == b2
                    vals = [rho[u] for u in dom]
                    assert all(a2 <= v <= b2 for v in vals)
                    assert all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
                    for i in range(len(dom)):
                        for j in range(i + 1, len(dom)):
                            assert (dom[j] - dom[i] == 1) == (vals[j] - vals[i] == 1)
    print("  [OK] Lemma 3: exhaustive over all S (|S|<=q) for q=1..4 and extra=0,1,5")


def check_ef_invariants_trial(
    k: int, l: int, q: int,
    x_layers: List[int],
    y_info: List[Tuple[str, int]],
    z_layers: List[int],
) -> None:
    """Check the full arithmetic/layer invariants (I1), pigeonhole c, and (I1')
    of Section 4 directly from PROOF.md lines 120-200.
    """
    G_req = l * (2 * q + 3) + q + 3
    N = (k + 1) * G_req + 1
    assert len(x_layers) == k and len(y_info) == l and len(z_layers) == q

    # Block 1: pigeonhole gap [a, b]
    gammas = sorted({1, N} | set(x_layers))
    gap = None
    for i in range(len(gammas) - 1):
        if gammas[i + 1] - gammas[i] >= G_req:
            gap = (gammas[i], gammas[i + 1])
            break
    assert gap is not None
    a, b = gap
    assert b - a >= G_req
    assert all(xl <= a or xl >= b for xl in x_layers)

    # Block 2: y' in G_2 -> G_1 target layer map tilde_lambda
    u_list = sorted({ly for side, ly in y_info if side == "L" and ly >= a + 1})
    v_list = sorted({ly for side, ly in y_info if side == "R" and ly <= b - 1})
    r = len(u_list)
    s = len(v_list)
    assert r + s <= l

    u = [a] + u_list
    tu = [a]
    for i in range(r):
        tu.append(tu[-1] + min(u[i + 1] - u[i], 2 * q + 3))
    v = v_list + [b]
    tv = [0] * (s + 1)
    tv[s] = b
    for j in range(s - 1, -1, -1):
        tv[j] = tv[j + 1] - min(v[j + 1] - v[j], 2 * q + 3)

    p_max = tu[r]
    p_min = tv[0]
    assert p_min - p_max >= q + 3

    def tilde_lam(side: str, ly: int) -> int:
        if side == "L":
            if ly <= a:
                return ly
            return tu[u.index(ly)]
        else:
            if ly >= b:
                return ly
            return tv[v.index(ly)]

    # Check (I1) on all vertices of Q_2
    Q2: List[Tuple[str, int]] = [("L", 1), ("R", N)]
    for xl in x_layers:
        Q2.append(("L", xl) if xl <= a else ("R", xl))
    Q2.extend(y_info)
    for (s1, l1), (s2, l2) in itertools.combinations(Q2, 2):
        t1, t2 = tilde_lam(s1, l1), tilde_lam(s2, l2)
        if s1 == s2:
            assert (l1 < l2) == (t1 < t2)
            assert (l1 > l2) == (t1 > t2)
            assert (abs(l1 - l2) == 1) == (abs(t1 - t2) == 1)
        else:
            if s1 == "L" and s2 == "R":
                assert t2 - t1 >= 2
            else:
                assert t1 - t2 >= 2

    # Block 3: pigeonhole empty layer c strictly between p_max and p_min
    z_set = set(z_layers)
    c = None
    for cand in range(p_max + 1, p_min):
        if cand not in z_set:
            c = cand
            break
    assert c is not None
    assert p_max < c < p_min

    # Collect P_3 layers in G_1
    P2_layers = {tilde_lam(sd, ly) for sd, ly in Q2}
    P3_layers = P2_layers | z_set
    assert c not in P3_layers

    # Build rho_i^L and rho_j^R
    rho_L: List[Dict[int, int]] = []
    for i in range(r):
        if u[i + 1] - u[i] <= 2 * q + 2:
            rho_L.append({t: u[i] + (t - tu[i]) for t in range(tu[i], tu[i + 1] + 1)})
        else:
            S = sorted(t for t in P3_layers if tu[i] < t < tu[i + 1])
            assert len(S) <= q
            rho_L.append(run_embedding(tu[i], tu[i + 1], u[i], u[i + 1], S, q))
    rho_R: List[Dict[int, int]] = []
    for j in range(s):
        if v[j + 1] - v[j] <= 2 * q + 2:
            rho_R.append({t: v[j] + (t - tv[j]) for t in range(tv[j], tv[j + 1] + 1)})
        else:
            S = sorted(t for t in P3_layers if tv[j] < t < tv[j + 1])
            assert len(S) <= q
            rho_R.append(run_embedding(tv[j], tv[j + 1], v[j], v[j + 1], S, q))

    target_L = min(u[r] + 1, N)
    target_R = max(v[0] - 1, 1)

    def map_lam(t: int) -> Tuple[str, int]:
        assert t != c
        if t <= a:
            return ("L", t)
        for i in range(1, r + 1):
            if t == tu[i]:
                return ("L", u[i])
        for i in range(r):
            if tu[i] < t < tu[i + 1]:
                return ("L", rho_L[i][t])
        if p_max < t < c:
            return ("L", target_L)
        if c < t < p_min:
            return ("R", target_R)
        for j in range(s):
            if tv[j] < t < tv[j + 1]:
                return ("R", rho_R[j][t])
        for j in range(s):
            if t == tv[j]:
                return ("R", v[j])
        assert t >= b
        return ("R", t)

    # Verify agreement with pi_2 on all of Q_2!
    for sd, ly in Q2:
        t = tilde_lam(sd, ly)
        assert map_lam(t) == (sd, ly), (sd, ly, t, map_lam(t))

    # Verify (I1') on all pairs in P_3!
    p3_list = sorted(P3_layers)
    mapped = {t: map_lam(t) for t in p3_list}
    for t1, t2 in itertools.combinations(p3_list, 2):
        s1, e1 = mapped[t1]
        s2, e2 = mapped[t2]
        assert t1 < t2
        if s1 == "L" and s2 == "R":
            assert t2 - t1 >= 2
        assert not (s1 == "R" and s2 == "L")
        if s1 == s2:
            if e2 - e1 >= 2:
                assert t2 - t1 >= 2
            if e1 - e2 >= 2:
                assert False, "monotonicity violated!"


def test_section4_ef_invariants() -> None:
    # Adversarial edge cases: r=0, s=0, u_r=N, v_1=1, tight adjacent y', z clustering around p_max/p_min
    k, l, q = 2, 3, 2
    G_req = l * (2 * q + 3) + q + 3
    N = (k + 1) * G_req + 1
    # r=0, s=0
    check_ef_invariants_trial(k, l, q, [1, N], [("L", 1), ("L", 2), ("R", N)], [G_req - 2, G_req - 1])
    # u_r = N (hits min(u_r+1, N) = N!) and v_1 = 1 (hits max(v_1-1, 1) = 1!)
    check_ef_invariants_trial(k, l, q, [1, N], [("L", N), ("R", 1), ("L", N - 1)], [2 * (2 * q + 3), 2 * (2 * q + 3) + 1])
    # All y' on L adjacent to a, a+1, a+2
    check_ef_invariants_trial(k, l, q, [1, N], [("L", 2), ("L", 3), ("L", 4)], [4, 5])
    # Exact boundary gap case: u_1 - a = 2q+3, z runs anchored both left and right
    check_ef_invariants_trial(1, 2, 3, [1], [("L", 1 + 2 * 3 + 3), ("R", (2 * ((2 * (2 * 3 + 3) + 3 + 3)) + 1) - (2 * 3 + 3))], [2, 3, 9])

    # Randomized stress across diverse (k, l, q)
    rng = random.Random(202612)
    trials = 0
    for k, l, q in [(1, 1, 1), (1, 2, 2), (2, 2, 2), (2, 3, 3), (3, 4, 2)]:
        G_req = l * (2 * q + 3) + q + 3
        N = (k + 1) * G_req + 1
        for _ in range(80):
            xs = [rng.randint(1, N) for _ in range(k)]
            ys = [(rng.choice(["L", "R"]), rng.randint(1, N)) for _ in range(l)]
            # Bias some z near boundaries
            zs = []
            for _ in range(q):
                if rng.random() < 0.5:
                    zs.append(rng.randint(1, N))
                else:
                    # near a random layer in 1..N
                    zs.append(rng.choice([1, 2, 3, N - 2, N - 1, N, rng.randint(1, N)]))
            check_ef_invariants_trial(k, l, q, xs, ys, zs)
            trials += 1
    print(f"  [OK] Section 4 EF invariants (I1), pigeonhole c, (I1') PASS (adversarial + {trials} random trials)")


def main() -> None:
    print("Running check-1 independent verifier for ECCC TR01-092...")
    test_part1_tantau_formula()
    test_lemma1_exact_ineq()
    test_lemma3_exhaustive()
    test_section4_ef_invariants()
    print("PASS")


if __name__ == "__main__":
    main()
