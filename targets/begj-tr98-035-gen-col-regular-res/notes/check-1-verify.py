"""Independent from-scratch exact-arithmetic verifier for BEGJ00 (TR98-035 / SICOMP 2000 §4):
Exponential regular resolution lower bound for Gen(p,q) U Col(p,r) and Stone(Pyr_d, [m]).

Written directly from TR98-035-siam4.pdf Eqs. (4.1)-(4.7) and PROOF.md without
reading verify.py. Strictly zero floating point: pure int and fractions.Fraction.
"""

from __future__ import annotations

import itertools
import random
from collections import deque
from fractions import Fraction
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


def pyr_vertices(d: int) -> List[Tuple[int, int]]:
    return [(i, j) for i in range(1, d + 1) for j in range(1, i + 1)]


def pyr_preds(d: int, v: Tuple[int, int]) -> List[Tuple[int, int]]:
    i, j = v
    if i == d:
        return []
    return [(i + 1, j), (i + 1, j + 1)]


def exact_peb_star(d: int, U: FrozenSet[Tuple[int, int]]) -> int:
    """Exact minimum number of pebbles for free-source black pebbling of (Pyr_d, U)."""
    verts = [v for v in pyr_vertices(d) if v not in U]
    sink = (1, 1)
    idx = {v: k for k, v in enumerate(verts)}
    pred_masks = [0] * len(verts)
    for k, v in enumerate(verts):
        pm = 0
        for u in pyr_preds(d, v):
            if u not in U:
                pm |= 1 << idx[u]
        pred_masks[k] = pm
    sink_bit = 1 << idx[sink]
    # Check if peak <= cap via BFS
    for cap in range(1, len(verts) + 1):
        seen = {0}
        dq = deque([0])
        ok = False
        while dq:
            st = dq.popleft()
            if st & sink_bit:
                ok = True
                break
            pop = st.bit_count()
            # Remove
            for k in range(len(verts)):
                if (st >> k) & 1:
                    ns = st ^ (1 << k)
                    if ns not in seen:
                        seen.add(ns)
                        dq.append(ns)
            # Place
            if pop < cap:
                for k in range(len(verts)):
                    if not ((st >> k) & 1) and (st & pred_masks[k]) == pred_masks[k]:
                        ns = st | (1 << k)
                        if ns not in seen:
                            seen.add(ns)
                            dq.append(ns)
        if ok:
            return cap
    raise AssertionError("Unreachable")


def exact_search_depth(clauses: Sequence[FrozenSet[Tuple[str, int]]], memo: Dict) -> int:
    """Exact minimum decision-tree height solving Search(clauses).

    Each literal is (var_name, polarity 0/1 where 1 means positive var, 0 negated).
    """
    key = frozenset(clauses)
    if key in memo:
        return memo[key]
    if frozenset() in key:
        memo[key] = 0
        return 0
    vars_set = sorted({v for c in key for v, _ in c})
    best = len(vars_set) + 1
    for var in vars_set:
        # Restrict var = 0 and var = 1
        c0 = []
        c1 = []
        for c in key:
            if (var, 0) not in c:
                c0.append(frozenset(lit for lit in c if lit != (var, 1)))
            if (var, 1) not in c:
                c1.append(frozenset(lit for lit in c if lit != (var, 0)))
        d0 = exact_search_depth(c0, memo)
        if d0 + 1 >= best:
            continue
        d1 = exact_search_depth(c1, memo)
        cand = 1 + max(d0, d1)
        if cand < best:
            best = cand
    memo[key] = best
    return best


def peb_clauses(d: int, U: FrozenSet[Tuple[int, int]]) -> List[FrozenSet[Tuple[str, int]]]:
    def vn(v: Tuple[int, int]) -> str:
        return f"x_{v[0]}_{v[1]}"
    cls = [frozenset({(vn((1, 1)), 1)})]
    for v in pyr_vertices(d):
        if v in U:
            continue
        lits = {(vn(v), 0)}
        for u in pyr_preds(d, v):
            if u not in U:
                lits.add((vn(u), 1))
        cls.append(frozenset(lits))
    return cls


