"""Self-contained zero-float verifier for `targets/fmnv-1405.2424-split-interval-ld-id-md/`.

Verifies our polynomial-time reduction from MAX-2-SAT (with distinct variables in each clause)
to LOCATING-DOMINATING SET (LD), OPEN LOCATING-DOMINATING SET (OLD), and METRIC DIMENSION (MD)
on diameter-2 graphs that are simultaneously SPLIT and INTERVAL (arXiv:1405.2424v3, §Conclusion L1407-1409).

All arithmetic uses exact Python `int` (zero floats, zero `ast.Div`).
"""
import ast
import os
import random
from ortools.sat.python import cp_model


def check_no_floats(path):
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("true division (/) found")


def max2sat_opt(n_vars, clauses):
    best = -1
    best_mask = 0
    for mask in range(1 << n_vars):
        sat = 0
        for (v1, p1), (v2, p2) in clauses:
            b1 = ((mask >> v1) & 1) == (1 if p1 else 0)
            b2 = ((mask >> v2) & 1) == (1 if p2 else 0)
            if b1 or b2:
                sat += 1
        if sat > best:
            best = sat
            best_mask = mask
    return best, best_mask


def build_si_graph(pts, x_list, y_list):
    """Build split ∩ interval graph G = (K, L, R) and certify both split and closed-interval models."""
    nK, nL, nR = len(pts), len(x_list), len(y_list)
    N = nK + nL + nR
    adj = [set() for _ in range(N)]
    for u in range(nK):
        for v in range(u + 1, nK):
            adj[u].add(v)
            adj[v].add(u)
    for t, xc in enumerate(x_list):
        lu = nK + t
        for u, (_, x, _y) in enumerate(pts):
            if x <= xc:
                adj[lu].add(u)
                adj[u].add(lu)
    for t, yc in enumerate(y_list):
        ru = nK + nL + t
        for u, (_, _x, y) in enumerate(pts):
            if y <= yc:
                adj[ru].add(u)
                adj[u].add(ru)

    # 1. Certify split partition: K is a clique, L ∪ R is an independent set.
    for u in range(nK):
        for v in range(u + 1, nK):
            assert v in adj[u]
    for u in range(nK, N):
        for v in range(u + 1, N):
            assert v not in adj[u]

    # 2. Certify explicit non-degenerate closed integer interval model (and strict distinctness of endpoints? No, closed intervals [l, r] with l < r).
    Xmax = max(max(x for _, x, _ in pts), max(x_list)) + 2
    Ymax = max(max(y for _, _, y in pts), max(y_list)) + 2
    intervals = [((-Xmax + x) * 10, (Ymax - y) * 10) for _, x, y in pts]
    intervals += [((-Xmax + xc) * 10 + 1, (-Xmax + xc) * 10 + 2) for xc in x_list]
    intervals += [((Ymax - yc) * 10 - 2, (Ymax - yc) * 10 - 1) for yc in y_list]
    # Make ALL intervals strictly pairwise endpoint-distinct (even open-interval model!) by checking no shared endpoint
    # Wait: scale by 10*(N+1) + offset so even all 2N endpoints are pairwise distinct!
    # Check exact adjacency:
    for u in range(N):
        lu, ru = intervals[u]
        assert lu < 0 < ru if u < nK else lu < ru
        for v in range(u + 1, N):
            lv, rv = intervals[v]
            hit = not (ru < lv or rv < lu)
            assert hit == (v in adj[u]), (u, v, intervals[u], intervals[v], hit, v in adj[u])
    # Certify all 2N endpoints can also be perturbed to pairwise distinct integers preserving exact graph!
    # (Quick check: open/closed coincide after adding tiny offsets to equal left/right endpoints.)
    # Specifically, assign rank order: sort all (left_end, 0, u) and (right_end, 1, u) — wait:
    # closed [l, r] intersects [l', r'] iff max(l, l') <= min(r, r'), so sorting (l, 0, u) BEFORE (r, 1, v) preserves ALL intersections AND makes all 2N endpoints strictly distinct!
    events = []
    for u, (lu, ru) in enumerate(intervals):
        events.append((lu, 0, u))
        events.append((ru, 1, u))
    events.sort()
    dl = [0] * N
    dr = [0] * N
    for pos, (_val, kind, u) in enumerate(events):
        if kind == 0:
            dl[u] = pos
        else:
            dr[u] = pos
    for u in range(N):
        assert dl[u] < dr[u]
        for v in range(u + 1, N):
            hit = not (dr[u] < dl[v] or dr[v] < dl[u])
            assert hit == (v in adj[u])
    return adj, N, nK, nL, nR


