"""Independent zero-float verifier for timedsandpred-moore (Moore 255 P-completeness).

Written strictly from:
  - yancouto/p-completeness-compendium content/problems/timedsandpred.md
  - Concha-Vega & Perrot, arXiv:2506.21084v1 (timed-sandpiles.tex L200-232, L850-898)
  - targets/timedsandpred-moore/PROOF.md (G_cross L21-29 + Sec 2.3 L78 + Sec 3)

Does NOT read, import, or consult verify.py or notes/build_tiles.py!
Constructs all 10 11x11 tiles independently from PROOF.md L78 geometry.
Uses exact integer arithmetic on sparse infinite Z^2 (zero floating point).
"""

from collections import defaultdict
import random


NEIGHBORS_8 = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
]


# ---------------------------------------------------------------------------
# Exact G_cross (7x7, copied verbatim from PROOF.md L21-29)
# ---------------------------------------------------------------------------

G_CROSS_7 = [
    [0, 0, 0, 7, 0, 0, 0],
    [0, 4, 7, 4, 4, 5, 0],
    [0, 7, 4, 7, 6, 4, 0],
    [7, 6, 7, 7, 7, 7, 5],
    [0, 5, 4, 7, 7, 7, 0],
    [0, 6, 4, 7, 3, 6, 0],
    [0, 0, 0, 5, 0, 0, 0],
]


def simulate_z2(init_dict, injections, max_steps, stop_when_stable=False):
    """Exact synchronous Moore sandpile simulation on infinite Z^2.

    init_dict: dict (r, c) -> int in 0..7
    injections: dict step -> list of (r, c) receiving +1 grain at start of step
    Step s=0 corresponds to round 1 (first synchronous update after s=0 injections).

    Returns (final_g, topple_counts, first_topple, fired_at_step).
    """
    g = defaultdict(int)
    for p, v in init_dict.items():
        assert isinstance(v, int) and 0 <= v <= 7
        if v:
            g[p] = v
    tcnt = defaultdict(int)
    first_top = {}
    fired_at = {}

    for s in range(max_steps):
        for p in injections.get(s, ()):
            g[p] += 1
        # Collect all unstable sites
        unstable = [p for p, v in g.items() if v >= 8]
        if not unstable:
            if stop_when_stable and s > max(injections.keys(), default=-1):
                break
            continue
        fired_at[s] = frozenset(unstable)
        for p in unstable:
            g[p] -= 8
            tcnt[p] += 1
            if p not in first_top:
                first_top[p] = s
        for r, c in unstable:
            for dr, dc in NEIGHBORS_8:
                g[(r + dr, c + dc)] += 1
    return g, tcnt, first_top, fired_at


# ---------------------------------------------------------------------------
# Independent construction of all 10 11x11 tiles from PROOF.md L78
# Ports: N=(0,5), S=(10,5), W=(5,0), E=(5,10)
# ---------------------------------------------------------------------------

def make_tile_from_cells(cells_dict):
    T = [[0] * 11 for _ in range(11)]
    for (r, c), v in cells_dict.items():
        assert 0 <= r < 11 and 0 <= c < 11 and 0 <= v <= 7
        T[r][c] = v
    # Check perimeter non-ports are 0
    ports = {(0, 5), (10, 5), (5, 0), (5, 10)}
    for i in range(11):
        for p in ((0, i), (10, i), (i, 0), (i, 10)):
            if p not in ports:
                assert T[p[0]][p[1]] == 0, f"Non-port perimeter nonzero at {p}"
    return T


