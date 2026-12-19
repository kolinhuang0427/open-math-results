"""Independent zero-float & exact SAT/LP/dual verifier for km-1401.1225-semiantichain-pv.

Written strictly from primary source (arXiv:1401.1225v1) and PROOF.md
before reading verify.py. Uses pure Python stdlib int/Fraction + pysat RC2/Cadical195
(zero floats, zero /).
"""

from collections import deque
from fractions import Fraction
from itertools import product
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF


def closure_edges(verts, cover_pairs):
    idx = {v: i for i, v in enumerate(verts)}
    n = len(verts)
    reach = [set() for _ in range(n)]
    for u, v in cover_pairs:
        reach[idx[u]].add(idx[v])
    for k in range(n):
        for i in range(n):
            if k in reach[i]:
                reach[i] |= reach[k]
    for i in range(n):
        assert i not in reach[i], f"cycle at {verts[i]}"
    return {(verts[i], verts[j]) for i in range(n) for j in reach[i]}


def poset_height(verts, rels):
    adj = {v: [] for v in verts}
    indeg = {v: 0 for v in verts}
    for u, v in rels:
        adj[u].append(v)
        indeg[v] += 1
    dq = deque([v for v in verts if indeg[v] == 0])
    dist = {v: 1 for v in verts}
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if dist[u] + 1 > dist[w]:
                dist[w] = dist[u] + 1
            indeg[w] -= 1
            if indeg[w] == 0:
                dq.append(w)
    return max(dist.values())


def all_maximal_chains(verts, rels):
    adj = {v: set() for v in verts}
    has_in = {v: False for v in verts}
    for u, v in rels:
        adj[u].add(v)
        has_in[v] = True
    # Cover edges: u < v with no w strictly between
    cov = {v: set() for v in verts}
    for u in verts:
        for v in adj[u]:
            if not any(w in adj[u] and v in adj[w] for w in adj[u]):
                cov[u].add(v)
    out = []
    def dfs(path):
        u = path[-1]
        if not cov[u]:
            out.append(tuple(path))
            return
        for w in sorted(cov[u]):
            path.append(w)
            dfs(path)
            path.pop()
    for v in sorted(verts):
        if not has_in[v]:
            dfs([v])
    return out


def build_qg(n_g, edges_g):
    """Build Q(G) for Theorem 1 (PROOF.md §2.1)."""
    verts = [("v", i) for i in range(n_g)]
    cov = []
    for ei, (x, y) in enumerate(edges_g):
        if x > y:
            x, y = y, x
        mAx = [(ei, "mAx", j) for j in range(3)]
        mAy = [(ei, "mAy", j) for j in range(3)]
        XY = [(ei, "XY", j) for j in range(6)]
        I2Ax = [(ei, "I2Ax", j) for j in range(9)]
        I1mAx = [(ei, "I1mAx", j) for j in range(6)]
        I1mXY = [(ei, "I1mXY", j) for j in range(12)]
        Ax = [(ei, "Ax", j) for j in range(3)]
        Ay = [(ei, "Ay", j) for j in range(3)]
        mXY = [(ei, "mXY", j) for j in range(6)]
        I1Ax = [(ei, "I1Ax", j) for j in range(18)]
        I2mAx = [(ei, "I2mAx", j) for j in range(3)]
        I1XY = [(ei, "I1XY", j) for j in range(24)]
        for blk in (mAx, mAy, XY, I2Ax, I1mAx, I1mXY, Ax, Ay, mXY, I1Ax, I2mAx, I1XY):
            verts.extend(blk)
        # Matched
        for j in range(3):
            cov.append((mAx[j], Ax[j])); cov.append((mAy[j], Ay[j]))
        for j in range(6):
            cov.append((XY[j], mXY[j]))
        # Complete bipartite
        def cb(A, B):
            for a in A:
                for b in B:
                    cov.append((a, b))
        cb([("v", x)], Ax); cb([("v", y)], Ay)
        cb(XY, Ax); cb(XY, Ay)
        cb(I2Ax, I1Ax); cb(I2Ax, Ax)
        cb(I1mAx, I2mAx); cb(mAx, I2mAx)
        cb(XY, I1XY); cb(I1mXY, mXY)
    rels = closure_edges(verts, cov)
    assert len(verts) == n_g + 96 * len(edges_g)
    assert poset_height(verts, rels) == 2
    return verts, rels