def test_lemma42_peb_depth() -> None:
    rng = random.Random(98035)
    for d in (2, 3):
        verts = [v for v in pyr_vertices(d) if v != (1, 1)]
        for r in range(0, len(verts) + 1):
            for U_tup in itertools.combinations(verts, r):
                U = frozenset(U_tup)
                peb = exact_peb_star(d, U)
                cls = peb_clauses(d, U)
                # Restrict x_{1,1} = 1
                cls_r1 = [frozenset(lit for lit in c if lit != ("x_1_1", 0)) for c in cls if ("x_1_1", 1) not in c]
                dep_r1 = exact_search_depth(cls_r1, {})
                assert peb <= dep_r1 + 1, (d, U, peb, dep_r1)
    # Sample d = 4 with large U
    verts4 = [v for v in pyr_vertices(4) if v != (1, 1)]
    for _ in range(12):
        U = frozenset(v for v in verts4 if rng.random() < 0.35)
        peb = exact_peb_star(4, U)
        cls = peb_clauses(4, U)
        cls_r1 = [frozenset(lit for lit in c if lit != ("x_1_1", 0)) for c in cls if ("x_1_1", 1) not in c]
        dep_r1 = exact_search_depth(cls_r1, {})
        assert peb <= dep_r1 + 1
    print("  [OK] Lemma 4.2: exact Peb* <= depth(Peb|_{x_s=1}) + 1 (exhaustive d=2,3 + 12 d=4)")


# --- Lemma 4.3 Discrete Outer-Boundary Contour Lemma ---

DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # E, N, W, S