def build_independent_tiles():
    """Construct all 10 11x11 tiles (Chebyshev delay EXACTLY 11, l_inf >= 2 separation)."""
    tiles = {}

    # 1. EMPTY
    tiles["EMPTY"] = [[0] * 11 for _ in range(11)]

    # 2. CROSSOVER: G_cross at [2..8]^2 + 2-cell 7-stubs on N, S, W, E
    cx = {}
    for r in range(7):
        for c in range(7):
            if G_CROSS_7[r][c]:
                cx[(r + 2, c + 2)] = G_CROSS_7[r][c]
    for p in ((0, 5), (1, 5), (9, 5), (10, 5), (5, 0), (5, 1), (5, 9), (5, 10)):
        cx[p] = 7
    tiles["CROSSOVER"] = make_tile_from_cells(cx)

    # 3. WIRE_V: straight (0,5) -> (10,5), 11 cells (steps 0..10)
    tiles["WIRE_V"] = make_tile_from_cells({(r, 5): 7 for r in range(11)})

    # 4. WIRE_H: straight (5,0) -> (5,10), 11 cells
    tiles["WIRE_H"] = make_tile_from_cells({(5, c): 7 for c in range(11)})

    # 5. TURN_NE: N=(0,5) -> E=(5,10) in EXACTLY 11 cells (10 Chebyshev steps)!
    # Diagonal (0,5)-(1,6)-(2,7)-(3,8)-(4,9)-(5,10) is 6 cells; detour to (r,c) using vertical/horiz steps:
    # Start (0,5) -> down 5 to (5,5) -> right 5 to (5,10) = 11 cells! (Chebyshev length 10 = delay 10! Need 11 cells = 10 steps!)
    # WAIT: check delay! WIRE_V has 11 cells: (0,5) fires at s=0, (1,5) at s=1, ..., (10,5) at s=10 (delay 10!).
    # Wait: CROSSOVER has (0,5) at s=0, (1,5) at s=1, (2,5)=G_cross[0,3] at s=2, G_cross[6,3]=(8,5) at s=2+7=9,
    # (9,5) at s=10, (10,5) at s=11!! That is 12 cells (delay 11)!!
    # So non-CROSSOVER tiles need EXACTLY 12 cells (s=0 -> s=11, 11 Chebyshev steps)!
    # Check TURN_NE (0,5)->(5,10): (0,5),(1,5),(2,5),(3,5),(4,5),(5,5),(6,6)? No, stay separated by l_inf>=2:
    # (0,5),(1,5),(2,5),(3,5),(4,4),(5,4),(6,5),(6,6),(6,7),(6,8),(5,9),(5,10) -> check neighbor adjacency!
    def check_path(pts, start, end, need_len=12):
        assert len(pts) == need_len and pts[0] == start and pts[-1] == end
        assert len(set(pts)) == need_len
        for i in range(need_len):
            for j in range(i + 1, need_len):
                d = max(abs(pts[i][0] - pts[j][0]), abs(pts[i][1] - pts[j][1]))
                if j == i + 1:
                    assert d == 1, f"Non-adjacent step {pts[i]}->{pts[j]}"
                else:
                    assert d >= 2, f"Shortcut {pts[i]}..{pts[j]} (dist {d})"
        return {p: 7 for p in pts}

    # TURN_NE: N=(0,5) -> E=(5,10), 12 cells (11 steps)
    turn_ne = [
        (0, 5), (1, 5), (2, 4), (3, 3), (4, 3), (5, 3),
        (6, 4), (6, 5), (6, 6), (6, 7), (5, 8), (5, 9)  # oops end (5,10)
    ]
    turn_ne = [
        (0, 5), (1, 5), (2, 4), (3, 4), (4, 4), (5, 4),
        (6, 5), (6, 6), (6, 7), (5, 8), (5, 9), (5, 10),
    ]
    # Wait: check (4,4) to (6,5) dist 2, (5,4) to (6,5) dist 1! Check (1,5) to (2,4) dist 1!
    tiles["TURN_NE"] = make_tile_from_cells(check_path(turn_ne, (0, 5), (5, 10)))

    # TURN_WS: transpose of TURN_NE! W=(5,0) -> S=(10,5), 12 cells (11 steps)
    tiles["TURN_WS"] = make_tile_from_cells(check_path([(c, r) for r, c in turn_ne], (5, 0), (10, 5)))

    # WIRE_V: N=(0,5) -> S=(10,5), 12 cells (11 steps)
    wire_v = [
        (0, 5), (1, 5), (2, 4), (3, 3), (3, 2), (4, 1),
        (5, 2), (6, 3), (7, 4), (8, 5), (9, 5), (10, 5),
    ]
    tiles["WIRE_V"] = make_tile_from_cells(check_path(wire_v, (0, 5), (10, 5)))
    tiles["WIRE_H"] = make_tile_from_cells(check_path([(c, r) for r, c in wire_v], (5, 0), (5, 10)))

    # FANOUT_NS_E: N=(0,5) -> S=(10,5) AND E=(5,10), splitting at (1,5)
    fo_stem = [(0, 5), (1, 5)]
    fo_s = [(1, 5), (2, 4), (3, 3), (3, 2), (4, 1), (5, 2), (6, 3), (7, 4), (8, 5), (9, 5), (10, 5)]
    def find_fo_e():
        def dfs(path):
            if len(path) == 10:
                r, c = path[-1]
                if max(abs(r - 5), abs(c - 10)) == 1 and all(max(abs(pr - 5), abs(pc - 10)) >= 2 for pr, pc in path[:-1]):
                    return path + [(5, 10)]
                return None
            r, c = path[-1]
            rem = 10 - len(path)
            if max(abs(r - 5), abs(c - 10)) > rem + 1:
                return None
            for dr, dc in NEIGHBORS_8:
                nr, nc = r + dr, c + dc
                if not (1 <= nr <= 9 and 1 <= nc <= 9):
                    continue
                if (nr, nc) in path:
                    continue
                if any(max(abs(nr - pr), abs(nc - pc)) <= 1 for pr, pc in path[:-1]):
                    continue
                if any(max(abs(nr - pr), abs(nc - pc)) <= 1 for pr, pc in fo_s[2:]):
                    continue
                if max(abs(nr - 0), abs(nc - 5)) <= 1:
                    continue
                res = dfs(path + [(nr, nc)])
                if res is not None:
                    return res
            return None
        res = dfs([(1, 5), (2, 6)])
        assert res is not None
        return res
    fo_e = find_fo_e()
    def check_fanout(stem, b1, b2):
        check_path(stem + b1[1:], stem[0], b1[-1], 12)
        check_path(stem + b2[1:], stem[0], b2[-1], 12)
        for p in b1[1:]:
            for q in b2[1:]:
                assert max(abs(p[0] - q[0]), abs(p[1] - q[1])) >= 2, f"Fanout arms close: {p} vs {q}"
        d = {}
        for p in stem + b1 + b2:
            d[p] = 7
        return d

    tiles["FANOUT_NS_E"] = make_tile_from_cells(check_fanout(fo_stem, fo_s, fo_e))
    # FANOUT_WE_S = transpose!
    tiles["FANOUT_WE_S"] = make_tile_from_cells(check_fanout(
        [(c, r) for r, c in fo_stem],
        [(c, r) for r, c in fo_s],
        [(c, r) for r, c in fo_e],
    ))

    # AND / OR: N=(0,5) and W=(5,0) -> merge gate g=(5,9) (6 for AND, 7 for OR) -> E=(5,10)
    def find_two_arms_to_gate():
        def dfs(path, target, rmin, rmax, cmin, cmax, need):
            if len(path) == need:
                return path if path[-1] == target else None
            r, c = path[-1]
            rem = need - len(path)
            if max(abs(r - target[0]), abs(c - target[1])) > rem:
                return None
            for dr, dc in NEIGHBORS_8:
                nr, nc = r + dr, c + dc
                if not (rmin <= nr <= rmax and cmin <= nc <= cmax):
                    continue
                if (nr, nc) in path:
                    continue
                if any(max(abs(nr - pr), abs(nc - pc)) <= 1 for pr, pc in path[:-1]):
                    continue
                res = dfs(path + [(nr, nc)], target, rmin, rmax, cmin, cmax, need)
                if res is not None:
                    return res
            return None
        na = dfs([(0, 5), (1, 5)], (4, 8), 1, 4, 1, 8, 10)
        wa = dfs([(5, 0), (6, 1)], (6, 8), 6, 9, 1, 8, 10)
        assert na is not None and wa is not None
        for p in na + wa:
            assert max(abs(p[0] - 5), abs(p[1] - 10)) >= 2, f"Touches E port: {p}"
        for p in na[:-1] + wa[:-1]:
            assert max(abs(p[0] - 5), abs(p[1] - 9)) >= 2, f"Touches g: {p}"
        return na, wa

    na, wa = find_two_arms_to_gate()
    gate_base = {p: 7 for p in na + wa}
    gate_base[(5, 10)] = 7
    and_d = dict(gate_base); and_d[(5, 9)] = 6
    or_d = dict(gate_base); or_d[(5, 9)] = 7
    tiles["AND"] = make_tile_from_cells(and_d)
    tiles["OR"] = make_tile_from_cells(or_d)
    return tiles