def solve_partial_kcol_rc2(verts, rels, weights):
    """Exact max-weight partial k-coloring via PySAT RC2 (weights = [w1, ..., wk], 0=uncolored)."""
    k = len(weights)
    wcnf = WCNF()
    v_id = {}
    top = 1
    for v in verts:
        for c in range(1, k + 1):
            v_id[(v, c)] = top; top += 1
        # At most one color
        row = [v_id[(v, c)] for c in range(1, k + 1)]
        for i in range(k):
            for j in range(i + 1, k):
                wcnf.append([-row[i], -row[j]])
        # Soft reward for color c
        for c in range(1, k + 1):
            wcnf.append([v_id[(v, c)]], weight=weights[c - 1])
    for u, v in rels:
        for c in range(1, k + 1):
            wcnf.append([-v_id[(u, c)], -v_id[(v, c)]])
    max_possible = sum(weights[0] for _ in verts)
    with RC2(wcnf, solver="cadical195") as rc2:
        model = set(rc2.compute())
        cost = rc2.cost
    # Recompute exact weight from model directly
    col = {}
    tot = 0
    for v in verts:
        picked = [c for c in range(1, k + 1) if v_id[(v, c)] in model]
        assert len(picked) <= 1
        c = picked[0] if picked else 0
        col[v] = c
        if c > 0:
            tot += weights[c - 1]
    for u, v in rels:
        assert not (col[u] > 0 and col[u] == col[v])
    return tot, col


def build_h2():
    x, xb = "x", "xb"
    mA1 = [f"mA1[{r}]" for r in range(2)]
    mA2 = [f"mA2[{r}]" for r in range(2)]
    XY = [f"XY[{r}]" for r in range(2)]
    I2A1 = [f"I2A1[{r}]" for r in range(5)]
    I1mA1 = [f"I1mA1[{r}]" for r in range(10)]
    I1mXY = [f"I1mXY[{r}]" for r in range(7)]
    A1 = [f"A1[{r}]" for r in range(2)]
    A2 = [f"A2[{r}]" for r in range(2)]
    mXY = [f"mXY[{r}]" for r in range(2)]
    I1A1 = [f"I1A1[{r}]" for r in range(10)]
    I2mA1 = [f"I2mA1[{r}]" for r in range(5)]
    I1XY = [f"I1XY[{r}]" for r in range(7)]
    verts = [x, xb] + mA1 + mA2 + XY + I2A1 + I1mA1 + I1mXY + A1 + A2 + mXY + I1A1 + I2mA1 + I1XY
    assert len(verts) == 58
    cov = []
    for r in range(2):
        cov.extend([(mA1[r], A1[r]), (mA2[r], A2[r]), (XY[r], mXY[r])])
    def cb(A, B):
        for a in A:
            for b in B:
                cov.append((a, b))
    cb([x], A1); cb([xb], A2)
    cb(XY, A1); cb(XY, A2)
    cb(I2A1, I1A1); cb(I2A1, A1)
    cb(I1mA1, I2mA1); cb(mA1, I2mA1)
    cb(XY, I1XY); cb(I1mXY, mXY)
    rels = closure_edges(verts, cov)
    assert poset_height(verts, rels) == 2
    return verts, rels


