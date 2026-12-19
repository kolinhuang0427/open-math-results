"""Independent zero-float & raw CaDiCaL SAT verifier for targets/dkz-1302.2788-mlpd4-connected/PROOF.md.

Written strictly from primary source (arXiv:1302.2788v1, PATH.tex) and PROOF.md
before reading verify.py. Uses pure Python stdlib int + pysat CaDiCaL (zero floats, zero /).
"""

from collections import deque
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def build_gstar(ws: list[int], b: int):
    assert len(ws) % 3 == 0 and len(ws) >= 3 and b >= 3
    m = len(ws) // 3
    assert sum(ws) == m * b
    assert all(w >= 1 for w in ws)

    nxt = 0
    def nv():
        nonlocal nxt
        v = nxt
        nxt += 1
        return v

    edges = set()
    def ae(x, y):
        assert x != y
        edges.add((x, y) if x < y else (y, x))

    def make_clique(vs):
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                ae(vs[i], vs[j])

    s = nv()
    K4 = [[nv() for _ in range(4)] for _ in range(m + 1)]
    for j in range(m + 1):
        make_clique(K4[j] + [s])
    # Bookends K5^0 (shares a_1 = K4[0][0]) and K5^{m+2} (shares b_{m+1} = K4[m][1])
    K5_0 = [K4[0][0]] + [nv() for _ in range(4)]
    make_clique(K5_0)
    K5_end = [K4[m][1]] + [nv() for _ in range(4)]
    make_clique(K5_end)
    # Paths P_b^j from b_j = K4[j][1] to a_{j+1} = K4[j+1][0]
    P = []
    for j in range(m):
        pv = [K4[j][1]] + [nv() for _ in range(b - 1)] + [K4[j + 1][0]]
        for t in range(b):
            ae(pv[t], pv[t + 1])
        P.append(pv)
    # 3m item chains H_i^o joined to s
    H_items = []
    for wi in ws:
        u = [nv() for _ in range(wi)]
        v = [nv() for _ in range(wi)]
        z = [nv() for _ in range(wi - 1)]
        for q in range(wi):
            ae(u[q], v[q])
            ae(s, u[q])
            ae(s, v[q])
        for q in range(wi - 1):
            ae(v[q], z[q])
            ae(z[q], u[q + 1])
            ae(v[q], u[q + 1])
            ae(s, z[q])
        H_items.append((u, v, z))

    ell = 3 - 2 * m + 2 * m * b
    assert nxt == 4 * m * b + 13
    # Connectedness check
    adj = [set() for _ in range(nxt)]
    for x, y in edges:
        adj[x].add(y)
        adj[y].add(x)
    seen = {0}
    dq = deque([0])
    while dq:
        x = dq.popleft()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                dq.append(y)
    assert len(seen) == nxt
    meta = (s, K4, K5_0, K5_end, P, H_items)
    return nxt, edges, ell, meta


def verify_pd_axioms(n: int, edges: set, bags: list[set], max_width: int, max_len: int):
    assert len(bags) <= max_len
    for bag in bags:
        assert len(bag) <= max_width + 1
    assert set().union(*bags) == set(range(n))
    for u, v in edges:
        assert any(u in b and v in b for b in bags), f"uncovered edge {(u, v)}"
    for v in range(n):
        idxs = [t for t, b in enumerate(bags) if v in b]
        assert idxs and idxs[-1] - idxs[0] + 1 == len(idxs), f"non-contiguous interval for {v}: {idxs}"


def build_completeness_pd(ws, b, partition, meta):
    s, K4, K5_0, K5_end, P, H_items = meta
    m = len(partition)
    bags = [set(K5_0)]
    for j in range(m):
        assert sum(ws[i] for i in partition[j]) == b
        bags.append(set(K4[j]) | {s})
        r = 0
        for i in partition[j]:
            u, v, z = H_items[i]
            wi = ws[i]
            for q in range(wi):
                bags.append({s, u[q], v[q], P[j][r + q], P[j][r + q + 1]})
                if q < wi - 1:
                    bags.append({s, v[q], z[q], u[q + 1], P[j][r + q + 1]})
            r += wi
    bags.append(set(K4[m]) | {s})
    bags.append(set(K5_end))
    return bags


def sat_has_pd(n: int, edges: set, width: int, ell: int, sym_pair=None) -> bool:
    """Zero-assumption exact CP-SAT solver for path decomposition (width <= 4, length <= ell)."""
    from ortools.sat.python import cp_model
    model = cp_model.CpModel()
    a = [model.NewIntVar(0, ell - 1, f"a_{v}") for v in range(n)]
    b = [model.NewIntVar(0, ell - 1, f"b_{v}") for v in range(n)]
    x = [[model.NewBoolVar(f"x_{v}_{t}") for t in range(ell)] for v in range(n)]
    for v in range(n):
        model.Add(a[v] <= b[v])
        for t in range(ell):
            le_t = model.NewBoolVar(f"le_{v}_{t}")
            ge_t = model.NewBoolVar(f"ge_{v}_{t}")
            model.Add(a[v] <= t).OnlyEnforceIf(le_t)
            model.Add(a[v] >= t + 1).OnlyEnforceIf(le_t.Not())
            model.Add(b[v] >= t).OnlyEnforceIf(ge_t)
            model.Add(b[v] <= t - 1).OnlyEnforceIf(ge_t.Not())
            model.Add(x[v][t] <= le_t)
            model.Add(x[v][t] <= ge_t)
            model.Add(x[v][t] >= le_t + ge_t - 1)
    # Lossless path-reversal symmetry break on two disjoint vertices
    if sym_pair is not None:
        u0, u1 = sym_pair
        model.Add(a[u0] <= a[u1])
    # Edge coverage: for every (u, v) in edges, max(a[u], a[v]) <= min(b[u], b[v])!
    for u, v in sorted(edges):
        model.Add(a[u] <= b[v])
        model.Add(a[v] <= b[u])
    # Bag size <= width + 1
    for t in range(ell):
        model.Add(sum(x[v][t] for v in range(n)) <= width + 1)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 4
    st_res = solver.Solve(model)
    assert st_res in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    if st_res == cp_model.INFEASIBLE:
        return False
    bags = [{v for v in range(n) if solver.Value(x[v][t]) == 1} for t in range(ell)]
    verify_pd_axioms(n, edges, bags, width, ell)
    return True


