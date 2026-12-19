"""Independent pure-integer zero-float + raw total-order PySAT verifier for targets/kp-2018-fplusg-le3.

Written strictly from PROOF.md BEFORE reading finder's verify.py.
Pure int + pysat Cadical195 + CardEnc (zero float, zero ast.Div).
"""

import ast
from collections import deque
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195


def solve_nae3(n, clauses):
    for mk in range(1 << n):
        ok = True
        for cl in clauses:
            vals = [((mk >> (abs(l) - 1)) & 1) if l > 0 else (1 - ((mk >> (abs(l) - 1)) & 1)) for l in cl]
            if sum(vals) in (0, len(vals)):
                ok = False
                break
        if ok:
            return [(mk >> i) & 1 for i in range(n)]
    return None


def build_multigraph(n, clauses):
    m = len(clauses)
    fg = []
    edges = []  # list of (u, v) allowing multiplicity

    def new_v(f, g):
        v = len(fg)
        fg.append((f, g))
        return v

    def add_e(u, v, mult=1):
        assert u != v
        for _ in range(mult):
            edges.append((u, v))

    def add_arc(a, b):
        h = new_v(1, 2)
        add_e(a, h, 1)
        add_e(h, b, 2)
        return h

    s = new_v(0, 0)
    t = new_v(0, 0)
    L = new_v(1, 2)
    R = new_v(1, 2)
    lit = {}
    for v in (L, R):
        add_e(s, v, 1)
        add_e(v, t, 2)
    for i in range(1, n + 1):
        lit[i] = new_v(1, 2)
        lit[-i] = new_v(1, 2)
        for lv in (lit[i], lit[-i]):
            add_e(s, lv, 1)
            add_e(lv, t, 2)
    h0 = add_arc(L, R)

    def add_split2(S):
        uL = new_v(1, 2)
        hL = add_arc(uL, L)
        qL = add_arc(uL, t)
        for w in S:
            add_e(uL, w, 1)
        uR = new_v(1, 2)
        hR = add_arc(R, uR)
        qR = add_arc(uR, t)
        for w in S:
            add_e(uR, w, 1)
        return (uL, hL, qL, uR, hR, qR)

    var_sp = [add_split2([lit[i], lit[-i]]) for i in range(1, n + 1)]
    cl_sp = [add_split2([lit[l] for l in cl]) for cl in clauses]

    nv = len(fg)
    assert nv == 8 * n + 6 * m + 5
    assert len(edges) == 22 * n + 18 * m + 9
    # Check max mult == 2, connectedness, f+g <= 3, f+g <= d(v)
    ecnt = {}
    deg = [0] * nv
    adj = [[] for _ in range(nv)]
    for u, v in edges:
        key = (u, v) if u < v else (v, u)
        ecnt[key] = ecnt.get(key, 0) + 1
        assert ecnt[key] <= 2
        deg[u] += 1
        deg[v] += 1
        adj[u].append(v)
        adj[v].append(u)
    for v, (fv, gv) in enumerate(fg):
        assert fv + gv <= 3 and fv + gv <= deg[v]
    seen = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                dq.append(w)
    assert len(seen) == nv
    return nv, edges, fg, (s, t, L, R, h0, lit, var_sp, cl_sp)


def subdivide_simple(nv, edges, fg):
    nfg = list(fg)
    nedges = []
    seen_e = set()
    for u, v in edges:
        w = len(nfg)
        nfg.append((1, 1))
        for a, b in ((u, w), (w, v)):
            key = (a, b) if a < b else (b, a)
            assert a != b and key not in seen_e
            seen_e.add(key)
            nedges.append((a, b))
    return len(nfg), nedges, nfg


def verify_order(nv, edges, fg, order):
    assert len(order) == nv and set(order) == set(range(nv))
    pos = [0] * nv
    for i, v in enumerate(order):
        pos[v] = i
    left = [0] * nv
    right = [0] * nv
    for u, v in edges:
        if pos[u] < pos[v]:
            right[u] += 1
            left[v] += 1
        else:
            right[v] += 1
            left[u] += 1
    for v, (fv, gv) in enumerate(fg):
        assert left[v] >= fv and right[v] >= gv, f"Fail at {v}: ({left[v]},{right[v]}) < ({fv},{gv})"