def build_h3():
    def blk(name, sz):
        return [f"{name}[{r}]" for r in range(sz)]
    A1, mA1 = blk("A1", 1), blk("mA1", 1)
    I3_1a, I2_1a, I1_1a = blk("I3_1a", 1), blk("I2_1a", 2), blk("I1_1a", 3)
    I3_1m, I2_1m, I1_1m = blk("I3_1m", 1), blk("I2_1m", 2), blk("I1_1m", 3)
    A2, mA2 = blk("A2", 1), blk("mA2", 1)
    I2_2a, I1_2a = blk("I2_2a", 2), blk("I1_2a", 3)
    I2_2m, I1_2m = blk("I2_2m", 2), blk("I1_2m", 3)
    A3, mA3 = blk("A3", 1), blk("mA3", 1)
    XYZ, m1, m2 = blk("XYZ", 1), blk("m1", 1), blk("m2", 1)
    I1_XYZ, I1_m1, I1_m2 = blk("I1_XYZ", 2), blk("I1_m1", 2), blk("I1_m2", 2)
    int_verts = (
        A1 + mA1 + I3_1a + I2_1a + I1_1a + I3_1m + I2_1m + I1_1m
        + A2 + mA2 + I2_2a + I1_2a + I2_2m + I1_2m
        + A3 + mA3
        + XYZ + m1 + m2 + I1_XYZ + I1_m1 + I1_m2
    )
    assert len(int_verts) == 37
    verts = ["a", "b", "c"] + int_verts
    cov = []
    def cb(A, B):
        for a in A:
            for b in B:
                cov.append((a, b))
    cb(I3_1a, I2_1a); cb(I2_1a, I1_1a); cb(I2_1a, A1)
    cb(I3_1m, I2_1m); cb(I2_1m, I1_1m); cb(I2_1m, mA1); cb(mA1, A1)
    cb(I2_2a, I1_2a); cb(I2_2a, A2)
    cb(I2_2m, I1_2m); cb(I2_2m, mA2); cb(mA2, A2)
    cb(mA3, A3)
    cb(XYZ, m1); cb(m1, m2); cb(XYZ, A1); cb(XYZ, A2); cb(XYZ, A3)
    cb(XYZ, I1_XYZ); cb(m1, I1_m1); cb(m2, I1_m2)
    cb(["a"], A1); cb(["b"], A2); cb(["c"], A3)
    rels = closure_edges(verts, cov)
    assert poset_height(verts, rels) == 4
    return int_verts, verts, rels


def verify_w4321_unichain_cover(verts, rels, unichains, exp_count):
    # W_{4,3,2,1} rows: L1={(0,0..3)}, L2={(1,0..2)}, L3={(2,0..1)}, L4={(3,0)}
    rows = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (3, 0)]
    all_pts = {(p, q) for p in rows for q in verts}
    rel_set = set(rels)
    covered = set()
    assert len(unichains) == exp_count
    for U in unichains:
        assert U
        ps = {p for p, _ in U}
        qs = {q for _, q in U}
        if len(qs) == 1:
            # Vertical unichain: distinct levels of W_{4,3,2,1}
            lvls = [p[0] for p, _ in U]
            assert len(lvls) == len(set(lvls))
        elif len(ps) == 1:
            # Horizontal unichain: chain in Q
            qlist = list(qs)
            for i in range(len(qlist)):
                for j in range(i + 1, len(qlist)):
                    assert (qlist[i], qlist[j]) in rel_set or (qlist[j], qlist[i]) in rel_set
        else:
            raise AssertionError(f"Not a unichain: {U}")
        covered.update(U)
    assert covered == all_pts, f"missing {len(all_pts - covered)} pts"