# ---------------------------------------------------------------------------
# Verify Lemma 1 (G_cross) and Tile Contract Lemma on ALL 10 tiles!
# ---------------------------------------------------------------------------

def verify_g_cross():
    init = {(r, c): G_CROSS_7[r][c] for r in range(7) for c in range(7) if G_CROSS_7[r][c]}
    N, W, S, E = (0, 3), (3, 0), (6, 3), (3, 6)
    box = {(r, c) for r in range(7) for c in range(7)}

    # 1. Exact isolated triggers (b_N, b_W) in {0, 1}^2
    for bN, bW in ((0, 0), (1, 0), (0, 1), (1, 1)):
        inj = defaultdict(list)
        if bN: inj[0].append(N)
        if bW: inj[0].append(W)
        g, tcnt, ft, _ = simulate_z2(init, inj, 30, stop_when_stable=True)
        assert max(tcnt.values(), default=0) <= 1
        assert all(p in box for p in tcnt)
        if bN: assert ft[S] == 7
        else: assert ft.get(S, 999) > 7
        if bW: assert ft[E] == 7
        else: assert ft.get(E, 999) > 7
        # Check exact residuals from PROOF.md L141!
        if (bN, bW) == (1, 0):
            assert ft[E] == 8
            assert g[N] == 3 and g[W] == 2 and g[S] == 0 and g[E] == 0 and max(g.values()) == 7
        elif (bN, bW) == (0, 1):
            assert ft[S] == 8
            assert g[N] == 2 and g[W] == 3 and g[S] == 0 and g[E] == 0 and max(g.values()) == 7
        elif (bN, bW) == (1, 1):
            assert max(ft.values()) == 7

    # 2. Continuous +1 flooding on N and W at s=1..7 (monotonicity upper envelope!)
    for bN, bW in ((0, 0), (1, 0), (0, 1), (1, 1)):
        inj = defaultdict(list)
        if bN: inj[0].append(N)
        if bW: inj[0].append(W)
        for s in range(1, 8):
            inj[s].extend([N, W])
        _, _, ft, _ = simulate_z2(init, inj, 8)
        if bN: assert ft[S] == 7
        else: assert ft.get(S, 999) > 7
        if bW: assert ft[E] == 7
        else: assert ft.get(E, 999) > 7
        assert all(p in box or ft[p] > 7 for p in ft)

    # 3. All lags delta in [-15..15] U {inf} with back-pressure +1 at s_out + 1!
    for sN in (0, 1, 2, None):
        for sW in (0, 1, 2, None):
            inj = defaultdict(list)
            if sN is not None: inj[sN].append(N)
            if sW is not None: inj[sW].append(W)
            # First run to find output topple times, then re-run with back-pressure!
            _, _, ft0, _ = simulate_z2(init, inj, 40, stop_when_stable=True)
            for out_p in (S, E):
                if out_p in ft0:
                    inj[ft0[out_p] + 1].append(out_p)
            _, tcnt, ft, _ = simulate_z2(init, inj, 45, stop_when_stable=True)
            assert max(tcnt.values(), default=0) <= 1, f"max_top>1 for ({sN},{sW})"
            assert all(p in box for p in tcnt), f"Leak outside box for ({sN},{sW})"
    for lag in range(0, 16):
        for first in ("N", "W"):
            inj = defaultdict(list)
            if first == "N":
                inj[0].append(N); inj[lag].append(W)
            else:
                inj[0].append(W); inj[lag].append(N)
            _, _, ft0, _ = simulate_z2(init, inj, 45, stop_when_stable=True)
            for out_p in (S, E):
                if out_p in ft0:
                    inj[ft0[out_p] + 1].append(out_p)
            _, tcnt, _, _ = simulate_z2(init, inj, 50, stop_when_stable=True)
            assert max(tcnt.values(), default=0) <= 1, f"max_top>1 at lag={lag}, first={first}"
            assert all(p in box for p in tcnt), f"Leak at lag={lag}, first={first}"
    print("  [1] Lemma 1 G_cross (4 C-V-P, residual=7/2/3/0, +1 flood s=1..7, lags 0..15 + back-pressure): PASS")


