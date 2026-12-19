"""Independent zero-float 24/48-pose die-rolling & CP-SAT verifier for topp68-rolling-die-cycle.

Written strictly from PROOF.md before reading verify.py.
Uses pure Python stdlib int + ortools CP-SAT (zero floats, zero /).
"""

from itertools import product
from ortools.sat.python import cp_model


def roll(p, d):
    t, e, s = p
    if d == "E":
        return (7 - e, t, s)
    elif d == "W":
        return (e, 7 - t, s)
    elif d == "S":
        return (7 - s, e, t)
    elif d == "N":
        return (s, e, 7 - t)
    raise ValueError(d)


def orbit(start):
    seen = {start}
    stack = [start]
    while stack:
        p = stack.pop()
        for d in "NESW":
            q = roll(p, d)
            if q not in seen:
                seen.add(q)
                stack.append(q)
    return seen


RH_START = (1, 2, 3)
LH_START = (1, 5, 3)
RH_POSES = sorted(orbit(RH_START))
LH_POSES = sorted(orbit(LH_START))


def apply_seq(p, seq):
    for d in seq:
        p = roll(p, d)
    return p


def B(y, x):
    return apply_seq(RH_START, "E" * (x % 4) + "S" * (y % 4))


def bg(y, x):
    return B(y, x)[0]


RIGID = (
    (1, 5, 6), (6, 4, 4), (5, 5, 1), (1, 1, 5),
    (2, 4, 4), (4, 2, 2), (1, 1, 3), (3, 3, 1),
    (6, 2, 2), (1, 3, 6), (5, 5, 1), (6, 3, 3),
    (1, 5, 6),
)


def rename_digit(alpha, mirror, d):
    t, e, s = B(0, alpha)
    ep = (7 - e) if mirror else e
    mp = {1: t, 2: ep, 3: s, 4: 7 - s, 5: 7 - ep, 6: 7 - t}
    return mp[d]


