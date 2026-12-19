"""Independent zero-float raw total-order SAT & Menger verifier for kiraly-2009-12-acyclic-orient.

Written strictly from PROOF.md before reading verify.py.
Uses pure Python stdlib int + pysat Cadical195 + CardEnc (zero floats, zero /).
"""

from collections import deque
from itertools import product
import random
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def build_gphi(n: int, clauses: list[tuple[tuple[int, bool], tuple[int, bool], tuple[int, bool]]]):
    """Build multigraph G_Phi strictly from PROOF.md §3."""
    s, t, L, R = 0, 1, 2, 3
    nxt = 4
    def nv():
        nonlocal nxt
        v = nxt; nxt += 1; return v

    lits = {}
    for i in range(n):
        lits[(i, True)] = nv()
        lits[(i, False)] = nv()
    edges = []  # list of (u, v) with multiplicity
    def ae(u, v, mult=1):
        assert u != v
        for _ in range(mult):
            edges.append((u, v))
    def add_arc(a, b):
        h = nv()
        ae(a, h, 1)
        ae(h, b, 2)
        return h
    def add_split(S):
        uL = nv(); hL = add_arc(uL, L)
        for w in S:
            ae(uL, w, 1)
        ae(uL, t, 1)
        uR = nv(); hR = add_arc(R, uR)
        for w in S:
            ae(uR, w, 1)
        ae(uR, t, 1)
        return (uL, hL, uR, hR)

    # Anchors
    for v in [L, R] + list(lits.values()):
        ae(s, v, 1)
        ae(v, t, 2)
    # Wall
    add_arc(L, R)
    # Variable splitters
    for i in range(n):
        add_split([lits[(i, True)], lits[(i, False)]])
    # Clause checkers
    for cl in clauses:
        S = [lits[lit] for lit in cl]
        assert len(set(S)) == 3
        add_split(S)

    m = len(clauses)
    assert nxt == 6 * n + 4 * m + 5
    assert len(edges) == 18 * n + 14 * m + 9
    # Check max edge multiplicity == 2 and no loops
    counts = {}
    for u, v in edges:
        e = (u, v) if u < v else (v, u)
        counts[e] = counts.get(e, 0) + 1
    assert max(counts.values()) == 2
    return nxt, edges, s, t


def edmonds_karp(n, arcs, src, snk):
    """Exact max-flow on unit-capacity arcs (with multiplicity)."""
    cap = {}
    adj = [set() for _ in range(n)]
    for u, v in arcs:
        cap[(u, v)] = cap.get((u, v), 0) + 1
        cap.setdefault((v, u), 0)
        adj[u].add(v); adj[v].add(u)
    flow = 0
    while True:
        par = {src: None}
        dq = deque([src])
        while dq and snk not in par:
            u = dq.popleft()
            for w in adj[u]:
                if w not in par and cap[(u, w)] > 0:
                    par[w] = u
                    dq.append(w)
        if snk not in par:
            break
        cur = snk
        while par[cur] is not None:
            p = par[cur]
            cap[(p, cur)] -= 1
            cap[(cur, p)] += 1
            cur = p
        flow += 1
    return flow


def verify_menger_and_acyclic(n, edges, sources, sinks, k, ell, order):
    assert len(order) == n and set(order) == set(range(n))
    pos = {v: i for i, v in enumerate(order)}
    assert set(order[:len(sources)]) == set(sources)
    assert set(order[n - len(sinks):]) == set(sinks)
    # Orient strictly left-to-right (guarantees acyclicity!)
    arcs = []
    for u, v in edges:
        if pos[u] < pos[v]:
            arcs.append((u, v))
        else:
            arcs.append((v, u))
    for v in range(n):
        if v in sources or v in sinks:
            continue
        assert sum(1 for a, b in arcs if b == v) >= k
        assert sum(1 for a, b in arcs if a == v) >= ell
        # If single s, single t, check EXACT Menger arc-disjoint paths!
        if len(sources) == 1 and len(sinks) == 1:
            assert edmonds_karp(n, arcs, sources[0], v) >= k
            assert edmonds_karp(n, arcs, v, sinks[0]) >= ell