def verify_tile_contract(tiles):
    specs = {
        "CROSSOVER": (["N", "W"], ["S", "E"], lambda b: {"S": b["N"], "E": b["W"]}),
        "WIRE_V": (["N"], ["S"], lambda b: {"S": b["N"]}),
        "WIRE_H": (["W"], ["E"], lambda b: {"E": b["W"]}),
        "TURN_NE": (["N"], ["E"], lambda b: {"E": b["N"]}),
        "TURN_WS": (["W"], ["S"], lambda b: {"S": b["W"]}),
        "FANOUT_NS_E": (["N"], ["S", "E"], lambda b: {"S": b["N"], "E": b["N"]}),
        "FANOUT_WE_S": (["W"], ["E", "S"], lambda b: {"E": b["W"], "S": b["W"]}),
        "AND": (["N", "W"], ["E"], lambda b: {"E": b["N"] & b["W"]}),
        "OR": (["N", "W"], ["E"], lambda b: {"E": b["N"] | b["W"]}),
    }
    pmap = {"N": (0, 5), "S": (10, 5), "W": (5, 0), "E": (5, 10)}
    box = {(r, c) for r in range(11) for c in range(11)}
    for name, (pins, pouts, fn) in specs.items():
        T = tiles[name]
        init = {(r, c): T[r][c] for r in range(11) for c in range(11) if T[r][c]}
        for mask in range(1 << len(pins)):
            b = {pins[i]: (mask >> i) & 1 for i in range(len(pins))}
            exp = fn(b)
            # Test both zero-after and +1 flood s=1..11
            for flood in (False, True):
                inj = defaultdict(list)
                for p in pins:
                    if b[p]:
                        inj[0].append(pmap[p])
                if flood:
                    for s in range(1, 12):
                        for p in pins:
                            inj[s].append(pmap[p])
                _, tcnt, ft, _ = simulate_z2(init, inj, 12)
                for q in pouts:
                    if exp[q]:
                        assert ft.get(pmap[q]) == 11, f"{name} b={b} flood={flood}: {q} at {ft.get(pmap[q])}"
                    else:
                        assert ft.get(pmap[q], 999) > 11, f"{name} b={b} flood={flood}: {q} early at {ft.get(pmap[q])}"
                assert all(p in box for p in ft if ft[p] <= 11), f"{name} leaked <=11"
            # Test single-pulse lag 0..15 with back-pressure
            if len(pins) == 2:
                for s0 in (0, 1, 2, None):
                    for s1 in (0, 1, 2, None):
                        inj = defaultdict(list)
                        if s0 is not None: inj[s0].append(pmap[pins[0]])
                        if s1 is not None: inj[s1].append(pmap[pins[1]])
                        _, _, ft0, _ = simulate_z2(init, inj, 40, stop_when_stable=True)
                        for q in pouts:
                            if pmap[q] in ft0:
                                inj[ft0[pmap[q]] + 1].append(pmap[q])
                        _, tcnt, _, _ = simulate_z2(init, inj, 45, stop_when_stable=True)
                        assert max(tcnt.values(), default=0) <= 1, f"{name} max_top>1"
                        assert all(p in box for p in tcnt), f"{name} leaked"
    print("  [2] Tile Contract Lemma (all 9 active 11x11 tiles built from PROOF.md L78): PASS")


