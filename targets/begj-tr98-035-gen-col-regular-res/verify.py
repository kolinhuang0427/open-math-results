#!/usr/bin/env python3
"""
Exact zero-floating-point verification suite for:
  targets/begj-tr98-035-gen-col-regular-res/PROOF.md
  (Bonet-Esteban-Galesi-Johannsen, ECCC TR98-035 / SIAM J. Comput. 30(5), 2000, Sec. 4, p. 1477)

Verifies:
  Suite 1: Exact BEGJ00 clauses (4.1)-(4.7) and exact equivalence F_0|_{rho_1} == F' (Lemma 5.1)
  Suite 2: Exact resolution depth vs free-source black pebbling Peb*(Pyr_d, U) (Lemma 4.2)
  Suite 3: Discrete outer-boundary Peierls contour lemma (Lemma 4.3)
  Suite 4: Every exact rational/integer inequality in Lemmas 4.4, 5.3, 5.4 and Theorem 1
  Suite 5: Guarded read-once adversary walk invariants on hostile/targeted provers and real regular refutation (Lemma 6.1)

Uses ONLY exact Python integers and fractions.Fraction (zero floating-point operations).
"""

import random
import sys
from collections import deque
from fractions import Fraction
from functools import lru_cache


def pyr_vertices(d):
    return [(i, j) for i in range(1, d + 1) for j in range(1, i + 1)]


def pyr_children(d, v):
    i, j = v
    if i == d:
        return ()
    return ((i + 1, j), (i + 1, j + 1))


def build_begj_clauses(d, n):
    """Exact clauses (4.1)-(4.7) of BEGJ00 (siam4.pdf, Section 4, pp. 1475-1476)."""
    clauses = []
    V = pyr_vertices(d)
    # (4.1)
    for (i, j) in V:
        clauses.append(frozenset((+1, ('q', i, j, a)) for a in range(1, n + 1)))
    # (4.2)
    for j in range(1, d + 1):
        for a in range(1, n + 1):
            clauses.append(frozenset([(-1, ('q', d, j, a)), (+1, ('p', 1, 1, a))]))
    # (4.3)
    for a in range(1, n + 1):
        clauses.append(frozenset([(-1, ('q', 1, 1, a)), (+1, ('p', a, a, n))]))
    # (4.4)
    for i in range(1, d):
        for j in range(1, i + 1):
            for a in range(1, n + 1):
                for b in range(1, n + 1):
                    for c in range(1, n + 1):
                        clauses.append(frozenset([
                            (-1, ('q', i + 1, j, a)),
                            (-1, ('q', i + 1, j + 1, b)),
                            (-1, ('q', i, j, c)),
                            (+1, ('p', a, b, c)),
                        ]))
    # (4.5)
    for a in range(1, n + 1):
        clauses.append(frozenset([(-1, ('p', 1, 1, a)), (-1, ('r', a))]))
    # (4.6)
    for a in range(1, n + 1):
        clauses.append(frozenset([(-1, ('p', a, a, n)), (+1, ('r', a))]))
    # (4.7)
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            for c in range(1, n + 1):
                clauses.append(frozenset([
                    (+1, ('r', a)),
                    (+1, ('r', b)),
                    (-1, ('p', a, b, c)),
                    (-1, ('r', c)),
                ]))
    return clauses


def restrict_cnf(clauses, assign):
    out = set()
    for cl in clauses:
        sat = False
        rem = []
        for sgn, var in cl:
            if var in assign:
                val = assign[var]
                if (sgn == +1 and val == 1) or (sgn == -1 and val == 0):
                    sat = True
                    break
            else:
                rem.append((sgn, var))
        if not sat:
            pos = {v for s, v in rem if s == +1}
            neg = {v for s, v in rem if s == -1}
            if pos & neg:
                continue  # drop tautologies (e.g., a == c or b == c in (4.7))
            out.add(frozenset(rem))
    return out


# ============================================================================
# Suite 1: Exact BEGJ00 Restriction Equivalence (Section 5.1-5.2, Lemma 5.1)
# ============================================================================