def solve_ordering_sat(n, edges, sources, sinks, k, ell):
    """Exact raw total-order SAT solver (zero Lemma 1/2 shortcuts!)."""
    src_set, snk_set = set(sources), set(sinks)
    mid = [v for v in range(n) if v not in src_set and v not in snk_set]
    # Variables p[u, v] for u < v in mid meaning u <_order v
    top = 1
    pvar = {}
    clauses = []
    for i in range(len(mid)):
        for j in range(i + 1, len(mid)):
            pvar[(mid[i], mid[j])] = top; top += 1

    def before(u, v):
        if u < v:
            return pvar[(u, v)]
        return -pvar[(v, u)]

    # Transitivity on mid
    for i in range(len(mid)):
        for j in range(i + 1, len(mid)):
            for q in range(j + 1, len(mid)):
                a, b, c = mid[i], mid[j], mid[q]
                clauses.append([-pvar[(a, b)], -pvar[(b, c)], pvar[(a, c)]])
                clauses.append([pvar[(a, b)], pvar[(b, c)], -pvar[(a, c)]])

    # Degree bounds on every v in mid
    inc = [[] for _ in range(n)]
    for u, v in edges:
        inc[u].append(v); inc[v].append(u)
    for v in mid:
        fixed_l = 0
        fixed_r = 0
        free_l = []
        free_r = []
        for w in inc[v]:
            if w in src_set:
                fixed_l += 1
            elif w in snk_set:
                fixed_r += 1
            else:
                lit = before(w, v)
                free_l.append(lit)
                free_r.append(-lit)
        need_l = k - fixed_l
        need_r = ell - fixed_r
        if need_l > len(free_l) or need_r > len(free_r):
            return None
        if need_l > 0:
            enc = CardEnc.atleast(lits=free_l, bound=need_l, top_id=top - 1, encoding=EncType.seqcounter)
            clauses.extend(enc.clauses)
            if enc.nv >= top:
                top = enc.nv + 1
        if need_r > 0:
            enc = CardEnc.atleast(lits=free_r, bound=need_r, top_id=top - 1, encoding=EncType.seqcounter)
            clauses.extend(enc.clauses)
            if enc.nv >= top:
                top = enc.nv + 1

    with Solver(name="cadical195", bootstrap_with=clauses) as sol:
        if not sol.solve():
            return None
        model = set(sol.get_model())
    # Reconstruct order on mid by indegree
    out_cnt = {v: 0 for v in mid}
    for i in range(len(mid)):
        for j in range(i + 1, len(mid)):
            a, b = mid[i], mid[j]
            if pvar[(a, b)] in model:
                out_cnt[b] += 1
            else:
                out_cnt[a] += 1
    mid_ord = sorted(mid, key=lambda v: out_cnt[v])
    order = list(sources) + mid_ord + list(sinks)
    verify_menger_and_acyclic(n, edges, sources, sinks, k, ell, order)
    return order


def make_cor2_simple(n, edges, s, t):
    """Exact Corollary 2 transformation to simple graph with (s, t1, t2)."""
    nxt = n
    t1 = t
    t2 = nxt; nxt += 1
    new_edges = []
    t_cnt = {}
    for u, v in edges:
        if u == t or v == t:
            other = v if u == t else u
            t_cnt[other] = t_cnt.get(other, 0) + 1
        else:
            w = nxt; nxt += 1
            new_edges.extend([(u, w), (w, v), (w, t1)])
    for other, cnt in t_cnt.items():
        assert 1 <= cnt <= 2
        new_edges.append((other, t1))
        if cnt == 2:
            new_edges.append((other, t2))
    # Verify simple!
    seen = set()
    for u, v in new_edges:
        assert u != v
        e = (u, v) if u < v else (v, u)
        assert e not in seen, f"parallel edge {e}"
        seen.add(e)
    return nxt, new_edges, [s], [t1, t2]