def left_right_squares(p: Tuple[int, int], dvec: Tuple[int, int]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    x, y = p
    dx, dy = dvec
    if (dx, dy) == (1, 0):    # E
        return (x, y), (x, y - 1)
    if (dx, dy) == (0, 1):    # N
        return (x - 1, y), (x, y)
    if (dx, dy) == (-1, 0):   # W
        return (x - 1, y - 1), (x - 1, y)
    if (dx, dy) == (0, -1):   # S
        return (x, y - 1), (x - 1, y - 1)
    raise AssertionError(dvec)


def check_contour(d: int, K: Set[Tuple[int, int]], open_gamma: Optional[List[Tuple[int, int]]] = None) -> None:
    assert (0, 0) not in K
    T_d = {(a, b) for a in range(d) for b in range(d - a)}
    H_d = {(a, b) for a, b in T_d if a + b == d - 1}
    # Compute R: reachable from (0,0) via E/N steps avoiding K
    R: Set[Tuple[int, int]] = {(0, 0)}
    dq = deque([(0, 0)])
    while dq:
        a, b = dq.popleft()
        for na, nb in ((a + 1, b), (a, b + 1)):
            if (na, nb) in T_d and (na, nb) not in K and (na, nb) not in R:
                R.add((na, nb))
                dq.append((na, nb))
    assert not (R & H_d), "K does not block H_d!"
    # Compute F_inf: 4-connected component of [-1..d] x [-1..d] \ R containing (-1, -1)
    box = {(a, b) for a in range(-1, d + 1) for b in range(-1, d + 1)}
    F_inf: Set[Tuple[int, int]] = {(-1, -1)}
    dq2 = deque([(-1, -1)])
    while dq2:
        a, b = dq2.popleft()
        for da, db in DIRS:
            nb = (a + da, b + db)
            if nb in box and nb not in R and nb not in F_inf:
                F_inf.add(nb)
                dq2.append(nb)
    # Build E_out
    E_out: Set[Tuple[Tuple[int, int], Tuple[int, int]]] = set()
    for a, b in R:
        for dvec in DIRS:
            # Find edge separating (a,b) on left from neighbor on right
            if dvec == (1, 0):
                e = ((a, b), (a + 1, b))
            elif dvec == (0, 1):
                e = ((a + 1, b), (a + 1, b + 1))
            elif dvec == (-1, 0):
                e = ((a + 1, b + 1), (a, b + 1))
            else:
                e = ((a, b + 1), (a, b))
            dv = (e[1][0] - e[0][0], e[1][1] - e[0][1])
            ls, rs = left_right_squares(e[0], dv)
            assert ls == (a, b)
            if rs in F_inf:
                E_out.add(e)

    assert ((0, 0), (1, 0)) in E_out and ((0, 1), (0, 0)) in E_out

    # Walk single cycle using left-first rule: Left, Straight, Right
    def next_edge(e: Tuple[Tuple[int, int], Tuple[int, int]]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        p0, p1 = e
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        for ndx, ndy in [(-dy, dx), (dx, dy), (dy, -dx)]:
            cand = (p1, (p1[0] + ndx, p1[1] + ndy))
            if cand in E_out:
                return cand
        raise AssertionError(f"Dead end at {e}")

    start = ((0, 0), (1, 0))
    cycle = [start]
    cur = next_edge(start)
    while cur != start:
        cycle.append(cur)
        cur = next_edge(cur)
    assert len(cycle) == len(E_out) and len(set(cycle)) == len(E_out)
    # Check no 180-degree U-turns and (2) N/W right-squares in K
    sq_hits: Dict[Tuple[int, int], int] = {}
    for idx, (p0, p1) in enumerate(cycle):
        q0, q1 = cycle[(idx + 1) % len(cycle)]
        assert not (q1 == p0), "U-turn!"
        dv = (p1[0] - p0[0], p1[1] - p0[1])
        if dv in ((0, 1), (-1, 0)):
            _, rs = left_right_squares(p0, dv)
            assert rs in K, (d, p0, p1, rs)
            sq_hits[rs] = sq_hits.get(rs, 0) + 1
            assert sq_hits[rs] <= 2

    # Check (3) Disconnection contour Gamma_0
    j = next(idx for idx in range(1, len(cycle)) if cycle[idx][1][0] == 0)
    assert cycle[j][1][1] >= 1
    i = max(idx for idx in range(j + 1) if cycle[idx][0][1] == 0)
    gamma0 = cycle[i : j + 1]
    L0 = len(gamma0)
    x_start = gamma0[0][0][0]
    assert L0 >= 2 and 1 <= x_start <= L0 - 1
    S0 = {
        left_right_squares(p0, (p1[0] - p0[0], p1[1] - p0[1]))[1]
        for p0, p1 in gamma0
        if (p1[0] - p0[0], p1[1] - p0[1]) in ((0, 1), (-1, 0))
    }
    assert S0.issubset(K) and 4 * len(S0) >= L0 + 2

    # Check (4) Open-path contour if provided
    if open_gamma is not None:
        a0, b0 = open_gamma[-1]
        assert (a0, b0) in H_d and a0 >= b0
        v_prev = open_gamma[-2]
        assert v_prev in R
        if v_prev == (a0 - 1, b_0 := b0):
            e0 = ((a0, b0), (a0, b0 + 1))
        else:
            assert v_prev == (a0, b0 - 1)
            e0 = ((a0 + 1, b0), (a0, b0))
        assert e0 in E_out
        idx0 = cycle.index(e0)
        gamma = []
        pos = idx0
        while True:
            ed = cycle[pos]
            gamma.append(ed)
            if ed[1][0] == 0:
                break
            pos = (pos + 1) % len(cycle)
        L = len(gamma)
        assert 2 * L >= d - 1
        S_g = {
            left_right_squares(p0, (p1[0] - p0[0], p1[1] - p0[1]))[1]
            for p0, p1 in gamma
            if (p1[0] - p0[0], p1[1] - p0[1]) in ((0, 1), (-1, 0))
        }
        assert S_g.issubset(K) and 4 * len(S_g) >= L


def test_lemma43_contours() -> None:
    rng = random.Random(43035)
    checked_open = 0
    for trial in range(250):
        d = rng.randint(4, 10)
        T_d = [(a, b) for a in range(d) for b in range(d - a) if (a, b) != (0, 0)]
        H_d = {(a, b) for a, b in T_d if a + b == d - 1}
        # Build a random blocking set K
        K = {v for v in T_d if rng.random() < 0.45} | H_d
        # Randomly delete some H_d vertices if still blocked, or force blocking with pinch vertices
        if trial < 125:
            check_contour(d, K)
        else:
            # Build an explicit E/N path gamma ending at (a0, b0) with a0 >= b0, and block everything else!
            a, b = 0, 0
            gamma = [(0, 0)]
            while a + b < d - 1:
                rem = (d - 1) - (a + b)
                if a + rem < b:
                    step = (1, 0)
                else:
                    step = rng.choice([(1, 0), (0, 1)])
                a += step[0]
                b += step[1]
                gamma.append((a, b))
            if b > a:
                gamma = [(y, x) for x, y in gamma]
            a0, b0 = gamma[-1]
            assert a0 >= b0
            # Keep gamma \ {(a0, b0)} free, block H_d and random other squares
            K_open = (set(T_d) & H_d) | {v for v in T_d if v not in gamma and rng.random() < 0.5}
            check_contour(d, K_open, open_gamma=gamma)
            checked_open += 1
    print(f"  [OK] Lemma 4.3 contour lemma exact on 250 random blocking sets ({checked_open} open-path)")


def test_rational_inequalities() -> None:
    # Lemma 4.4
    b1 = Fraction(4, 3) * (Fraction(3, 64) ** 2) / (Fraction(61, 64) ** 2)
    assert b1 == Fraction(12, 3721)
    f60 = Fraction(160) * (Fraction(3, 4) ** 30)
    f61 = Fraction(488, 3) * (Fraction(3, 4) ** 30)
    assert f60 < Fraction(1, 30) and f61 < Fraction(1, 30)
    assert b1 + Fraction(1, 30) < Fraction(1, 10)
    assert Fraction(10, 8) * Fraction(3, 4) == Fraction(15, 16) < 1
    assert 24 * (60 - 17) - 16 * 60 == 72 > 0

    # Lemma 5.3
    assert (Fraction(8, 9) ** 4) / Fraction(2, 3) == Fraction(2048, 2187)
    assert (Fraction(4, 3) ** 2) / 2 == Fraction(8, 9)
    assert (Fraction(4, 5) ** 6) / Fraction(2, 5) == Fraction(2048, 3125) <= Fraction(2, 3)
    assert (Fraction(4, 5) ** 8) / (Fraction(3, 5) ** 3) == Fraction(65536, 84375) <= Fraction(4, 5)

    # Lemma 5.4 & Theorem 1
    assert (Fraction(5, 6) ** 4) == Fraction(625, 1296) < Fraction(1, 2)
    assert (Fraction(2, 3) ** 2) == Fraction(4, 9) < Fraction(1, 2)
    assert Fraction(1, 3 * (1 << 30)) > Fraction(1, 1 << 32)
    assert (Fraction(2048, 2187) ** 11) < Fraction(1, 2)
    assert (Fraction(8, 9) ** 6) < Fraction(1, 2)
    assert (Fraction(4, 5) ** 4) == Fraction(256, 625) < Fraction(1, 2)
    assert Fraction(1 << 26) * (100 ** 2) * Fraction(1, 1 << 100) < Fraction(1, 1000)
    assert Fraction(2) * Fraction(1, 1 << 7) == Fraction(1, 64)
    assert Fraction(1, 1000) + Fraction(1, 10) + Fraction(1, 1000) + Fraction(1, 64) < Fraction(1, 5)
    # Check c - 1 >= d/1024 and M/32 >= d/1024 at d = 2^45
    d0 = 1 << 45
    M0 = d0 // 16
    c0 = M0 // 48
    assert M0 >= (1 << 41) and c0 >= (1 << 35)
    assert c0 - 1 >= d0 // 1024 and c0 >= M0 // 64
    assert M0 // 32 >= d0 // 1024
    assert Fraction(3, 8) * 12 == Fraction(9, 2)
    print("  [OK] All exact Fraction inequalities in Lemmas 4.4, 5.3, 5.4 & Theorem 1 PASS")


def restrict_clauses(clauses: Sequence[FrozenSet[Tuple[str, int]]], rho: Dict[str, int]) -> Set[FrozenSet[Tuple[str, int]]]:
    out = set()
    for c in clauses:
        sat = False
        rem = set()
        for v, pol in c:
            if v in rho:
                if rho[v] == pol:
                    sat = True
                    break
            else:
                rem.add((v, pol))
        if not sat:
            out.add(frozenset(rem))
    return out


def test_lemma51_restriction_exact() -> None:
    # Build literal BEGJ00 Eqs. (4.1)-(4.7) for d=3, n=5 and apply rho_0, rho_1
    d, n = 3, 5
    V = pyr_vertices(d)
    clauses: List[FrozenSet[Tuple[str, int]]] = []
    # (4.1)
    for v in V:
        clauses.append(frozenset((f"q_{v[0]}_{v[1]}_{a}", 1) for a in range(1, n + 1)))
    # (4.2)
    for j in range(1, d + 1):
        for a in range(1, n + 1):
            clauses.append(frozenset({(f"q_{d}_{j}_{a}", 0), (f"p_1_1_{a}", 1)}))
    # (4.3)
    for a in range(1, n + 1):
        clauses.append(frozenset({(f"q_1_1_{a}", 0), (f"p_{a}_{a}_{n}", 1)}))
    # (4.4)
    for i, j in pyr_vertices(d - 1):
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                for c in range(1, n + 1):
                    clauses.append(frozenset({
                        (f"q_{i+1}_{j}_{a}", 0),
                        (f"q_{i+1}_{j+1}_{b}", 0),
                        (f"q_{i}_{j}_{c}", 0),
                        (f"p_{a}_{b}_{c}", 1),
                    }))
    # (4.5)
    for a in range(1, n + 1):
        clauses.append(frozenset({(f"p_1_1_{a}", 0), (f"r_{a}", 0)}))
    # (4.6)
    for a in range(1, n + 1):
        clauses.append(frozenset({(f"p_{a}_{a}_{n}", 0), (f"r_{a}", 1)}))
    # (4.7)
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            for c in range(1, n + 1):
                clauses.append(frozenset({
                    (f"r_{a}", 1), (f"r_{b}", 1), (f"p_{a}_{b}_{c}", 0), (f"r_{c}", 0),
                }))

    # rho_0 with S0 = {2, 3, 4}
    S0 = {2, 3, 4}
    rho0: Dict[str, int] = {"r_1": 0, f"r_{n}": 1}
    for s in range(2, n):
        if s not in S0:
            rho0[f"r_{s}"] = 0
    for v in V:
        for s in range(1, n + 1):
            if s not in S0:
                rho0[f"q_{v[0]}_{v[1]}_{s}"] = 0
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            for c in range(1, n + 1):
                keep = (a in S0 and b in S0 and c in S0) or (a == 1 and b == 1 and c in S0) or (a == b and a in S0 and c == n)
                if not keep:
                    rho0[f"p_{a}_{b}_{c}"] = 0
    F0 = restrict_clauses(clauses, rho0)
    assert frozenset() not in F0

    # rho_1: S_R={2}, S_B={3}, S_free={4}
    S_R, S_B, S_free = {2}, {3}, {4}
    rng = random.Random(51035)
    U = {(3, 1), (2, 2)}  # includes a source and internal vertex, never (1,1)
    s_u = {(3, 1): 2, (2, 2): 2}
    rho1: Dict[str, int] = {}
    for s in S_R:
        rho1[f"r_{s}"] = 0; rho1[f"p_1_1_{s}"] = 1; rho1[f"p_{s}_{s}_{n}"] = 0
    for s in S_B:
        rho1[f"r_{s}"] = 1; rho1[f"p_1_1_{s}"] = 0; rho1[f"p_{s}_{s}_{n}"] = 1
    for a in S0:
        for b in S0:
            for c in S0:
                if a in S_B or b in S_B:
                    rho1[f"p_{a}_{b}_{c}"] = rng.randint(0, 1)
                elif c in S_R:
                    rho1[f"p_{a}_{b}_{c}"] = 1
                elif c in S_B:
                    rho1[f"p_{a}_{b}_{c}"] = 0
    for v in U:
        sv = s_u[v]
        for s in S0:
            rho1[f"q_{v[0]}_{v[1]}_{s}"] = 1 if s == sv else 0
    N_H = {}
    for v in V:
        if v not in U:
            for s in S_R | S_B:
                rho1[f"q_{v[0]}_{v[1]}_{s}"] = 0
            N_H[v] = sorted(S_free)
    F_prime = restrict_clauses(list(F0), rho1)
    # Remove tautologies
    F_prime = {c for c in F_prime if not any((v, 1 - pol) in c for v, pol in c)}
    assert frozenset() not in F_prime

    # Build expected (4.1')-(4.7') directly from Lemma 5.1
    exp: Set[FrozenSet[Tuple[str, int]]] = set()
    for v in V:
        if v not in U:
            exp.add(frozenset((f"q_{v[0]}_{v[1]}_{s}", 1) for s in N_H[v]))
    for j in range(1, d + 1):
        if (d, j) not in U:
            for c in N_H[(d, j)]:
                exp.add(frozenset({(f"q_{d}_{j}_{c}", 0), (f"p_1_1_{c}", 1)}))
    for a in N_H[(1, 1)]:
        exp.add(frozenset({(f"q_1_1_{a}", 0), (f"p_{a}_{a}_{n}", 1)}))
    for i, j in pyr_vertices(d - 1):
        v = (i, j)
        if v in U:
            continue
        vL, vR = (i + 1, j), (i + 1, j + 1)
        for c in N_H[v]:
            as_ = [(s_u[vL], True)] if vL in U else [(a, False) for a in N_H[vL]]
            bs_ = [(s_u[vR], True)] if vR in U else [(b, False) for b in N_H[vR]]
            for a, aU in as_:
                for b, bU in bs_:
                    lits = {(f"q_{v[0]}_{v[1]}_{c}", 0), (f"p_{a}_{b}_{c}", 1)}
                    if not aU:
                        lits.add((f"q_{vL[0]}_{vL[1]}_{a}", 0))
                    if not bU:
                        lits.add((f"q_{vR[0]}_{vR[1]}_{b}", 0))
                    exp.add(frozenset(lits))
    for c in S_free:
        exp.add(frozenset({(f"p_1_1_{c}", 0), (f"r_{c}", 0)}))
        exp.add(frozenset({(f"p_{c}_{c}_{n}", 0), (f"r_{c}", 1)}))
    for a in S_R | S_free:
        for b in S_R | S_free:
            for c in S_free:
                if a == c or b == c:
                    continue
                lits = {(f"p_{a}_{b}_{c}", 0), (f"r_{c}", 0)}
                if a in S_free:
                    lits.add((f"r_{a}", 1))
                if b in S_free:
                    lits.add((f"r_{b}", 1))
                exp.add(frozenset(lits))
    assert F_prime == exp, (F_prime ^ exp)
    print(f"  [OK] Lemma 5.1 exact clause equality ({len(F_prime)} clauses, d=3, n=5)")


def main() -> None:
    print("Running check-1 independent verifier for BEGJ00 (TR98-035 / SICOMP 2000 §4)...")
    test_lemma42_peb_depth()
    test_lemma43_contours()
    test_rational_inequalities()
    test_lemma51_restriction_exact()
    print("PASS")


if __name__ == "__main__":
    main()
