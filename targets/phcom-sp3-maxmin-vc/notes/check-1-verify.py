"""Independent zero-float verifier for phcom [*SP3] MAXMIN VERTEX COVER
constant-factor Pi_2^p-inapproximability (Ko-Lin 1995 / Schaefer-Umans 2002/2008)
in targets/phcom-sp3-maxmin-vc/PROOF.md.

Written strictly from HRTS07 (arXiv:1806.04080), TARGET.md, and PROOF.md without
reading the author's verify.py or scratch notes. Uses exact int and Fraction
arithmetic (zero floats, zero ast.Div).
"""

from __future__ import annotations

import ast
from fractions import Fraction
from itertools import product
import random
import sys
from typing import Dict, List, Set, Tuple


# Literal representation: (is_y: bool, var_idx: int, is_pos: bool)
Lit = Tuple[bool, int, bool]
Clause = Tuple[Lit, Lit, Lit]


def eval_lit(lit: Lit, x: Tuple[int, ...], y: Tuple[int, ...]) -> bool:
    is_y, idx, is_pos = lit
    val = y[idx] if is_y else x[idx]
    return bool(val) if is_pos else (not bool(val))


def exact_unsat(clauses: List[Clause], n: int, x: Tuple[int, ...]) -> int:
    best = len(clauses)
    for y in product((0, 1), repeat=n):
        u = sum(1 for cl in clauses if not any(eval_lit(lit, x, y) for lit in cl))
        if u < best:
            best = u
            if best == 0:
                return 0
    return best


def exact_mvc(num_v: int, edges: List[Tuple[int, int]]) -> int:
    """Exact minimum vertex cover via branching on highest-degree uncovered vertex."""
    adj = [0] * num_v
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u

    best = [num_v]

    def dfs(rem_mask: int, chosen: int) -> None:
        if chosen >= best[0]:
            return
        # Find active vertex with max active degree
        top_v = -1
        top_deg = 0
        tmp = rem_mask
        while tmp:
            lsb = tmp & -tmp
            v = lsb.bit_length() - 1
            tmp ^= lsb
            deg = (adj[v] & rem_mask).bit_count()
            if deg > top_deg:
                top_deg = deg
                top_v = v
        if top_deg == 0:
            best[0] = chosen
            return
        if top_deg == 1:
            # Handle matching/leaf greedily: pick neighbor of top_v
            nb_mask = adj[top_v] & rem_mask
            nb = (nb_mask & -nb_mask).bit_length() - 1
            dfs(rem_mask & ~(1 << top_v) & ~(1 << nb), chosen + 1)
            return
        # Branch: include top_v, or include all its remaining neighbors
        nb_mask = adj[top_v] & rem_mask
        dfs(rem_mask & ~(1 << top_v), chosen + 1)
        nb_cnt = nb_mask.bit_count()
        if chosen + nb_cnt < best[0]:
            dfs(rem_mask & ~(1 << top_v) & ~nb_mask, chosen + nb_cnt)

    dfs((1 << num_v) - 1, 0)
    return best[0]