def suite_1_restriction_exactness():
    rng = random.Random(202601)
    checked = 0
    for d, n in [(3, 10), (4, 14)]:
        raw = build_begj_clauses(d, n)
        V = pyr_vertices(d)
        for _ in range(10):
            # S0 is a strict subset of {2..n-1} to test trimmed stones too
            S0 = set(range(2, n - 1))
            S_R, S_B, S_free = set(), set(), set()
            for s in sorted(S0):
                bucket = rng.randrange(3)
                if bucket == 0:
                    S_R.add(s)
                elif bucket == 1:
                    S_B.add(s)
                else:
                    S_free.add(s)
            if not S_R or not S_free:
                continue
            U = {v for v in V if v != (1, 1) and rng.randrange(5) == 0}
            SR_sorted = sorted(S_R)
            SF_sorted = sorted(S_free)
            s_u = {u: SR_sorted[rng.randrange(len(SR_sorted))] for u in sorted(U)}
            E_rem = {(v, s) for v in V if v not in U for s in SF_sorted if rng.randrange(2) == 0}
            for v in V:
                if v not in U and not any((v, s) in E_rem for s in SF_sorted):
                    E_rem.add((v, SF_sorted[0]))

            # Build combined restriction rho_0 U rho_1
            assign = {('r', 1): 0, ('r', n): 1}
            for s in range(2, n):
                if s not in S0:
                    assign[('r', s)] = 0
            for s in S_R:
                assign[('r', s)] = 0
                assign[('p', 1, 1, s)] = 1
                assign[('p', s, s, n)] = 0
            for s in S_B:
                assign[('r', s)] = 1
                assign[('p', 1, 1, s)] = 0
                assign[('p', s, s, n)] = 1
            for v in V:
                i, j = v
                for s in range(1, n + 1):
                    if v in U:
                        assign[('q', i, j, s)] = 1 if s == s_u[v] else 0
                    elif (v, s) not in E_rem:
                        assign[('q', i, j, s)] = 0
            for a in range(1, n + 1):
                for b in range(1, n + 1):
                    for c in range(1, n + 1):
                        if ('p', a, b, c) in assign:
                            continue
                        if a == 1 and b == 1 and c in S_free:
                            continue
                        if a == b and c == n and a in S_free:
                            continue
                        if a in S0 and b in S0 and c in S0:
                            if a in S_B or b in S_B:
                                assign[('p', a, b, c)] = rng.randrange(2)
                            elif c in S_R:
                                assign[('p', a, b, c)] = 1
                            elif c in S_B:
                                assign[('p', a, b, c)] = 0
                        else:
                            assign[('p', a, b, c)] = 0

            F_actual = restrict_cnf(raw, assign)
            assert frozenset() not in F_actual, "Restriction falsified an axiom!"

            # Expected F' from Lemma 5.1
            N_H = {v: {s for s in S_free if (v, s) in E_rem} for v in V if v not in U}
            F_exp = set()
            for v in V:
                if v not in U:
                    F_exp.add(frozenset((+1, ('q', v[0], v[1], s)) for s in N_H[v]))
            for j in range(1, d + 1):
                v = (d, j)
                if v not in U:
                    for c in N_H[v]:
                        F_exp.add(frozenset([(-1, ('q', d, j, c)), (+1, ('p', 1, 1, c))]))
            for a in N_H[(1, 1)]:
                F_exp.add(frozenset([(-1, ('q', 1, 1, a)), (+1, ('p', a, a, n))]))
            for i in range(1, d):
                for j in range(1, i + 1):
                    v = (i, j)
                    if v in U:
                        continue
                    vL, vR = (i + 1, j), (i + 1, j + 1)
                    a_opts = [(s_u[vL], None)] if vL in U else [(a, (-1, ('q', vL[0], vL[1], a))) for a in N_H[vL]]
                    b_opts = [(s_u[vR], None)] if vR in U else [(b, (-1, ('q', vR[0], vR[1], b))) for b in N_H[vR]]
                    for c in N_H[v]:
                        for a, lit_a in a_opts:
                            for b, lit_b in b_opts:
                                lits = [(-1, ('q', v[0], v[1], c)), (+1, ('p', a, b, c))]
                                if lit_a is not None:
                                    lits.append(lit_a)
                                if lit_b is not None:
                                    lits.append(lit_b)
                                F_exp.add(frozenset(lits))
            for c in S_free:
                F_exp.add(frozenset([(-1, ('p', 1, 1, c)), (-1, ('r', c))]))
                F_exp.add(frozenset([(-1, ('p', c, c, n)), (+1, ('r', c))]))
            SR_SF = S_R | S_free
            for a in SR_SF:
                for b in SR_SF:
                    for c in S_free:
                        if a == c or b == c:
                            continue
                        lits = [(-1, ('p', a, b, c)), (-1, ('r', c))]
                        if a in S_free:
                            lits.append((+1, ('r', a)))
                        if b in S_free:
                            lits.append((+1, ('r', b)))
                        F_exp.add(frozenset(lits))

            assert F_actual == F_exp, f"Clause mismatch: +{len(F_actual - F_exp)} / -{len(F_exp - F_actual)}"
            checked += 1
    assert checked >= 12
    print(f"[Suite 1] Exact BEGJ00 restriction equivalence (Lemma 5.1): OK ({checked} instances)")


# ============================================================================
# Suite 2: Resolution Depth vs Free-Source Black Pebbling (Lemma 4.2)
# ============================================================================

def peb_cnf(d, U):
    V = pyr_vertices(d)
    clauses = [frozenset([(+1, (1, 1))])]
    for v in V:
        if v in U:
            continue
        lits = [(-1, v)]
        for ch in pyr_children(d, v):
            if ch not in U:
                lits.append((+1, ch))
        clauses.append(frozenset(lits))
    return clauses


def exact_resolution_depth(clauses):
    cl_tuple = tuple(sorted(set(clauses), key=lambda c: (len(c), sorted(c))))

    @lru_cache(maxsize=None)
    def solve(cls):
        for c in cls:
            if len(c) == 0:
                return 0
        vars_set = {v for c in cls for _, v in c}
        best = 10**9
        for v in sorted(vars_set):
            branch_depths = []
            for val in (0, 1):
                nxt = []
                hit_empty = False
                for c in cls:
                    sat = False
                    rem = []
                    for s, u in c:
                        if u == v:
                            if (s == 1 and val == 1) or (s == -1 and val == 0):
                                sat = True
                                break
                        else:
                            rem.append((s, u))
                    if not sat:
                        if not rem:
                            hit_empty = True
                            break
                        nxt.append(frozenset(rem))
                if hit_empty:
                    branch_depths.append(0)
                else:
                    branch_depths.append(solve(tuple(sorted(set(nxt), key=lambda c: (len(c), sorted(c))))))
            cand = 1 + max(branch_depths)
            if cand < best:
                best = cand
        return best

    return solve(cl_tuple)


def subdag(d, root):
    ri, rj = root
    return [(i, j) for i in range(ri, d + 1) for j in range(rj, rj + (i - ri) + 1)]


def exact_peb_sub(d, root, U_set):
    if root in U_set:
        return 0
    V = [v for v in subdag(d, root) if v not in U_set]
    idx = {v: k for k, v in enumerate(V)}
    preds = []
    for v in V:
        mask = 0
        for ch in pyr_children(d, v):
            if ch not in U_set:
                mask |= (1 << idx[ch])
        preds.append(mask)
    sink_bit = 1 << idx[root]
    for k in range(1, len(V) + 1):
        seen = {0}
        stack = [0]
        while stack:
            m = stack.pop()
            if m & sink_bit:
                return k
            pop = m.bit_count()
            tmp = m
            while tmp:
                b = tmp & -tmp
                nm = m ^ b
                if nm not in seen:
                    seen.add(nm)
                    stack.append(nm)
                tmp ^= b
            if pop < k:
                for vi in range(len(V)):
                    bit = 1 << vi
                    if not (m & bit) and (m & preds[vi]) == preds[vi]:
                        nm = m | bit
                        if nm not in seen:
                            seen.add(nm)
                            stack.append(nm)
    raise RuntimeError("No pebbling found")


