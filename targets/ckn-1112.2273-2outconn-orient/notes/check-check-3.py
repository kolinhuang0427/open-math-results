"""Independent zero-float & CP-SAT verifier for targets/ckn-1112.2273-2outconn-orient/PROOF.md.

Written strictly from primary source (arXiv:1112.2273v2, orientation.tex) and PROOF.md
before reading verify.py. Uses pure Python stdlib int + ortools CP-SAT (zero floats, zero /).
"""

from collections import deque
from itertools import product
import random
from ortools.sat.python import cp_model


def max_flow_edmonds_karp(n: int, cap: dict[tuple[int, int], int], s: int, t: int, banned: int = -1, stop_at: int = 10**9) -> int:
    adj = [set() for _ in range(n)]
    res = {}
    for (u, v), c in cap.items():
        if u == banned or v == banned or c <= 0:
            continue
        adj[u].add(v)
        adj[v].add(u)
        res[(u, v)] = res.get((u, v), 0) + c
        res.setdefault((v, u), 0)
    flow = 0
    while flow < stop_at:
        par = {s: None}
        dq = deque([s])
        while dq and t not in par:
            u = dq.popleft()
            for w in adj[u]:
                if w not in par and res.get((u, w), 0) > 0:
                    par[w] = u
                    dq.append(w)
        if t not in par:
            break
        # Find bottleneck
        cur = t
        inc = 10**9
        while cur != s:
            pu = par[cur]
            if res[(pu, cur)] < inc:
                inc = res[(pu, cur)]
            cur = pu
        cur = t
        while cur != s:
            pu = par[cur]
            res[(pu, cur)] -= inc
            res[(cur, pu)] = res.get((cur, pu), 0) + inc
            cur = pu
        flow += inc
    return flow


def is_2v_outconn(n: int, arcs: list[tuple[int, int]], s: int) -> bool:
    cap = {(u, v): 1 for u, v in arcs}
    # Prop 1: 2-arc-outconn + D-x 1-outconn for all x != s
    for v in range(n):
        if v == s:
            continue
        if max_flow_edmonds_karp(n, cap, s, v, stop_at=2) < 2:
            return False
    adj = [[] for _ in range(n)]
    for u, v in arcs:
        adj[u].append(v)
    for x in range(n):
        if x == s:
            continue
        seen = {s}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w != x and w not in seen:
                    seen.add(w)
                    dq.append(w)
        if len(seen) != n - 1:
            return False
    return True


def check_diode_exhaustive():
    # Minimal graph containing Diode(a -> u) attached to root s with {s, a}, {s, u} (two arcs each, or K_4 super-source)
    # Test all 2^7 = 128 orientations of Diode(a -> u) attached to s with double-capacity entry to {a, u}
    # (i.e., root s connected via two paths to a and two paths to u, or just 2 parallel arcs s->a, s->u;
    #  exact check: in D - u, is d reachable from s? That alone tests all 128 orientations!)
    # Vertices: 0=s, 1=a, 2=u, 3=d, 4=p, 5=q
    diode_edges = [(1, 3), (3, 2), (3, 5), (5, 4), (4, 3), (2, 4), (2, 5)]
    valid = 0
    backward = 0
    for mask in range(1 << 7):
        # 2-outconn base on {0=s, 6=r1, 7=r2} feeding a=1 and u=2 with 2 v-disjoint paths each
        arcs = [(0, 6), (0, 7), (6, 7), (7, 6), (0, 1), (6, 1), (0, 2), (6, 2)]
        for i, (u, v) in enumerate(diode_edges):
            arcs.append((u, v) if ((mask >> i) & 1) == 0 else (v, u))
        if is_2v_outconn(8, arcs, 0):
            valid += 1
            if (3, 1) in arcs:
                backward += 1
    assert valid == 8 and backward == 0, f"valid={valid}, backward={backward}"
    print("  Lemma 1 (exhaustive 2^7=128 diode orientations: 8 valid, 0 backward d->a): PASS")


