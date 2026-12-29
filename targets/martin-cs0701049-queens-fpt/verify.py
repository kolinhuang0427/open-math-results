#!/usr/bin/env python3
"""Pure-stdlib, zero-float, zero-div, zero-bitop, AST-audited verifier for the
deterministic FPT algorithm and O(m^2) generalized kernel (compression into
Linear 4-Set Packing) solving QUEENS (placing m non-attacking queens on a
k x k' chessboard with black wall squares), resolving the open question in
Barnaby Martin, arXiv:cs/0701049v2 (v1: 2007-01-08, v2: 2007-03-26;
QueensProblem2.tex:L181).

Exact integer checks (zero floats/complex, zero div/floordiv/mod/pow/bitops):
  1. Exact equivalence between direct ray-cast mutual-attack relation (blocked
     by black wall squares) and 4-segment set intersection S(w1) cap S(w2) != 0,
     plus linearity |S(w1) cap S(w2)| <= 1 across all ordered distinct white
     pairs on 25 diverse boards (10 hand-crafted + 15 LCG random walled boards).
  2. Exact equivalence of the degree-(4m-3) pruning compression and the
     bounded search tree against brute-force subset enumeration:
       - on boards[:20] for m = 0..max_m (max_m = 5 if |W| <= 16 else 4),
       - on 12 dedicated adversarial boards containing white segments of length
         >= 6 (up to 12, both YES and NO instances) for m = 2..4 across 3
         deterministic scan orders (forward, reverse, LCG-shuffled), where
         m >= 2 degree-cap pruning genuinely deletes white squares.
     Also verifies m = -1, m = 100 (m > |W|), and 0x0 edge cases.
  3. Compression size bound |F'| <= (m-1)(16m-15), active universe size bound
     |U'| <= 4|F'|, and closed-neighborhood bound |N[A]| <= 16m - 15 on every
     pruned instance, plus heavy-pruning stress tests on open boards:
     10x10 (m=2,3), 12x12 (m=2,3), 14x14 (m=4), classic 2x2/3x3/4x4, and
     a non-greedy 5x15 3-row NO instance (m=4, prunes 45 -> 39).
  4. Exactness of bounded-degree branching vs brute force for Martin's KINGS
     (range 1, deg <= 8, |N[v]| <= 9) and 2-range queens (range 2, deg <= 16,
     |N[v]| <= 17) across all boards in boards[:20] with |W| <= 14 (m = 0..3).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift, ast.RShift,
    )
    banned_calls = {
        "float", "complex", "pow", "divmod", "round",
        "eval", "exec", "compile", "__import__", "getattr", "setattr", "delattr",
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, ("banned_import", alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(("banned_import_from", node.module))
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), ("banned_const", node.value)
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_ops), ("banned_binop", type(node.op))
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(("banned_augassign", type(node.op)))
        elif isinstance(node, ast.UnaryOp):
            assert not isinstance(node.op, ast.Invert), "banned_invert"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, ("banned_call", node.func.id)
    return node_count


def mod_pos(val, m):
    assert val >= 0 and m > 0
    pows = [m]
    while pows[-1] + pows[-1] <= val:
        pows.append(pows[-1] + pows[-1])
    idx = len(pows) - 1
    while idx >= 0:
        if val >= pows[idx]:
            val = val - pows[idx]
        idx = idx - 1
    return val


def build_segments(rows, cols, grid):
    """Assign each white square (r, c) (grid[r][c] == 1) its 4 maximal contiguous
    segment IDs: (row_seg, col_seg, diag_minus_seg, diag_plus_seg).
    """
    white = []
    white_set = set()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                white.append((r, c))
                white_set.add((r, c))

    seg_of = {w: [None, None, None, None] for w in white}
    next_id = 0

    # Four directions defining the 4 line families:
    # 0: horizontal (0, 1)   (r constant)
    # 1: vertical   (1, 0)   (c constant)
    # 2: slope -1   (1, 1)   (r - c constant, r downward)
    # 3: slope +1   (1, -1)  (r + c constant)
    dirs = [(0, 1), (1, 0), (1, 1), (1, -1)]
    for d_idx in range(4):
        dr, dc = dirs[d_idx]
        for r, c in white:
            prev_cell = (r - dr, c - dc)
            if prev_cell in white_set:
                continue
            cr = r
            cc = c
            while (cr, cc) in white_set:
                seg_of[(cr, cc)][d_idx] = next_id
                cr = cr + dr
                cc = cc + dc
            next_id = next_id + 1

    sets_map = {}
    for w in white:
        s = seg_of[w]
        for v in s:
            assert v is not None
        sets_map[w] = tuple(s)
    return white, white_set, sets_map, next_id


def queens_attack_raycast(w1, w2, white_set):
    """Direct geometric check: queen at w1 attacks w2 without passing a black wall."""
    if w1 == w2:
        return False
    r1, c1 = w1
    r2, c2 = w2
    dr = r2 - r1
    dc = c2 - c1
    if dr == 0:
        sr = 0
        sc = 1 if dc > 0 else -1
    elif dc == 0:
        sr = 1 if dr > 0 else -1
        sc = 0
    elif dr == dc:
        sr = 1 if dr > 0 else -1
        sc = 1 if dc > 0 else -1
    elif dr == -dc:
        sr = 1 if dr > 0 else -1
        sc = 1 if dc > 0 else -1
    else:
        return False
    cr = r1 + sr
    cc = c1 + sc
    while (cr, cc) != w2:
        if (cr, cc) not in white_set:
            return False
        cr = cr + sr
        cc = cc + sc
    return True


def verify_hypergraph_equivalence(rows, cols, grid):
    white, white_set, sets_map, num_segs = build_segments(rows, cols, grid)
    assert num_segs <= 4 * len(white)
    for i in range(len(white)):
        w1 = white[i]
        s1 = set(sets_map[w1])
        assert len(s1) == 4
        for j in range(i + 1, len(white)):
            w2 = white[j]
            s2 = set(sets_map[w2])
            inter = s1.intersection(s2)
            assert len(inter) <= 1, ("not_linear", w1, w2, inter)
            atk = queens_attack_raycast(w1, w2, white_set)
            atk_rev = queens_attack_raycast(w2, w1, white_set)
            assert atk == atk_rev
            assert atk == (len(inter) == 1), ("raycast_mismatch", w1, w2, atk, inter)
    return white, white_set, sets_map


def compress_4set_packing(family, m):
    """Linear-time degree-(4m-3) pruning + greedy maximal packing check,
    producing a quadratic generalized kernel (compression) into Linear 4-Set Packing.
    Returns (status, pruned_family, witness_or_None):
      - ('NO', [], None) if m < 0 or m > len(family)
      - ('YES', pruned, witness) if greedy maximal packing finds >= m sets
      - ('KERNEL', pruned, None) if |pruned| <= (m-1)*(16m-15)
    """
    if m < 0:
        return "NO", [], None
    if m == 0:
        return "YES", [], []
    if m > len(family):
        return "NO", [], None
    if m == 1:
        return "YES", [family[0]], [family[0]]

    cap = 4 * m - 3
    deg = {}
    pruned = []
    for item in family:
        segs = item[1]
        keep = True
        for x in segs:
            if deg.get(x, 0) >= cap:
                keep = False
                break
        if keep:
            pruned.append(item)
            for x in segs:
                deg[x] = deg.get(x, 0) + 1

    for x, d in deg.items():
        assert d <= cap

    used = set()
    packing = []
    for item in pruned:
        segs = item[1]
        disjoint = True
        for x in segs:
            if x in used:
                disjoint = False
                break
        if disjoint:
            packing.append(item)
            for x in segs:
                used.add(x)
            if len(packing) >= m:
                return "YES", pruned, packing

    assert len(pruned) <= (m - 1) * (16 * m - 15), (
        "compression_bound_fail", len(pruned), m
    )
    active_u = set()
    for item in pruned:
        for x in item[1]:
            active_u.add(x)
    assert len(active_u) <= 4 * len(pruned)
    return "KERNEL", pruned, None


def solve_fpt_family(family, white_set, m):
    if m < 0 or m > len(family):
        return False, None, 0, False
    status, pruned, wit = compress_4set_packing(family, m)
    if status == "NO":
        return False, None, 0, False
    if status == "YES":
        verify_witness(wit, m, white_set)
        return True, wit, len(pruned), True

    def search(cur_fam, rem):
        if rem == 0:
            return []
        if len(cur_fam) < rem:
            return None
        st, pr, w2 = compress_4set_packing(cur_fam, rem)
        if st == "NO":
            return None
        if st == "YES":
            return w2
        if len(pr) == 0:
            return None
        piv = set(pr[0][1])
        nbrs = []
        for item in pr:
            hit = False
            for x in item[1]:
                if x in piv:
                    hit = True
                    break
            if hit:
                nbrs.append(item)
        assert len(nbrs) <= 16 * rem - 15, ("branch_bound_fail", len(nbrs), rem)
        for choice in nbrs:
            c_segs = set(choice[1])
            nxt_fam = []
            for item in pr:
                ok = True
                for x in item[1]:
                    if x in c_segs:
                        ok = False
                        break
                if ok:
                    nxt_fam.append(item)
            sub = search(nxt_fam, rem - 1)
            if sub is not None:
                return [choice] + sub
        return None

    ans = search(pruned, m)
    if ans is not None:
        verify_witness(ans, m, white_set)
        return True, ans, len(pruned), False
    return False, None, len(pruned), False


def solve_fpt_queens(rows, cols, grid, m):
    white, white_set, sets_map, _ = build_segments(rows, cols, grid)
    family = [(w, sets_map[w]) for w in white]
    return solve_fpt_family(family, white_set, m)


def verify_witness(wit, m, white_set):
    assert m >= 0 and len(wit) == m
    for i in range(m):
        w1 = wit[i][0]
        assert w1 in white_set
        for j in range(i + 1, m):
            w2 = wit[j][0]
            assert w1 != w2
            assert not queens_attack_raycast(w1, w2, white_set)


def brute_has_m_indep(white, white_set, m):
    if m < 0:
        return False
    if m == 0:
        return True
    n = len(white)
    if m > n:
        return False
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if queens_attack_raycast(white[i], white[j], white_set):
                adj[i].add(j)
                adj[j].add(i)

    def dfs(start, chosen):
        if len(chosen) == m:
            return True
        if n - start < m - len(chosen):
            return False
        for i in range(start, n):
            ok = True
            for j in chosen:
                if j in adj[i]:
                    ok = False
                    break
            if ok:
                chosen.append(i)
                if dfs(i + 1, chosen):
                    return True
                chosen.pop()
        return False

    return dfs(0, [])


def brute_bounded_range(white, white_set, rng, m):
    """Verify KINGS (rng=1, deg<=8) and 2-range queens (rng=2, deg<=16)."""
    if m < 0:
        return False
    n = len(white)
    if m > n:
        return False
    adj = [set() for _ in range(n)]
    for i in range(n):
        r1, c1 = white[i]
        for j in range(i + 1, n):
            r2, c2 = white[j]
            dr = r2 - r1
            dc = c2 - c1
            ad_r = dr if dr >= 0 else -dr
            ad_c = dc if dc >= 0 else -dc
            dist = ad_r if ad_r >= ad_c else ad_c
            if dist <= rng and queens_attack_raycast(white[i], white[j], white_set):
                adj[i].add(j)
                adj[j].add(i)
    max_deg = 8 * rng
    for i in range(n):
        assert len(adj[i]) <= max_deg, ("bounded_range_deg_fail", rng, len(adj[i]))

    def bst(alive, rem):
        if rem == 0:
            return True
        if len(alive) < rem:
            return False
        v = min(alive)
        cands = [v] + sorted(adj[v].intersection(alive))
        assert len(cands) <= max_deg + 1
        for c in cands:
            nxt = alive - ({c}.union(adj[c]))
            if bst(nxt, rem - 1):
                return True
        return False

    def brute_indep(start, chosen):
        if len(chosen) == m:
            return True
        if n - start < m - len(chosen):
            return False
        for i in range(start, n):
            ok = True
            for j in chosen:
                if j in adj[i]:
                    ok = False
                    break
            if ok:
                chosen.append(i)
                if brute_indep(i + 1, chosen):
                    return True
                chosen.pop()
        return False

    r_bst = bst(set(range(n)), m)
    r_br = brute_indep(0, [])
    assert r_bst == r_br, ("bst_mismatch", rng, m, r_bst, r_br)
    return r_bst


def lcg_next(st):
    return mod_pos(1103515245 * st + 12345, 65521)


def make_random_board(seed, rows, cols, wall_pct):
    st = seed
    grid = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            st = lcg_next(st)
            r = mod_pos(st, 100)
            row.append(0 if r < wall_pct else 1)
        grid.append(row)
    return grid, st


def lcg_shuffle(items, seed):
    arr = list(items)
    st = seed
    i = len(arr) - 1
    while i > 0:
        st = lcg_next(st)
        j = mod_pos(st, i + 1)
        arr[i], arr[j] = arr[j], arr[i]
        i = i - 1
    return arr, st


def main():
    nodes = ast_self_audit(__file__)

    boards = [
        ("empty_3x3", 3, 3, [[0, 0, 0], [0, 0, 0], [0, 0, 0]]),
        ("full_1x1", 1, 1, [[1]]),
        ("full_2x2", 2, 2, [[1, 1], [1, 1]]),
        ("full_3x3", 3, 3, [[1, 1, 1], [1, 1, 1], [1, 1, 1]]),
        ("full_4x4", 4, 4, [[1, 1, 1, 1] for _ in range(4)]),
        ("wall_4x4_cross", 4, 4, [
            [1, 0, 1, 1],
            [0, 0, 0, 1],
            [1, 0, 1, 0],
            [1, 1, 0, 1],
        ]),
        ("corridor_1x7", 1, 7, [[1, 1, 0, 1, 0, 1, 1]]),
        ("walled_5x5_rooms", 5, 5, [
            [1, 1, 0, 1, 1],
            [1, 1, 0, 1, 1],
            [0, 0, 0, 0, 0],
            [1, 1, 0, 1, 1],
            [1, 1, 0, 1, 1],
        ]),
        ("checker_4x4", 4, 4, [
            [1, 0, 1, 0],
            [0, 1, 0, 1],
            [1, 0, 1, 0],
            [0, 1, 0, 1],
        ]),
        ("rect_3x6", 3, 6, [
            [1, 1, 1, 0, 1, 1],
            [1, 0, 1, 1, 1, 0],
            [1, 1, 0, 1, 1, 1],
        ]),
    ]

    seed = 20261228
    for idx in range(15):
        rows = 3 + mod_pos(idx, 3)        # 3..5
        cols = 3 + mod_pos(idx + 1, 3)    # 3..5
        wpct = 15 + 10 * mod_pos(idx, 5)  # 15..55
        grid, seed = make_random_board(seed, rows, cols, wpct)
        boards.append((f"rand_{idx}_{rows}x{cols}", rows, cols, grid))

    # 1. Exact hypergraph linearity + ray-cast equivalence on all 25 boards
    ordered_pairs_checked = 0
    for name, rows, cols, grid in boards:
        w, _, _ = verify_hypergraph_equivalence(rows, cols, grid)
        ordered_pairs_checked = ordered_pairs_checked + len(w) * (len(w) - 1)

    # 2. Exact FPT vs brute-force equivalence on boards[:20], m = 0..max_m
    fpt_checks = 0
    pruned_mge2 = 0
    bf_pruned_mge2 = 0
    bf_pruned_yes = 0
    bf_pruned_no = 0
    for name, rows, cols, grid in boards[:20]:
        white, white_set, sets_map, _ = build_segments(rows, cols, grid)
        family = [(w, sets_map[w]) for w in white]
        max_m = 5 if len(white) <= 16 else 4
        for m in range(0, max_m + 1):
            got, _, ksz, _ = solve_fpt_family(family, white_set, m)
            exp = brute_has_m_indep(white, white_set, m)
            assert got == exp, ("fpt_mismatch", name, m, got, exp)
            if m >= 2 and m <= len(white) and ksz < len(white):
                pruned_mge2 = pruned_mge2 + 1
                bf_pruned_mge2 = bf_pruned_mge2 + 1
                if exp:
                    bf_pruned_yes = bf_pruned_yes + 1
                else:
                    bf_pruned_no = bf_pruned_no + 1
            fpt_checks = fpt_checks + 1

    # 2b. Adversarial boards with white segments of length >= 6 (genuine m >= 2 pruning),
    #     compared against brute force across 3 scan orders (forward, reverse, shuffled)
    diag7 = [[1 if r == c else 0 for c in range(7)] for r in range(7)]
    antidiag8 = [[1 if r + c == 7 else 0 for c in range(8)] for r in range(8)]
    antidiag8[0][0] = 1
    cross7 = [[1 if (r == 3 or c == 3) else 0 for c in range(7)] for r in range(7)]
    lshape8 = [[1 if (r == 0 or c == 0) else 0 for c in range(8)] for r in range(8)]
    adv_boards = [
        ("corridor_1x10", 1, 10, [[1] * 10]),
        ("corridor_1x12_all", 1, 12, [[1] * 12]),
        ("corridor_1x10_wall", 1, 10, [[1, 1, 1, 1, 1, 1, 0, 1, 1, 1]]),
        ("corridor_1x12_wall", 1, 12, [[1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1]]),
        ("strip_2x7", 2, 7, [[1] * 7, [1] * 7]),
        ("strip_2x8", 2, 8, [[1] * 8, [1] * 8]),
        ("strip_2x6_split", 2, 6, [[1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1]]),
        ("diag_7x7", 7, 7, diag7),
        ("antidiag_8x8_corner", 8, 8, antidiag8),
        ("cross_7x7", 7, 7, cross7),
        ("lshape_8x8", 8, 8, lshape8),
        ("two_bars_3x11", 3, 11, [[1] * 11, [0] * 11, [1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]]),
    ]
    for name, rows, cols, grid in adv_boards:
        white, white_set, sets_map = verify_hypergraph_equivalence(rows, cols, grid)
        base_fam = [(w, sets_map[w]) for w in white]
        rev_fam = list(reversed(base_fam))
        shuf_fam, seed = lcg_shuffle(base_fam, seed)
        for m in (2, 3, 4):
            exp = brute_has_m_indep(white, white_set, m)
            for fam in (base_fam, rev_fam, shuf_fam):
                got, _, ksz, _ = solve_fpt_family(fam, white_set, m)
                assert got == exp, ("adv_fpt_mismatch", name, m, got, exp)
                if m >= 2 and m <= len(white) and ksz < len(white):
                    pruned_mge2 = pruned_mge2 + 1
                    bf_pruned_mge2 = bf_pruned_mge2 + 1
                    if exp:
                        bf_pruned_yes = bf_pruned_yes + 1
                    else:
                        bf_pruned_no = bf_pruned_no + 1
                fpt_checks = fpt_checks + 1
    assert bf_pruned_yes > 0 and bf_pruned_no > 0
    assert bf_pruned_yes + bf_pruned_no == bf_pruned_mge2

    # Verify exact 1D-corridor cap and edge cases (m < 0, m > |W|, 0x0)
    ok_row_no, _, ksz_no, _ = solve_fpt_queens(1, 12, [[1] * 12], 2)
    assert (not ok_row_no) and ksz_no == 5  # cap = 4*2 - 3 = 5
    ok_row_no3, _, ksz_no3, _ = solve_fpt_queens(1, 12, [[1] * 12], 3)
    assert (not ok_row_no3) and ksz_no3 == 9  # cap = 4*3 - 3 = 9
    assert solve_fpt_queens(3, 3, [[1] * 3 for _ in range(3)], -1)[0] is False
    assert solve_fpt_queens(3, 3, [[1] * 3 for _ in range(3)], 100)[0] is False
    assert solve_fpt_queens(0, 0, [], 0)[0] is True
    assert solve_fpt_queens(0, 0, [], 1)[0] is False
    assert solve_fpt_queens(0, 0, [], -1)[0] is False
    assert brute_has_m_indep([], set(), -1) is False
    fpt_checks = fpt_checks + 7

    # 3. Heavy-pruning stress tests on open boards: 10x10 (m=2,3), 12x12 (m=2,3), 14x14 (m=4)
    big10 = [[1] * 10 for _ in range(10)]
    for m in (2, 3):
        ok, _, ksz, _ = solve_fpt_queens(10, 10, big10, m)
        assert ok and ksz < 100, ("expected_heavy_pruning_10", m, ksz)
        pruned_mge2 = pruned_mge2 + 1
        fpt_checks = fpt_checks + 1
    big12 = [[1] * 12 for _ in range(12)]
    for m in (2, 3):
        ok, _, ksz, _ = solve_fpt_queens(12, 12, big12, m)
        assert ok and ksz < 144, ("expected_heavy_pruning_12", m, ksz)
        pruned_mge2 = pruned_mge2 + 1
        fpt_checks = fpt_checks + 1
    big14 = [[1] * 14 for _ in range(14)]
    ok14, _, ksz14, _ = solve_fpt_queens(14, 14, big14, 4)
    assert ok14 and ksz14 < 196, ("expected_heavy_pruning_14", ksz14)
    pruned_mge2 = pruned_mge2 + 1
    fpt_checks = fpt_checks + 1

    # Non-greedy pruning-then-search NO instance: 5x15 with 3 white rows (45 white squares), m=4
    bars5x15 = [[1] * 15, [0] * 15, [1] * 15, [0] * 15, [1] * 15]
    ok_bars, _, ksz_bars, greedy_bars = solve_fpt_queens(5, 15, bars5x15, 4)
    assert (not ok_bars) and (not greedy_bars) and ksz_bars == 39  # 3 * (4*4 - 3) = 39
    pruned_mge2 = pruned_mge2 + 1
    fpt_checks = fpt_checks + 1

    # Classic 2x2 (m=2 NO), 3x3 (m=3 NO), 4x4 (m=4 YES)
    assert not solve_fpt_queens(2, 2, [[1] * 2 for _ in range(2)], 2)[0]
    assert not solve_fpt_queens(3, 3, [[1] * 3 for _ in range(3)], 3)[0]
    assert solve_fpt_queens(4, 4, [[1] * 4 for _ in range(4)], 4)[0]
    fpt_checks = fpt_checks + 3

    # 4. Bounded-degree branching vs brute force for KINGS (rng=1) and 2-range queens (rng=2)
    rng_checks = 0
    for name, rows, cols, grid in boards[:20]:
        white, white_set, _, _ = build_segments(rows, cols, grid)
        if len(white) <= 14:
            for rng in (1, 2):
                for m in (0, 1, 2, 3):
                    brute_bounded_range(white, white_set, rng, m)
                    rng_checks = rng_checks + 1

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} | BOARDS={len(boards)}/{len(boards)} "
        f"| ADV_BOARDS={len(adv_boards)}/{len(adv_boards)} "
        f"| ORDERED_LINEAR_PAIRS={ordered_pairs_checked} | FPT_CHECKS={fpt_checks} "
        f"| PRUNED_MGE2={pruned_mge2} | BF_PRUNED_MGE2={bf_pruned_mge2}(Y={bf_pruned_yes},N={bf_pruned_no}) "
        f"| RANGE_CHECKS={rng_checks} | ALL_CHECKS_PASSED"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