def suite_2_depth_vs_pebbling():
    checked = 0
    # Exhaustive for d = 2 (4 subsets) and d = 3 (32 subsets)
    for d in (2, 3):
        V_non_sink = [v for v in pyr_vertices(d) if v != (1, 1)]
        for mask in range(1 << len(V_non_sink)):
            U = {V_non_sink[i] for i in range(len(V_non_sink)) if (mask >> i) & 1}
            peb = exact_peb_sub(d, (1, 1), U)
            cnf = peb_cnf(d, U)
            dep = exact_resolution_depth(cnf)
            dep1 = exact_resolution_depth(restrict_cnf(cnf, {(1, 1): 1}))
            assert peb <= dep1 + 1, f"d={d}, U={U}: peb={peb} > dep1+1={dep1+1}"
            assert dep >= peb - 1, f"d={d}, U={U}: dep={dep} < peb-1={peb-1}"
            checked += 1
    # Sampled for d = 4 (30 subsets including empty and large U)
    rng = random.Random(202602)
    V4 = [v for v in pyr_vertices(4) if v != (1, 1)]
    for trial in range(30):
        U = set() if trial == 0 else {v for v in V4 if rng.randrange(4) == 0}
        peb = exact_peb_sub(4, (1, 1), U)
        cnf = peb_cnf(4, U)
        dep = exact_resolution_depth(cnf)
        dep1 = exact_resolution_depth(restrict_cnf(cnf, {(1, 1): 1}))
        assert peb <= dep1 + 1
        assert dep >= peb - 1
        checked += 1
    print(f"[Suite 2] Exact depth vs Peb*(Pyr_d, U) (Lemma 4.2): OK ({checked} instances)")


# ============================================================================
# Suite 3: Discrete Outer-Boundary Contour Lemma (Lemma 4.3)
# ============================================================================

def reachable_grid(d, K):
    if (0, 0) in K:
        return set()
    R = {(0, 0)}
    q = deque([(0, 0)])
    while q:
        a, b = q.popleft()
        for na, nb in ((a + 1, b), (a, b + 1)):
            if na + nb <= d - 1 and (na, nb) not in K and (na, nb) not in R:
                R.add((na, nb))
                q.append((na, nb))
    return R


def outer_boundary_cycle(R):
    max_a = max(a for a, _ in R)
    max_b = max(b for _, b in R)
    lo_a, hi_a = -1, max_a + 1
    lo_b, hi_b = -1, max_b + 1
    F_inf = {(-1, -1)}
    q = deque([(-1, -1)])
    while q:
        a, b = q.popleft()
        for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            na, nb = a + da, b + db
            if lo_a <= na <= hi_a and lo_b <= nb <= hi_b:
                if (na, nb) not in R and (na, nb) not in F_inf:
                    F_inf.add((na, nb))
                    q.append((na, nb))

    DIRS = ((1, 0), (0, 1), (-1, 0), (0, -1))

    def lr_squares(x, y, di):
        if di == 0:
            return (x, y), (x, y - 1)
        if di == 1:
            return (x - 1, y), (x, y)
        if di == 2:
            return (x - 1, y - 1), (x - 1, y)
        return (x, y - 1), (x - 1, y - 1)

    E_out = set()
    for a, b in R:
        for x, y, di in ((a, b, 0), (a + 1, b, 1), (a + 1, b + 1, 2), (a, b + 1, 3)):
            _, Rsq = lr_squares(x, y, di)
            if Rsq in F_inf:
                E_out.add((x, y, di))

    start = (0, 0, 0)
    assert start in E_out and (0, 1, 3) in E_out
    cycle = []
    cur = start
    seen = set()
    while cur not in seen:
        seen.add(cur)
        cycle.append(cur)
        x, y, di = cur
        nx, ny = x + DIRS[di][0], y + DIRS[di][1]
        nxt = None
        for nd in ((di + 1) % 4, di, (di - 1) % 4):
            if (nx, ny, nd) in E_out:
                nxt = (nx, ny, nd)
                break
        assert nxt is not None
        cur = nxt
    assert cur == start
    assert len(cycle) == len(E_out), "Outer boundary not a single cycle!"
    # Edge-simple and no 180-degree U-turns
    undir = set()
    for idx_e, (x, y, di) in enumerate(cycle):
        nx, ny = x + DIRS[di][0], y + DIRS[di][1]
        e_u = tuple(sorted(((x, y), (nx, ny))))
        assert e_u not in undir
        undir.add(e_u)
        _, _, next_di = cycle[(idx_e + 1) % len(cycle)]
        assert (di + 2) % 4 != next_di
    return cycle, lr_squares