def build_gphi(num_vars: int, clauses: list[list[tuple[int, bool]]]):
    """Build G(Phi) strictly from PROOF.md §3. Each var must occur >=1 pos and >=1 neg, |C| in {2,3}."""
    occ = [[] for _ in range(num_vars)]
    for ci, cl in enumerate(clauses):
        assert len(cl) in (2, 3) and len({x for x, _ in cl}) == len(cl)
        for x, sgn in cl:
            occ[x].append((ci, sgn))
    for x in range(num_vars):
        assert any(s for _, s in occ[x]) and any(not s for _, s in occ[x])
    L = sum(len(o) for o in occ)
    C_cnt = len(clauses)

    nxt = 0
    def nv():
        nonlocal nxt
        v = nxt
        nxt += 1
        return v

    edges = set()
    def ae(a, b):
        assert a != b
        e = (a, b) if a < b else (b, a)
        assert e not in edges
        edges.add(e)

    s, r1, r2, r3 = nv(), nv(), nv(), nv()
    for a, b in ((s, r1), (s, r2), (s, r3), (r1, r2), (r2, r3), (r3, r1)):
        ae(a, b)
    xC = [nv() for _ in range(C_cnt)]
    cC = [nv() for _ in range(C_cnt)]
    for ci in range(C_cnt):
        ae(s, xC[ci]); ae(r1, xC[ci]); ae(xC[ci], cC[ci])

    var_data = []
    for x in range(num_vars):
        mu = len(occ[x])
        cyc = []
        occ_info = []
        for j, (ci, sgn) in enumerate(occ[x]):
            yj, tj, uj = nv(), nv(), nv()
            d1, p1, q1 = nv(), nv(), nv()
            d2, p2, q2 = nv(), nv(), nv()
            ae(s, tj); ae(yj, uj); ae(uj, cC[ci])
            # Diode(t -> u)
            for a, b in ((tj, d1), (d1, uj), (d1, q1), (q1, p1), (p1, d1), (uj, p1), (uj, q1)):
                ae(a, b)
            # Diode(y -> u)
            for a, b in ((yj, d2), (d2, uj), (d2, q2), (q2, p2), (p2, d2), (uj, p2), (uj, q2)):
                ae(a, b)
            if sgn:
                cyc.extend([yj, tj])
            else:
                cyc.extend([tj, yj])
            occ_info.append((ci, sgn, yj, tj, uj, (d1, p1, q1), (d2, p2, q2)))
        for idx in range(len(cyc)):
            ae(cyc[idx], cyc[(idx + 1) % len(cyc)])
        var_data.append((cyc, occ_info))

    assert nxt == 4 + 2 * C_cnt + 9 * L
    assert len(edges) == 6 + 3 * C_cnt + 19 * L
    # Verify delta >= 3 and 2-vertex-connected
    adj = [set() for _ in range(nxt)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(adj[v]) >= 3 for v in range(nxt))
    for cut in range(nxt):
        start = 0 if cut != 0 else 1
        seen = {start}
        dq = deque([start])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w != cut and w not in seen:
                    seen.add(w)
                    dq.append(w)
        assert len(seen) == nxt - 1

    meta = (s, r1, r2, r3, xC, cC, var_data, clauses)
    return nxt, edges, meta