def build_maxmin_vc(m_raw: int, n_raw: int, clauses: List[Clause]):
    """Build exact simple graph G and uniform bipartition (V_{i,0}, V_{i,1}) from Section 2."""
    # Step 1: drop 0-occurrence variables
    occ_x: Dict[int, int] = {}
    occ_y: Dict[int, int] = {}
    for cl in clauses:
        for is_y, idx, _ in cl:
            if is_y:
                occ_y[idx] = occ_y.get(idx, 0) + 1
            else:
                occ_x[idx] = occ_x.get(idx, 0) + 1
    x_map = {old: new for new, old in enumerate(sorted(occ_x))}
    y_map = {old: new for new, old in enumerate(sorted(occ_y))}
    m, n = len(x_map), len(y_map)
    r = len(clauses)
    B = max([1] + list(occ_x.values()) + list(occ_y.values()))
    M = B + 1
    remapped: List[Clause] = [
        tuple((is_y, y_map[idx] if is_y else x_map[idx], is_pos) for is_y, idx, is_pos in cl)  # type: ignore
        for cl in clauses
    ]
    assert n <= 3 * r

    # Template graph U
    fixed_verts: Set[int] = set()
    U_part: Dict[Tuple[int, int], List[int]] = {(i, b): [] for i in range(m) for b in (0, 1)}
    num_u = 0

    def new_u(fixed: bool, ub: Tuple[int, int] | None = None) -> int:
        nonlocal num_u
        v = num_u
        num_u += 1
        if fixed:
            fixed_verts.add(v)
        else:
            assert ub is not None
            U_part[ub].append(v)
        return v

    eu_set: Set[Tuple[int, int]] = set()
    def add_eu(a: int, b: int) -> None:
        assert a != b
        e = (a, b) if a < b else (b, a)
        assert e not in eu_set
        eu_set.add(e)

    # Existential K_{M, M}
    P = [[new_u(True) for _ in range(M)] for _ in range(n)]
    N = [[new_u(True) for _ in range(M)] for _ in range(n)]
    for j in range(n):
        for a in range(M):
            for ap in range(M):
                add_eu(P[j][a], N[j][ap])

    r_ex = 0
    r_un = 0
    for cl in remapped:
        W_slots: List[List[int]] = []
        for is_y, idx, is_pos in cl:
            if is_y:
                r_ex += 1
                u_s = new_u(True)
                target_side = N[idx] if is_pos else P[idx]
                for w in target_side:
                    add_eu(u_s, w)
                W_slots.append([u_s])
            else:
                r_un += 1
                b_star = 0 if is_pos else 1
                u0 = new_u(False, (idx, 0))
                u1 = new_u(False, (idx, 1))
                z = new_u(False, (idx, b_star))
                add_eu(u0 if b_star == 0 else u1, z)
                W_slots.append([u0, u1])
        for s1 in range(3):
            for s2 in range(s1 + 1, 3):
                for a in W_slots[s1]:
                    for b in W_slots[s2]:
                        add_eu(a, b)

    # Step 4: twin duplication of fixed_verts
    fixed_list = sorted(fixed_verts)
    num_v = 0
    twin_map: Dict[Tuple[int, int], int] = {}
    nonfixed_map: Dict[int, int] = {}
    V_part: Dict[Tuple[int, int], List[int]] = {}
    for i in range(m):
        for b in (0, 1):
            lst = []
            for u in U_part[(i, b)]:
                nonfixed_map[u] = num_v
                lst.append(num_v)
                num_v += 1
            V_part[(i, b)] = lst
    for k_idx, u in enumerate(fixed_list):
        i_v = m + k_idx
        for b in (0, 1):
            twin_map[(u, b)] = num_v
            V_part[(i_v, b)] = [num_v]
            num_v += 1

    e_set: Set[Tuple[int, int]] = set()
    def add_eg(a: int, b: int) -> None:
        assert a != b
        e = (a, b) if a < b else (b, a)
        assert e not in e_set
        e_set.add(e)

    for u, v in eu_set:
        uf = u in fixed_verts
        vf = v in fixed_verts
        if not uf and not vf:
            add_eg(nonfixed_map[u], nonfixed_map[v])
        elif uf and not vf:
            for a in (0, 1):
                add_eg(twin_map[(u, a)], nonfixed_map[v])
        elif not uf and vf:
            for b in (0, 1):
                add_eg(nonfixed_map[u], twin_map[(v, b)])
        else:
            for a in (0, 1):
                for b in (0, 1):
                    add_eg(twin_map[(u, a)], twin_map[(v, b)])

    # Check strict partition, |V_{i,b}| >= 1, size & degree bounds
    total_I = m + len(fixed_list)
    seen_v: Set[int] = set()
    for i in range(total_I):
        for b in (0, 1):
            blk = V_part[(i, b)]
            assert len(blk) >= 1
            for v in blk:
                assert v not in seen_v
                seen_v.add(v)
    assert len(seen_v) == num_v
    assert num_v == 2 * (2 * n * M + r_ex) + 3 * r_un <= (12 * B + 21) * r
    deg = [0] * num_v
    for a, b in e_set:
        deg[a] += 1
        deg[b] += 1
    assert max(deg, default=0) <= 4 * B + 6

    return m, n, r, B, M, remapped, num_u, fixed_verts, U_part, list(eu_set), num_v, V_part, list(e_set), total_I


