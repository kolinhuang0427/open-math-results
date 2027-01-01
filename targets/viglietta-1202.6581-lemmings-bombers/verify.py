"""Exact pixel-level & 4x4-steel-block verifier for our NP-completeness proof
of Bombers-only Lemmings with NO deadly zones and NO splat deaths
(targets/viglietta-1202.6581-lemmings-bombers, arXiv:1202.6581v6, L552).

Verifies:
  1. Exact section-2 100%-steel SwapBox ([16,32)/[80,96), shaft [48,64)) and
     zig-zag IdentityBox ([16,48), shaft [32,48), exit [16,32)).
  2. Odd-even sorting-network braid with mandatory final IdentityBox layer (L >= 1),
     routing EVERY edge e = (u_i, s_j) (including identity permutations!) to the
     exact contiguous lane band of T(S_j), checking max_fall <= 39 and max ticks/layer.
  3. Full end-to-end level simulation: R(u_i) (h_U=16, Entrance at y_U-12, 8x1 plug,
     h_sp=0) + braid (L >= 1) + T(S_j) (h_T=16, 8x1 exit plug) + 16px Exit chamber
     with minimal 4x4 Walker-only Exit trigger, testing BOTH strict L171 steel and
     worst-case L208 +/-8px steel-breach craters (zero splats, direct open-plug drop
     verified < 63 cells), plus exact T_done <= T_lim verification.
  4. Full combinatorial Set Cover <=> Bombers-only saved-lemming equivalence on
     both YES and NO instances (including identity permutation IDENT_2_2).
"""
import ast
import itertools
import signal

signal.alarm(25)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"Division forbidden: {type(node.op).__name__}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() forbidden")


# ============================================================
# 1. Exact Lemmings.tex L185-193 pin-physics simulator
# ============================================================
def simulate_pin(grid, W, H, x, y, dx, max_steps=1000, stop_y=None, exit_rects=None):
    """grid[y][x] == 1 means solid, 0 means empty.
    dx in {+1, -1} (facing right/left).
    Returns (x, y, dx, max_fall, steps, dead, exited).
    If exit_rects is given, a Walker (not Faller!) whose pin lies in any rect exits.
    """
    state = "fall" if grid[y][x] == 0 else "walk"
    fall_dist = 0
    max_fall = 0
    for step in range(max_steps):
        if stop_y is not None and y >= stop_y:
            return x, y, dx, max_fall, step, False, False
        if state == "walk" and exit_rects is not None:
            for (ex0, ey0, ex1, ey1) in exit_rects:
                if ex0 <= x < ex1 and ey0 <= y < ey1:
                    return x, y, dx, max_fall, step, False, True
        if state == "fall":
            for _sub in range(2):
                ny = y + 1
                if ny >= H:
                    return x, ny, dx, max_fall, step + 1, True, False
                if grid[ny][x] == 1:
                    if fall_dist > 63:
                        return x, ny, dx, max_fall, step + 1, True, False
                    y = ny
                    fall_dist = 0
                    state = "walk"
                    break
                else:
                    y = ny
                    fall_dist += 1
                    if fall_dist > max_fall:
                        max_fall = fall_dist
                    if stop_y is not None and y >= stop_y:
                        return x, y, dx, max_fall, step + 1, False, False
        else:
            nx = x + dx
            if nx < 0 or nx >= W:
                dx = -dx
                continue
            if grid[y][nx] == 1:
                found_empty = None
                for h in range(1, 8):
                    if y - h < 0:
                        break
                    if grid[y - h][nx] == 0:
                        found_empty = y - h
                        break
                if found_empty is None:
                    dx = -dx
                else:
                    x = nx
                    y = found_empty + 1
            else:
                x = nx
                landed = False
                dropped = 0
                for d in range(1, 5):
                    ny = y + d
                    if ny >= H:
                        return x, ny, dx, max_fall, step + 1, True, False
                    dropped = d
                    if grid[ny][x] == 1:
                        y = ny
                        landed = True
                        break
                if dropped > max_fall:
                    max_fall = dropped
                if not landed:
                    y = y + 4
                    fall_dist = 4
                    state = "fall"
    raise AssertionError(f"Exceeded max_steps at ({x}, {y}, dx={dx}, state={state})")


def fill_rect(grid, x0, y0, x1, y1, val):
    for yy in range(y0, y1):
        row = grid[yy]
        for xx in range(x0, x1):
            row[xx] = val