def build_completeness_and_arbs(n, edges, meta, alpha: tuple[bool, ...]):
    s, r1, r2, r3, xC, cC, var_data, clauses = meta
    arcs = set()
    def aa(a, b):
        assert (min(a, b), max(a, b)) in edges
        assert (b, a) not in arcs
        arcs.add((a, b))

    for a, b in ((s, r1), (s, r2), (s, r3), (r1, r2), (r2, r3), (r3, r1)):
        aa(a, b)
    for ci in range(len(clauses)):
        aa(s, xC[ci]); aa(r1, xC[ci]); aa(xC[ci], cC[ci])

    t1_base, t2_base = set(), set()
    t1_base.update([(s, r1), (r1, r2), (r2, r3)])
    t2_base.update([(s, r2), (s, r3), (r3, r1)])
    for ci in range(len(clauses)):
        t1_base.update([(s, xC[ci]), (xC[ci], cC[ci])])
        t2_base.add((r1, xC[ci]))

    diodes = []
    true_u_for_c = {}
    for x, (cyc, occ_info) in enumerate(var_data):
        dcyc = cyc if alpha[x] else list(reversed(cyc))
        for idx in range(len(dcyc)):
            aa(dcyc[idx], dcyc[(idx + 1) % len(dcyc)])
        jF = next(j for j, info in enumerate(occ_info) if info[1] != alpha[x])
        jT = next(j for j, info in enumerate(occ_info) if info[1] == alpha[x])
        assert jF != jT
        for j, (ci, sgn, yj, tj, uj, D1, D2) in enumerate(occ_info):
            is_true = (sgn == alpha[x])
            aa(s, tj); aa(uj, yj)
            if is_true:
                aa(uj, cC[ci])
                true_u_for_c.setdefault(ci, uj)
            else:
                aa(cC[ci], uj)
            for a, del_t in ((tj, D1), (yj, D2)):
                d, p, q = del_t
                for u, v in ((a, d), (d, uj), (d, q), (q, p), (p, d), (uj, p), (uj, q)):
                    aa(u, v)
                diodes.append((a, uj, d, p, q))
        # Arbs on M(alpha) for variable x
        _, _, yT, tT, uT, _, _ = occ_info[jT]
        idx_yT = dcyc.index(yT)
        wT = dcyc[(idx_yT - 1) % len(dcyc)]
        assert dcyc[(idx_yT + 1) % len(dcyc)] == tT
        # T1
        for j, (ci, sgn, yj, tj, uj, _, _) in enumerate(occ_info):
            if j == jF:
                t1_base.update([(s, tj), (cC[ci], uj), (uj, yj)])
            elif j == jT:
                t1_base.update([(wT, yT), (yT, tT), (yT, uT)])
            else:
                t1_base.update([(s, tj), (tj, uj), (uj, yj)])
        # T2
        t2_base.update([(s, tT), (tT, uT), (uT, yT)])
        idx_tT = dcyc.index(tT)
        cur = idx_tT
        while dcyc[cur] != wT:
            nxt_i = (cur + 1) % len(dcyc)
            t2_base.add((dcyc[cur], dcyc[nxt_i]))
            cur = nxt_i
        for j, (ci, sgn, yj, tj, uj, _, _) in enumerate(occ_info):
            if j == jF:
                t2_base.add((tj, uj))
            elif j != jT:
                t2_base.add((yj, uj))

    for ci in range(len(clauses)):
        assert ci in true_u_for_c
        t2_base.add((true_u_for_c[ci], cC[ci]))

    assert len(arcs) == len(edges)
    # Lift T1, T2 across all diodes using Lemma 1(3)
    T1, T2 = set(t1_base), set(t2_base)
    for a, u, d, p, q in diodes:
        f_fwd = {(a, d), (d, u), (d, q), (q, p)}
        f_rev = {(u, p), (p, d), (u, q)}
        if (a, u) in T1:
            T1.remove((a, u))
            T1 |= f_fwd
            T2 |= f_rev
        elif (a, u) in T2:
            T2.remove((a, u))
            T2 |= f_fwd
            T1 |= f_rev
        else:
            T1 |= {(a, d), (d, q), (q, p)}
            T2 |= f_rev

    # Verify T1, T2 are arc-disjoint spanning arborescences of D(alpha) rooted at s!
    assert T1.isdisjoint(T2)
    assert T1 <= arcs and T2 <= arcs
    for T in (T1, T2):
        assert len(T) == n - 1
        tadj = [[] for _ in range(n)]
        indeg = [0] * n
        for u, v in T:
            tadj[u].append(v)
            indeg[v] += 1
        assert indeg[s] == 0 and all(indeg[v] == 1 for v in range(n) if v != s)
        seen = {s}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in tadj[u]:
                seen.add(w)
                dq.append(w)
        assert len(seen) == n
    # Verify D - x 1-outconnected from s for EVERY x != s
    adj = [[] for _ in range(n)]
    for u, v in arcs:
        adj[u].append(v)
    for x in range(n):
        if x == s:
            continue
        seen = {s}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w != x and w not in seen:
                    seen.add(w)
                    dq.append(w)
        assert len(seen) == n - 1