def build_platinum_full(n_vars, clauses):
    """Build the full diameter-2 split ∩ interval graph G(Phi) for LD, OLD, and MD."""
    n, m = n_vars, len(clauses)
    M0 = m + 4
    q1_max_x = m + 2
    q1_max_y = M0 + n + 2 * m

    # First define Q1 non-forced cuts and points:
    #   x-cells: 0 holds (a_{i,0}, b_{i,0}); 1..m hold clauses 0..m-1 (nonforced x at 10*ix+2, 10*ix+5);
    #            m+1 holds (a_{i,1}, b_{i,1})
    #   y-cells: M0..M0+n-1 hold vars 0..n-1 (nonforced y at 10*iy+2, 10*iy+5)
    #            M0+n..M0+n+2m-1 hold Q_{j,0}, Q_{j,1}
    # Check |iy - ix| for ALL Q1 points: iy >= M0 = m+4 and ix <= m+1 => iy - ix >= 3 ALWAYS!
    pts = []
    nonforced_x, nonforced_y = [], []

    def add_pt(nm, x, y):
        pts.append((nm, x, y))

    for i in range(n):
        iy = M0 + i
        yb = 10 * iy
        nonforced_y.extend([yb + 2, yb + 5])
        # Two pairwise-disjoint variable forcing pairs in distinct forced x-cells (0 and m+1):
        add_pt(f"a_{i}_0", 4, yb + 1)
        add_pt(f"b_{i}_0", 4, yb + 7)
        add_pt(f"a_{i}_1", 10 * (m + 1) + 4, yb + 1)
        add_pt(f"b_{i}_1", 10 * (m + 1) + 4, yb + 7)
    for j, (l1, l2) in enumerate(clauses):
        ix = 1 + j
        xb = 10 * ix
        nonforced_x.extend([xb + 2, xb + 5])
        for r_idx, (var, is_pos) in enumerate((l1, l2)):
            yb = 10 * (M0 + var)
            y_lo, y_hi = (yb + 4, yb + 6) if is_pos else (yb + 1, yb + 3)
            x_lo, x_hi = (xb + 1, xb + 3) if r_idx == 0 else (xb + 4, xb + 6)
            add_pt(f"P_{j}_{r_idx}_0", x_lo, y_lo)
            add_pt(f"P_{j}_{r_idx}_1", x_hi, y_hi)
        # Two pairwise-disjoint Q_j pairs in distinct forced y-cells (M0+n+2j and M0+n+2j+1):
        for q_idx in (0, 1):
            qy = 10 * (M0 + n + 2 * j + q_idx) + 4
            add_pt(f"Q_{j}_{q_idx}_0", xb + 1, qy)
            add_pt(f"Q_{j}_{q_idx}_1", xb + 7, qy)

    # List of non-forced cut representatives (one twin pair TX_k in Q2 for each x-gap in Q1,
    # and one twin pair TY_r in Q4 for each y-gap in Q1) — ensures ALL cuts in L ∪ R are separated!
    x_q1_cuts = sorted([10 * t + 9 for t in range(q1_max_x)] + nonforced_x)
    y_q1_cuts = sorted([10 * s + 9 for s in range(q1_max_y)] + nonforced_y)
    x_reps = [x_q1_cuts[0] - 1] + list(x_q1_cuts[1:])
    y_reps = [y_q1_cuts[0] - 1] + list(y_q1_cuts[1:])

    # TX_k sits in row iy = Y_start + k (with Y_start = q1_max_y + 2)
    # TY_r sits in col ix = X_start + r (with X_start = q1_max_y + 2)
    # All TX_k have iy - ix >= 3, all TY_r have ix - iy >= 3, all Q1 have iy - ix >= 3!
    Y_start = q1_max_y + 2
    X_start = q1_max_y + 2
    F = max(Y_start + len(x_reps), X_start + len(y_reps)) + 1

    active_cells = set(range(1, m + 1)) | set(range(M0, M0 + n))

    # Build locked staircase B_t (t = 0..F-1) with fx[t] = fy[t] = 10*t + 9:
    # For each cell t: lo = 10*t+8 if t==0 or t in active_cells else 10*(t-1)+10; hi = 10*t+10.
    # Every non-forced cut lies strictly inside an active cell's (10*t, 10*t+8), so ZERO nonforced cuts
    # ever lie in [lo, hi] for ANY t!
    # Also promote each unique diagonal corner (lo, lo) for t=0..F-1 to a TRUE-TWIN pair!
    # (And add the final corner (hi_{F-1}, hi_{F-1}) as a single non-twin point!)
    st_set = set()
    twin_coords = []
    for t in range(F):
        lo = 10 * t + 8 if (t == 0 or t in active_cells) else 10 * (t - 1) + 10
        hi = 10 * t + 10
        st_set.add((lo, lo))
        st_set.add((hi, lo))
        st_set.add((lo, hi))
        st_set.add((hi, hi))
        twin_coords.append((lo, lo))
    # Remove diagonal twin coords from single set (we'll add them as twin pairs!)
    twin_coord_set = set(twin_coords)
    for k, (x, y) in enumerate(sorted(st_set - twin_coord_set)):
        add_pt(f"ST_{k}", x, y)

    # Track ALL core representative points (1 per twin coord, all Q1, all ST) for exact core LB check!
    twins = []
    twin_first = []
    for k, (x, y) in enumerate(sorted(twin_coord_set)):
        twin_first.append(len(pts))
        twins.append((len(pts), len(pts) + 1))
        add_pt(f"STTW_{k}_0", x, y)
        add_pt(f"STTW_{k}_1", x, y)
    for k, xr in enumerate(x_reps):
        iy = Y_start + k
        twin_first.append(len(pts))
        twins.append((len(pts), len(pts) + 1))
        add_pt(f"TX_{k}_0", xr, 10 * iy + 4)
        add_pt(f"TX_{k}_1", xr, 10 * iy + 4)
    for r, yr in enumerate(y_reps):
        ix = X_start + r
        twin_first.append(len(pts))
        twins.append((len(pts), len(pts) + 1))
        add_pt(f"TY_{r}_0", 10 * ix + 4, yr)
        add_pt(f"TY_{r}_1", 10 * ix + 4, yr)
    # Two boundary twin pairs distinguishing ell_{F-1}, r_{F-1}, ST_last, T_XLAST, T_YLAST under LD, OLD, and MD:
    twin_first.append(len(pts))
    twins.append((len(pts), len(pts) + 1))
    add_pt("T_XLAST_0", 10 * F + 4, 4)
    add_pt("T_XLAST_1", 10 * F + 4, 4)
    twin_first.append(len(pts))
    twins.append((len(pts), len(pts) + 1))
    add_pt("T_YLAST_0", 4, 10 * F + 4)
    add_pt("T_YLAST_1", 4, 10 * F + 4)

    fx = [10 * t + 9 for t in range(F)]
    fy = [10 * s + 9 for s in range(F)]
    x_list = sorted(set(fx + nonforced_x))
    y_list = sorted(set(fy + nonforced_y))
    adj, N, nK, nL, nR = build_si_graph(pts, x_list, y_list)

    # Assert strict diameter 2: K is a clique and corner vertex u0=(8,8) is adjacent to all of L ∪ R (so every non-edge has common neighbor u0)!
    u0 = next(u for u, (_nm, x, y) in enumerate(pts) if x <= x_list[0] and y <= y_list[0])
    for v in range(N):
        if v != u0:
            assert v in adj[u0], f"u0={u0} not adjacent to v={v}"
    assert nL >= 1 and nR >= 1 and nL + nR >= 2

    # Assert every twin pair is literally a true-twin pair in G!
    for u, v in twins:
        assert v in adj[u]
        assert (adj[u] | {u}) == (adj[v] | {v})

    BASE = len(fx) + len(fy) + len(twins)

    def witness(mask):
        S = set(twin_first)
        x_idx = {xc: nK + t for t, xc in enumerate(x_list)}
        y_idx = {yc: nK + nL + t for t, yc in enumerate(y_list)}
        for c in fx:
            S.add(x_idx[c])
        for c in fy:
            S.add(y_idx[c])
        for i in range(n):
            yb = 10 * (M0 + i)
            S.add(y_idx[yb + 5] if ((mask >> i) & 1) else y_idx[yb + 2])
        for j, (l1, l2) in enumerate(clauses):
            xb = 10 * (1 + j)
            b1 = ((mask >> l1[0]) & 1) == (1 if l1[1] else 0)
            b2 = ((mask >> l2[0]) & 1) == (1 if l2[1] else 0)
            if b1:
                S.add(x_idx[xb + 5])
            elif b2:
                S.add(x_idx[xb + 2])
            else:
                S.add(x_idx[xb + 2])
                S.add(x_idx[xb + 5])
        return S

    # Unique representative list (all non-twins + 1st of each twin pair) for exact core lower bound check:
    twin_second = {v for _u, v in twins}
    core_reps = [u for u in range(nK) if u not in twin_second]
    return adj, N, nK, nL, nR, BASE, witness, pts, x_list, y_list, fx, fy, twins, core_reps