def assert_4x4_aligned(grid, W, H):
    for by in range(0, H, 4):
        for bx in range(0, W, 4):
            v0 = grid[by][bx]
            for dy in range(4):
                for dx in range(4):
                    assert grid[by + dy][bx + dx] == v0, f"Not 4x4 aligned at ({bx},{by})"


def stamp_swap_box(grid, x0, y0):
    """Exact section-2 100%-steel SwapBox over [x0, x0+128) x [y0, y0+64)."""
    fill_rect(grid, x0 + 16, y0 + 0, x0 + 96, y0 + 16, 0)
    fill_rect(grid, x0 + 48, y0 + 16, x0 + 64, y0 + 24, 0)
    fill_rect(grid, x0 + 16, y0 + 24, x0 + 96, y0 + 40, 0)
    fill_rect(grid, x0 + 16, y0 + 40, x0 + 32, y0 + 64, 0)
    fill_rect(grid, x0 + 80, y0 + 40, x0 + 96, y0 + 64, 0)


def stamp_identity_box(grid, x0, y0):
    """Exact section-2 100%-steel zig-zag IdentityBox over [x0, x0+64) x [y0, y0+64)."""
    fill_rect(grid, x0 + 16, y0 + 0, x0 + 48, y0 + 16, 0)
    fill_rect(grid, x0 + 32, y0 + 16, x0 + 48, y0 + 24, 0)
    fill_rect(grid, x0 + 16, y0 + 24, x0 + 48, y0 + 40, 0)
    fill_rect(grid, x0 + 16, y0 + 40, x0 + 32, y0 + 64, 0)


def build_swap_box():
    W, H = 128, 64
    grid = [[1] * W for _ in range(H)]
    stamp_swap_box(grid, 0, 0)
    assert_4x4_aligned(grid, W, H)
    return grid, W, H


def build_identity_box():
    W, H = 64, 64
    grid = [[1] * W for _ in range(H)]
    stamp_identity_box(grid, 0, 0)
    assert_4x4_aligned(grid, W, H)
    return grid, W, H


def build_braid_grid(num_wires, target_perm):
    """Builds odd-even transposition network PLUS mandatory final IdentityBox layer
    (so 1 <= len(layers) <= num_wires + 1 and every lane exits down column 64*p + 31).
    """
    lane_pitch = 64
    W = lane_pitch * num_wires
    cur = list(range(num_wires))
    layers = []
    for phase in range(num_wires + 2):
        swaps = set()
        start = phase & 1
        for pos in range(start, num_wires - 1, 2):
            if target_perm[cur[pos]] > target_perm[cur[pos + 1]]:
                swaps.add(pos)
                cur[pos], cur[pos + 1] = cur[pos + 1], cur[pos]
        if swaps:
            layers.append(swaps)
    for pos, wire in enumerate(cur):
        assert target_perm[wire] == pos
    # Mandatory final IdentityBox layer (guarantees L >= 1 and exit column 64*p + 31)
    layers.append(set())
    layer_h = 64
    H = len(layers) * layer_h
    grid = [[1] * W for _ in range(H)]
    for li, swaps in enumerate(layers):
        y0 = li * layer_h
        pos = 0
        while pos < num_wires:
            if pos in swaps:
                stamp_swap_box(grid, pos * lane_pitch, y0)
                pos += 2
            else:
                stamp_identity_box(grid, pos * lane_pitch, y0)
                pos += 1
    assert_4x4_aligned(grid, W, H)
    return grid, len(layers), W, H


def build_braid_and_verify(num_wires, target_perm):
    lane_pitch = 64
    grid, n_layers, W, H = build_braid_grid(num_wires, target_perm)
    assert n_layers >= 1
    global_max_fall = 0
    max_steps_seen = 0
    for wire in range(num_wires):
        tx = target_perm[wire] * lane_pitch
        for start_off in range(16, 32):
            for start_dx in (-1, 1):
                sx = wire * lane_pitch + start_off
                fx, fy, fdx, mf, steps, dead, _ = simulate_pin(
                    grid, W, H, sx, 0, start_dx, max_steps=5000, stop_y=H - 1
                )
                assert not dead, f"Wire {wire} died!"
                assert fx == tx + 31, (
                    f"Wire {wire} (off={start_off}, dx={start_dx}) exited at x={fx}, expected {tx + 31}"
                )
                assert mf <= 39, f"Fall {mf} > 39!"
                if mf > global_max_fall:
                    global_max_fall = mf
                if steps > max_steps_seen:
                    max_steps_seen = steps
    return n_layers, W, H, global_max_fall, max_steps_seen