def check_lemma21_22_23_24():
    # 1. Verify U_2 (209 unichains) on W_{4,3,2,1} x H_2
    v2, r2 = build_h2()
    F = {
        (2, 1): [("XY[1]", "A1[0]")],
        (1, 1): [("XY[1]", "A2[1]"), ("I2A1[1]", "A1[0]")],
        (1, 2): [("XY[0]", "mXY[0]"), ("XY[1]", "mXY[1]"), ("I2A1[0]", "A1[0]"), ("I2A1[2]", "A1[1]"),
                 ("mA1[0]", "I2mA1[0]"), ("mA1[1]", "I2mA1[1]")],
        (0, 1): [("x", "A1[0]"), ("xb", "A2[1]"), ("mA1[1]", "A1[1]"), ("mA2[0]", "A2[0]")]
                + [(f"I2A1[{r}]", f"I1A1[{r}]") for r in range(5)]
                + [(f"I1mA1[{r}]", f"I2mA1[{r}]") for r in range(5)]
                + [("XY[0]", "I1XY[0]"), ("XY[1]", "I1XY[1]"), ("I1mXY[0]", "mXY[0]"), ("I1mXY[1]", "mXY[1]")],
        (0, 2): [("mA1[0]", "A1[0]"), ("mA1[1]", "A1[1]"), ("mA2[1]", "A2[1]")]
                + [(f"I2A1[{r}]", f"I1A1[{r+5}]") for r in range(3)]
                + [("I1mA1[5]", "I2mA1[0]"), ("I1mA1[6]", "I2mA1[1]"),
                   ("XY[0]", "I1XY[2]"), ("XY[1]", "I1XY[3]"), ("I1mXY[2]", "mXY[0]"), ("I1mXY[3]", "mXY[1]")],
        (0, 3): [("mA1[0]", "A1[0]"), ("XY[1]", "I1XY[4]")],
    }
    unichains2 = []
    used_row_q = set()
    for p, pairs in F.items():
        seen_q = set()
        for a, b in pairs:
            assert (a, b) in r2, (p, a, b)
            assert a not in seen_q and b not in seen_q
            seen_q.update([a, b])
            unichains2.append([(p, a), (p, b)])
            used_row_q.update([(p, a), (p, b)])
    rows = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (3, 0)]
    for q in v2:
        by_lvl = [[p for p in rows if p[0] == lv and (p, q) not in used_row_q] for lv in range(4)]
        c_q = max(len(bl) for bl in by_lvl)
        for t in range(c_q):
            unichains2.append([(by_lvl[lv][t], q) for lv in range(4) if t < len(by_lvl[lv])])
    verify_w4321_unichain_cover(v2, r2, unichains2, 209)

    # 2. Verify U_3 (124 unichains) on W_{4,3,2,1} x H_3^int
    iv3, v3, r3 = build_h3()
    chains_h3 = [
        ["I3_1m[0]", "I2_1m[0]", "mA1[0]", "A1[0]"],
        ["XYZ[0]", "m1[0]", "m2[0]", "I1_m2[0]"],
        ["I3_1a[0]", "I2_1a[0]", "I1_1a[0]"],
        ["I2_2m[0]", "mA2[0]", "A2[0]"],
        ["I2_1m[1]", "I1_1m[0]"],
        ["I2_1a[1]", "I1_1a[1]"],
        ["I2_2m[1]", "I1_2m[0]"],
        ["I2_2a[0]", "I1_2a[0]"],
        ["I2_2a[1]", "I1_2a[1]"],
        ["mA3[0]", "A3[0]"],
        ["I1_1m[1]"], ["I1_1m[2]"], ["I1_1a[2]"], ["I1_2m[1]"], ["I1_2m[2]"],
        ["I1_2a[2]"], ["I1_m2[1]"], ["I1_m1[0]"], ["I1_m1[1]"], ["I1_XYZ[0]"], ["I1_XYZ[1]"],
    ]
    assert sum(len(ch) for ch in chains_h3) == 37
    assert {q for ch in chains_h3 for q in ch} == set(iv3)
    V = [[(0,0),(1,0),(2,0),(3,0)], [(0,1),(1,1),(2,1)], [(0,2),(1,2)], [(0,3)]]
    unichains3 = []
    for D in chains_h3:
        ell = len(D)
        for q in D:
            for t in range(5 - ell):
                unichains3.append([(p, q) for p in V[t]])
        for t in range(5 - ell, 4):
            for p in V[t]:
                unichains3.append([(p, q) for q in D])
    verify_w4321_unichain_cover(iv3, r3, unichains3, 124)
    print("  Lemma 2.1 (explicit 209-unichain U_2 & 124-unichain U_3 verified cell-by-cell): PASS")

    # 3. Verify Lemma 2.2 exact rational fractional dual f on H_2 and H_3 (with attachment chains!)
    def f2_of(q):
        if q in ("x", "xb"):
            return (Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0))
        if q.startswith("I1"):
            return (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
        if q.startswith("I2"):
            return (Fraction(0), Fraction(1), Fraction(0), Fraction(0))
        if q.startswith("A1") or q.startswith("mA1"):
            return (Fraction(1, 2), Fraction(0), Fraction(1, 2), Fraction(0))
        if q.startswith("A2") or q.startswith("mA2"):
            return (Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0))
        if q.startswith("XY") or q.startswith("mXY"):
            return (Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0))
        raise ValueError(q)

    def f3_of(q):
        if q in ("a", "b", "c"):
            return (Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0))
        if q.startswith("I1"):
            return (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
        if q.startswith("I2"):
            return (Fraction(0), Fraction(1), Fraction(0), Fraction(0))
        if q.startswith("I3"):
            return (Fraction(0), Fraction(0), Fraction(1), Fraction(0))
        if q.startswith("A1") or q.startswith("mA1"):
            return (Fraction(1, 2), Fraction(0), Fraction(0), Fraction(1, 2))
        if q.startswith("A2") or q.startswith("mA2"):
            return (Fraction(1, 2), Fraction(0), Fraction(1, 2), Fraction(0))
        if q.startswith("A3") or q.startswith("mA3"):
            return (Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0))
        if q.startswith("XYZ") or q.startswith("m1") or q.startswith("m2"):
            return (Fraction(0), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3))
        raise ValueError(q)

    mu = (4, 3, 2, 1)
    tot2 = sum((sum(mu[i] * f2_of(q)[i] for i in range(4)) for q in v2), Fraction(0))
    assert tot2 == 209
    for q in v2:
        assert sum(f2_of(q)) == 1
    for D in all_maximal_chains(v2, r2):
        for i in range(4):
            assert sum((f2_of(q)[i] for q in D), Fraction(0)) <= 1
    tot3 = sum((sum(mu[i] * f3_of(q)[i] for i in range(4)) for q in iv3), Fraction(0))
    assert tot3 == 124
    for q in iv3:
        assert sum(f3_of(q)) == 1
    for D in all_maximal_chains(v3, r3):
        for i in range(4):
            assert sum((f3_of(q)[i] for q in D), Fraction(0)) <= 1
    print("  Lemma 2.2 (exact Fraction dual f: H_2=209, H_3^int=124, ALL maximal chains <= 1): PASS")

    # 4. Verify Lemma 2.3 (H_2: ALL 25 pairs (c(x), c(xb)) in {0..4}^2!)
    for cx, cxb in product(range(5), repeat=2):
        # Add forced constraints via dummy pinned? Simpler: solve exact RC2 with fixed cx, cxb!
        wcnf = WCNF()
        v_id = {}
        top = 1
        for v in v2:
            for c in range(1, 5):
                v_id[(v, c)] = top; top += 1
            row = [v_id[(v, c)] for c in range(1, 5)]
            for i in range(4):
                for j in range(i + 1, 4):
                    wcnf.append([-row[i], -row[j]])
            for c in range(1, 5):
                wcnf.append([v_id[(v, c)]], weight=mu[c - 1])
        for u, v in r2:
            for c in range(1, 5):
                wcnf.append([-v_id[(u, c)], -v_id[(v, c)]])
        for nm, val in (("x", cx), ("xb", cxb)):
            if val == 0:
                for c in range(1, 5):
                    wcnf.append([-v_id[(nm, c)]])
            else:
                wcnf.append([v_id[(nm, val)]])
        with RC2(wcnf, solver="cadical195") as rc2:
            model = set(rc2.compute())
        tot = sum(mu[c - 1] for v in v2 for c in range(1, 5) if v_id[(v, c)] in model)
        assert tot <= 209
        assert (tot == 209) == ((cx, cxb) in ((1, 2), (2, 1))), ((cx, cxb), tot)
    print("  Lemma 2.3 (H_2 exhaustive 25/25 (c(x), c(xb)) pairs: ==209 iff {(1,2),(2,1)}): PASS")

    # 5. Verify Lemma 2.4 (H_3: ALL 8 triples (c(a), c(b), c(c)) in {1, 2}^3!)
    for ca, cb, cc in product((1, 2), repeat=3):
        wcnf = WCNF()
        v_id = {}
        top = 1
        for v in iv3:
            for c in range(1, 5):
                v_id[(v, c)] = top; top += 1
            row = [v_id[(v, c)] for c in range(1, 5)]
            for i in range(4):
                for j in range(i + 1, 4):
                    wcnf.append([-row[i], -row[j]])
            for c in range(1, 5):
                wcnf.append([v_id[(v, c)]], weight=mu[c - 1])
        for u, v in r3:
            if u in ("a", "b", "c"):
                fc = {"a": ca, "b": cb, "c": cc}[u]
                wcnf.append([-v_id[(v, fc)]])
            else:
                for c in range(1, 5):
                    wcnf.append([-v_id[(u, c)], -v_id[(v, c)]])
        with RC2(wcnf, solver="cadical195") as rc2:
            model = set(rc2.compute())
        tot = sum(mu[c - 1] for v in iv3 for c in range(1, 5) if v_id[(v, c)] in model)
        assert tot <= 124
        assert (tot == 124) == ((ca, cb, cc) != (1, 1, 1)), ((ca, cb, cc), tot)
    print("  Lemma 2.4 (H_3 exhaustive 8/8 triples in {1,2}^3: ==124 iff !=(1,1,1)): PASS")