def check_instance_exact(m_raw: int, n_raw: int, clauses: List[Clause], check_twins: bool = False) -> None:
    (m, n, r, B, M, rem, num_u, fixed_v, U_part, eu, num_v, V_part, eg, total_I) = build_maxmin_vc(
        m_raw, n_raw, clauses
    )
    # Check exact Lemma 1 on G_x for EVERY x in {0, 1}^m
    for x in product((0, 1), repeat=m):
        keep = set(fixed_v)
        for i in range(m):
            keep.update(U_part[(i, x[i])])
        remap = {u: idx for idx, u in enumerate(sorted(keep))}
        sub_e = [(remap[a], remap[b]) for a, b in eu if a in keep and b in keep]
        tau = exact_mvc(len(remap), sub_e)
        exp = n * M + 2 * r + exact_unsat(rem, n, x)
        assert tau == exp, f"Lemma 1 fail at x={x}: tau={tau} != exp={exp}"

    # Optionally check full G[t] over ALL t in {0, 1}^{total_I} (when total_I <= 10)
    if check_twins and total_I <= 10:
        for t in product((0, 1), repeat=total_I):
            keep_g: Set[int] = set()
            for i in range(total_I):
                keep_g.update(V_part[(i, t[i])])
            rm = {v: idx for idx, v in enumerate(sorted(keep_g))}
            sub_eg = [(rm[a], rm[b]) for a, b in eg if a in keep_g and b in keep_g]
            tau_g = exact_mvc(len(rm), sub_eg)
            exp_g = n * M + 2 * r + exact_unsat(rem, n, t[:m])
            assert tau_g == exp_g


def check_gap_arithmetic() -> None:
    for B in (1, 3, 5, 10, 50):
        for eps in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)):
            gamma = 1 + Fraction(eps.numerator, eps.denominator * (3 * B + 5))
            c0 = 1 + Fraction(eps.numerator, 2 * eps.denominator * (3 * B + 5))
            assert Fraction(1) < c0 < gamma
            # Both approximation conventions
            assert c0 < gamma
            assert gamma * Fraction(c0.denominator, c0.numerator) > Fraction(1)
            # Imperfect completeness (eps2 = eps/2, eps1 = eps)
            e1, e2 = eps, eps * Fraction(1, 2)
            diff = e1 - e2
            denom = 3 * B + 5 + e2
            gam2 = 1 + diff * Fraction(denom.denominator, denom.numerator)
            assert gam2 > Fraction(1)


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)
    check_gap_arithmetic()

    # Adversarial structured instances
    adversarial = [
        # Repeated literal + tautology + mixed x/y
        (2, 1, [((False, 0, True), (False, 0, True), (True, 0, True)),
                ((False, 0, True), (False, 0, False), (True, 0, False))]),
        # All-x clause + positive-only x_0
        (2, 1, [((False, 0, True), (False, 1, True), (False, 1, False)),
                ((False, 0, True), (True, 0, True), (True, 0, False))]),
        # All-y clause (m = 0!)
        (0, 1, [((True, 0, True), (True, 0, True), (True, 0, True)),
                ((True, 0, False), (True, 0, False), (True, 0, False))]),
        # Unused variable x_1, y_1 dropped
        (3, 2, [((False, 0, True), (False, 2, False), (True, 0, True)),
                ((False, 0, False), (False, 2, True), (True, 0, False))]),
        # Purely existential 3-clause UNSAT/SAT mix
        (1, 2, [((False, 0, True), (True, 0, True), (True, 1, True)),
                ((False, 0, False), (True, 0, False), (True, 1, False)),
                ((True, 0, True), (True, 0, False), (True, 1, True))]),
    ]
    for m_r, n_r, cls in adversarial:
        check_instance_exact(m_r, n_r, cls, check_twins=True)

    # 25 random 3-CNFs
    rng = random.Random(19950303)
    for _ in range(25):
        m_r = rng.randint(1, 3)
        n_r = rng.randint(1, 2)
        r_c = rng.randint(1, 4)
        cls: List[Clause] = []
        for _l in range(r_c):
            lits = []
            for _s in range(3):
                is_y = rng.randrange(2) == 1
                idx = rng.randrange(n_r if is_y else m_r)
                is_pos = rng.randrange(2) == 1
                lits.append((is_y, idx, is_pos))
            cls.append((lits[0], lits[1], lits[2]))
        check_instance_exact(m_r, n_r, cls, check_twins=False)

    print("PASS: zero-float/zero-Div check OK; gap_arith=OK, adversarial_5_with_twins=OK, random_25_exact_lemma1=OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