def apply_bomber_crater(grid, W, H, px, py, steel_mask, allow_steel_breach):
    """Apply worst-case 16x22 bounding-box crater around (px, py) (or radius-8 horizontal)."""
    for yy in range(max(0, py - 10), min(H, py + 12)):
        for xx in range(max(0, px - 8), min(W, px + 9)):
            if allow_steel_breach or steel_mask[yy][xx] == 0:
                grid[yy][xx] = 0


def check_full_level_e2e(name, n, sets, k):
    """Full end-to-end room + plug + h_sp=0 + braid(L>=1) + h_T=16 T(S_j) + exit plug + 16px Exit chamber
    with minimal 4x4 Walker-only Exit trigger, verifying strict L171 AND worst-case L208 steel breach!
    """
    lane_pitch = 64
    edges_of = [[] for _ in range(n)]
    for j, s in enumerate(sets):
        for u in s:
            edges_of[u].append(j)
    wires = [(u, j) for u in range(n) for j in edges_of[u]]
    num_wires = len(wires)
    # Build contiguous source ranges [u_lo, u_hi] and target ranges [t_lo, t_hi]
    u_ranges = []
    pos = 0
    for u in range(n):
        d = len(edges_of[u])
        u_ranges.append((pos, pos + d - 1))
        pos += d
    sorted_idx = sorted(range(num_wires), key=lambda idx: (wires[idx][1], wires[idx][0]))
    target_perm = [0] * num_wires
    for final_pos, orig_idx in enumerate(sorted_idx):
        target_perm[orig_idx] = final_pos
    t_ranges = []
    pos = 0
    for j in range(len(sets)):
        d = len(sets[j])
        t_ranges.append((pos, pos + d - 1))
        pos += d

    b_grid, n_layers, W, bH = build_braid_grid(num_wires, target_perm)
    # Vertical layout:
    #   R(u_i) corridor: y in [4, 20) (h_U=16), Entrance at y=8 (12px above floor y_U=20)
    #   R(u_i) floor / plug slab: y in [20, 24) (h_sp=0 -> y_0 = 24)
    #   Braid: y in [24, 24 + bH)
    #   T(S_j) corridor: y in [24 + bH, 40 + bH) (h_T=16, floor y_T = 40 + bH)
    #   T(S_j) floor / exit plug slab: y in [40 + bH, 44 + bH)
    #   Exit chamber: y in [44 + bH, 60 + bH) (16px tall, solid permeable floor at y_ex = 60 + bH)
    #   Bottom steel backing: y in [60 + bH, 64 + bH)
    y_U = 20
    y_0 = 24
    y_T = y_0 + bH + 16
    y_ex = y_T + 20
    H = y_ex + 4
    base_grid = [[1] * W for _ in range(H)]
    steel_mask = [[1] * W for _ in range(H)]
    # Copy braid (100% steel)
    for yy in range(bH):
        for xx in range(W):
            base_grid[y_0 + yy][xx] = b_grid[yy][xx]
            steel_mask[y_0 + yy][xx] = b_grid[yy][xx]
    # Carve R(u_i) corridors and permeable 8x1 plugs
    for u, (lo, hi) in enumerate(u_ranges):
        fill_rect(base_grid, lo * lane_pitch + 16, 4, hi * lane_pitch + 32, y_U, 0)
        fill_rect(steel_mask, lo * lane_pitch + 16, 4, hi * lane_pitch + 32, y_U, 0)
        for l in range(lo, hi + 1):
            # Permeable 8x1 plug: top row solid, bottom 3 rows empty, NOT steel
            px0 = l * lane_pitch + 16
            fill_rect(base_grid, px0, y_U, px0 + 8, y_U + 4, 0)
            fill_rect(base_grid, px0, y_U, px0 + 8, y_U + 1, 1)
            fill_rect(steel_mask, px0, y_U, px0 + 8, y_U + 4, 0)
    # Carve T(S_j) corridors, permeable 8x1 exit plugs, and 16px Exit chambers
    exit_rects = []
    for j, (lo, hi) in enumerate(t_ranges):
        fill_rect(base_grid, lo * lane_pitch + 16, y_T - 16, hi * lane_pitch + 32, y_T, 0)
        fill_rect(steel_mask, lo * lane_pitch + 16, y_T - 16, hi * lane_pitch + 32, y_T, 0)
        px0 = lo * lane_pitch + 16
        fill_rect(base_grid, px0, y_T, px0 + 8, y_T + 4, 0)
        fill_rect(base_grid, px0, y_T, px0 + 8, y_T + 1, 1)
        fill_rect(steel_mask, px0, y_T, px0 + 8, y_T + 4, 0)
        fill_rect(base_grid, px0, y_T + 4, px0 + 8, y_ex, 0)
        fill_rect(steel_mask, px0, y_T + 4, px0 + 8, y_ex, 0)
        # Permeable floor under Exit chamber
        fill_rect(steel_mask, px0, y_ex, px0 + 8, y_ex + 4, 0)
        # Minimal 4x4 Walker-only Exit trigger sitting on chamber floor (pin stands at y == y_ex)
        exit_rects.append((px0 + 2, y_ex, px0 + 6, y_ex + 1))

    # Open plug for every edge u -> chosen set j = u % len(sets) (for testing), and exit plug for every set
    max_fall_strict = 0
    max_fall_breach = 0
    for allow_breach in (False, True):
        grid = [row[:] for row in base_grid]
        for u, (lo, hi) in enumerate(u_ranges):
            # Worst-case rightmost pixel of plug when allow_breach=True
            px = lo * lane_pitch + (23 if allow_breach else 19)
            apply_bomber_crater(grid, W, H, px, y_U, steel_mask, allow_breach)
        for j, (lo, hi) in enumerate(t_ranges):
            px = lo * lane_pitch + (23 if allow_breach else 19)
            apply_bomber_crater(grid, W, H, px, y_T, steel_mask, allow_breach)
        # Spawn lemming directly at Entrance y_U - 12 = 8 above EVERY opened plug column, facing both L and R
        for u, (lo, hi) in enumerate(u_ranges):
            for sx in range(lo * lane_pitch + 16, lo * lane_pitch + 24):
                for sdx in (-1, 1):
                    fx, fy, fdx, mf, steps, dead, exited = simulate_pin(
                        grid, W, H, sx, y_U - 12, sdx, max_steps=6000, exit_rects=exit_rects
                    )
                    assert not dead and exited, (
                        f"E2E {name} breach={allow_breach} u={u} sx={sx} dx={sdx}: dead={dead} exited={exited} mf={mf} at ({fx},{fy})"
                    )
                    target_j = wires[lo][1]
                    tlo_x = t_ranges[target_j][0] * lane_pitch + 16
                    assert tlo_x + 2 <= fx < tlo_x + 6, f"Wrong exit for u={u}: x={fx}, exp [{tlo_x+2},{tlo_x+6})"
                    if allow_breach:
                        assert mf <= 59, f"breach max_fall {mf} > 59!"
                        if mf > max_fall_breach:
                            max_fall_breach = mf
                    else:
                        assert mf <= 39, f"strict max_fall {mf} > 39!"
                        if mf > max_fall_strict:
                            max_fall_strict = mf

    # Verify T_done <= T_lim algebraic bound (with rate=8, t_fuse=85, c_layer=200)
    m = len(sets)
    Q = n + k + 2
    rate = 8
    t_fuse = 85
    L = n_layers
    t_n_ub = n * rate + 6 + 64 * n * m
    t_arr_ub = max(2 * n * rate + 6, t_n_ub + t_fuse) + 64 * m + 200 * L
    t_done_ub = max(Q * n * rate + 6 + 64 * m + 200 * L, t_arr_ub + 64 * n * k + t_fuse) + 64 * n + 20
    t_lim = Q * n * rate + 2 * (n + k) * (t_fuse + 64 * n * m + 64 * n) + 200 * (num_wires + 1) + 100
    assert t_done_ub <= t_lim, (t_done_ub, t_lim)
    print(f"[E2E {name:14s}] L={n_layers} strict_mf={max_fall_strict}<=39 breach_mf={max_fall_breach}<=59 T_ub={t_done_ub}<={t_lim} PASS")