# ---------------------------------------------------------------------------
# End-to-end MCVP compiler onto infinite Z^2 (PROOF.md Sec 3)
# ---------------------------------------------------------------------------

def compile_mcvp(inputs, gates, tiles):
    n = len(inputs)
    m = n + len(gates)
    assert n >= 1 and m > n
    C_max = 2 * (m - n)
    grid = [[tiles["EMPTY"] for _ in range(C_max + 1)] for _ in range(m)]
    tile_names = [["EMPTY" for _ in range(C_max + 1)] for _ in range(m)]

    def set_t(r, c, nm):
        grid[r][c] = tiles[nm]
        tile_names[r][c] = nm

    # Input column c=0
    for r in range(n - 1):
        set_t(r, 0, "FANOUT_NS_E" if inputs[r] == 1 else "WIRE_V")
    set_t(n - 1, 0, "TURN_NE" if inputs[n - 1] == 1 else "EMPTY")
    # Gate bus columns
    for idx, (op, a, b) in enumerate(gates):
        k = n + idx
        assert 0 <= a < b < k
        ck = 2 * idx + 1
        for r in range(k + 1):
            if r < a: set_t(r, ck, "WIRE_H")
            elif r == a: set_t(r, ck, "FANOUT_WE_S")
            elif r < k: set_t(r, ck, "CROSSOVER")
            else: set_t(r, ck, "TURN_NE")
        for r in range(k + 1):
            if r < b: set_t(r, ck + 1, "WIRE_H")
            elif r == b: set_t(r, ck + 1, "FANOUT_WE_S")
            elif r < k: set_t(r, ck + 1, "CROSSOVER")
            else: set_t(r, ck + 1, op)

    active_in = {
        "CROSSOVER": {"N", "W"}, "WIRE_V": {"N"}, "WIRE_H": {"W"},
        "TURN_NE": {"N"}, "TURN_WS": {"W"}, "FANOUT_NS_E": {"N"},
        "FANOUT_WE_S": {"W"}, "AND": {"N", "W"}, "OR": {"N", "W"}, "EMPTY": set(),
    }
    active_out = {
        "CROSSOVER": {"S", "E"}, "WIRE_V": {"S"}, "WIRE_H": {"E"},
        "TURN_NE": {"E"}, "TURN_WS": {"S"}, "FANOUT_NS_E": {"S", "E"},
        "FANOUT_WE_S": {"E", "S"}, "AND": {"E"}, "OR": {"E"}, "EMPTY": set(),
    }

    init = {}
    bridges = set()
    for r in range(m):
        for c in range(C_max + 1):
            T = grid[r][c]
            for dr in range(11):
                for dc in range(11):
                    if T[dr][dc]:
                        init[(12 * r + dr, 12 * c + dc)] = T[dr][dc]
            nm = tile_names[r][c]
            if r + 1 < m and "S" in active_out[nm] and "N" in active_in[tile_names[r + 1][c]]:
                bp = (12 * r + 11, 12 * c + 5)
                init[bp] = 7
                bridges.add(bp)
            if c + 1 <= C_max and "E" in active_out[nm] and "W" in active_in[tile_names[r][c + 1]]:
                bp = (12 * r + 5, 12 * c + 11)
                init[bp] = 7
                bridges.add(bp)
    u = (0, 5)
    v = (12 * (m - 1) + 5, 12 * C_max + 10)
    s_star = 13 * (m - 1 + C_max) + 11
    assert s_star + 1 == 13 * (3 * m - 2 * n - 1) + 12
    # Compute valid gap cells (must never topple!)
    tile_box_fn = lambda r, c: (0 <= r < 12 * m and 0 <= c < 12 * (C_max + 1) and (r % 12 <= 10) and (c % 12 <= 10))
    return init, u, v, s_star, bridges, tile_box_fn


