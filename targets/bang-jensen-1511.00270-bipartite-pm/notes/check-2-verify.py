#!/usr/bin/env python3
"""Independent zero-float exact verifier for bang-jensen-1511.00270-bipartite-pm.

Written from scratch directly from arXiv:1511.00270v1 (problemcollection.tex)
and PROOF.md without reading the author's verify.py.

Pure Python stdlib (zero floating point).
Run with:
    .venv/bin/python -B -W error -u targets/bang-jensen-1511.00270-bipartite-pm/notes/check-2-verify.py
"""

from collections import deque
from itertools import product
import random
import sys


def build_graph(n_vars: int, clauses: list[list[tuple[int, bool]]]):
    """Build B_Phi = (U, V, E1, E2) verbatim from PROOF.md L27-55."""
    # Count positive & negative occurrences per variable
    pos_cnt = [0] * n_vars
    neg_cnt = [0] * n_vars
    occ_idx: list[list[int]] = []
    for cl in clauses:
        row = []
        for var, is_pos in cl:
            if is_pos:
                row.append(pos_cnt[var])
                pos_cnt[var] += 1
            else:
                row.append(neg_cnt[var])
                neg_cnt[var] += 1
        occ_idx.append(row)

    u_set: set[tuple] = set()
    v_set: set[tuple] = set()
    e1: set[tuple[tuple, tuple]] = set()
    e2: set[tuple[tuple, tuple]] = set()

    def add_e(es: set, u: tuple, v: tuple) -> None:
        assert u in u_set and v in v_set
        assert (u, v) not in e1 and (u, v) not in e2
        es.add((u, v))

    # Variable gadgets
    m_plus: dict[int, set] = {}
    m_minus: dict[int, set] = {}
    ports: dict[tuple[int, int], tuple[tuple, tuple]] = {}
    for x in range(n_vars):
        ax, bx = pos_cnt[x], neg_cnt[x]
        kx = max(ax, bx, 2)
        for i in range(kx):
            u_set.add(("u", x, i))
            v_set.add(("v", x, i))
        mp: set = set()
        mm: set = set()
        # Even edges e^+_{x,i} = u_{x,i} v_{x,i}
        for i in range(kx):
            ux = ("u", x, i)
            vx = ("v", x, i)
            if i < ax:
                yp = ("yp", x, i)
                zp = ("zp", x, i)
                v_set.add(yp)
                u_set.add(zp)
                add_e(e1, ux, yp)
                add_e(e1, zp, yp)
                add_e(e1, zp, vx)
                mp.add((ux, yp))
                mp.add((zp, vx))
                mm.add((zp, yp))
            else:
                add_e(e1, ux, vx)
                mp.add((ux, vx))
        # Odd edges e^-_{x,i} = v_{x,i} u_{x,(i+1)%kx}
        for i in range(kx):
            vx = ("v", x, i)
            uxn = ("u", x, (i + 1) % kx)
            if i < bx:
                zn = ("zn", x, i)
                yn = ("yn", x, i)
                u_set.add(zn)
                v_set.add(yn)
                add_e(e1, zn, vx)
                add_e(e1, zn, yn)
                add_e(e1, uxn, yn)
                mm.add((zn, vx))
                mm.add((uxn, yn))
                mp.add((zn, yn))
            else:
                add_e(e1, uxn, vx)
                mm.add((uxn, vx))
        m_plus[x] = mp
        m_minus[x] = mm

    # Clause gadgets
    for j, cl in enumerate(clauses):
        cu = ("cU", j)
        cv = ("cV", j)
        u_set.add(cu)
        v_set.add(cv)
        add_e(e1, cu, cv)
        for r, (var, is_pos) in enumerate(cl):
            idx = occ_idx[j][r]
            if is_pos:
                y_v = ("yp", var, idx)
                z_u = ("zp", var, idx)
            else:
                y_v = ("yn", var, idx)
                z_u = ("zn", var, idx)
            ports[(j, r)] = (y_v, z_u)
            add_e(e2, cu, y_v)
            add_e(e2, z_u, cv)

    # Verify balance, simplicity, degrees, B[E1] structure
    assert len(u_set) == len(v_set) == sum(max(pos_cnt[x], neg_cnt[x], 2) + pos_cnt[x] + neg_cnt[x] for x in range(n_vars)) + len(clauses)
    assert not (e1 & e2)
    e_all = e1 | e2
    for es, cap in [(e_all, 4), (e1, 2), (e2, 3)]:
        deg = {}
        for u, v in es:
            deg[u] = deg.get(u, 0) + 1
            deg[v] = deg.get(v, 0) + 1
        assert max(deg.values(), default=0) <= cap

    # Verify B[E1] is disjoint union of even cycles of length 2*kx + 2*(ax+bx) and K2's
    adj1 = {w: [] for w in u_set | v_set}
    for u, v in e1:
        adj1[u].append(v)
        adj1[v].append(u)
    seen = set()
    cyc_lens = []
    k2_cnt = 0
    for st in adj1:
        if st in seen:
            continue
        comp = []
        dq = deque([st])
        seen.add(st)
        while dq:
            w = dq.popleft()
            comp.append(w)
            for nb in adj1[w]:
                if nb not in seen:
                    seen.add(nb)
                    dq.append(nb)
        if len(comp) == 2:
            assert all(len(adj1[w]) == 1 for w in comp)
            k2_cnt += 1
        else:
            assert len(comp) >= 4 and len(comp) % 2 == 0
            assert all(len(adj1[w]) == 2 for w in comp)
            cyc_lens.append(len(comp))
    assert k2_cnt == len(clauses)
    assert sorted(cyc_lens) == sorted(2 * max(pos_cnt[x], neg_cnt[x], 2) + 2 * (pos_cnt[x] + neg_cnt[x]) for x in range(n_vars))
    return u_set, v_set, e1, e2, m_plus, m_minus, ports