def check_theorem1_mis():
    # Exact check of Claim 1.1 on K2, P3, C3, C4, K4!
    graphs = [
        ("K2", 2, [(0, 1)], 1),
        ("P3", 3, [(0, 1), (1, 2)], 2),
        ("C3", 3, [(0, 1), (1, 2), (2, 0)], 1),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 1),
    ]
    for name, ng, eg, alpha in graphs:
        verts, rels = build_qg(ng, eg)
        opt, _ = solve_partial_kcol_rc2(verts, rels, (3, 2, 1))
        want = 2 * ng + 249 * len(eg) + alpha
        assert opt == want, f"{name}: opt={opt} != {want}"
        print(f"  Theorem 1 Claim 1.1 {name:3s} (|Q|={len(verts):3d}): alpha(W_321 x Q)={opt} == 2n+249m+{alpha}: PASS")


def check_p9_v_gap():
    # Quick exact check on Theorem 1 raw product sanity for K1 (1 edge): no, verify exact Claim 1.1 on raw W_{3,2,1} x Q(K2)!
    # Q(K2) has 98 verts -> 588 product verts, 3,000+ edges; verify alpha(G_W321 □ G_Q(K2)) = 2*2 + 249*1 + 1 = 254!
    verts, rels = build_qg(2, [(0, 1)])
    W321 = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)]
    prod_v = [(p, q) for p in W321 for q in verts]
    wcnf = WCNF()
    vid = {pv: i + 1 for i, pv in enumerate(prod_v)}
    for pv in prod_v:
        wcnf.append([vid[pv]], weight=1)
    # Vertical edges (same q, different level of W_321)
    for q in verts:
        for i in range(len(W321)):
            for j in range(i + 1, len(W321)):
                if W321[i][0] != W321[j][0]:
                    wcnf.append([-vid[(W321[i], q)], -vid[(W321[j], q)]])
    # Horizontal edges (same p, comparable in Q)
    for p in W321:
        for u, v in rels:
            wcnf.append([-vid[(p, u)], -vid[(p, v)]])
    with RC2(wcnf, solver="cadical195") as rc2:
        model = set(rc2.compute())
    raw_alpha = sum(1 for pv in prod_v if vid[pv] in model)
    assert raw_alpha == 254, raw_alpha
    print(f"  Theorem 1 RAW product graph G_W321 □ G_Q(K2) ({len(prod_v)} verts, zero Prop.1): alpha={raw_alpha} == 254: PASS")


def main():
    check_lemma21_22_23_24()
    check_theorem1_mis()
    check_p9_v_gap()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