def suite_3_outer_boundary_contour():
    rng = random.Random(202603)
    DIRS = ((1, 0), (0, 1), (-1, 0), (0, -1))
    n_block = 0
    for d in (4, 6, 10, 15, 20):
        for trial in range(150):
            lo_a0 = d // 2  # ceil((d-1)/2)
            if trial % 10 == 0:
                a0 = d - 1
            elif trial % 10 == 1:
                a0 = lo_a0
            else:
                a0 = lo_a0 + rng.randrange(d - lo_a0)
            b0 = (d - 1) - a0
            steps = [0] * a0 + [1] * b0
            rng.shuffle(steps)
            gamma = [(0, 0)]
            ca, cb = 0, 0
            for s in steps:
                if s == 0:
                    ca += 1
                else:
                    cb += 1
                gamma.append((ca, cb))
            gamma_open = set(gamma[:-1])
            K = {(a0, b0)}
            pool = [(a, b) for a in range(d) for b in range(d - a)
                    if (a, b) not in gamma_open and (a, b) != (a0, b0)]
            rng.shuffle(pool)
            p_idx = 0
            while True:
                R = reachable_grid(d, K)
                H_hit = [v for v in R if v[0] + v[1] == d - 1]
                if not H_hit:
                    break
                if p_idx < len(pool) and rng.randrange(5) < 4:
                    K.add(pool[p_idx])
                    p_idx += 1
                else:
                    K.add(H_hit[rng.randrange(len(H_hit))])
            R = reachable_grid(d, K)
            assert gamma_open.issubset(R)
            v_prev = gamma[-2]
            e0 = (a0, b0, 1) if v_prev == (a0 - 1, b0) else (a0 + 1, b0, 2)
            cycle, lr_squares = outer_boundary_cycle(R)
            idx0 = cycle.index(e0)
            Gamma = []
            for k in range(len(cycle)):
                e = cycle[(idx0 + k) % len(cycle)]
                Gamma.append(e)
                x, y, di = e
                if x + DIRS[di][0] == 0:
                    break
            L = len(Gamma)
            nw = [e for e in Gamma if e[2] in (1, 2)]
            G = len(nw)
            S_Gamma = set()
            for x, y, di in nw:
                _, Rsq = lr_squares(x, y, di)
                assert 0 <= Rsq[0] and 0 <= Rsq[1] and Rsq[0] + Rsq[1] <= d - 1
                assert Rsq in K
                S_Gamma.add(Rsq)
            assert 2 * G >= L
            assert 2 * L >= d - 1
            assert 4 * len(S_Gamma) >= L
            n_block += 1

    n_disconn = 0
    for d in (4, 6, 10, 15):
        for _ in range(150):
            K = set()
            pool = [(a, b) for a in range(d) for b in range(d - a) if (a, b) != (0, 0)]
            rng.shuffle(pool)
            for v in pool:
                R = reachable_grid(d, K)
                if all(a + b < d - 1 for a, b in R):
                    break
                K.add(v)
            R = reachable_grid(d, K)
            cycle, lr_squares = outer_boundary_cycle(R)
            pts = [(e[0], e[1]) for e in cycle]
            j_end = next(j for j in range(1, len(pts)) if pts[j][0] == 0)
            i_start = max(i for i in range(j_end) if pts[i][1] == 0)
            Gamma0 = cycle[i_start:j_end]
            L = len(Gamma0)
            nw = [e for e in Gamma0 if e[2] in (1, 2)]
            G = len(nw)
            S_G0 = set()
            for x, y, di in nw:
                _, Rsq = lr_squares(x, y, di)
                assert 0 <= Rsq[0] and 0 <= Rsq[1] and Rsq[0] + Rsq[1] <= d - 1
                assert Rsq in K
                S_G0.add(Rsq)
            assert L >= 2
            assert 1 <= pts[i_start][0] <= L - 1
            assert 2 * G >= L + 2
            assert 4 * len(S_G0) >= L + 2
            n_disconn += 1

    print(f"[Suite 3] Discrete outer-boundary contour lemma (Lemma 4.3): OK (blocking={n_block}, disconn={n_disconn})")


# ============================================================================
# Suite 4: Exact Rational Inequalities (Lemmas 4.4, 5.3, 5.4, Theorem 1)
# ============================================================================