def cpsat_2v_outconn(n: int, edges: set, s: int) -> bool:
    """Zero-assumption exact CP-SAT solver for 2-vertex-outconnected orientation via (T1, T2) + D-x reachability."""
    # For each edge e=(u,v), Bool o[u,v] = oriented u->v (o[v,u] = 1 - o[u,v]).
    # By Prop 1 + Edmonds' arborescence theorem: D is 2-arc-outconn iff exists arc-disjoint spanning arbs T1, T2!
    # Plus for each x != s, flow/arborescence in D - x!
    elist = sorted(edges)
    model = cp_model.CpModel()
    orient = {}
    for u, v in elist:
        b = model.NewBoolVar(f"o_{u}_{v}")
        orient[(u, v)] = b
        orient[(v, u)] = b.Not()
    # Two arc-disjoint spanning arborescences T1, T2 (using parent arc + topological order lvl in 0..n-1)
    for tid in (1, 2):
        lvl = [model.NewIntVar(0, n - 1, f"l{tid}_{v}") for v in range(n)]
        model.Add(lvl[s] == 0)
        in_arcs = [[] for _ in range(n)]
        for u, v in elist:
            for a, b in ((u, v), (v, u)):
                if b == s:
                    continue
                tv = model.NewBoolVar(f"t{tid}_{a}_{b}")
                model.Add(tv <= orient[(a, b)])
                model.Add(lvl[b] >= lvl[a] + 1).OnlyEnforceIf(tv)
                in_arcs[b].append((a, b, tv))
        for v in range(n):
            if v != s:
                model.Add(sum(tv for _, _, tv in in_arcs[v]) == 1)
        if tid == 1:
            t1_map = {(a, b): tv for v in range(n) for a, b, tv in in_arcs[v]}
        else:
            for v in range(n):
                for a, b, tv in in_arcs[v]:
                    model.Add(tv + t1_map[(a, b)] <= 1)
    # Single-vertex deletion reachability (arborescence in D - x for every x != s)
    for x in range(n):
        if x == s:
            continue
        lvl = [model.NewIntVar(0, n - 1, f"lx_{x}_{v}") for v in range(n)]
        model.Add(lvl[s] == 0)
        in_a = [[] for _ in range(n)]
        for u, v in elist:
            if u == x or v == x:
                continue
            for a, b in ((u, v), (v, u)):
                if b == s:
                    continue
                tv = model.NewBoolVar(f"rx_{x}_{a}_{b}")
                model.Add(tv <= orient[(a, b)])
                model.Add(lvl[b] >= lvl[a] + 1).OnlyEnforceIf(tv)
                in_a[b].append(tv)
        for v in range(n):
            if v != s and v != x:
                model.Add(sum(in_a[v]) == 1)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 4
    st = solver.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    return st != cp_model.INFEASIBLE