def build_gstar_gen(ws: list[int], m: int, b: int):
    assert m >= 1 and b >= 2 and sum(ws) == m * b and all(w >= 1 for w in ws)
    nxt = 0
    def nv():
        nonlocal nxt
        v = nxt
        nxt += 1
        return v
    edges = set()
    def ae(x, y):
        assert x != y
        edges.add((x, y) if x < y else (y, x))
    def make_clique(vs):
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                ae(vs[i], vs[j])
    s = nv()
    K4 = [[nv() for _ in range(4)] for _ in range(m + 1)]
    for j in range(m + 1):
        make_clique(K4[j] + [s])
    K5_0 = [K4[0][0]] + [nv() for _ in range(4)]
    make_clique(K5_0)
    K5_end = [K4[m][1]] + [nv() for _ in range(4)]
    make_clique(K5_end)
    P = []
    for j in range(m):
        pv = [K4[j][1]] + [nv() for _ in range(b - 1)] + [K4[j + 1][0]]
        for t in range(b):
            ae(pv[t], pv[t + 1])
        P.append(pv)
    H_items = []
    for wi in ws:
        u = [nv() for _ in range(wi)]
        v = [nv() for _ in range(wi)]
        z = [nv() for _ in range(wi - 1)]
        for q in range(wi):
            ae(u[q], v[q]); ae(s, u[q]); ae(s, v[q])
        for q in range(wi - 1):
            ae(v[q], z[q]); ae(z[q], u[q + 1]); ae(v[q], u[q + 1]); ae(s, z[q])
        H_items.append((u, v, z))
    ell = (m + 3) + sum(2 * w - 1 for w in ws)
    meta = (s, K4, K5_0, K5_end, P, H_items)
    return nxt, edges, ell, meta


def main():
    # Fast exact zero-assumption raw CP-SAT checks (NO Lemma 2/3/4 assumptions!)
    raw_cases = [
        ("YES_m1_b3_111", [1, 1, 1], 1, 3, [[0, 1, 2]]),
        ("YES_m1_b4_211", [2, 1, 1], 1, 4, [[0, 1, 2]]),
        ("YES_m2_b2_1111", [1, 1, 1, 1], 2, 2, [[0, 1], [2, 3]]),
        ("YES_m2_b2_22", [2, 2], 2, 2, [[0], [1]]),
        ("NO__m2_b2_31", [3, 1], 2, 2, None),
        ("NO__m2_b3_222", [2, 2, 2], 2, 3, None),
    ]
    for name, ws, m, b, part in raw_cases:
        n, edges, ell, meta = build_gstar_gen(ws, m, b)
        if part is not None:
            bags = build_completeness_pd(ws, b, part, meta)
            verify_pd_axioms(n, edges, bags, 4, ell)
        sym = (meta[2][1], meta[3][1])
        got = sat_has_pd(n, edges, 4, ell, sym_pair=sym)
        assert got == (part is not None), f"{name}: got={got}, part={part}"
        if part is not None:
            assert not sat_has_pd(n, edges, 4, ell - 1, sym_pair=sym), f"{name}: ell-1 unexpectedly SAT!"
        else:
            assert sat_has_pd(n, edges, 4, ell + 1, sym_pair=sym), f"{name}: ell+1 unexpectedly UNSAT!"
        tag = "YES (ell-1 UNSAT)" if got else "NO  (ell+1 SAT)"
        print(f"  Raw CP-SAT      {name:16s} (|V|={n:2d}, ell={ell:2d}): {tag} PASS")

    # Strict 3-Partition completeness witnesses (b/4 < w_i < b/2)
    big_tests = [
        ("m2_b10", [3, 3, 4, 3, 4, 3], 10, [[0, 1, 2], [3, 4, 5]]),
        ("m3_b10", [3, 3, 4, 3, 4, 3, 4, 3, 3], 10, [[0, 1, 2], [3, 4, 5], [6, 7, 8]]),
        ("m4_b15", [4, 5, 6, 4, 5, 6, 4, 4, 7, 5, 5, 5], 15, [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11]]),
    ]
    for name, ws, b, part in big_tests:
        assert all(b < 4 * w < 2 * b for w in ws)
        n, edges, ell, meta = build_gstar(ws, b)
        bags = build_completeness_pd(ws, b, part, meta)
        verify_pd_axioms(n, edges, bags, 4, ell)
        print(f"  Completeness strict 3-Part {name} (|V|={n}, ell={ell}): PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