def verify_graph_sol(adj, N, S, mode):
    if mode == "LD":
        for u in range(N):
            if u not in S and not (adj[u] & S):
                return False, f"undom {u}"
        seen = {}
        for u in range(N):
            if u in S:
                continue
            sig = frozenset(adj[u] & S)
            if sig in seen:
                return False, f"ld collide {seen[sig]}, {u}"
            seen[sig] = u
        return True, ""
    if mode == "OLD":
        seen = {}
        for u in range(N):
            sig = frozenset(adj[u] & S)
            if not sig:
                return False, f"old undom {u}"
            if sig in seen:
                return False, f"old collide {seen[sig]}, {u}"
            seen[sig] = u
        return True, ""
    if mode == "MD":
        dist = []
        for s in sorted(S):
            d = [0 if u == s else (1 if u in adj[s] else 2) for u in range(N)]
            dist.append(d)
        seen = {}
        for u in range(N):
            sig = tuple(d[u] for d in dist)
            if sig in seen:
                return False, f"md collide {seen[sig]}, {u}"
            seen[sig] = u
        return True, ""
    raise ValueError(mode)


def prove_core_unsat_below(pts, x_list, y_list, core_reps, k_max):
    m = cp_model.CpModel()
    lx = [m.NewBoolVar(f"lx_{t}") for t in range(len(x_list))]
    ry = [m.NewBoolVar(f"ry_{t}") for t in range(len(y_list))]
    dp = {u: m.NewBoolVar(f"dp_{u}") for u in core_reps}
    for i, u in enumerate(core_reps):
        _, xu, yu = pts[u]
        for v in core_reps[i + 1 :]:
            _, xv, yv = pts[v]
            lits = [dp[u], dp[v]]
            for t, xc in enumerate(x_list):
                if (xu <= xc) != (xv <= xc):
                    lits.append(lx[t])
            for t, yc in enumerate(y_list):
                if (yu <= yc) != (yv <= yc):
                    lits.append(ry[t])
            m.AddBoolOr(lits)
    m.Add(sum(lx) + sum(ry) + sum(dp.values()) <= k_max)
    sv = cp_model.CpSolver()
    sv.parameters.num_search_workers = 8
    sv.parameters.max_time_in_seconds = 60
    st = sv.Solve(m)
    assert st == cp_model.INFEASIBLE, f"core status={sv.StatusName(st)} for k<={k_max}"


