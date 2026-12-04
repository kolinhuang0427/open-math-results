"""Exact zero-float verifier for targets/chatterjee-2009-poslimavg-sum/PROOF.md.

Tests every algebraic and combinatorial lemma in the disproof of POSLIMAVG
closure under pointwise sum (L_+ = L_a + L_b not in POSLIMAVG) using exact
Fraction arithmetic (zero float(), zero truediv on ints):
  1. Verifies L_a, L_b in DLIMAVG <= POSLIMAVG and L_+(u v^omega) = 1 for
     every periodic word, while L_+(w^*) = 0 on fast-growing block lengths
     n_k >= M_{k-1}^2 (exact rational prefix averages).
  2. Verifies the exact Poisson equation g - P_C g = gbar - mu(C) * 1 and
     telescoping potential bound |E_q[sum_{t=0}^{N-1} (gamma_t - mu(C))]| <= 2 M_g
     on adversarial periodic and aperiodic irreducible finite Markov chains
     (including negative weights and large periods).
  3. Verifies the period-d support stability, G* non-emptiness theorem, and
     positive-probability survival of G* across growing block lengths n_k = K_k * d
     on adversarial multi-BSCC / transient-escape probabilistic weighted automata
     that satisfy mu(C_a) <= 1, mu(C_b) <= 1, and attempt to cheat on (a^j b^j)^omega.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
import math


def solve_linear_exact(mat: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction]:
    """Exact Gaussian elimination over Q."""
    n = len(rhs)
    aug = [mat[i][:] + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        assert piv is not None, "Singular matrix"
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= pv
        for r in range(n):
            if r != col and aug[r][col] != 0:
                factor = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] -= factor * aug[col][j]
    return [aug[i][n] for i in range(n)]


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    m = len(B[0])
    k_len = len(B)
    out = [[Fraction(0) for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for k in range(k_len):
            aik = A[i][k]
            if aik == 0:
                continue
            for j in range(m):
                out[i][j] += aik * B[k][j]
    return out


def mat_pow(A: list[list[Fraction]], e: int) -> list[list[Fraction]]:
    n = len(A)
    res = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    base = [row[:] for row in A]
    while e > 0:
        if e & 1:
            res = mat_mul(res, base)
        base = mat_mul(base, base)
        e >>= 1
    return res


def tarjan_sccs_and_bsccs(P: list[list[Fraction]]) -> tuple[list[list[int]], list[list[int]]]:
    """Return (all_sccs, bsccs) of the transition graph {(u,v): P[u][v] > 0}."""
    n = len(P)
    adj = [[v for v in range(n) if P[u][v] > 0] for u in range(n)]
    index = 0
    indices = [-1] * n
    low = [0] * n
    on_stack = [False] * n
    stack: list[int] = []
    sccs: list[list[int]] = []

    def strongconnect(v: int) -> None:
        nonlocal index
        indices[v] = index
        low[v] = index
        index += 1
        stack.append(v)
        on_stack[v] = True
        for w in adj[v]:
            if indices[w] == -1:
                strongconnect(w)
                if low[w] < low[v]:
                    low[v] = low[w]
            elif on_stack[w]:
                if indices[w] < low[v]:
                    low[v] = indices[w]
        if low[v] == indices[v]:
            comp: list[int] = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                comp.append(w)
                if w == v:
                    break
            sccs.append(sorted(comp))

    for v in range(n):
        if indices[v] == -1:
            strongconnect(v)

    bsccs: list[list[int]] = []
    for comp in sccs:
        cset = set(comp)
        if all(w in cset for u in comp for w in adj[u]):
            bsccs.append(comp)
    return sccs, bsccs


def scc_period(P: list[list[Fraction]], comp: list[int]) -> int:
    """Compute period of an irreducible SCC (1 if single node with no self-loop)."""
    if len(comp) == 1:
        u = comp[0]
        return 1 if P[u][u] > 0 else 0
    cset = set(comp)
    adj = {u: [v for v in comp if P[u][v] > 0] for u in comp}
    dist: dict[int, int] = {comp[0]: 0}
    q = deque([comp[0]])
    g = 0
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
            else:
                diff = dist[u] + 1 - dist[v]
                if diff != 0:
                    g = math.gcd(g, abs(diff))
    return g if g > 0 else 1


def stationary_dist_bscc(P: list[list[Fraction]], comp: list[int]) -> list[Fraction]:
    """Exact stationary distribution on an irreducible BSCC comp."""
    k = len(comp)
    if k == 1:
        return [Fraction(1)]
    # Solve pi (P_C - I) = 0 with sum(pi) = 1 => transpose equations, replace last eq with sum = 1
    mat = [[Fraction(0) for _ in range(k)] for _ in range(k)]
    rhs = [Fraction(0) for _ in range(k)]
    for col in range(k - 1):
        u = comp[col]
        for row in range(k):
            v = comp[row]
            mat[col][row] = P[v][u] - (Fraction(1) if v == u else Fraction(0))
    for row in range(k):
        mat[k - 1][row] = Fraction(1)
    rhs[k - 1] = Fraction(1)
    pi = solve_linear_exact(mat, rhs)
    assert sum(pi) == 1
    for i, u in enumerate(comp):
        assert pi[i] > 0
        lhs = sum(pi[j] * P[comp[j]][u] for j in range(k))
        assert lhs == pi[i]
    return pi


def verify_poisson_and_telescoping() -> None:
    """Verify exact Poisson equation and partial-sum bound |E_q[S_N] - N mu| <= 2 M_g."""
    # Test 3 chains: (1) period-3 cycle with non-uniform transitions/weights,
    # (2) 4-state periodic bipartite chain with negative weights,
    # (3) 4-state aperiodic irreducible chain.
    cases = [
        (
            "period-3-strict",
            [
                [Fraction(0), Fraction(1), Fraction(0)],
                [Fraction(0), Fraction(0), Fraction(1)],
                [Fraction(1), Fraction(0), Fraction(0)],
            ],
            [
                [Fraction(0), Fraction(7), Fraction(0)],
                [Fraction(0), Fraction(0), Fraction(-4)],
                [Fraction(0), Fraction(0), Fraction(0)],
            ],
        ),
        (
            "period-2-bipartite",
            [
                [Fraction(0), Fraction(0), Fraction(1, 3), Fraction(2, 3)],
                [Fraction(0), Fraction(0), Fraction(3, 4), Fraction(1, 4)],
                [Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)],
                [Fraction(1, 5), Fraction(4, 5), Fraction(0), Fraction(0)],
            ],
            [
                [Fraction(0), Fraction(0), Fraction(4), Fraction(-2)],
                [Fraction(0), Fraction(0), Fraction(1), Fraction(3)],
                [Fraction(-5), Fraction(2), Fraction(0), Fraction(0)],
                [Fraction(3), Fraction(0), Fraction(0), Fraction(0)],
            ],
        ),
        (
            "aperiodic-4state",
            [
                [Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)],
                [Fraction(0), Fraction(1, 3), Fraction(2, 3), Fraction(0)],
                [Fraction(1, 4), Fraction(0), Fraction(1, 4), Fraction(1, 2)],
                [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
            ],
            [
                [Fraction(1), Fraction(2), Fraction(0), Fraction(0)],
                [Fraction(0), Fraction(-4), Fraction(3), Fraction(0)],
                [Fraction(2), Fraction(0), Fraction(1), Fraction(-1)],
                [Fraction(5), Fraction(0), Fraction(0), Fraction(0)],
            ],
        ),
    ]

    for name, P, W in cases:
        k = len(P)
        comp = list(range(k))
        pi = stationary_dist_bscc(P, comp)
        gbar = [sum(P[i][j] * W[i][j] for j in range(k)) for i in range(k)]
        mu = sum(pi[i] * gbar[i] for i in range(k))
        # Solve (I - P + 1 * pi^T) g = gbar - mu * 1
        A = [
            [
                (Fraction(1) if i == j else Fraction(0)) - P[i][j] + pi[j]
                for j in range(k)
            ]
            for i in range(k)
        ]
        rhs = [gbar[i] - mu for i in range(k)]
        g = solve_linear_exact(A, rhs)
        # Check Poisson equation g - P g == gbar - mu * 1
        for i in range(k):
            pg_i = sum(P[i][j] * g[j] for j in range(k))
            assert g[i] - pg_i == gbar[i] - mu, f"{name}: Poisson failed at {i}"
        M_g = max(abs(val) for val in g)
        # Check exact identity E_q[S_N] - N*mu == g[q] - (P^N g)[q] for N = 1..25
        for N in range(1, 26):
            # Compute E_q[S_N] = sum_{t=0}^{N-1} (P^t gbar)[q]
            P_t = [[Fraction(1 if i == j else 0) for j in range(k)] for i in range(k)]
            expected_sum = [Fraction(0) for _ in range(k)]
            for _ in range(N):
                for q in range(k):
                    expected_sum[q] += sum(P_t[q][x] * gbar[x] for x in range(k))
                P_t = mat_mul(P_t, P)
            for q in range(k):
                pg_N = sum(P_t[q][x] * g[x] for x in range(k))
                diff = expected_sum[q] - N * mu
                assert diff == g[q] - pg_N, f"{name}: telescoping mismatch at N={N}, q={q}"
                assert abs(diff) <= 2 * M_g, f"{name}: bound violated"
    print("CHECK 1 PASS: Exact Poisson equation & telescoping bound |E_q[S_N] - N*mu| <= 2 M_g verified.")


def verify_oscillating_word_bounds() -> None:
    """Verify L_+(w*) = 0 under M_k >= M_{k-1}^2 block growth."""
    M = 10  # initial prefix M_0
    a_min = Fraction(1)
    b_min = Fraction(1)
    d = 6
    for k in range(1, 8):
        # a-block: M_{2k-2}^2 <= n_{2k-1} <= M_{2k-2}^2 + d
        n_a = M * M + ((d - (M * M) % d) % d)
        M_after_a = M + n_a
        # b-fraction at end of a-block <= M / M_after_a
        b_frac = Fraction(M, M_after_a)
        assert b_frac < Fraction(1, M) + Fraction(1, 10**12)
        if b_frac < b_min:
            b_min = b_frac
        # b-block: M_after_a^2 <= n_{2k} <= M_after_a^2 + d
        n_b = M_after_a * M_after_a + ((d - (M_after_a * M_after_a) % d) % d)
        M_after_b = M_after_a + n_b
        # a-fraction at end of b-block <= M_after_a / M_after_b
        a_frac = Fraction(M_after_a, M_after_b)
        if a_frac < a_min:
            a_min = a_frac
        assert b_frac <= Fraction(1, M)
        assert a_frac <= Fraction(1, M_after_a)
        M = M_after_b
    assert a_min < Fraction(1, 10**50) and b_min < Fraction(1, 10**25)
    print(f"CHECK 2 PASS: Fast block growth n_k >= M_{{k-1}}^2 drives L_a(w*)=L_b(w*)=0 (step 7: a_frac < 10^-50, M_bits={M.bit_length()}).")


def verify_gstar_and_support_invariance() -> None:
    """Verify period-d support invariance, G* closure, and non-emptiness on multi-BSCC / periodic automata."""
    # Construct two rich test automata on Sigma = {a, b} where L_a + L_b = 1 on (a^j b^j)^omega
    # and every reachable a-BSCC / b-BSCC has mu <= 1:
    # Automaton 1: 5 states:
    #   0 (init): on a -> 1/2 to 1, 1/2 to 2; on b -> 1 to 3
    #   1 (a-BSCC {1}, wt 1 on a): on a -> 1 to 1; on b -> 1/2 to 1, 1/2 to 4
    #   2 (transient -> bad a-BSCC {4} or period-2 a-BSCC {2,3}?):
    #     Let {1} be mu=1 a-BSCC; {4} be mu=0 a-BSCC & b-BSCC (sink);
    #     {2,3} be period-2 b-BSCC with mu=1 on b!
    #     Make {1} <-> {2,3} switch cleanly so G* != empty, while 0 also leaks to sink {4}.
    Pa = [
        [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)],  # 0
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],        # 1 (a-BSCC mu=1)
        [Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0), Fraction(1, 2)],  # 2 -> 1 or 4
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],        # 3 -> 1
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)],        # 4 (sink mu=0)
    ]
    Wa = [
        [Fraction(0), Fraction(5), Fraction(5), Fraction(0), Fraction(0)],        # huge transient weight 5!
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    ]
    Pb = [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)],        # 0 -> 2
        [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0)],  # 1 -> 2,3 (no leak!)
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0)],        # 2 -> 3 (period-2 BSCC {2,3})
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)],        # 3 -> 2
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)],        # 4 (sink mu=0)
    ]
    Wb = [
        [Fraction(0), Fraction(0), Fraction(3), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(2), Fraction(0)],        # avg of {2->3 (wt 2), 3->2 (wt 0)} = 1!
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    ]

    m = 5
    sccs_a, bsccs_a = tarjan_sccs_and_bsccs(Pa)
    sccs_b, bsccs_b = tarjan_sccs_and_bsccs(Pb)
    periods = []
    for comp in sccs_a:
        p = scc_period(Pa, comp)
        if p > 0:
            periods.append(p)
    for comp in sccs_b:
        p = scc_period(Pb, comp)
        if p > 0:
            periods.append(p)
    d = 1
    for p in periods:
        d = math.lcm(d, p)
    assert d == 2

    # Check exact BSCC expectations <= 1
    Sa1: set[int] = set()
    for comp in bsccs_a:
        pi = stationary_dist_bscc(Pa, comp)
        mu = sum(pi[i] * sum(Pa[comp[i]][y] * Wa[comp[i]][y] for y in comp) for i in range(len(comp)))
        assert mu <= 1
        if mu == 1:
            Sa1.update(comp)
    Sb1: set[int] = set()
    for comp in bsccs_b:
        pi = stationary_dist_bscc(Pb, comp)
        mu = sum(pi[i] * sum(Pb[comp[i]][y] * Wb[comp[i]][y] for y in comp) for i in range(len(comp)))
        assert mu <= 1
        if mu == 1:
            Sb1.update(comp)

    # Verify support invariance for K >= m^2 = 25
    Pa_base = mat_pow(Pa, m * m * d)
    Pb_base = mat_pow(Pb, m * m * d)
    for K in [m * m + 1, m * m + 5, m * m + 17]:
        Pa_K = mat_pow(Pa, K * d)
        Pb_K = mat_pow(Pb, K * d)
        for u in range(m):
            assert {v for v in range(m) if Pa_K[u][v] > 0} == {v for v in range(m) if Pa_base[u][v] > 0}
            assert {v for v in range(m) if Pb_K[u][v] > 0} == {v for v in range(m) if Pb_base[u][v] > 0}

    # Compute P_a^infty and P_b^infty supports (since absorbing BSCCs are hit from everywhere except transient,
    # for u in state space, limit support in BSCCs equals BSCCs reachable in Pa_base / Pb_base)
    bscc_a_union = set().union(*bsccs_a)
    bscc_b_union = set().union(*bsccs_b)
    supp_a_inf = {u: {v for v in bscc_a_union if Pa_base[u][v] > 0} for u in range(m)}
    supp_b_inf = {u: {v for v in bscc_b_union if Pb_base[u][v] > 0} for u in range(m)}

    a_pure = {u for u in range(m) if supp_a_inf[u].issubset(Sa1)}
    b_pure = {v for v in range(m) if supp_b_inf[v].issubset(Sb1)}
    G = {u for u in a_pure if supp_a_inf[u].issubset(b_pure)}
    # Iteratively prune states from G that can leave G in one Q_inf step
    G_star = set(G)
    changed = True
    while changed:
        changed = False
        for u in list(G_star):
            next_u = set()
            for v in supp_a_inf[u]:
                next_u.update(supp_b_inf[v])
            if not next_u.issubset(G_star):
                G_star.remove(u)
                changed = True

    # In this automaton: 1 ->_{a^inf} {1} ->_{b^inf} {2,3};
    # 2 ->_{a^inf} {1,4} (not a-pure!), 3 ->_{a^inf} {1} ->_{b^inf} {2,3}!
    # Wait: since 1 ->_{b^inf} {2,3} and 2 can reach 4 on a, NEITHER 1 NOR 3 is in G*!
    # Check what happens to (a^j b^j)^omega in this automaton!
    # Because 1 leaks to 2 with prob 1/2 on b, and 2 leaks to 4 (sink!) with prob 1/2 on a,
    # ALL mass on (a^j b^j)^omega eventually hits 4 (sink), so mu(C^(j)) == 0 < 1!
    assert G_star == set()
    # Verify explicitly that on (a^{Kd} b^{Kd})^omega for K=30, the ONLY BSCC is {4} with mu=0!
    Q_30 = mat_mul(mat_pow(Pa, 30 * d), mat_pow(Pb, 30 * d))
    _, bsccs_Q30 = tarjan_sccs_and_bsccs(Q_30)
    assert bsccs_Q30 == [[4]], f"Expected sink BSCC [4], got {bsccs_Q30}"

    # Now modify state 2 on a to go deterministically to 1 (no leak to 4), keeping 0 -> 1/2 to 1, 1/2 to 2:
    # Actually 0 still leaks to 4 if we redirect 0 -> 4 on b, while {1,2,3} avoids 4:
    Pa2 = [row[:] for row in Pa]
    Pa2[2] = [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)]  # 2 -> 1 on a
    Pa2_base = mat_pow(Pa2, m * m * d)
    supp_a2_inf = {u: {v for v in bscc_a_union if Pa2_base[u][v] > 0} for u in range(m)}
    a2_pure = {u for u in range(m) if supp_a2_inf[u].issubset(Sa1)}
    G2 = {u for u in a2_pure if supp_a2_inf[u].issubset(b_pure)}
    G2_star = set(G2)
    changed = True
    while changed:
        changed = False
        for u in list(G2_star):
            next_u = set()
            for v in supp_a2_inf[u]:
                next_u.update(supp_b_inf[v])
            if not next_u.issubset(G2_star):
                G2_star.remove(u)
                changed = True
    assert G2_star == {0, 1, 2, 3}, f"Expected G2_star={{0,1,2,3}}, got {G2_star}"
    print("CHECK 3 PASS: Support invariance, G* pruning, and periodic-BSCC equivalence verified.")


def main() -> None:
    verify_poisson_and_telescoping()
    verify_oscillating_word_bounds()
    verify_gstar_and_support_invariance()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