def solve_nae3sat(n, clauses):
    for bits in product((False, True), repeat=n):
        ok = True
        for cl in clauses:
            vals = [bits[vi] == pos for vi, pos in cl]
            if not (any(vals) and not all(vals)):
                ok = False; break
        if ok:
            return bits
    return None


def main():
    rng = random.Random(20261213)
    cases = [
        ("SAT_2v_eq", 2, [((0, True), (1, False), (0, False))]),
        ("UNSAT_2v_all4", 3, [
            ((0, True), (1, True), (2, True)),
            ((0, True), (1, True), (2, False)),
            ((0, True), (1, False), (2, True)),
            ((0, False), (1, True), (2, True)),
        ]),
        ("SAT_3v_2c", 3, [
            ((0, True), (1, True), (2, False)),
            ((0, False), (1, True), (2, True)),
        ]),
    ]
    # Note: make sure all 3 literals distinct per clause
    for idx in range(8):
        nv = 3
        mc = rng.randint(2, 5)
        cls = []
        for _ in range(mc):
            pool = [(i, p) for i in range(nv) for p in (False, True)]
            cls.append(tuple(rng.sample(pool, 3)))
        cases.append((f"rand_{idx}", nv, cls))

    sat_c = unsat_c = 0
    for name, nv, cls in cases:
        ans = solve_nae3sat(nv, cls) is not None
        n, es, s, t = build_gphi(nv, cls)
        # Main Theorem 1: (1, 2) AND reversed (2, 1)!
        o12 = solve_ordering_sat(n, es, [s], [t], 1, 2)
        assert (o12 is not None) == ans, f"(1,2) {name}: got={o12 is not None} != {ans}"
        o21 = solve_ordering_sat(n, es, [t], [s], 2, 1)
        assert (o21 is not None) == ans, f"(2,1) {name}: got={o21 is not None} != {ans}"
        if ans:
            sat_c += 1
        else:
            unsat_c += 1
        # Corollary 1 check on first 2 cases (SAT & UNSAT): (1, 3), (3, 1), (2, 2), (2, 3)
        if name in ("SAT_2v_eq", "UNSAT_2v_all4"):
            for k, ell in ((1, 3), (2, 2), (2, 3)):
                es2 = list(es)
                for v in range(n):
                    if v != s and v != t:
                        for _ in range(k - 1):
                            es2.append((s, v))
                        for _ in range(ell - 2):
                            es2.append((v, t))
                oc = solve_ordering_sat(n, es2, [s], [t], k, ell)
                assert (oc is not None) == ans
            # (3, 1) from (2, 1)
            es31 = list(es)
            for v in range(n):
                if v != s and v != t:
                    es31.append((t, v))
            oc = solve_ordering_sat(n, es31, [t], [s], 3, 1)
            assert (oc is not None) == ans
    print(f"  Main Theorem 1 (1,2) & (2,1) + Menger max-flow: {len(cases)}/{len(cases)} exact (sat={sat_c}, unsat={unsat_c}): PASS")
    print("  Corollary 1 ((1,3), (3,1), (2,2), (2,3) on SAT & UNSAT): PASS")

    # Corollary 2 simple-graph (s, t1, t2) on SAT and UNSAT!
    for name in ("SAT_2v_eq", "UNSAT_2v_all4", "SAT_3v_2c"):
        nv, cls = next((nv, cls) for nm, nv, cls in cases if nm == name)
        ans = solve_nae3sat(nv, cls) is not None
        n, es, s, t = build_gphi(nv, cls)
        ns, ess, srcs, snks = make_cor2_simple(n, es, s, t)
        osimp = solve_ordering_sat(ns, ess, srcs, snks, 1, 2)
        assert (osimp is not None) == ans, f"Cor2 {name}: {osimp is not None} != {ans}"
        print(f"  Corollary 2 simple-graph (s, t1, t2) {name:14s} (|V|={ns:3d}, |E|={len(ess):3d}): {'YES' if ans else 'NO '} PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