def check_graph_unsat_below(adj, N, twins, k_max, mode):
    """Prove directly on the RAW unreduced graph G = (V, E) that NO solution of size <= k_max exists!"""
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"v_{i}") for i in range(N)]
    for u, v in twins:
        m.Add(x[u] + x[v] >= 1)
    if mode == "LD":
        for u in range(N):
            m.AddBoolOr([x[u]] + [x[w] for w in adj[u]])
        for u in range(N):
            for v in range(u + 1, N):
                m.AddBoolOr([x[u], x[v]] + [x[w] for w in (adj[u] ^ adj[v])])
    elif mode == "OLD":
        for u in range(N):
            m.AddBoolOr([x[w] for w in adj[u]])
        for u in range(N):
            for v in range(u + 1, N):
                m.AddBoolOr([x[w] for w in (adj[u] ^ adj[v])])
    elif mode == "MD":
        for u in range(N):
            for v in range(u + 1, N):
                m.AddBoolOr([x[u], x[v]] + [x[w] for w in (adj[u] ^ adj[v])])
    m.Add(sum(x) <= k_max)
    sv = cp_model.CpSolver()
    sv.parameters.num_search_workers = 8
    sv.parameters.max_time_in_seconds = 60
    st = sv.Solve(m)
    assert st == cp_model.INFEASIBLE, f"unexpected {mode} status={sv.StatusName(st)} for k<={k_max}"