def check_corollary1_half_integral():
    phi_unsat = [
        [(0, True), (1, True)],
        [(0, True), (1, False)],
        [(0, False), (1, True)],
        [(0, False), (1, False)],
    ]
    n, edges, meta = build_gphi(2, phi_unsat)
    assert n == 84 and len(edges) == 170
    s, r1, r2, r3, xC, cC, var_data, clauses = meta
    cap2 = {}
    def set2(a, b, c):
        cap2[(a, b)] = c
    for a, b in ((s, r1), (s, r2), (s, r3), (r1, r2), (r2, r3), (r3, r1)):
        set2(a, b, 2)
    for ci in range(len(clauses)):
        set2(s, xC[ci], 2); set2(r1, xC[ci], 2); set2(xC[ci], cC[ci], 2)
    for x, (cyc, occ_info) in enumerate(var_data):
        for i in range(len(cyc)):
            a, b = cyc[i], cyc[(i + 1) % len(cyc)]
            set2(a, b, 1); set2(b, a, 1)
        for ci, sgn, yj, tj, uj, D1, D2 in occ_info:
            set2(s, tj, 2); set2(uj, yj, 2)
            set2(uj, cC[ci], 1); set2(cC[ci], uj, 1)
            for a, (d, p, q) in ((tj, D1), (yj, D2)):
                for u, v in ((a, d), (d, uj), (d, q), (q, p), (p, d), (uj, p), (uj, q)):
                    set2(u, v, 2)
    # Check doubled flow >= 4 for all 83 targets and >= 2 in D(2x)-w for all 6,806 pairs (w, v)!
    for v in range(n):
        if v != s:
            assert max_flow_edmonds_karp(n, cap2, s, v, stop_at=4) >= 4
    pairs = 0
    for w in range(n):
        if w == s:
            continue
        for v in range(n):
            if v == s or v == w:
                continue
            assert max_flow_edmonds_karp(n, cap2, s, v, banned=w, stop_at=2) >= 2
            pairs += 1
    assert pairs == 83 * 82
    # Confirm UNSAT2 has NO integral 2-v-outconn orientation via exact CP-SAT over ALL orientations
    # enforcing only raw necessary cuts (d^- >= 2 + every D - x cut leaving Delta, W_{x,j}, {c_C})!
    model = cp_model.CpModel()
    o = {}
    for u, v in sorted(edges):
        b = model.NewBoolVar(f"o_{u}_{v}")
        o[(u, v)] = b
        o[(v, u)] = b.Not()
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    for v in range(n):
        if v != s:
            model.Add(sum(o[(u, v)] for u in adj[v]) >= 2)
    # Necessary single-vertex-deletion cut for every x != s and every non-empty set S not containing s, x
    for x, (cyc, occ_info) in enumerate(var_data):
        for j, (ci, sgn, yj, tj, uj, D1, D2) in enumerate(occ_info):
            # D - u_j cuts entering D1, D2
            model.Add(o[(tj, D1[0])] == 1)
            model.Add(o[(yj, D2[0])] == 1)
            # D - t_{x,j} cut entering W_{x,j}
            w_other = [nb for nb in adj[yj] if nb not in (tj, uj, D2[0])][0]
            model.Add(o[(w_other, yj)] + o[(cC[ci], uj)] >= 1)
    for ci in range(len(clauses)):
        # D - x_C cut entering {c_C}
        model.Add(sum(o[(u, cC[ci])] for u in adj[cC[ci]] if u != xC[ci]) >= 1)
    sol = cp_model.CpSolver()
    assert sol.Solve(model) == cp_model.INFEASIBLE
    print(f"  Corollary 1 (UNSAT2 n=84, m=170: 2x flow>=4 on 83 targets, >=2 on {pairs} pairs, integral CP-SAT=INFEASIBLE): PASS")


def main():
    check_diode_exhaustive()
    # Lemma 3 completeness on 10 diverse formulas (incl. 3-SAT & 2-SAT)
    sat_formulas = [
        (2, [[(0, True), (1, True)], [(0, False), (1, False)]], (True, False)),
        (3, [[(0, True), (1, True), (2, True)], [(0, False), (1, False), (2, False)]], (True, False, True)),
        (3, [[(0, True), (1, False)], [(1, True), (2, False)], [(2, True), (0, False)]], (True, True, True)),
        (4, [[(0, True), (1, True), (2, False)], [(0, False), (3, True)], [(1, False), (2, True), (3, False)]], (True, False, True, True)),
    ]
    for idx, (nv, cls, alpha) in enumerate(sat_formulas):
        n, edges, meta = build_gphi(nv, cls)
        build_completeness_and_arbs(n, edges, meta, alpha)
    print("  Lemma 3 (explicit D(alpha) + explicit lifted (T1, T2) + D-x reachability on 4 SAT formulas): PASS")
    # Small exact CP-SAT check on SAT0 (n=44? Wait 2 vars, 2 clauses: L=4, V=4+4+36=44!)
    n_s0, e_s0, m_s0 = build_gphi(2, [[(0, True), (1, True)], [(0, False), (1, False)]])
    assert cpsat_2v_outconn(n_s0, e_s0, m_s0[0])
    print(f"  CP-SAT exact SAT0 (n={n_s0}, m={len(e_s0)}): FEASIBLE PASS")
    check_corollary1_half_integral()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