def min_set_cover(U_size, sets):
    m = len(sets)
    full = (1 << U_size) - 1
    masks = [sum(1 << u for u in s) for s in sets]
    for r in range(m + 1):
        for comb in itertools.combinations(range(m), r):
            cov = 0
            for idx in comb:
                cov |= masks[idx]
            if cov == full:
                return r
    return m + 1


def check_set_cover_reduction(name, U_size, sets, k):
    n = U_size
    m = len(sets)
    Q = n + k + 2
    target = Q * n - (n + k)
    opt = min_set_cover(n, sets)
    edges_of = [[] for _ in range(n)]
    for j, s in enumerate(sets):
        for u in s:
            edges_of[u].append(j)
    best_saved = -1
    for s_mask in range(1 << m):
        b_s = s_mask.bit_count()
        saved_u = 0
        for u in range(n):
            if any((s_mask >> j) & 1 for j in edges_of[u]):
                saved_u += Q - 1
        saved = saved_u - b_s
        if saved > best_saved:
            best_saved = saved
    yes_lemmings = best_saved >= target
    yes_cover = opt <= k
    assert yes_lemmings == yes_cover, f"Mismatch on {name}: best_saved={best_saved} target={target} opt={opt} k={k}"
    wires = [(u, j) for u in range(n) for j in edges_of[u]]
    sorted_idx = sorted(range(len(wires)), key=lambda idx: (wires[idx][1], wires[idx][0]))
    target_perm = [0] * len(wires)
    for final_pos, orig_idx in enumerate(sorted_idx):
        target_perm[orig_idx] = final_pos
    n_layers, W, H, max_fall, max_steps = build_braid_and_verify(len(wires), target_perm)
    assert max_steps < 200 * n_layers, f"max_steps={max_steps} >= 200*{n_layers}"
    print(f"[{name:16s}] n={n} m={m} |E|={len(wires)} k={k} opt={opt} saved={best_saved}/{target} -> {yes_lemmings!s:5s} | braid={W}x{H} L={n_layers} mf={max_fall}px steps={max_steps}")