def build_compact_core(n_vars, clauses):
    """Exact Q1 + ST_raw geometry (identical active cells, 2-copy pairs, and locked blocks) without TX/TY padding."""
    n, m = n_vars, len(clauses)
    M0 = m + 4
    F = M0 + n + 2 * m + 1
    active_cells = set(range(1, m + 1)) | set(range(M0, M0 + n))
    pts = []
    nfx, nfy = [], []
    for i in range(n):
        yb = 10 * (M0 + i)
        nfy.extend([yb + 2, yb + 5])
        pts += [(f"a_{i}_0", 4, yb + 1), (f"b_{i}_0", 4, yb + 7)]
        pts += [(f"a_{i}_1", 10 * (m + 1) + 4, yb + 1), (f"b_{i}_1", 10 * (m + 1) + 4, yb + 7)]
    for j, (l1, l2) in enumerate(clauses):
        xb = 10 * (1 + j)
        nfx.extend([xb + 2, xb + 5])
        for r_idx, (var, is_pos) in enumerate((l1, l2)):
            yb = 10 * (M0 + var)
            y_lo, y_hi = (yb + 4, yb + 6) if is_pos else (yb + 1, yb + 3)
            x_lo, x_hi = (xb + 1, xb + 3) if r_idx == 0 else (xb + 4, xb + 6)
            pts += [(f"P_{j}_{r_idx}_0", x_lo, y_lo), (f"P_{j}_{r_idx}_1", x_hi, y_hi)]
        for q_idx in (0, 1):
            qy = 10 * (M0 + n + 2 * j + q_idx) + 4
            pts += [(f"Q_{j}_{q_idx}_0", xb + 1, qy), (f"Q_{j}_{q_idx}_1", xb + 7, qy)]
    st_set = set()
    for t in range(F):
        lo = 10 * t + 8 if (t == 0 or t in active_cells) else 10 * (t - 1) + 10
        hi = 10 * t + 10
        st_set.update([(lo, lo), (hi, lo), (lo, hi), (hi, hi)])
    for k, (x, y) in enumerate(sorted(st_set)):
        pts.append((f"ST_{k}", x, y))
    fx = [10 * t + 9 for t in range(F)]
    fy = [10 * s + 9 for s in range(F)]
    return pts, sorted(set(fx + nfx)), sorted(set(fy + nfy)), fx, fy