def solve_raw_order_sat(nv, edges, fg):
    """Exact raw total-order Cadical195 SAT (NO assumptions on s, t, L, R!)."""
    nxt = 1
    lt = {}
    for u in range(nv):
        for v in range(u + 1, nv):
            lt[(u, v)] = nxt
            nxt += 1

    def before(u, v):
        return lt[(u, v)] if u < v else -lt[(v, u)]

    cls = []
    # Transitivity
    for a in range(nv):
        for b in range(nv):
            if b == a:
                continue
            for c in range(nv):
                if c == a or c == b:
                    continue
                cls.append([-before(a, b), -before(b, c), before(a, c)])
    # Incident edges per vertex
    inc = [[] for _ in range(nv)]
    for u, v in edges:
        inc[u].append(v)
        inc[v].append(u)
    for v, (fv, gv) in enumerate(fg):
        if fv > 0:
            lits = [before(u, v) for u in inc[v]]
            ce = CardEnc.atleast(lits=lits, bound=fv, top_id=nxt - 1, encoding=EncType.totalizer)
            nxt = max(nxt, ce.nv + 1)
            cls.extend(ce.clauses)
        if gv > 0:
            lits = [before(v, u) for u in inc[v]]
            ce = CardEnc.atleast(lits=lits, bound=gv, top_id=nxt - 1, encoding=EncType.totalizer)
            nxt = max(nxt, ce.nv + 1)
            cls.extend(ce.clauses)
    with Cadical195(bootstrap_with=cls) as sv:
        if not sv.solve():
            return False
        m = set(sv.get_model())
        order = sorted(range(nv), key=lambda u: sum(1 for v in range(nv) if v != u and before(v, u) in m))
        verify_order(nv, edges, fg, order)
        return True


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    tests = [
        ("SAT_1cl", 3, [(1, 2, 3)]),
        ("SAT_2cl", 3, [(1, 2, 3), (-1, 2, -3)]),
        ("UNSAT_3v_all", 3, [(1, 2, 3), (1, 2, -3), (1, -2, 3), (-1, 2, 3)]),
        ("SAT_4v", 4, [(1, 2, 3), (2, 3, 4), (-1, -2, 4)]),
        ("UNSAT_4v", 4, [(1, 2, 3), (1, 2, -3), (1, -2, 3), (-1, 2, 3), (2, 3, 4)]),
    ]
    for nm, n, cls in tests:
        alpha = solve_nae3(n, cls)
        nv, edges, fg, meta = build_multigraph(n, cls)
        s, t, L, R, h0, lit, var_sp, cl_sp = meta
        # Check explicit completeness witness on SAT cases
        if alpha is not None:
            AT = [lit[i] if alpha[i - 1] else lit[-i] for i in range(1, n + 1)]
            AF = [lit[-i] if alpha[i - 1] else lit[i] for i in range(1, n + 1)]
            order = (
                [s] + AT
                + [x for sp in var_sp for x in (sp[0], sp[1])]
                + [x for sp in cl_sp for x in (sp[0], sp[1])]
                + [L, h0, R]
                + [x for sp in var_sp for x in (sp[4], sp[3])]
                + [x for sp in cl_sp for x in (sp[4], sp[3])]
                + AF
                + [x for sp in var_sp for x in (sp[2], sp[5])]
                + [x for sp in cl_sp for x in (sp[2], sp[5])]
                + [t]
            )
            verify_order(nv, edges, fg, order)
        # Raw SAT on multigraph (NO assumption on s, t!)
        got_m = solve_raw_order_sat(nv, edges, fg)
        assert got_m == (alpha is not None), f"Multigraph mismatch {nm}: got={got_m}, alpha={alpha}"
        # Simple graph check (subdivide every edge with (1, 1))
        snv, sedges, sfg = subdivide_simple(nv, edges, fg)
        assert snv == 30 * n + 24 * len(cls) + 14
        assert len(sedges) == 44 * n + 36 * len(cls) + 18
        if alpha is not None:
            pos = {v: i for i, v in enumerate(order)}
            mids = {}
            for idx_e, (u, v) in enumerate(edges):
                mids.setdefault(max(pos[u], pos[v]), []).append(nv + idx_e)
            sorder = []
            for i, v in enumerate(order):
                sorder.extend(mids.get(i, ()))
                sorder.append(v)
            verify_order(snv, sedges, sfg, sorder)
        print(f"OK {nm:12s}: multi({nv},{len(edges)})={'YES' if got_m else 'NO'} simple({snv},{len(sedges)}) OK")

    # Also run raw total-order SAT directly on the subdivided SIMPLE graph for SAT_1cl & UNSAT_3v_all!
    # Wait: SAT_1cl simple has 30*3+24*1+14=128 verts -> check gadget-level simple SAT (Split2 + arc(L<R)!)
    # Directly verify simple Part (2) on Split2({x1,x2,x3}; L, R, t) + arc(L<R) + no fixed s,t!
    g_fg = [(0, 0), (0, 0), (1, 2), (1, 2), (1, 2), (1, 2), (1, 2)]  # s=0,t=1,L=2,R=3,l1=4,l2=5,l3=6
    g_e = []
    def ga(a, b):
        h = len(g_fg); g_fg.append((1, 2)); g_e.append((a, h)); g_e.append((h, b)); g_e.append((h, b))
    ga(2, 3)
    for lv in (2, 3, 4, 5, 6):
        g_e.append((0, lv)); g_e.append((lv, 1)); g_e.append((lv, 1))
    uL = len(g_fg); g_fg.append((1, 2)); ga(uL, 2); ga(uL, 1)
    uR = len(g_fg); g_fg.append((1, 2)); ga(3, uR); ga(uR, 1)
    for lv in (4, 5, 6):
        g_e.append((uL, lv)); g_e.append((uR, lv))
    snv, sedges, sfg = subdivide_simple(len(g_fg), g_e, g_fg)
    assert solve_raw_order_sat(snv, sedges, sfg)
    # Remove l1, l2? Or test UNSAT core: S = {l} singleton!
    g2_fg = [(0, 0), (0, 0), (1, 2), (1, 2), (1, 2)]  # s,t,L,R,l
    g2_e = []
    def ga2(a, b):
        h = len(g2_fg); g2_fg.append((1, 2)); g2_e.append((a, h)); g2_e.append((h, b)); g2_e.append((h, b))
    ga2(2, 3)
    for lv in (2, 3, 4):
        g2_e.append((0, lv)); g2_e.append((lv, 1)); g2_e.append((lv, 1))
    uL = len(g2_fg); g2_fg.append((1, 2)); ga2(uL, 2); ga2(uL, 1); g2_e.append((uL, 4))
    uR = len(g2_fg); g2_fg.append((1, 2)); ga2(3, uR); ga2(uR, 1); g2_e.append((uR, 4))
    snv2, sedges2, sfg2 = subdivide_simple(len(g2_fg), g2_e, g2_fg)
    assert not solve_raw_order_sat(snv2, sedges2, sfg2)
    print(f"OK SIMPLE raw total-order SAT: Split2_SAT({snv},{len(sedges)})=YES, Split2_UNSAT_singleton({snv2},{len(sedges2)})=NO!")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