def has_perfect_matching(u_set: set, v_set: set, edges: set) -> bool:
    """Exact Hopcroft-Karp / augmenting-path bipartite PM check."""
    adj = {u: [] for u in u_set}
    for u, v in edges:
        adj[u].append(v)
    match_u = {}
    match_v = {}

    def bfs() -> bool:
        dist = {}
        dq = deque()
        for u in u_set:
            if u not in match_u:
                dist[u] = 0
                dq.append(u)
        found = False
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in match_v:
                    found = True
                else:
                    u2 = match_v[v]
                    if u2 not in dist:
                        dist[u2] = dist[u] + 1
                        dq.append(u2)
        return found

    # Standard DFS using BFS layering
    while True:
        dist = {}
        dq = deque()
        for u in u_set:
            if u not in match_u:
                dist[u] = 0
                dq.append(u)
        found = False
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in match_v:
                    found = True
                else:
                    u2 = match_v[v]
                    if u2 not in dist:
                        dist[u2] = dist[u] + 1
                        dq.append(u2)
        if not found:
            break

        def dfs(u) -> bool:
            for v in adj[u]:
                if v not in match_v:
                    match_u[u] = v
                    match_v[v] = u
                    return True
                u2 = match_v[v]
                if dist.get(u2, -1) == dist[u] + 1 and dfs(u2):
                    match_u[u] = v
                    match_v[v] = u
                    return True
            dist[u] = -1
            return False

        for u in u_set:
            if u not in match_u:
                dfs(u)
    return len(match_u) == len(u_set)