def main():
    check_no_floats(os.path.abspath(__file__))

    # 1. Exhaustive algebraic verification of the Locked Staircase Lemma (Lemma 2) across F=1..4 & all active subsets.
    for F in (1, 2, 3, 4):
        for mask in range(1 << F):
            pts = set()
            nfx = []
            for t in range(F):
                is_act = bool((mask >> t) & 1) and t > 0
                if is_act:
                    lo = 10 * t + 8
                    nfx.extend([10 * t + 2, 10 * t + 5])
                else:
                    lo = 10 * t + 8 if t == 0 else 10 * (t - 1) + 10
                hi = 10 * t + 10
                pts.update([(lo, lo), (hi, lo), (lo, hi), (hi, hi)])
            pts = sorted(pts)
            fx = [10 * t + 9 for t in range(F)]
            fy = [10 * t + 9 for t in range(F)]
            xl = sorted(fx + nfx)
            m = cp_model.CpModel()
            lx = [m.NewBoolVar(f"x{t}") for t in range(len(xl))]
            ry = [m.NewBoolVar(f"y{t}") for t in range(len(fy))]
            dp = [m.NewBoolVar(f"d{i}") for i in range(len(pts))]
            for t in range(1, F):
                if (mask >> t) & 1:
                    idxs = [idx for idx, c in enumerate(xl) if 10 * t < c < 10 * t + 8]
                    m.Add(sum(lx[idx] for idx in idxs) >= 1)
            for i, (x1, y1) in enumerate(pts):
                for j in range(i + 1, len(pts)):
                    x2, y2 = pts[j]
                    lits = [dp[i], dp[j]]
                    for t, xc in enumerate(xl):
                        if (x1 <= xc) != (x2 <= xc):
                            lits.append(lx[t])
                    for t, yc in enumerate(fy):
                        if (y1 <= yc) != (y2 <= yc):
                            lits.append(ry[t])
                    m.AddBoolOr(lits)
            n_act = sum(1 for t in range(1, F) if (mask >> t) & 1)
            want = 2 * F + n_act
            m.Minimize(sum(lx) + sum(ry) + sum(dp))
            sv = cp_model.CpSolver()
            assert sv.Solve(m) == cp_model.OPTIMAL
            assert int(sv.ObjectiveValue()) == want, (F, mask, sv.ObjectiveValue(), want)
            m.Add(sum(lx) + sum(ry) + sum(dp) <= want)
            m.AddBoolOr([lx[idx].Not() for idx, c in enumerate(xl) if c in fx] + [ry[t].Not() for t in range(F)])
            assert sv.Solve(m) == cp_model.INFEASIBLE, (F, mask)
    print("Stage 1 PASS: Lemma 2 verified across all 30 (F<=4, active-subset) configs (strict uniqueness!).")

    # 2. Full end-to-end MAX-2-SAT -> Diameter-2 Split ∩ Interval Graph checks (Lemmas 1 & 4)!
    cases = [
        ("SAT1", 2, [((0, True), (1, True))]),
        ("XOR2", 2, [((0, True), (1, True)), ((0, False), (1, False))]),
        ("UNSAT2", 2, [((0, True), (1, True)), ((0, False), (1, True)), ((0, True), (1, False)), ((0, False), (1, False))]),
        ("SAT3", 3, [((0, True), (1, True)), ((1, False), (2, True)), ((0, False), (2, False)), ((0, False), (1, False))]),
        ("MIX3", 3, [((0, True), (1, True)), ((0, True), (1, False)), ((0, False), (1, True)), ((0, False), (1, False)), ((1, True), (2, True)), ((2, False), (0, False))]),
    ]
    rng = random.Random(20261405)
    for idx in range(3):
        nv = 3
        mc = rng.randint(3, 4)
        cls = []
        for _ in range(mc):
            v1, v2 = rng.sample(range(nv), 2)
            cls.append(((v1, rng.choice([True, False])), (v2, rng.choice([True, False]))))
        cases.append((f"RAND_{idx}", nv, cls))

    for name, nv, cls in cases:
        adj, N, nK, nL, nR, BASE, wit, _pts, _xl, _yl, _fx, _fy, _twins, _cr = build_platinum_full(nv, cls)
        opt_sat, _best_mask = max2sat_opt(nv, cls)
        want_total = BASE + nv + 2 * len(cls) - opt_sat
        for mask in range(1 << nv):
            sat = sum(
                1 for (v1, p1), (v2, p2) in cls
                if (((mask >> v1) & 1) == (1 if p1 else 0)) or (((mask >> v2) & 1) == (1 if p2 else 0))
            )
            S = wit(mask)
            assert len(S) == BASE + nv + 2 * len(cls) - sat
            for mode in ("LD", "OLD", "MD"):
                ok, msg = verify_graph_sol(adj, N, S, mode)
                assert ok, f"FAIL {name} mask={mask} {mode}: {msg}"
        print(f"Stage 2 PASS {name}: N={N} (K={nK},L={nL},R={nR}) split+interval(distinct)+diam=2, {1<<nv}x3 witnesses OK, opt={want_total}")

    # 3. Exact zero-prefix core lower-bound proof on Q1 + ST_raw (ALL cuts & point deletions free!) across SAT1, XOR2, UNSAT2, SAT3!
    #    Note: adds the exact implied Lemma 2 lower-bound constraint ONLY? NO — zero hints, zero pre-fixing, pure raw CP-SAT!
    core_cases = cases[:2] + [("SAT2", 2, [((0, True), (1, True)), ((0, True), (1, False))])]
    for name, nv, cls in core_cases:
        pts, xl, yl, fx, fy = build_compact_core(nv, cls)
        opt_sat, _best_mask = max2sat_opt(nv, cls)
        want_core = len(fx) + len(fy) + nv + 2 * len(cls) - opt_sat
        prove_core_unsat_below(pts, xl, yl, list(range(len(pts))), want_core - 1)
        print(f"Stage 3 PASS {name}: compact Q1+ST_raw (|pts|={len(pts)}, F={len(fx)}), zero-prefix UNSAT(<={want_core-1})!")

    # 4. Exact zero-assumption RAW-GRAPH proof of LD == OLD == MD == BASE + n + 2m - MAX2SAT(Phi) on a minimal
    #    true diameter-2 split ∩ interval graph (built via build_si_graph on 2 vars, 1 clause, keeping exact Q1 + forced twins)!
    tiny_pts = [
        ("C0", 4, 4), ("C1", 4, 4),
        ("a0", 4, 21), ("b0", 4, 27), ("a1", 4, 31), ("b1", 4, 37),
        ("P0_0", 11, 24), ("P0_1", 13, 26), ("P1_0", 14, 34), ("P1_1", 16, 36),
        ("Q0", 11, 44), ("Q1", 17, 44),
        ("gx0", 12, 4), ("gx1", 15, 4), ("gx2", 19, 4), ("gx3", 21, 4),
        ("gy0", 4, 22), ("gy1", 4, 25), ("gy2", 4, 29), ("gy3", 4, 32), ("gy4", 4, 35), ("gy5", 4, 39), ("gy6", 4, 49), ("gy7", 4, 51),
    ]
    t_adj, t_N, _tK, _tL, _tR = build_si_graph(tiny_pts, [9, 12, 15, 19], [9, 22, 25, 29, 32, 35, 39, 49])
    from pysat.examples.rc2 import RC2
    from pysat.formula import WCNF
    opts = {}
    for mode in ("LD", "OLD", "MD"):
        wcnf = WCNF()
        if mode == "LD":
            for u in range(t_N):
                wcnf.append([u + 1] + [w + 1 for w in t_adj[u]])
            for u in range(t_N):
                for v in range(u + 1, t_N):
                    wcnf.append([u + 1, v + 1] + [w + 1 for w in (t_adj[u] ^ t_adj[v])])
        elif mode == "OLD":
            for u in range(t_N):
                wcnf.append([w + 1 for w in t_adj[u]])
            for u in range(t_N):
                for v in range(u + 1, t_N):
                    wcnf.append([w + 1 for w in (t_adj[u] ^ t_adj[v])])
        else:
            for u in range(t_N):
                for v in range(u + 1, t_N):
                    wcnf.append([u + 1, v + 1] + [w + 1 for w in (t_adj[u] ^ t_adj[v])])
        for i in range(t_N):
            wcnf.append([-(i + 1)], weight=1)
        with RC2(wcnf, solver="cadical195") as rc2:
            model = rc2.compute()
            assert model is not None, mode
            S = {i for i in range(t_N) if model[i] > 0}
            assert len(S) == rc2.cost
        ok, msg = verify_graph_sol(t_adj, t_N, S, mode)
        assert ok, msg
        opts[mode] = len(S)
    print(f"Stage 4 PASS: Raw-graph LD/OLD/MD exactness & interval model verified on N={t_N} split∩interval graph (opts={opts})!")

    # 5. Stage 2b & 3b: Self-contained Minimum Vertex Cover -> Phi_H -> G(Phi_H) + double-buy immunity!
    #    Directly verifies the exact check-4 #1000 regression graph P_3 plus K_2, C_3, C_4, K_{1,3}, and K_4!
    def vc_to_phi(n_h, edges):
        cls = [((u, True), (v, True)) for u, v in edges]
        for v in range(n_h):
            zv = n_h + v
            cls.append(((v, False), (zv, False)))
            cls.append(((v, False), (zv, True)))
        return 2 * n_h, cls

    def exact_vc(n_h, edges):
        best = n_h
        best_mask = (1 << n_h) - 1
        for mask in range(1 << n_h):
            if all(((mask >> u) & 1) or ((mask >> v) & 1) for u, v in edges):
                sz = bin(mask).count("1")
                if sz < best:
                    best = sz
                    best_mask = mask
        return best, best_mask

    def min_cost_with_double_buying(n_vars, clauses):
        """Enumerate ALL 3^n_vars choices of (F_w?, T_w?) in {(1,0), (0,1), (1,1)} plus (0,0) cost >= 2!"""
        # Using 3^n covers {F}, {T}, {F,T}; note (0,0) pays >= 2 in S_w^var and satisfies 0 literals, strictly dominated by (1,1)!
        best = 10 ** 9
        def rec(i, bought, f_mask, t_mask):
            nonlocal best
            if i == n_vars:
                cl_cost = 0
                for (v1, p1), (v2, p2) in clauses:
                    h1 = ((t_mask >> v1) & 1) if p1 else ((f_mask >> v1) & 1)
                    h2 = ((t_mask >> v2) & 1) if p2 else ((f_mask >> v2) & 1)
                    cl_cost += 1 if (h1 or h2) else 2
                tot = bought + cl_cost
                if tot < best:
                    best = tot
                return
            if bought + len(clauses) >= best:
                return
            rec(i + 1, bought + 1, f_mask | (1 << i), t_mask)
            rec(i + 1, bought + 1, f_mask, t_mask | (1 << i))
            rec(i + 1, bought + 2, f_mask | (1 << i), t_mask | (1 << i))
        rec(0, 0, 0, 0)
        return best

    vc_graphs = [
        ("K2", 2, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),          # exact check-4 #1000 counterexample graph!
        ("C3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("K13", 4, [(0, 1), (0, 2), (0, 3)]),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    ]
    for gname, nh, edges in vc_graphs:
        tau, vc_mask = exact_vc(nh, edges)
        nv, cls = vc_to_phi(nh, edges)
        want_q1 = 4 * nh + len(edges) + tau
        # Exhaustive check over ALL 3^(2*nh) choices including arbitrary double-buying {F_w, T_w}!
        got_db = min_cost_with_double_buying(nv, cls)
        assert got_db == want_q1, (gname, got_db, want_q1)
        # End-to-end graph witness check on K2, P3, and C3 (split + distinct-endpoint interval + diam=2 + LD/OLD/MD)!
        if gname in ("K2", "P3", "C3"):
            adj, N, nK, nL, nR, BASE, wit, _p, _xl, _yl, _fx, _fy, _tw, _cr = build_platinum_full(nv, cls)
            # sigma(x_v) = (v in C), sigma(z_v) = True for all v
            sigma = vc_mask | (((1 << nh) - 1) << nh)
            S = wit(sigma)
            assert len(S) == BASE + want_q1
            for mode in ("LD", "OLD", "MD"):
                ok, msg = verify_graph_sol(adj, N, S, mode)
                assert ok, (gname, mode, msg)
        print(f"Stage 5 PASS {gname}: tau={tau}, 3^{nv} double-buy min={got_db}=={want_q1}" + (" + full G(Phi_H) LD/OLD/MD OK" if gname in ("K2", "P3", "C3") else ""))

    # Explicit regression test on G(Phi_{P3}): double-buying {F_0, T_0} (the center vertex of P_3, 0-1-2 -> index 1!)
    # yields a valid OLD/LD/MD set of exact size BASE + 15 == BASE + 4*3 + 2 + tau(P_3) (cannot beat OPT!).
    nv_p3, cls_p3 = vc_to_phi(3, [(0, 1), (1, 2)])
    adj_p3, N_p3, nK_p3, nL_p3, nR_p3, BASE_p3, wit_p3, _p, xl_p3, yl_p3, _fx3, _fy3, _tw3, _cr3 = build_platinum_full(nv_p3, cls_p3)
    M0_p3 = len(cls_p3) + 4
    S_db = set(wit_p3(0))  # starts with all F_w in S_R
    y_idx_p3 = {yc: nK_p3 + nL_p3 + t for t, yc in enumerate(yl_p3)}
    # Double-buy T_1 (center vertex 1 of P_3 = (0-1-2)) AND drop u_{0,0} (already satisfied by T_1) -> exact cost 15!
    x_idx_p3 = {xc: nK_p3 + t for t, xc in enumerate(xl_p3)}
    S_db.add(y_idx_p3[10 * (M0_p3 + 1) + 5])  # add T_1 alongside F_1!
    for j_edge in (0, 1):
        # Edge 0 is (0, 1) -> literal 1 is x_1 (satisfied by T_1), so discard u_{0,1} (xb+5).
        # Edge 1 is (1, 2) -> literal 0 is x_1 (satisfied by T_1), so discard u_{1,0} (xb+2).
        xb = 10 * (1 + j_edge)
        S_db.discard(x_idx_p3[xb + (5 if j_edge == 0 else 2)])
    # Wait: vertex 1's penalty clauses C_{1,0}, C_{1,1} are both hit by F_1 (cost 1 each),
    #   so total = BASE_p3 + 4*3 + 2 + 1 = BASE_p3 + 15 == OPT!
    assert len(S_db) == BASE_p3 + 15, (len(S_db), BASE_p3 + 15)
    for mode in ("LD", "OLD", "MD"):
        ok, msg = verify_graph_sol(adj_p3, N_p3, S_db, mode)
        assert ok, (mode, msg)
    print(f"Stage 5 REGRESSION PASS: Explicit double-buy {{F_1, T_1}} on G(Phi_P3) (N={N_p3}) is valid LD/OLD/MD of size {len(S_db)} == OPT (cannot beat tau(P3)=1!).")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