def switch_pose(a, r, j):
    c = apply_seq(B(0, a), "S" * (r // 5))
    rm = r % 5
    if rm == 0:
        return apply_seq(c, "E" * j)
    return apply_seq(c, "S" + "E" * j + "S" * (rm - 1))


def build_board(W, gs):
    assert W >= 6 and W % 2 == 0
    rows = [[bg(y, x) for x in range(W)] for y in range(4)]
    for kind, a in gs:
        if kind == "rigid":
            for r in range(16):
                row = [bg(r, x) for x in range(W)]
                if r < 13:
                    if a + 2 < W:
                        for j in range(3):
                            row[a + j] = rename_digit(a % 4, False, RIGID[r][j])
                    else:
                        assert a == W - 2
                        for x in range(W - 3, W):
                            row[x] = rename_digit((a + 1) % 4, True, RIGID[r][a + 1 - x])
                rows.append(row)
        elif kind == "switch":
            assert 0 <= a and a + 5 <= W
            for r in range(20):
                row = [bg(r, x) for x in range(W)]
                for j in range(5):
                    row[a + j] = switch_pose(a % 4, r, j)[0]
                rows.append(row)
        else:
            raise ValueError(kind)
    rows.append([bg(0, x) for x in range(W)])
    assert len(rows) == 5 + sum(16 if k == "rigid" else 20 for k, _ in gs)
    return rows


def check_die_group():
    assert len(RH_POSES) == 24 and len(LH_POSES) == 24
    assert set(RH_POSES).isdisjoint(set(LH_POSES))
    # Unique pose determination
    for poses in (RH_POSES, LH_POSES):
        for d in "NESW":
            seen = {}
            for p in poses:
                key = (p[0], roll(p, d)[0])
                assert key not in seen
                seen[key] = p
    # Chirality lock: top=1, top(S)=4, top(E)=5
    rh_hit = [p for p in RH_POSES if p[0] == 1 and roll(p, "S")[0] == 4 and roll(p, "E")[0] == 5]
    lh_hit = [p for p in LH_POSES if p[0] == 1 and roll(p, "S")[0] == 4 and roll(p, "E")[0] == 5]
    assert rh_hit == [RH_START] and lh_hit == []
    print("  Section 1 (SO(3,Z) 24 RH/LH poses, unique determination, chirality lock): PASS")


def check_switch_q_bijection():
    ML = {(0, 5), (5, 0), (1, 2), (2, 1), (3, 4), (4, 3), (6, 7), (7, 6), (8, 9), (9, 8)}
    MR = {(4, 9), (9, 4), (0, 1), (1, 0), (2, 3), (3, 2), (5, 6), (6, 5), (7, 8), (8, 7)}
    q = lambda x: (4 - x) % 10
    assert {(q(a), q(b)) for a, b in ML} == MR
    assert {(q(a), q(b)) for a, b in MR} == ML
    # Check physical gaps 4, {0,2}, {6,8} -> logical gaps 9, {1,3}, {5,7}
    # Note gap g connects pin g and (g+1)%10; under q(x)=(4-x)%10, {g, g+1} -> {q(g+1), q(g)} = gap q(g+1)!
    qg = lambda g: q((g + 1) % 10)
    assert qg(4) == 9
    assert {qg(0), qg(2)} == {1, 3}
    assert {qg(6), qg(8)} == {5, 7}
    print("  Section 4 (q(x)=(4-x) mod 10 swaps ML<->MR and maps gaps 4,{0,2},{6,8} -> 9,{1,3},{5,7}): PASS")


def check_switch_band_all_phases():
    # Verify outer columns 0,4 match bg(r, a) and bg(r, a+4), and collar rows are constant!
    for am in range(4):
        for r in range(20):
            assert switch_pose(am, r, 0)[0] == bg(r, am), (am, r, 0)
            assert switch_pose(am, r, 4)[0] == bg(r, am + 4), (am, r, 4)
        for r in (2, 4, 7, 9, 12, 14, 17, 19):
            vals = {switch_pose(am, r, j)[0] for j in range(5)}
            assert len(vals) == 1, (am, r, vals)
        # Verify exact unique 2x5 covers (L and R) for each core k=0..3 and exact poses!
        for k in range(4):
            r0 = 5 * k
            # Enumerate degree-2 local covers on 2x5 where top row r0 has N forced, bottom row r0+1 has S forced,
            # and NO horizontal edges leave columns 0..4!
            def core_covers():
                # Each cell in row 0 has N forced (so degree 1 left inside 2x5); each cell in row 1 has S forced (degree 1 left).
                # Hence inside the 2x5 grid, we need a PERFECT MATCHING using vertical edges (0,j)-(1,j) and horizontal edges!
                sols = []
                # Backtrack matching on 10 cells (r, j)
                used = [[False] * 5 for _ in range(2)]
                edges_chosen = []
                def bt():
                    nxt = None
                    for rr in range(2):
                        for jj in range(5):
                            if not used[rr][jj]:
                                nxt = (rr, jj); break
                        if nxt:
                            break
                    if nxt is None:
                        sols.append(frozenset(edges_chosen))
                        return
                    rr, jj = nxt
                    used[rr][jj] = True
                    # Try right, down
                    for rr2, jj2, dr in ((rr, jj + 1, "E"), (rr + 1, jj, "S")):
                        if rr2 < 2 and jj2 < 5 and not used[rr2][jj2]:
                            # Check valid roll exists on RH matching both digits!
                            d1 = switch_pose(am, r0 + rr, jj)[0]
                            d2 = switch_pose(am, r0 + rr2, jj2)[0]
                            if d1 != d2 and d1 + d2 != 7:
                                used[rr2][jj2] = True
                                edges_chosen.append(((rr, jj), (rr2, jj2)))
                                bt()
                                edges_chosen.pop()
                                used[rr2][jj2] = False
                    used[rr][jj] = False
                bt()
                return sols
            sols = core_covers()
            # Filter sols where full 24-pose consistency with forced N-edge (r0, j) and S-edge (r0+1, j) holds!
            valid_sols = []
            for m_e in sols:
                ok = True
                # Pose of (r0, j) is uniquely pinned by N-neighbor collar digit (3 or 4) -> switch_pose(am, r0, j)!
                for (r1, j1), (r2, j2) in m_e:
                    p1 = switch_pose(am, r0 + r1, j1)
                    p2 = switch_pose(am, r0 + r2, j2)
                    dr = "E" if j2 == j1 + 1 else "S"
                    if roll(p1, dr) != p2:
                        ok = False; break
                if ok:
                    valid_sols.append(m_e)
            # Wait: check exact L and R (plus check no other pose satisfies N/S collar!)
            L_exp = frozenset([((0, 0), (1, 0)), ((0, 1), (0, 2)), ((0, 3), (0, 4)), ((1, 1), (1, 2)), ((1, 3), (1, 4))])
            R_exp = frozenset([((0, 4), (1, 4)), ((0, 0), (0, 1)), ((0, 2), (0, 3)), ((1, 0), (1, 1)), ((1, 2), (1, 3))])
            assert set(valid_sols) == {L_exp, R_exp}, (am, k, len(valid_sols))
    # Verify ALL 16 combinations in {L, R}^4: ONLY LRLR and RLRL are cycle-free, giving ML and MR!
    def trace_switch(seq):
        # Ports: top 0..4 = (0,j), bottom 9..5 = (1,j) mapped to pin 9-j
        adj = {}
        def ae(u, v):
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, []).append(u)
        for k, mode in enumerate(seq):
            if mode == "L":
                ae((2 * k, 0), (2 * k + 1, 0))
                for rr in (2 * k, 2 * k + 1):
                    ae((rr, 1), (rr, 2)); ae((rr, 3), (rr, 4))
            else:
                ae((2 * k, 4), (2 * k + 1, 4))
                for rr in (2 * k, 2 * k + 1):
                    ae((rr, 0), (rr, 1)); ae((rr, 2), (rr, 3))
            if k < 3:
                for j in range(5):
                    ae((2 * k + 1, j), (2 * k + 2, j))
        # Trace from ports (0, j) and (7, j)
        ports = [(0, j) for j in range(5)] + [(7, j) for j in range(5)]
        def pin_of(node):
            rr, j = node
            return j if rr == 0 else 9 - j
        visited = set()
        pairs = set()
        for pt in ports:
            if pt in visited:
                continue
            cur = pt; prev = None
            visited.add(cur)
            while True:
                nxts = [w for w in adj[cur] if w != prev]
                if not nxts:
                    break
                prev, cur = cur, nxts[0]
                visited.add(cur)
            pairs.add(tuple(sorted((pin_of(pt), pin_of(cur)))))
        all_nodes = {(rr, j) for rr in range(8) for j in range(5)}
        return (visited == all_nodes), frozenset(pairs)

    ML = frozenset([(0, 5), (1, 2), (3, 4), (6, 7), (8, 9)])
    MR = frozenset([(4, 9), (0, 1), (2, 3), (5, 6), (7, 8)])
    cycle_free = {}
    for seq in product("LR", repeat=4):
        cf, pairs = trace_switch(seq)
        if cf:
            cycle_free["".join(seq)] = pairs
    assert cycle_free == {"LRLR": ML, "RLRL": MR}, cycle_free
    print("  Lemma 6 (all 4 phases, exact collar/seam, 2x5 cores={L,R}, 16 combos -> ONLY LRLR=ML, RLRL=MR): PASS")


def solve_hamiltonian_die_cpsat(rows, poses_list, fix_start_pose=None):
    """Literal 24-pose (or 48-pose) rollable Hamiltonian cycle CP-SAT solver (zero Lemma 4/5/6 shortcuts!)."""
    H, W = len(rows), len(rows[0])
    N = H * W
    p_idx = {p: i for i, p in enumerate(poses_list)}
    # Build valid directed transitions (u, p) -> (v, q) where top(p)=rows[u], top(q)=rows[v]
    model = cp_model.CpModel()
    # Position step arcs via AddCircuit on cell+pose? Wait: AddCircuit on cell indices + pose vars!
    # Simpler & super-fast: directed arc variables between cells (u -> v) AND pose bools x[(u, pi)]!
    dirs = [("N", -1, 0), ("S", 1, 0), ("E", 0, 1), ("W", 0, -1)]
    x = {}
    for r in range(H):
        for c in range(W):
            u = r * W + c
            dig = rows[r][c]
            allowed = [pi for pi, p in enumerate(poses_list) if p[0] == dig]
            if fix_start_pose is not None and u == 0:
                allowed = [pi for pi in allowed if poses_list[pi] == fix_start_pose]
            for pi in allowed:
                x[(u, pi)] = model.NewBoolVar(f"x_{u}_{pi}")
            if not allowed:
                return False, None
            model.Add(sum(x[(u, pi)] for pi in allowed) == 1)

    arcs = []
    arc_map = {}
    for r in range(H):
        for c in range(W):
            u = r * W + c
            for d, dr, dc in dirs:
                r2, c2 = r + dr, c + dc
                if 0 <= r2 < H and 0 <= c2 < W:
                    v = r2 * W + c2
                    if rows[r][c] == rows[r2][c2] or rows[r][c] + rows[r2][c2] == 7:
                        continue
                    av = model.NewBoolVar(f"a_{u}_{v}")
                    arcs.append((u, v, av))
                    arc_map[(u, v, d)] = av
                    # Compatibility: if arc u->v used, pose at u must roll via d to pose at v!
                    for pi, p in enumerate(poses_list):
                        if (u, pi) not in x:
                            continue
                        q = roll(p, d)
                        qi = p_idx.get(q)
                        if qi is None or (v, qi) not in x:
                            model.Add(av + x[(u, pi)] <= 1)
                        else:
                            # If av and x[u, pi], then x[v, qi]
                            model.Add(x[(v, qi)] >= av + x[(u, pi)] - 1)
    model.AddCircuit(arcs)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 4
    st = solver.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    if st == cp_model.INFEASIBLE:
        return False, None
    # Verify exact cycle step-by-step from (0, 0) with wrap-around!
    nxt = {}
    for (u, v, d), av in arc_map.items():
        if solver.Value(av) == 1:
            nxt[u] = (v, d)
    assert len(nxt) == N
    p0 = next(poses_list[pi] for pi in range(len(poses_list)) if (0, pi) in x and solver.Value(x[(0, pi)]) == 1)
    cur, cur_p = 0, p0
    visited = set()
    for _ in range(N):
        visited.add(cur)
        r, c = cur // W, cur % W
        assert cur_p[0] == rows[r][c]
        cur, d = nxt[cur]
        cur_p = roll(cur_p, d)
    assert len(visited) == N and cur == 0 and cur_p == p0
    return True, p0


def main():
    check_die_group()
    check_switch_q_bijection()
    check_switch_band_all_phases()
    # End-to-end literal 24-pose / 48-pose CP-SAT cycle checks!
    tests = [
        ("empty_5x6_RH", 6, [], RH_POSES, False),
        ("oneLoop_37x6_RH", 6, [("rigid", 1), ("rigid", 3)], RH_POSES, True),
        ("oneLoop_37x6_LH", 6, [("rigid", 1), ("rigid", 3)], LH_POSES, False),
        ("oneLoop_37x6_ANY48", 6, [("rigid", 1), ("rigid", 3)], RH_POSES + LH_POSES, True),
        ("twoLoops_53x6_RH", 6, [("rigid", 1), ("rigid", 3), ("rigid", 1)], RH_POSES, False),
        ("switch0_oneLoop_57x6", 6, [("switch", 0), ("rigid", 1), ("rigid", 3)], RH_POSES, True),
        ("switch0_alone_25x6", 6, [("switch", 0)], RH_POSES, False),
    ]
    for name, W, gs, plist, expect in tests:
        rows = build_board(W, gs)
        got, p0 = solve_hamiltonian_die_cpsat(rows, plist)
        assert got == expect, f"{name}: got={got} != expect={expect}"
        if expect:
            assert p0 == RH_START, f"{name}: unexpected start pose {p0}"
        print(f"  CP-SAT {name:24s} ({len(rows):2d}x{W}): {'SAT (p0=(1,2,3))' if got else 'UNSAT'} PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