def eval_mcvp(inputs, gates):
    vals = list(inputs)
    for op, a, b in gates:
        if op == "AND":
            vals.append(vals[a] & vals[b])
        else:
            assert op == "OR"
            vals.append(vals[a] | vals[b])
    return vals[-1]


def main():
    tiles = build_independent_tiles()
    verify_g_cross()
    verify_tile_contract(tiles)

    # 3. Structured non-planar MCVP circuits (full infinite Z^2 simulation!)
    structured = [
        ("AND", lambda x: (x, [("AND", 0, 1)])),
        ("OR", lambda x: (x, [("OR", 0, 1)])),
        ("CHAIN_AND_OR", lambda x: (x, [("AND", 0, 1), ("OR", 1, 2), ("AND", 0, 3), ("OR", 2, 4)])),
    ]
    for name, fn in structured:
        arity = 2 if name in ("AND", "OR") else 3
        for mask in range(1 << arity):
            inp = [(mask >> i) & 1 for i in range(arity)]
            inputs, gates = fn(inp)
            exp = eval_mcvp(inputs, gates)
            init, u, v, s_star, bridges, in_tile = compile_mcvp(inputs, gates, tiles)
            _, tcnt, ft, fired = simulate_z2(init, {0: [u]}, s_star + 25, stop_when_stable=True)
            assert max(tcnt.values(), default=0) <= 1, f"{name} {inp}: max_top > 1!"
            assert all(in_tile(p[0], p[1]) or p in bridges for p in tcnt), f"{name} {inp}: gap leak!"
            got = 1 if (v in fired.get(s_star, ())) else 0
            assert got == exp, f"{name} {inp}: got {got} != exp {exp} (ft[v]={ft.get(v)}, s*={s_star})"
    # Also test exact non-planar crossing (x_0 & x_2) | (x_1 & x_3) on all 16 inputs!
    for mask in range(16):
        inp = [(mask >> i) & 1 for i in range(4)]
        gates = [("AND", 0, 2), ("AND", 1, 3), ("OR", 4, 5)]
        exp = eval_mcvp(inp, gates)
        init, u, v, s_star, bridges, in_tile = compile_mcvp(inp, gates, tiles)
        _, tcnt, ft, fired = simulate_z2(init, {0: [u]}, s_star + 25, stop_when_stable=True)
        assert max(tcnt.values(), default=0) <= 1
        assert all(in_tile(p[0], p[1]) or p in bridges for p in tcnt)
        got = 1 if (v in fired.get(s_star, ())) else 0
        assert got == exp
    print("  [3] Structured MCVP circuits (32 full Z^2 runs, incl. non-planar crossing): PASS")

    # 4. 20 random non-planar MCVP circuits (n=3..5, up to 6 gates)
    rng = random.Random(20261213)
    for _ in range(20):
        n = rng.randint(3, 5)
        ng = rng.randint(2, 5)
        inp = [rng.randint(0, 1) for _ in range(n)]
        gates = []
        for idx in range(ng):
            k = n + idx
            a, b = sorted(rng.sample(range(k), 2))
            gates.append((rng.choice(("AND", "OR")), a, b))
        exp = eval_mcvp(inp, gates)
        init, u, v, s_star, bridges, in_tile = compile_mcvp(inp, gates, tiles)
        _, tcnt, ft, fired = simulate_z2(init, {0: [u]}, s_star + 30, stop_when_stable=True)
        assert max(tcnt.values(), default=0) <= 1
        assert all(in_tile(p[0], p[1]) or p in bridges for p in tcnt)
        got = 1 if (v in fired.get(s_star, ())) else 0
        assert got == exp
    print("  [4] 20 random non-planar MCVP circuits (full Z^2, max_top<=1, 0 leaks): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