def suite_4_exact_rational_inequalities():
    # Lemma 4.4: disconnection bound
    r = Fraction(3, 64)
    b1 = Fraction(4, 3) * (r * r) / ((1 - r) * (1 - r))
    assert b1 == Fraction(12, 3721)
    assert b1 < Fraction(1, 300)

    # Lemma 4.4: Peierls contour bound at d = 60, 61 and step ratio for d >= 8
    def f_peierls(d):
        L0 = (d - 1 + 1) // 2  # ceil((d-1)/2)
        return Fraction(8 * d, 3) * (Fraction(3, 4) ** L0)

    assert f_peierls(60) < Fraction(1, 30)
    assert f_peierls(61) < Fraction(1, 30)
    assert Fraction(10, 8) * Fraction(3, 4) == Fraction(15, 16) < 1
    assert b1 + Fraction(1, 30) < Fraction(1, 10)
    # Depth margin: (d - 17)/16 > d/24 for d >= 60
    assert 24 * (60 - 17) > 16 * 60

    # Lemma 5.3: exact rational Markov MGF bases
    q13 = Fraction(1, 3)
    q12 = Fraction(1, 2)
    assert ((1 - q13 + q13 * Fraction(2, 3)) ** 4) / Fraction(2, 3) == Fraction(2048, 2187)
    assert ((1 - q13 + q13 * Fraction(2, 1)) ** 2) / Fraction(2, 1) == Fraction(8, 9)
    assert ((1 - q13 + q13 * Fraction(2, 5)) ** 6) / Fraction(2, 5) == Fraction(2048, 3125) < Fraction(2, 3)
    assert ((1 - q12 + q12 * Fraction(3, 5)) ** 8) / (Fraction(3, 5) ** 3) == Fraction(65536, 84375) < Fraction(4, 5)

    # Lemma 5.4 & Theorem 1: exact power inequalities
    assert Fraction(5, 6) ** 4 == Fraction(625, 1296) < Fraction(1, 2)
    assert Fraction(2, 3) ** 2 == Fraction(4, 9) < Fraction(1, 2)
    assert Fraction(4, 5) ** 4 == Fraction(256, 625) < Fraction(1, 2)
    assert Fraction(2048, 2187) ** 11 < Fraction(1, 2)
    assert Fraction(8, 9) ** 6 == Fraction(262144, 531441) < Fraction(1, 2)

    # Bernoulli inequality (1 - 1/K)^K < 1/2 verified explicitly for K = 2..50
    for K in range(2, 51):
        assert Fraction(K - 1, K) ** K < Fraction(1, 2)

    # Parameter checks at threshold d0 = 2**45
    d0 = 1 << 45
    M0 = d0 // 16
    c0 = M0 // 48
    assert M0 == (1 << 41)
    assert c0 >= (1 << 35)
    assert 64 * c0 >= M0
    assert 1024 * (c0 - 1) >= d0
    p0 = Fraction(1, 1 << 24)
    assert p0 * Fraction(c0, 3 * M0) > Fraction(1, 1 << 32)
    # Check F_1, F_3, F_4, total failure probability
    f1_ub = Fraction(4, 1 << 20)
    assert f1_ub < Fraction(1, 1000)
    f3_ub = Fraction((1 << 26) * 100 * 100, 1 << 100)
    assert f3_ub < Fraction(1, 1000)
    assert Fraction(101 * 101, 2 * 100 * 100) < 1  # monotonicity of k^2 2^-k for k >= 100
    f4_ub = Fraction(2, 1 << 7)
    assert f4_ub == Fraction(1, 64)
    total_fail_ub = Fraction(1, 1000) + Fraction(1, 10) + Fraction(1, 1000) + Fraction(1, 64)
    assert total_fail_ub < Fraction(1, 5) < 1
    # Check BEGJ00 regime n = C(d+1, 2) * d^28 + 2 >= floor(d/16) + 2 for all d >= 1
    for d in (1, 2, 16, 60, 1000):
        n_begj = (d * (d + 1) // 2) * (d ** 28) + 2
        assert n_begj >= (d // 16) + 2

    print("[Suite 4] Exact rational inequalities (Lemmas 4.4, 5.3, 5.4, Theorem 1): OK")


# ============================================================================
# Suite 5: Guarded Read-Once Adversary Walk (Lemma 6.1)
# ============================================================================

class PebOracle:
    """Exact depth-preserving oracle using AJPU07 Lemma 4.5 on Peb*(Pyr_d[k], U_red)."""
    def __init__(self, d, U):
        self.d = d
        self.U = set(U)
        self.k = (1, 1)
        self.U_red = set(U)
        self.blue_path = [(1, 1)]
        self.tau = {}
        self.peb_val = exact_peb_sub(d, self.k, self.U_red)

    def query(self, v):
        if v in self.tau:
            return self.tau[v]
        if v in self.blue_path:
            self.tau[v] = 1
            return 1
        sub_k = set(subdag(self.d, self.k))
        if v in self.U_red or v not in sub_k:
            self.tau[v] = 0
            return 0
        parent_map = {}
        stack = [v]
        seen = {v}
        found_path = None
        while stack:
            cur = stack.pop()
            if cur == self.k:
                path = [cur]
                while cur != v:
                    cur = parent_map[cur]
                    path.append(cur)
                found_path = list(reversed(path))
                break
            ci, cj = cur
            if ci > self.k[0]:
                for par in ((ci - 1, cj - 1), (ci - 1, cj)):
                    if par in sub_k and par not in self.U_red and par not in seen:
                        seen.add(par)
                        parent_map[par] = cur
                        stack.append(par)
        if found_path is None:
            self.U_red.add(v)
            self.tau[v] = 0
            return 0
        p1 = exact_peb_sub(self.d, self.k, self.U_red | {v})
        p2 = exact_peb_sub(self.d, v, self.U_red)
        assert max(p1, p2) >= self.peb_val - 1
        if p1 >= p2:
            self.U_red.add(v)
            self.peb_val = p1
            self.tau[v] = 0
            return 0
        self.blue_path = found_path[:-1] + self.blue_path
        self.k = v
        self.peb_val = p2
        self.tau[v] = 1
        return 1

    def check_no_falsified_peb_clause(self):
        assert self.tau.get((1, 1)) != 0
        for v in pyr_vertices(self.d):
            if v in self.U:
                continue
            if self.tau.get(v) == 1:
                chs = [ch for ch in pyr_children(self.d, v) if ch not in self.U]
                assert not all(self.tau.get(ch) == 0 for ch in chs)


class GenColAdversary:
    """Exact adversary walk of Lemma 6.1 with full invariant assertions."""
    N_SENTINEL = 999999

    def __init__(self, d, U, s_u, S_R, S_free, N_H, c, peb_oracle):
        self.d = d
        self.U = set(U)
        self.s_u = dict(s_u)
        self.S_R = set(S_R)
        self.S_free = set(S_free)
        self.N_H = {v: set(ss) for v, ss in N_H.items()}
        self.c = c
        self.peb = peb_oracle
        self.M = {}
        self.M_inv = {}
        self.psi = {}
        self.sigma = {}
        self.C = set()

    def compute_sets(self, C_set):
        A = set()
        R_mem = set()
        for _, var in C_set:
            if var[0] == 'r':
                s = var[1]
                if s in self.S_free:
                    A.add(s)
                    R_mem.add(s)
            elif var[0] == 'p':
                _, a, b, c_s = var
                if a == 1 and b == 1:
                    if c_s in self.S_free:
                        A.add(c_s)
                elif c_s == self.N_SENTINEL:
                    if a in self.S_free:
                        A.add(a)
                else:
                    for s in (a, b, c_s):
                        if s in self.S_free:
                            A.add(s)
        F = {s for s in self.S_free if ('r', s) in self.sigma and s not in R_mem}
        return A, R_mem, F

    def is_complex(self, C_set):
        A, _, _ = self.compute_sets(C_set)
        if len(A) >= self.c:
            return "Type1'"
        neg_q = [(var[1], var[2], var[3]) for sgn, var in C_set if var[0] == 'q' and sgn == -1]
        if len(neg_q) >= self.c:
            return "Type2"
        pos_counts = {}
        for sgn, var in C_set:
            if var[0] == 'q' and sgn == +1:
                v = (var[1], var[2])
                pos_counts[v] = pos_counts.get(v, 0) + 1
        if sum(1 for cnt in pos_counts.values() if cnt >= self.c) >= self.c:
            return "Type3"
        return None

    def answer_query(self, var):
        assert var not in self.sigma
        A, _, F = self.compute_sets(self.C)
        kind = var[0]
        if kind == 'r':
            s = var[1]
            if s in self.psi:
                return self.peb.query(self.psi[s]), None
            return 0, None
        if kind == 'q':
            v = (var[1], var[2])
            s = var[3]
            if self.M.get(v) == s:
                return 1, None
            if s in F and s not in A:
                return 1, None
            if s not in F and s not in A and v not in self.M and s not in self.M_inv:
                return 1, ('add_M', v, s)
            return 0, None
        if kind == 'p':
            _, a, b, c_s = var
            if a == 1 and b == 1:
                if c_s in F:
                    return 1, None
                if c_s in self.psi and self.psi[c_s][0] == self.d:
                    return 1, None
                return 0, None
            if c_s == self.N_SENTINEL:
                if a in F:
                    return 1, None
                if a in self.psi and self.psi[a] == (1, 1):
                    return 1, None
                return 0, None
            free_stones = [s for s in (a, b, c_s) if s in self.S_free]
            if any(s in F for s in free_stones):
                return 1, None
            if c_s in self.psi:
                v = self.psi[c_s]
                if v[0] < self.d:
                    vL, vR = (v[0] + 1, v[1]), (v[0] + 1, v[1] + 1)
                    okL = (self.s_u[vL] == a) if vL in self.U else (self.psi.get(a) == vL)
                    okR = (self.s_u[vR] == b) if vR in self.U else (self.psi.get(b) == vR)
                    if okL and okR:
                        return 1, None
            return 0, None
        raise ValueError(var)

    def step(self, var, new_C):
        ans, action = self.answer_query(var)
        new_lit = (+1, var) if ans == 0 else (-1, var)
        assert new_C.issubset(self.C | {new_lit})
        assert self.is_complex(new_C) is None

        self.sigma[var] = ans
        self.C = set(new_C)
        A_new, _, _ = self.compute_sets(self.C)

        if action is not None and action[0] == 'add_M':
            _, v, s = action
            self.M[v] = s
            self.M_inv[s] = v
            self.psi[s] = v

        pos_q_by_v = {}
        neg_q_set = set()
        for sgn, vr in self.C:
            if vr[0] == 'q':
                vv, ss = (vr[1], vr[2]), vr[3]
                if sgn == +1:
                    pos_q_by_v.setdefault(vv, set()).add(ss)
                else:
                    neg_q_set.add((vv, ss))

        for v, s in list(self.M.items()):
            if (v, s) not in neg_q_set and len(pos_q_by_v.get(v, ())) < self.c:
                del self.M[v]
                del self.M_inv[s]

        if var[0] == 'q' and ans == 0:
            v = (var[1], var[2])
            if len(pos_q_by_v.get(v, ())) >= self.c and v not in self.M:
                forbidden = set(self.M_inv.keys()) | A_new | pos_q_by_v[v]
                avail = self.N_H[v] - forbidden
                assert len(avail) >= 1
                s_star = min(avail)
                self.M[v] = s_star
                self.M_inv[s_star] = v
                self.psi[s_star] = v

        for s in list(self.psi.keys()):
            if s not in self.M_inv and s not in A_new:
                del self.psi[s]

        self.verify_invariants()
        return ans

    def verify_invariants(self):
        self.peb.check_no_falsified_peb_clause()
        assert self.peb.peb_val >= 1
        A, R_mem, F = self.compute_sets(self.C)
        assert len(self.M) == len(self.M_inv)
        for v, s in self.M.items():
            assert self.M_inv[s] == v and s in self.N_H[v]
            assert self.psi.get(s) == v
            assert (+1, ('q', v[0], v[1], s)) not in self.C
        assert set(self.psi.keys()).issubset(set(self.M_inv.keys()) | A)
        for sgn, var in self.C:
            if var[0] == 'q' and sgn == -1:
                v, s = (var[1], var[2]), var[3]
                if s not in F:
                    assert self.M.get(v) == s
        for s in R_mem:
            if s in self.psi:
                v = self.psi[s]
                assert v in self.peb.tau and self.peb.tau[v] == self.sigma[('r', s)]
        pos_q_by_v = {}
        for sgn, var in self.C:
            if var[0] == 'q' and sgn == +1:
                pos_q_by_v.setdefault((var[1], var[2]), set()).add(var[3])
        for v, ss in pos_q_by_v.items():
            if len(ss) >= self.c:
                assert v in self.M
        for sgn, var in self.C:
            if var[0] != 'p':
                continue
            _, a, b, c_s = var
            if a == 1 and b == 1:
                if sgn == -1:
                    if c_s not in F:
                        assert c_s in self.psi and self.psi[c_s][0] == self.d
                else:
                    for j in range(1, self.d + 1):
                        if (self.d, j) not in self.U:
                            assert (-1, ('q', self.d, j, c_s)) not in self.C
                            assert self.psi.get(c_s) != (self.d, j)
            elif c_s == self.N_SENTINEL:
                if sgn == -1:
                    if a not in F:
                        assert a in self.psi and self.psi[a] == (1, 1)
                else:
                    assert (-1, ('q', 1, 1, a)) not in self.C
                    assert self.psi.get(a) != (1, 1)
            else:
                free_stones = [s for s in (a, b, c_s) if s in self.S_free]
                if sgn == -1:
                    if not any(s in F for s in free_stones):
                        assert c_s in self.psi
                        v = self.psi[c_s]
                        assert v[0] < self.d
                        vL, vR = (v[0] + 1, v[1]), (v[0] + 1, v[1] + 1)
                        if vL in self.U:
                            assert self.s_u[vL] == a
                        else:
                            assert self.psi.get(a) == vL
                        if vR in self.U:
                            assert self.s_u[vR] == b
                        else:
                            assert self.psi.get(b) == vR
                else:
                    for i in range(1, self.d):
                        for j in range(1, i + 1):
                            v = (i, j)
                            if v in self.U or c_s not in self.N_H[v]:
                                continue
                            vL, vR = (i + 1, j), (i + 1, j + 1)
                            compL = (self.s_u[vL] == a) if vL in self.U else (a in self.N_H[vL])
                            compR = (self.s_u[vR] == b) if vR in self.U else (b in self.N_H[vR])
                            if not (compL and compR):
                                continue
                            free_pairs = [(v, c_s)]
                            if vL not in self.U:
                                free_pairs.append((vL, a))
                            if vR not in self.U:
                                free_pairs.append((vR, b))
                            assert any(
                                self.psi.get(s) != w and (-1, ('q', w[0], w[1], s)) not in self.C
                                for w, s in free_pairs
                            )
        # Check no axiom of F' is a subset of self.C
        for v, ss in self.N_H.items():
            assert not all((+1, ('q', v[0], v[1], s)) in self.C for s in ss)
        for c_s in self.S_free:
            assert not ((-1, ('p', 1, 1, c_s)) in self.C and (-1, ('r', c_s)) in self.C)
            assert not ((-1, ('p', c_s, c_s, self.N_SENTINEL)) in self.C and (+1, ('r', c_s)) in self.C)
        for sgn, var in self.C:
            if var[0] == 'p' and sgn == -1:
                _, a, b, c_s = var
                if a != 1 and c_s != self.N_SENTINEL and a != c_s and b != c_s:
                    bad = (
                        (-1, ('r', c_s)) in self.C
                        and (a in self.S_R or (+1, ('r', a)) in self.C)
                        and (b in self.S_R or (+1, ('r', b)) in self.C)
                    )
                    assert not bad


def build_real_reg_refutation(clauses):
    clauses = [frozenset(c) for c in clauses]

    def dpll(active):
        for orig, rem in active:
            if len(rem) == 0:
                return (orig, None, None, None)
        var = None
        for _, rem in active:
            if len(rem) == 1:
                _, var = next(iter(rem))
                break
        if var is None:
            _, rem = min(active, key=lambda x: len(x[1]))
            _, var = next(iter(rem))
        children = []
        for val in (0, 1):
            nxt_active = []
            for orig, rem in active:
                sat = False
                new_rem = []
                for s, u in rem:
                    if u == var:
                        if (s == 1 and val == 1) or (s == -1 and val == 0):
                            sat = True
                            break
                    else:
                        new_rem.append((s, u))
                if not sat:
                    nxt_active.append((orig, frozenset(new_rem)))
            children.append(dpll(nxt_active))
        c0 = children[0][0]
        c1 = children[1][0]
        if (+1, var) not in c0:
            return children[0]
        if (-1, var) not in c1:
            return children[1]
        return ((c0 - {(+1, var)}) | (c1 - {(-1, var)}), var, children[0], children[1])

    root = dpll([(c, c) for c in clauses])
    assert root[0] == frozenset()
    return root


def suite_5_adversary_walk():
    rng = random.Random(202605)
    total_steps = 0

    # 5a: Hostile randomized prover on Pyr_5 (U=empty, Peb*=6, m=5, c=2, |N_H|=5 >= 4c-3=5)
    d = 5
    S_R = {2, 3}
    S_free = {4, 5, 6, 7, 8}
    V5 = pyr_vertices(d)
    N_H5 = {v: set(S_free) for v in V5}
    vars5 = (
        [('r', s) for s in sorted(S_free)]
        + [('p', 1, 1, s) for s in sorted(S_free)]
        + [('p', s, s, GenColAdversary.N_SENTINEL) for s in sorted(S_free)]
        + [('q', v[0], v[1], s) for v in V5 for s in sorted(S_free)]
        + [('p', a, b, c_s) for a in sorted(S_R | S_free) for b in sorted(S_R | S_free) for c_s in sorted(S_free)]
    )
    for _ in range(50):
        adv = GenColAdversary(d, set(), {}, S_R, S_free, N_H5, c=2, peb_oracle=PebOracle(d, set()))
        unq = list(vars5)
        rng.shuffle(unq)
        for _ in range(200):
            if not unq:
                break
            mode = rng.randrange(5)
            var = None
            if mode == 0:
                cands = [vr for vr in unq if vr[0] == 'p']
                if cands:
                    var = cands[rng.randrange(len(cands))]
            elif mode == 1:
                cands = [vr for vr in unq if vr[0] == 'r']
                if cands:
                    var = cands[rng.randrange(len(cands))]
            elif mode == 2:
                cands = [vr for vr in unq if vr[0] == 'q']
                if cands:
                    var = cands[rng.randrange(len(cands))]
            if var is None:
                var = unq[-1]
            unq.remove(var)
            ans, _ = adv.answer_query(var)
            new_lit = (+1, var) if ans == 0 else (-1, var)
            new_C = set(adv.C) | {new_lit}
            if rng.randrange(3) == 0 and len(new_C) > 1:
                r_lits = [l for l in new_C if l[1][0] == 'r' and l != new_lit]
                if r_lits and rng.randrange(2) == 0:
                    new_C.remove(r_lits[rng.randrange(len(r_lits))])
                else:
                    dc = [l for l in new_C if l != new_lit]
                    if dc:
                        new_C.remove(dc[rng.randrange(len(dc))])
            while adv.is_complex(new_C) is not None:
                dc = [l for l in new_C if l != new_lit]
                if not dc:
                    new_C.clear()
                    break
                new_C.remove(dc[rng.randrange(len(dc))])
            adv.step(var, new_C)
            total_steps += 1

    # 5b: Targeted nonempty-U hostile prover on Pyr_6 (all 4 child patterns, colliding s_u, repeated p-indices)
    d6 = 6
    U6 = {(6, 1), (6, 2), (6, 5), (6, 6)}
    assert exact_peb_sub(d6, (1, 1), U6) == 6
    s_u6 = {(6, 1): 2, (6, 2): 2, (6, 5): 2, (6, 6): 3}
    V6 = [v for v in pyr_vertices(d6) if v not in U6]
    N_H6 = {v: set(S_free) for v in V6}
    vars6 = (
        [('r', s) for s in sorted(S_free)]
        + [('p', 1, 1, s) for s in sorted(S_free)]
        + [('p', s, s, GenColAdversary.N_SENTINEL) for s in sorted(S_free)]
        + [('q', v[0], v[1], s) for v in V6 for s in sorted(S_free)]
        + [('p', a, b, c_s) for a in sorted(S_R | S_free) for b in sorted(S_R | S_free) for c_s in sorted(S_free)]
    )
    for _ in range(30):
        adv = GenColAdversary(d6, U6, s_u6, S_R, S_free, N_H6, c=2, peb_oracle=PebOracle(d6, U6))
        unq = list(vars6)
        rng.shuffle(unq)
        for t in range(150):
            if not unq:
                break
            mode = t % 6
            var = None
            if mode == 0:
                cands = [vr for vr in unq if vr[0] == 'p' and (vr[1] in S_R or vr[2] in S_R)]
                if cands:
                    var = cands[rng.randrange(len(cands))]
            elif mode == 1:
                cands = [vr for vr in unq if vr[0] == 'q' and (vr[1], vr[2]) in {(5, 1), (5, 2), (5, 4), (5, 5), (1, 1), (6, 3)}]
                if cands:
                    var = cands[rng.randrange(len(cands))]
            elif mode == 2 and adv.psi:
                ps = set(adv.psi.keys())
                cands = [vr for vr in unq if vr[0] == 'p' and vr[3] in ps]
                if cands:
                    var = cands[rng.randrange(len(cands))]
            elif mode == 3:
                cands = [vr for vr in unq if vr[0] == 'r']
                if cands:
                    var = cands[rng.randrange(len(cands))]
            elif mode == 4:
                cands = [vr for vr in unq if vr[0] == 'p' and (vr[1] == vr[2] or vr[1] == vr[3] or vr[2] == vr[3])]
                if cands:
                    var = cands[rng.randrange(len(cands))]
            if var is None:
                var = unq[-1]
            unq.remove(var)
            ans, _ = adv.answer_query(var)
            new_lit = (+1, var) if ans == 0 else (-1, var)
            new_C = set(adv.C) | {new_lit}
            if rng.randrange(5) < 2 and len(new_C) > 1:
                r_lits = [l for l in new_C if l[1][0] == 'r' and l != new_lit]
                q_neg = [l for l in new_C if l[1][0] == 'q' and l[0] == -1 and l != new_lit]
                if r_lits and rng.randrange(2) == 0:
                    new_C.remove(r_lits[rng.randrange(len(r_lits))])
                elif q_neg:
                    new_C.remove(q_neg[rng.randrange(len(q_neg))])
            while adv.is_complex(new_C) is not None:
                dc = [l for l in new_C if l != new_lit]
                if not dc:
                    new_C.clear()
                    break
                new_C.remove(dc[rng.randrange(len(dc))])
            adv.step(var, new_C)
            total_steps += 1

    # 5c: Real regular resolution refutation on Pyr_3 F' (m=3 < Peb*=4, c=1)
    d3 = 3
    S_free3 = {4, 5, 6}
    V3 = pyr_vertices(d3)
    N_H3 = {v: set(S_free3) for v in V3}
    F3 = []
    for v in V3:
        F3.append([(+1, ('q', v[0], v[1], s)) for s in sorted(S_free3)])
    for j in range(1, d3 + 1):
        for c_s in sorted(S_free3):
            F3.append([(-1, ('q', d3, j, c_s)), (+1, ('p', 1, 1, c_s))])
    for a in sorted(S_free3):
        F3.append([(-1, ('q', 1, 1, a)), (+1, ('p', a, a, GenColAdversary.N_SENTINEL))])
    for i in range(1, d3):
        for j in range(1, i + 1):
            v = (i, j)
            vL, vR = (i + 1, j), (i + 1, j + 1)
            for a in sorted(S_free3):
                for b in sorted(S_free3):
                    for c_s in sorted(S_free3):
                        F3.append([
                            (-1, ('q', vL[0], vL[1], a)),
                            (-1, ('q', vR[0], vR[1], b)),
                            (-1, ('q', v[0], v[1], c_s)),
                            (+1, ('p', a, b, c_s)),
                        ])
    for c_s in sorted(S_free3):
        F3.append([(-1, ('p', 1, 1, c_s)), (-1, ('r', c_s))])
        F3.append([(-1, ('p', c_s, c_s, GenColAdversary.N_SENTINEL)), (+1, ('r', c_s))])
    for a in sorted(S_free3):
        for b in sorted(S_free3):
            for c_s in sorted(S_free3):
                if a == c_s or b == c_s:
                    continue
                F3.append([(+1, ('r', a)), (+1, ('r', b)), (-1, ('p', a, b, c_s)), (-1, ('r', c_s))])
    tree = build_real_reg_refutation(F3)
    adv3 = GenColAdversary(d3, set(), {}, {2}, S_free3, N_H3, c=1, peb_oracle=PebOracle(d3, set()))
    node = tree
    hit = None
    while node[1] is not None:
        _, var, ch0, ch1 = node
        ans, _ = adv3.answer_query(var)
        nxt = ch0 if ans == 0 else ch1
        nxt_cl = set(nxt[0])
        cx = adv3.is_complex(nxt_cl)
        if cx is not None:
            hit = cx
            break
        adv3.step(var, nxt_cl)
        node = nxt
    assert hit is not None, "Walk on real regular refutation reached leaf without complex clause!"

    print(f"[Suite 5] Guarded read-once adversary walk (Lemma 6.1): OK ({total_steps} hostile steps + real refutation hit {hit})")


def main():
    suite_1_restriction_exactness()
    suite_2_depth_vs_pebbling()
    suite_3_outer_boundary_contour()
    suite_4_exact_rational_inequalities()
    suite_5_adversary_walk()
    print("PASS")


if __name__ == "__main__":
    main()