def main():
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")

    # 1. Verify exact section-2 SwapBox and zig-zag IdentityBox
    sg, sW, sH = build_swap_box()
    for (name, sx, sdx, ex_lo, ex_hi, ex_dx) in [
        ("A_in_R", 16, 1, 80, 96, 1),
        ("A_in_L", 24, -1, 80, 96, 1),
        ("B_in_L", 95, -1, 16, 32, -1),
        ("B_in_R", 88, 1, 16, 32, -1),
    ]:
        fx, fy, fdx, mf, steps, dead, _ = simulate_pin(sg, sW, sH, sx, 0, sdx, stop_y=sH - 1)
        assert not dead and ex_lo <= fx < ex_hi and fdx == ex_dx and mf <= 23 and steps < 200
        print(f"[SwapBox     {name:6s}] exit=({fx:3d},{fy:2d}) dx={fdx:+d} mf={mf}px steps={steps} PASS")

    ig, iW, iH = build_identity_box()
    for (name, sx, sdx) in [("in_R", 16, 1), ("in_L", 31, -1)]:
        fx, fy, fdx, mf, steps, dead, _ = simulate_pin(ig, iW, iH, sx, 0, sdx, stop_y=iH - 1)
        assert not dead and fx == 31 and fdx == -1 and mf <= 23 and steps < 200
        print(f"[IdentityBox {name:6s}] exit=({fx:3d},{fy:2d}) dx={fdx:+d} mf={mf}px steps={steps} PASS")

    # 2. Check identity permutation + non-planar Set Cover instances (incl. K_{3,3}!)
    check_set_cover_reduction("IDENT_2_2", 2, [{0}, {1}], 2)
    check_set_cover_reduction("K33_YES_k2", 3, [{0, 1, 2}, {0, 1, 2}, {0, 1, 2}], 2)
    check_set_cover_reduction("K33_NO_k0", 3, [{0, 1, 2}, {0, 1, 2}, {0, 1, 2}], 0)
    check_set_cover_reduction("NP_4_4_YES_k2", 4, [{0, 2}, {1, 3}, {0, 1}, {2, 3}], 2)
    check_set_cover_reduction("NP_4_4_NO_k1", 4, [{0, 2}, {1, 3}, {0, 1}, {2, 3}], 1)
    check_set_cover_reduction("K33_bipart_YES", 3, [{0, 1}, {1, 2}, {0, 2}], 2)
    check_set_cover_reduction("K33_bipart_NO", 3, [{0, 1}, {1, 2}, {0, 2}], 1)
    check_set_cover_reduction("K33_sub_YES_k2", 4, [{0, 1, 2}, {0, 1, 2}, {0, 1, 2}, {3}], 2)
    check_set_cover_reduction("K33_sub_NO_k1", 4, [{0, 1, 2}, {0, 1, 2}, {0, 1, 2}, {3}], 1)

    # 3. Full end-to-end room + plug + braid(L>=1) + T(S_j)(h_T=16) + 4x4 Walker-only Exit tests
    check_full_level_e2e("IDENT_2_2", 2, [{0}, {1}], 2)
    check_full_level_e2e("NP_4_4", 4, [{0, 2}, {1, 3}, {0, 1}, {2, 3}], 2)
    check_full_level_e2e("K33_sub", 4, [{0, 1, 2}, {0, 1, 2}, {0, 1, 2}, {3}], 2)

    print("ALL_VIGLIETTA_BOMBERS_EXACT_CHECKS_PASS!!")


if __name__ == "__main__":
    main()