def check_formula(n_vars: int, clauses: list[list[tuple[int, bool]]]) -> bool:
    u_set, v_set, e1, e2, m_plus, m_minus, ports = build_graph(n_vars, clauses)
    e_all = e1 | e2
    # Check exact 3-SAT satisfiability
    sat_assign = None
    for asgn in product((False, True), repeat=n_vars):
        if all(any((asgn[v] if p else not asgn[v]) for v, p in cl) for cl in clauses):
            sat_assign = asgn
            break

    # Check exact CR-2PM by enumerating ALL 2^{n_vars} perfect matchings of B[E1]
    cr_yes = False
    clause_e1 = {("cU", j): ("cV", j) for j in range(len(clauses))}
    for asgn in product((False, True), repeat=n_vars):
        m1 = set()
        for x in range(n_vars):
            m1 |= (m_plus[x] if asgn[x] else m_minus[x])
        for cu, cv in clause_e1.items():
            m1.add((cu, cv))
        assert len(m1) == len(u_set)
        if has_perfect_matching(u_set, v_set, e_all - m1):
            cr_yes = True
            break

    assert cr_yes == (sat_assign is not None), f"Mismatch on n={n_vars}, clauses={clauses}"

    # If SAT, explicitly construct (M1, M2) from PROOF.md L68-76 and validate independently!
    if sat_assign is not None:
        m1 = set()
        m_comp = set()
        for x in range(n_vars):
            if sat_assign[x]:
                m1 |= m_plus[x]
                m_comp |= m_minus[x]
            else:
                m1 |= m_minus[x]
                m_comp |= m_plus[x]
        for j in range(len(clauses)):
            m1.add((("cU", j), ("cV", j)))
        m2 = set(m_comp)
        for j, cl in enumerate(clauses):
            rj = next(r for r, (v, p) in enumerate(cl) if (sat_assign[v] if p else not sat_assign[v]))
            y_st, z_st = ports[(j, rj)]
            assert (z_st, y_st) in m2
            m2.remove((z_st, y_st))
            m2.add((("cU", j), y_st))
            m2.add((z_st, ("cV", j)))
        # Validate (M1, M2) directly
        assert m1 <= e1 and m2 <= e_all and not (m1 & m2)
        for mm in (m1, m2):
            used_u = {u for u, _ in mm}
            used_v = {v for _, v in mm}
            assert len(mm) == len(u_set) and used_u == u_set and used_v == v_set
    return cr_yes


def main() -> int:
    rng = random.Random(20261212)
    crafted = [
        # 1-var SAT & UNSAT (with duplicate literals in a clause!)
        (1, [[(0, True), (0, True), (0, True)]]),
        (1, [[(0, True), (0, True), (0, True)], [(0, False), (0, False), (0, False)]]),
        # 2-var duplicate-variable clause SAT & all-4 UNSAT
        (2, [[(0, True), (0, False), (1, True)], [(0, False), (1, False), (1, False)]]),
        (2, [[(0, True), (1, True), (1, True)], [(0, True), (1, False), (1, False)],
             [(0, False), (1, True), (1, True)], [(0, False), (1, False), (1, False)]]),
        # 3-var all 8 clauses UNSAT & 7 clauses SAT
        (3, [[(0, a), (1, b), (2, c)] for a, b, c in product((False, True), repeat=3)]),
        (3, [[(0, a), (1, b), (2, c)] for a, b, c in product((False, True), repeat=3) if (a, b, c) != (True, True, True)]),
        # Unused variable (tests kx=max(0,0,2)=2)
        (2, [[(0, True), (0, True), (0, True)]]),
    ]
    sat_c, unsat_c = 0, 0
    for nv, cls in crafted:
        if check_formula(nv, cls):
            sat_c += 1
        else:
            unsat_c += 1
    # 25 random 3-SAT instances (n=3..4, m=3..10)
    for _ in range(25):
        nv = rng.choice((3, 4))
        m = rng.randint(3, 10)
        cls = [[(rng.randrange(nv), rng.choice((False, True))) for _ in range(3)] for _ in range(m)]
        if check_formula(nv, cls):
            sat_c += 1
        else:
            unsat_c += 1

    print(
        f"CHECK PASS: 3-SAT -> CR-2PM verified on {sat_c + unsat_c} instances "
        f"(sat={sat_c}, unsat={unsat_c}; simple, balanced, d<=4, d1<=2, d2<=3, "
        f"constructive witnesses & exact M1 enumeration)"
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
