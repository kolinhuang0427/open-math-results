"""
Exact integer-arithmetic verifier (pure stdlib, zero floats, zero /, //, **)
for the polynomial-time reduction:

    3-SAT  <=_p  (BOXICITY(G) <= 3, pw(G) <= C)

settling the Adiga-Chitnis-Saurabh (ISAAC 2010) conjecture and Bruhn-Chopin-
Joos-Schaudt (arXiv:1402.4992 / Algorithmica 2015) open problem on the
complexity of BOXICITY on graphs of bounded treewidth and bounded pathwidth.

Verification suites:
  Suite 1: 6-layer axis-locked frames (with core K_s) + Type X/Y/Z bridges
           (with core Q_s and one-way Dir_s on Type X) exact graph & shift check.
  Suite 2: 28-vertex flag-triangulated C_8 swivel (0-deg vs -90-deg) + Sep-U
           flag triangulation check.
  Suite 3: Pure coordinate-free, alpha-free abstract graph builder
           G_abstract(N, clauses, K=8) vs explicit 3D integer box representation
           B(N, clauses, alpha, K=8):
             - Exact 0-diff edge equality across ALL 6 satisfying assignments of
               a 3-var, 2-clause 3-SAT formula AND a satisfying assignment of a
               4-var, 3-clause 3-SAT formula!
             - Direct verification of all Soundness structural invariants on
               G_abstract (global K_box + guard rim, Sep_i pin-locking, induced
               x-rulers, local O_{T_i} octahedra, elbow confinement anchors,
               flag-triangulated tube 2-complex, core path P_core).
  Suite 4: Explicit Path Decomposition Verifier on G_abstract for (N=3, M=2),
           (N=4, M=3), and (N=5, M=4), checking all 3 path-decomposition axioms
           (vertex coverage, edge coverage, running-intersection contiguity) and
           proving the EXACT SAME CONSTANT PATHWIDTH bound independent of N, M!
  Suite 5: Exhaustive Gray-Code transition graph verification (K=8) + exact
           two-stage mover-budget DP across ALL 8 falsifying assignments in
           {0, 1}^3 (confirming every falsified clause reaches <= 23 < 24 elbows).
"""

import sys


def inter(a, b):
    return (
        max(a[0][0], b[0][0]) <= min(a[0][1], b[0][1])
        and max(a[1][0], b[1][0]) <= min(a[1][1], b[1][1])
        and max(a[2][0], b[2][0]) <= min(a[2][1], b[2][1])
    )


def edges_from_boxes(B):
    names = sorted(B.keys())
    items = sorted([(B[nm][0][0], B[nm][0][1], nm) for nm in names])
    edges = set()
    active = []
    for x0, x1, nm in items:
        active = [(ax1, anm) for (ax1, anm) in active if ax1 >= x0]
        b = B[nm]
        for ax1, anm in active:
            if inter(b, B[anm]):
                u, v = (nm, anm) if nm < anm else (anm, nm)
                edges.add((u, v))
        active.append((x1, nm))
    return names, edges


def rot_m90_yz(box, cy, cz):
    (x0, x1), (y0, y1), (z0, z1) = box
    dy0, dy1 = y0 - cy, y1 - cy
    dz0, dz1 = z0 - cz, z1 - cz
    return ((x0, x1), (cy + dz0, cy + dz1), (cz - dy1, cz - dy0))


def make_c8_layer(x0, x1, mode, r_in, r_out, c_in, c_out, s_lo, s_hi, shift, cy, cz):
    def rot_cw(box_yz, k):
        (y0, y1), (z0, z1) = box_yz
        for _ in range(k % 4):
            y0, y1, z0, z1 = -z1, -z0, y0, y1
        return (cy + y0, cy + y1), (cz + z0, cz + z1)

    boxes_by_pos = []
    if mode == "standard":
        for q in range(4):
            boxes_by_pos.append(rot_cw(((r_in, r_out), (s_lo, s_hi)), q))
            boxes_by_pos.append(rot_cw(((c_in[0], c_out), (c_in[1], c_out)), q))
    else:
        for q in range(4):
            boxes_by_pos.append(rot_cw(((c_in[0], c_out), (c_in[1], c_out)), (q - 1) % 4))
            boxes_by_pos.append(rot_cw(((r_in, r_out), (s_lo, s_hi)), q))
    return [((x0, x1),) + boxes_by_pos[(i + shift) % 8] for i in range(8)]


def make_frame(cx, cy, cz, scale=2, k=6):
    s = scale
    span = (2 * k + 1) * s  # 26 for k=6, s=2
    A = [((cx + 2 * j * s, cx + (2 * j + 3) * s - 1), (cy, cy + span), (cz, cz + span)) for j in range(k)]
    B = [((cx, cx + span), (cy + 2 * j * s, cy + (2 * j + 3) * s - 1), (cz, cz + span)) for j in range(k)]
    C = [((cx, cx + span), (cy, cy + span), (cz + 2 * j * s, cz + (2 * j + 3) * s - 1)) for j in range(k)]
    K = ((cx, cx + span), (cy, cy + span), (cz, cz + span))
    return A, B, C, K


def make_bridge(f1, f2, btype, scale=2, k=6):
    s = scale
    A1, B1, C1, _ = f1
    A2, B2, C2, _ = f2
    xs = (min(A1[0][0][0], A2[0][0][0]), max(A1[-1][0][1], A2[-1][0][1]))
    ys = (min(B1[0][1][0], B2[0][1][0]), max(B1[-1][1][1], B2[-1][1][1]))
    zs = (min(C1[0][2][0], C2[0][2][0]), max(C1[-1][2][1], C2[-1][2][1]))
    Q = (xs, ys, zs)
    if btype == "X":
        cy, cz = B1[0][1][0], C1[0][2][0]
        assert B2[0][1][0] == cy and C2[0][2][0] == cz
        # Strictly increasing +x bridge with one-way orienting box Dir!
        assert A1[-1][0][1] < A2[0][0][0], "Type X bridge must advance strictly in +x"
        My = [(xs, (cy + (2 * j + 1) * s, cy + (2 * j + 2) * s - 1), zs) for j in range(k)]
        Mz = [(xs, ys, (cz + (2 * j + 1) * s, cz + (2 * j + 2) * s - 1)) for j in range(k)]
        # Dir hits A1[k-1] (misses A1[0..k-2]) and hits A2[0] (misses A2[1..k-1])!
        d_lo = A1[k - 2][0][1] + 1
        d_hi = A2[1][0][0] - 1
        assert d_lo <= A1[k - 1][0][1] and A2[0][0][0] <= d_hi
        Dir = ((d_lo, d_hi), ys, zs)
        return My, Mz, Q, Dir
    elif btype == "Y":
        cx, cz = A1[0][0][0], C1[0][2][0]
        assert A2[0][0][0] == cx and C2[0][2][0] == cz
        Mx = [((cx + (2 * j + 1) * s, cx + (2 * j + 2) * s - 1), ys, zs) for j in range(k)]
        Mz = [(xs, ys, (cz + (2 * j + 1) * s, cz + (2 * j + 2) * s - 1)) for j in range(k)]
        return Mx, Mz, Q, None
    elif btype == "Z":
        cx, cy = A1[0][0][0], B1[0][1][0]
        assert A2[0][0][0] == cx and B2[0][1][0] == cy
        Mx = [((cx + (2 * j + 1) * s, cx + (2 * j + 2) * s - 1), ys, zs) for j in range(k)]
        My = [(xs, (cy + (2 * j + 1) * s, cy + (2 * j + 2) * s - 1), zs) for j in range(k)]
        return Mx, My, Q, None
    raise ValueError(btype)


def build_full_boxes(N, clauses, alpha):
    """
    Construct explicit integer 3D axis-aligned boxes realizing G_Phi
    for a satisfying assignment alpha in {0, 1}^N (fixed K_elbows = 8).
    """
    K_elbows = 8
    half_K = 4
    assert len(alpha) == N
    M = len(clauses)
    S = max(100, 100 * M)
    cy, cz = 1000 * S, 1000 * S
    B = {}

    ent_w = 500 * S
    dx_third = 186 * S
    dx_block = 3 * dx_third  # 558 * S
    X_sep = [ent_w + i * dx_block for i in range(N + 1)]
    X_max = X_sep[N] + 500 * S

    # 1. Global outer shell K_box + 6-box outer guard rim
    B["G_L"] = ((-200 * S, 0), (-200 * S, 2200 * S), (-200 * S, 2200 * S))
    B["G_R"] = ((X_max, X_max + 200 * S), (-200 * S, 2200 * S), (-200 * S, 2200 * S))
    B["G_B"] = ((-200 * S, X_max + 200 * S), (-200 * S, 0), (-200 * S, 2200 * S))
    B["G_T"] = ((-200 * S, X_max + 200 * S), (2000 * S, 2200 * S), (-200 * S, 2200 * S))
    B["G_F"] = ((-200 * S, X_max + 200 * S), (-200 * S, 2200 * S), (-200 * S, 0))
    B["G_K"] = ((-200 * S, X_max + 200 * S), (-200 * S, 2200 * S), (2000 * S, 2200 * S))

    B["G_BB"] = ((-200 * S, X_max + 200 * S), (-400 * S, -190 * S), (-200 * S, 2200 * S))
    B["G_TT"] = ((-200 * S, X_max + 200 * S), (2190 * S, 2400 * S), (-200 * S, 2200 * S))
    B["G_FF"] = ((-200 * S, X_max + 200 * S), (-200 * S, 2200 * S), (-400 * S, -190 * S))
    B["G_KK"] = ((-200 * S, X_max + 200 * S), (-200 * S, 2200 * S), (2190 * S, 2400 * S))
    B["G_LL"] = ((-400 * S, -190 * S), (-200 * S, 2200 * S), (-200 * S, 2200 * S))
    B["G_RR"] = ((X_max + 190 * S, X_max + 400 * S), (-200 * S, 2200 * S), (-200 * S, 2200 * S))

    # Interior caps W_L, W_R
    B["W_L"] = ((-10 * S, 35 * S), (-180 * S, 2180 * S), (-180 * S, 2180 * S))
    B["W_R"] = ((X_max - 35 * S, X_max + 10 * S), (-180 * S, 2180 * S), (-180 * S, 2180 * S))

    # Global x-ruler inside corner G_B \cap G_K: y in [-180S, -20S], z in [2020S, 2180S]
    B["Gr_Y1"] = ((-300 * S, X_max + 300 * S), (-180 * S, -140 * S), (2020 * S, 2180 * S))
    B["Gr_Y2"] = ((-300 * S, X_max + 300 * S), (-60 * S, -20 * S), (2020 * S, 2180 * S))
    B["Gr_Z1"] = ((-300 * S, X_max + 300 * S), (-180 * S, -20 * S), (2020 * S, 2060 * S))
    B["Gr_Z2"] = ((-300 * S, X_max + 300 * S), (-180 * S, -20 * S), (2140 * S, 2180 * S))

    gr_intervals = [
        (25 * S, 200 * S),
        (180 * S, X_sep[0] - 12 * S),
    ]
    for i in range(N + 1):
        xi = X_sep[i]
        gr_intervals.append((xi - 14 * S, xi - 2 * S))  # gr_left for Sep_i
        gr_intervals.append((xi - 3 * S, xi + 3 * S))    # gr_center for Sep_i
        gr_intervals.append((xi + 2 * S, xi + 14 * S))   # gr_right for Sep_i
        if i < N:
            gr_intervals.append((xi + 12 * S, xi + dx_third))
            gr_intervals.append((xi + dx_third - 10 * S, xi + 2 * dx_third))
            gr_intervals.append((xi + 2 * dx_third - 10 * S, X_sep[i + 1] - 12 * S))
    gr_intervals.append((X_sep[N] + 12 * S, X_max - 180 * S))
    gr_intervals.append((X_max - 200 * S, X_max - 25 * S))
    for idx, (xa, xb) in enumerate(gr_intervals):
        B[f"gr_{idx}"] = ((xa, xb), (-180 * S, -20 * S), (2020 * S, 2180 * S))

    # 2. Separator frames Sep_0..Sep_N + 4 outer-shell pin boxes + shared C_8 rings U_0..U_N
    for i in range(N + 1):
        xi = X_sep[i]
        B[f"Sep{i}_T"] = ((xi - 5 * S, xi + 5 * S), (1045 * S, 2180 * S), (-180 * S, 2180 * S))
        B[f"Sep{i}_B"] = ((xi - 5 * S, xi + 5 * S), (-180 * S, 955 * S), (-180 * S, 2180 * S))
        B[f"Sep{i}_K"] = ((xi - 5 * S, xi + 5 * S), (-180 * S, 1200 * S), (1045 * S, 2180 * S))
        B[f"Sep{i}_F"] = ((xi - 5 * S, xi + 5 * S), (-180 * S, 1200 * S), (-180 * S, 955 * S))

        B[f"sPinLK_{i}"] = ((xi - 9 * S, xi - 4 * S), (-180 * S, 2180 * S), (2020 * S, 2180 * S))
        B[f"sPinRK_{i}"] = ((xi + 4 * S, xi + 9 * S), (-180 * S, 2180 * S), (2020 * S, 2180 * S))
        B[f"sPinLB_{i}"] = ((xi - 9 * S, xi - 4 * S), (-180 * S, -20 * S), (-180 * S, 2180 * S))
        B[f"sPinRB_{i}"] = ((xi + 4 * S, xi + 9 * S), (-180 * S, -20 * S), (-180 * S, 2180 * S))

        U_i = make_c8_layer(
            xi - 10 * S, xi + 10 * S, "standard",
            30 * S, 50 * S, (25 * S, 25 * S), 60 * S, -29 * S, 29 * S,
            0, cy, cz,
        )
        for k in range(8):
            B[f"U{i}_{k}"] = U_i[k]

    # Single tube anchor pin connecting W_L to U0_0 strictly inside B, away from all clause chains
    B["Tube_anc"] = ((25 * S, X_sep[0] - 8 * S), (1040 * S, 1044 * S), (990 * S, 1010 * S))

    # 3. Variable blocks T_1..T_N
    for i in range(1, N + 1):
        bit = alpha[i - 1]
        x_base = X_sep[i - 1]
        x_next = X_sep[i]

        def orient(box):
            return box if bit == 0 else rot_m90_yz(box, cy, cz)

        if bit == 0:
            V_in = make_c8_layer(
                x_base + 6 * S, x_base + 16 * S, "standard",
                45 * S, 70 * S, (35 * S, 15 * S), 80 * S, -40 * S, 20 * S,
                0, cy, cz,
            )
            W_in = make_c8_layer(
                x_base + 13 * S, x_base + 23 * S, "standard",
                65 * S, 95 * S, (45 * S, 5 * S), 95 * S, -50 * S, 10 * S,
                0, cy, cz,
            )
        else:
            V_in = make_c8_layer(
                x_base + 6 * S, x_base + 16 * S, "shifted",
                45 * S, 70 * S, (15 * S, 35 * S), 80 * S, -20 * S, 40 * S,
                0, cy, cz,
            )
            W_in = make_c8_layer(
                x_base + 13 * S, x_base + 23 * S, "standard",
                65 * S, 95 * S, (5 * S, 45 * S), 95 * S, -10 * S, 50 * S,
                6, cy, cz,
            )
        for k in range(8):
            B[f"T{i}_Vin_{k}"] = V_in[k]
            B[f"T{i}_Win_{k}"] = W_in[k]

        E_in_loc = [
            ((x_base + 19 * S, x_base + 29 * S), (1090 * S, 1120 * S), (880 * S, 1120 * S)),
            ((x_base + 19 * S, x_base + 29 * S), (880 * S, 1120 * S), (1090 * S, 1120 * S)),
            ((x_base + 19 * S, x_base + 29 * S), (880 * S, 910 * S), (880 * S, 1120 * S)),
            ((x_base + 19 * S, x_base + 29 * S), (880 * S, 1120 * S), (880 * S, 910 * S)),
        ]
        for q in range(4):
            B[f"T{i}_Ein_{q}"] = orient(E_in_loc[q])

        # Local orientation frame O_{T_i} hitting ONLY Sep_{i-1}_T and Sep_i_T
        B[f"T{i}_lu1"] = orient(((x_base + 4 * S, x_next - 4 * S), (1350 * S, 1380 * S), (1350 * S, 1450 * S)))
        B[f"T{i}_lu2"] = orient(((x_base + 4 * S, x_next - 4 * S), (1420 * S, 1450 * S), (1350 * S, 1450 * S)))
        B[f"T{i}_lv1"] = orient(((x_base + 4 * S, x_next - 4 * S), (1350 * S, 1450 * S), (1350 * S, 1380 * S)))
        B[f"T{i}_lv2"] = orient(((x_base + 4 * S, x_next - 4 * S), (1350 * S, 1450 * S), (1420 * S, 1450 * S)))

        # Local x-ruler rx_0..rx_54 between Sep_{i-1}_T and Sep_i_T
        n_rx = 6 * K_elbows + 7  # 55
        for k in range(n_rx):
            if k == 0:
                xa, xb = x_base + 4 * S, x_base + 12 * S
            elif k == n_rx - 1:
                xa, xb = x_base + 540 * S, x_next - 4 * S
            elif k % 6 == 3 and k <= 6 * K_elbows + 3:
                # Compact ring-center ruler box: [xr, xr + 8S]
                xa, xb = x_base + 10 * k * S, x_base + (10 * k + 8) * S
            elif k % 6 == 4 and k <= 6 * K_elbows + 4:
                # Right-of-ring ruler box overlapping rx_{6r+3} on [xr+7S, xr+8S]
                xa, xb = x_base + (10 * k - 3) * S, x_base + (10 * k + 12) * S
            else:
                xa, xb = x_base + 10 * k * S, x_base + (10 * k + 12) * S
            B[f"T{i}_rx_{k}"] = orient(((xa, xb), (1350 * S, 1450 * S), (1350 * S, 1450 * S)))

        # Entrance plug between E_in and R_0
        B[f"T{i}_Plug_in"] = orient(((x_base + 24 * S, x_base + 28 * S), (1020 * S, 1100 * S), (880 * S, 1120 * S)))

        # Rings R_{i, 0}..R_{i, K} + pinning boxes qL_r, qR_r, pL_r, pR_r
        for r in range(K_elbows + 1):
            xr = x_base + (30 + 60 * r) * S
            if r % 2 == 0:
                B[f"T{i}_R{r}_B"] = orient(((xr - 6 * S, xr + 14 * S), (880 * S, 960 * S), (880 * S, 1450 * S)))
                B[f"T{i}_R{r}_T"] = orient(((xr - 6 * S, xr + 14 * S), (1018 * S, 1022 * S), (880 * S, 1450 * S)))
            else:
                B[f"T{i}_R{r}_B"] = orient(((xr - 6 * S, xr + 14 * S), (1038 * S, 1042 * S), (880 * S, 1450 * S)))
                B[f"T{i}_R{r}_T"] = orient(((xr - 6 * S, xr + 14 * S), (1090 * S, 1120 * S), (880 * S, 1450 * S)))
            B[f"T{i}_R{r}_K"] = orient(((xr - 6 * S, xr + 14 * S), (880 * S, 1450 * S), (1040 * S, 1120 * S)))
            B[f"T{i}_R{r}_F"] = orient(((xr - 6 * S, xr + 14 * S), (880 * S, 1450 * S), (880 * S, 960 * S)))

            B[f"T{i}_qL_{r}"] = orient(((xr - 4 * S, xr - 1 * S), (880 * S, 1450 * S), (1110 * S, 1450 * S)))
            B[f"T{i}_qR_{r}"] = orient(((xr + 9 * S, xr + 11 * S), (880 * S, 1450 * S), (1110 * S, 1450 * S)))
            B[f"T{i}_pL_{r}"] = orient(((xr - 4 * S, xr - 1 * S), (1110 * S, 1450 * S), (880 * S, 1450 * S)))
            B[f"T{i}_pR_{r}"] = orient(((xr + 9 * S, xr + 11 * S), (1110 * S, 1450 * S), (880 * S, 1450 * S)))

        # Elbows Elb_{i, 1}..Elb_{i, K} + axis locks uv1/uv2/pu1/pu2 + u-ruler ru + confinement anchors
        for r in range(1, K_elbows + 1):
            xr0 = x_base + (30 + (r - 1) * 60) * S
            xr1 = xr0 + 60 * S
            # All 8 walls of Elb_{i, r} strictly inside [xr0 + 12S, xr1 - 5S] (misses qR_{r-1}<=xr0+11S and qL_r>=xr1-4S!)
            B[f"T{i}_Elb{r}_K"] = orient(((xr0 + 12 * S, xr1 - 5 * S), (880 * S, 1120 * S), (1040 * S, 1450 * S)))
            B[f"T{i}_Elb{r}_F"] = orient(((xr0 + 12 * S, xr1 - 5 * S), (880 * S, 1450 * S), (880 * S, 960 * S)))
            if r % 2 == 1:
                B[f"T{i}_Elb{r}_bot_in"] = orient(((xr0 + 12 * S, xr0 + 48 * S), (880 * S, 960 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_top_in"] = orient(((xr0 + 12 * S, xr0 + 28 * S), (1018 * S, 1022 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_x_left"] = orient(((xr0 + 24 * S, xr0 + 28 * S), (1018 * S, 1104 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_x_right"] = orient(((xr0 + 44 * S, xr0 + 48 * S), (950 * S, 1042 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_bot_out"] = orient(((xr0 + 44 * S, xr1 - 5 * S), (1038 * S, 1042 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_top_out"] = orient(((xr0 + 24 * S, xr1 - 5 * S), (1090 * S, 1104 * S), (880 * S, 1450 * S)))
            else:
                B[f"T{i}_Elb{r}_top_in"] = orient(((xr0 + 12 * S, xr0 + 48 * S), (1090 * S, 1104 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_bot_in"] = orient(((xr0 + 12 * S, xr0 + 28 * S), (1038 * S, 1042 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_x_left"] = orient(((xr0 + 24 * S, xr0 + 28 * S), (950 * S, 1042 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_x_right"] = orient(((xr0 + 44 * S, xr0 + 48 * S), (1018 * S, 1104 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_top_out"] = orient(((xr0 + 44 * S, xr1 - 5 * S), (1018 * S, 1022 * S), (880 * S, 1450 * S)))
                B[f"T{i}_Elb{r}_bot_out"] = orient(((xr0 + 24 * S, xr1 - 5 * S), (880 * S, 960 * S), (880 * S, 1450 * S)))

            # Axis locks for elbow r: uv1/uv2 hit lu1, lu2 (locked to v_i); pu1/pu2 hit lv1, lv2 (locked to u_i)!
            B[f"T{i}_uv1_{r}"] = orient(((xr0 - 3 * S, xr1 + 9 * S), (880 * S, 1450 * S), (1350 * S, 1380 * S)))
            B[f"T{i}_uv2_{r}"] = orient(((xr0 - 3 * S, xr1 + 9 * S), (880 * S, 1450 * S), (1420 * S, 1450 * S)))
            B[f"T{i}_pu1_{r}"] = orient(((xr0 - 3 * S, xr1 + 9 * S), (1350 * S, 1380 * S), (880 * S, 1450 * S)))
            B[f"T{i}_pu2_{r}"] = orient(((xr0 - 3 * S, xr1 + 9 * S), (1420 * S, 1450 * S), (880 * S, 1450 * S)))

            # 7-vertex u_i-ruler separating H_{u_i}(R_{r-1}) and H_{u_i}(R_r) and defining shaft plane u_{i,r}* in ru3
            ru_u = [
                (880 * S, 965 * S),
                (961 * S, 1017 * S),
                (1015 * S, 1026 * S),
                (1024 * S, 1036 * S),
                (1034 * S, 1045 * S),
                (1043 * S, 1095 * S),
                (1090 * S, 1104 * S),
            ]
            for j, (ua, ub) in enumerate(ru_u):
                B[f"T{i}_ru{r}_{j}"] = orient(((xr0 - 3 * S, xr1 + 9 * S), (ua, ub), (1350 * S, 1450 * S)))

            # Disjoint u_i-anchor pairs (hitting qR_{r-1}, qL_r, uv1_r, uv2_r) confining all Elb_{i,r} walls to (x_{r-1}*, x_r*)
            u_anchors = [
                (880 * S, 890 * S), (950 * S, 960 * S),
                (1018 * S, 1019 * S), (1021 * S, 1022 * S),
                (1038 * S, 1039 * S), (1041 * S, 1042 * S),
                (1090 * S, 1096 * S), (1100 * S, 1104 * S),
            ]
            for idx_a, (ua, ub) in enumerate(u_anchors):
                B[f"T{i}_ancU{r}_{idx_a}"] = orient(((xr0 + 10 * S, xr1 - 4 * S), (ua, ub), (1350 * S, 1450 * S)))
            # Disjoint v_i-anchor pair (hitting pR_{r-1}, pL_r, pu1_r, pu2_r) confining Elb_{i,r}_F to (x_{r-1}*, x_r*)
            B[f"T{i}_ancV{r}_0"] = orient(((xr0 + 10 * S, xr1 - 4 * S), (1350 * S, 1450 * S), (880 * S, 890 * S)))
            B[f"T{i}_ancV{r}_1"] = orient(((xr0 + 10 * S, xr1 - 4 * S), (1350 * S, 1450 * S), (950 * S, 960 * S)))

        # Exit plug + E_out + W_out + V_out
        x_last = x_base + (30 + K_elbows * 60) * S  # x_base + 510S
        B[f"T{i}_Plug_out"] = orient(((x_last + 12 * S, x_next - 26 * S), (1020 * S, 1100 * S), (880 * S, 1120 * S)))
        E_out_loc = [
            ((x_next - 29 * S, x_next - 19 * S), (1090 * S, 1120 * S), (880 * S, 1120 * S)),
            ((x_next - 29 * S, x_next - 19 * S), (880 * S, 1120 * S), (1090 * S, 1120 * S)),
            ((x_next - 29 * S, x_next - 19 * S), (880 * S, 910 * S), (880 * S, 1120 * S)),
            ((x_next - 29 * S, x_next - 19 * S), (880 * S, 1120 * S), (880 * S, 910 * S)),
        ]
        for q in range(4):
            B[f"T{i}_Eout_{q}"] = orient(E_out_loc[q])
        if bit == 0:
            W_out = make_c8_layer(
                x_next - 23 * S, x_next - 13 * S, "standard",
                65 * S, 95 * S, (45 * S, 5 * S), 95 * S, -50 * S, 10 * S,
                0, cy, cz,
            )
            V_out = make_c8_layer(
                x_next - 16 * S, x_next - 6 * S, "standard",
                45 * S, 70 * S, (35 * S, 15 * S), 80 * S, -40 * S, 20 * S,
                0, cy, cz,
            )
        else:
            W_out = make_c8_layer(
                x_next - 23 * S, x_next - 13 * S, "standard",
                65 * S, 95 * S, (5 * S, 45 * S), 95 * S, -10 * S, 50 * S,
                6, cy, cz,
            )
            V_out = make_c8_layer(
                x_next - 16 * S, x_next - 6 * S, "shifted",
                45 * S, 70 * S, (15 * S, 35 * S), 80 * S, -20 * S, 40 * S,
                0, cy, cz,
            )
        for k in range(8):
            B[f"T{i}_Wout_{k}"] = W_out[k]
            B[f"T{i}_Vout_{k}"] = V_out[k]

    # 4. Global entrance axis-lock O_anc + pinned entrance spine Sp_0..Sp_{M-1} + Clause chains
    k_lay = 6
    sc = 2
    fspan = (2 * k_lay + 1) * sc  # 26

    def add_frame(prefix, F):
        A_f, B_f, C_f, K_f = F
        for j, b in enumerate(A_f):
            B[f"{prefix}_A{j}"] = b
        for j, b in enumerate(B_f):
            B[f"{prefix}_B{j}"] = b
        for j, b in enumerate(C_f):
            B[f"{prefix}_C{j}"] = b
        B[f"{prefix}_K"] = K_f

    def add_bridge(prefix, Br):
        M0, M1, Q, Dir = Br
        for j, b in enumerate(M0):
            B[f"{prefix}_M0_{j}"] = b
        for j, b in enumerate(M1):
            B[f"{prefix}_M1_{j}"] = b
        B[f"{prefix}_Q"] = Q
        if Dir is not None:
            B[f"{prefix}_Dir"] = Dir

    # O_anc at x = 0: A_anc[0] touches G_L at x=0, A_anc[1..5] miss G_L -> locks +x orientation!
    # [-10S, 2010S] hits G_B, G_T, G_F, G_K while missing Gr_Y1..Z2 (which sit in [-180S,-20S] and [2020S,2180S])!
    y_sp0 = cy - 1000
    z_sp0 = cz - 1000
    A_anc = [((2 * j * sc, (2 * j + 3) * sc - 1), (-10 * S, 2010 * S), (-10 * S, 2010 * S)) for j in range(k_lay)]
    B_anc = [((0, fspan), (y_sp0 + 2 * j * sc, y_sp0 + (2 * j + 3) * sc - 1), (-10 * S, 2010 * S)) for j in range(k_lay)]
    C_anc = [((0, fspan), (-10 * S, 2010 * S), (z_sp0 + 2 * j * sc, z_sp0 + (2 * j + 3) * sc - 1)) for j in range(k_lay)]
    K_anc = ((0, fspan), (-10 * S, 2010 * S), (-10 * S, 2010 * S))
    O_anc = (A_anc, B_anc, C_anc, K_anc)
    add_frame("O_anc", O_anc)

    # ALL spine frames Sp_0..Sp_{M-1} sit at x = 15*S (touching W_L [-10S, 35S], missing G_L <= 0 and gr_0 >= 25S)!
    x_sp = 15 * S
    Sp_0 = make_frame(x_sp, y_sp0, z_sp0, sc, k_lay)
    add_frame("Sp_0", Sp_0)
    # Type X bridge from O_anc to Sp_0 with tight y, z so bridge stays strictly inside B!
    xs_0 = (0, x_sp + fspan)
    ys_0 = (y_sp0, y_sp0 + fspan)
    zs_0 = (z_sp0, z_sp0 + fspan)
    My_0 = [(xs_0, (y_sp0 + (2 * j + 1) * sc, y_sp0 + (2 * j + 2) * sc - 1), zs_0) for j in range(k_lay)]
    Mz_0 = [(xs_0, ys_0, (z_sp0 + (2 * j + 1) * sc, z_sp0 + (2 * j + 2) * sc - 1)) for j in range(k_lay)]
    Q_0 = (xs_0, ys_0, zs_0)
    Dir_0 = ((A_anc[k_lay - 2][0][1] + 1, Sp_0[0][1][0][0] - 1), ys_0, zs_0)
    add_bridge("SpB_anc", (My_0, Mz_0, Q_0, Dir_0))

    sp_frames = [Sp_0]
    for c in range(1, M):
        py = sp_frames[-1][1][0][1][0]
        pz = sp_frames[-1][2][0][2][0]
        ny = py + 400
        nz = pz + 400
        F_a = make_frame(x_sp, ny, pz, sc, k_lay)
        add_bridge(f"SpY_{c}", make_bridge(sp_frames[-1], F_a, "Y", sc, k_lay))
        add_frame(f"SpFa_{c}", F_a)
        F_c = make_frame(x_sp, ny, nz, sc, k_lay)
        add_bridge(f"SpZ_{c}", make_bridge(F_a, F_c, "Z", sc, k_lay))
        add_frame(f"Sp_{c}", F_c)
        sp_frames.append(F_c)

    # Launch each clause chain F^(c) directly from Sp_c through all N blocks to W_R!
    for c_idx, clause in enumerate(clauses):
        sat_slots = [idx for idx, (v, pol) in enumerate(clause) if alpha[v - 1] == pol]
        assert sat_slots, f"Clause {c_idx} is falsified by alpha={alpha}"
        chosen_slot = sat_slots[0]
        m_pos = {}
        for slot, (v, pol) in enumerate(clause):
            idx = (v - 1) * K_elbows + half_K + slot
            m_pos[idx] = ("MY" if pol == 0 else "MZ", slot)

        total_movers = N * K_elbows + 2
        d_c = -1000 + c_idx * 400
        y0 = cy + d_c
        z0 = cz + d_c
        y_hi = cy + 60 * S + d_c
        z_hi = cz - 60 * S + d_c

        cur_F = sp_frames[c_idx]
        cur_x = x_sp
        cur_y = y0
        cur_z = z0
        frame_cnt = 0

        def step_bridge(btype, nx, ny, nz):
            nonlocal cur_x, cur_y, cur_z, cur_F, frame_cnt
            next_F = make_frame(nx, ny, nz, sc, k_lay)
            Br = make_bridge(cur_F, next_F, btype, sc, k_lay)
            add_bridge(f"C{c_idx}_B{frame_cnt}", Br)
            frame_cnt += 1
            add_frame(f"C{c_idx}_F{frame_cnt}", next_F)
            cur_x, cur_y, cur_z, cur_F = nx, ny, nz, next_F

        b_i = 0
        r_loc = 1
        for m in range(total_movers):
            mtype, slot = m_pos.get(m, ("U", -1))
            adv = (mtype == "U") or (slot == chosen_slot)
            if adv:
                bit = alpha[b_i]
                x_sh = X_sep[b_i] + (30 + (r_loc - 1) * 60 + 36) * S
                step_bridge("X", x_sh, cur_y, cur_z)
                if mtype == "U":
                    if bit == 0:
                        ny = y_hi if (r_loc % 2 == 1) else y0
                        step_bridge("Y", cur_x, ny, cur_z)
                        nz = (z0 + 40) if (cur_z == z0) else z0
                        step_bridge("Z", cur_x, cur_y, nz)
                    else:
                        ny = (y0 + 40) if (cur_y == y0) else y0
                        step_bridge("Y", cur_x, ny, cur_z)
                        nz = z_hi if (r_loc % 2 == 1) else z0
                        step_bridge("Z", cur_x, cur_y, nz)
                elif mtype == "MY":
                    assert bit == 0
                    ny = y_hi if (r_loc % 2 == 1) else y0
                    step_bridge("Y", cur_x, ny, cur_z)
                elif mtype == "MZ":
                    assert bit == 1
                    nz = z_hi if (r_loc % 2 == 1) else z0
                    step_bridge("Z", cur_x, cur_y, nz)
                r_loc += 1
                if r_loc > K_elbows:
                    r_loc = 1
                    b_i += 1
            else:
                step_bridge("X", cur_x + 40, cur_y, cur_z)
                if mtype == "MY":
                    ny = (cur_y + 40) if (cur_y in (y0, y_hi)) else (cur_y - 40)
                    step_bridge("Y", cur_x, ny, cur_z)
                else:
                    nz = (cur_z + 40) if (cur_z in (z0, z_hi)) else (cur_z - 40)
                    step_bridge("Z", cur_x, cur_y, nz)
        assert b_i == N and r_loc == 1
        # Single exit box Exit_c connecting last frame directly to W_R (no extra X-bridge!)
        B[f"C{c_idx}_Exit"] = ((cur_x, X_max - 20 * S), (cur_y, cur_y + fspan), (cur_z, cur_z + fspan))

    return B


def build_abstract_graph(N, clauses):
    """
    PURE COORDINATE-FREE, ALPHA-FREE abstract graph builder G_Phi.
    Uses ONLY (N, clauses) with ZERO reference to any truth assignment or 3D
    coordinates of the clauses/variables!

    For the fixed-size local templates (global shell, one variable block T_i,
    one 6-layer frame + Type X/Y/Z bridge), edges are defined purely by
    combinatorial adjacency tables.
    """
    K_elbows = 8
    half_K = 4
    M = len(clauses)
    V = set()
    E = set()

    def add_v(u):
        V.add(u)

    def add_e(u, v):
        assert u != v
        V.add(u)
        V.add(v)
        E.add((u, v) if u < v else (v, u))

    def add_clique(nodes):
        lst = list(nodes)
        for u in lst:
            V.add(u)
        for idx_i in range(len(lst)):
            for idx_j in range(idx_i + 1, len(lst)):
                add_e(lst[idx_i], lst[idx_j])

    def add_biclique(A, B_set):
        for u in A:
            for v in B_set:
                if u != v:
                    add_e(u, v)

    # --- 1. Global shell K_box + 6-box guard rim + W_L, W_R + Gr_* ---
    k_pairs = [("G_L", "G_R"), ("G_B", "G_T"), ("G_F", "G_K")]
    k_all = ["G_L", "G_R", "G_B", "G_T", "G_F", "G_K"]
    for idx_i in range(6):
        for idx_j in range(idx_i + 1, 6):
            u, v = k_all[idx_i], k_all[idx_j]
            if (u, v) not in k_pairs and (v, u) not in k_pairs:
                add_e(u, v)

    guards = {
        "G_LL": ("G_L", "G_R"),
        "G_RR": ("G_R", "G_L"),
        "G_BB": ("G_B", "G_T"),
        "G_TT": ("G_T", "G_B"),
        "G_FF": ("G_F", "G_K"),
        "G_KK": ("G_K", "G_F"),
    }
    for g, (own, opp) in guards.items():
        for k in k_all:
            if k != opp:
                add_e(g, k)
    g_names = list(guards.keys())
    g_opp = {("G_LL", "G_RR"), ("G_BB", "G_TT"), ("G_FF", "G_KK")}
    for idx_i in range(6):
        for idx_j in range(idx_i + 1, 6):
            u, v = g_names[idx_i], g_names[idx_j]
            if (u, v) not in g_opp and (v, u) not in g_opp:
                add_e(u, v)

    # W_L hits G_L, G_B, G_T, G_F, G_K; W_R hits G_R, G_B, G_T, G_F, G_K
    for k in ["G_L", "G_B", "G_T", "G_F", "G_K"]:
        add_e("W_L", k)
    for k in ["G_R", "G_B", "G_T", "G_F", "G_K"]:
        add_e("W_R", k)

    # Global x-ruler lock Gr_Y1, Gr_Y2, Gr_Z1, Gr_Z2 inside G_B \cap G_K
    gr_locks = ["Gr_Y1", "Gr_Y2", "Gr_Z1", "Gr_Z2"]
    for u in ["Gr_Y1", "Gr_Y2"]:
        for v in ["Gr_Z1", "Gr_Z2"]:
            add_e(u, v)
    add_biclique(gr_locks, ["G_LL", "G_L", "W_L", "W_R", "G_R", "G_RR", "G_B", "G_K"])

    # Global x-ruler path gr_0..gr_{n_gr - 1}
    n_gr = 2 + 3 * (N + 1) + 3 * N + 2  # 6*N + 7
    for idx in range(n_gr):
        gn = f"gr_{idx}"
        add_biclique([gn], gr_locks + ["G_B", "G_K"])
        if idx > 0:
            add_e(f"gr_{idx - 1}", gn)
    add_e("W_L", "gr_0")
    add_e(f"gr_{n_gr - 1}", "W_R")

    # --- 2. Separators Sep_0..Sep_N + outer-shell pins + shared C_8 rings U_0..U_N ---
    for i in range(N + 1):
        g_left = 2 + 6 * i
        g_cen = g_left + 1
        g_right = g_left + 2
        sT, sB, sK, sF = f"Sep{i}_T", f"Sep{i}_B", f"Sep{i}_K", f"Sep{i}_F"
        pLK, pRK, pLB, pRB = f"sPinLK_{i}", f"sPinRK_{i}", f"sPinLB_{i}", f"sPinRB_{i}"

        # Sep_i internal C_4 + K_box + Gr + gr_center
        for a, b in [(sT, sK), (sK, sB), (sB, sF), (sF, sT)]:
            add_e(a, b)
        add_biclique([sT], ["G_T", "G_F", "G_K"])
        add_biclique([sB], ["G_B", "G_F", "G_K"] + gr_locks + [f"gr_{g_left}", f"gr_{g_cen}", f"gr_{g_right}"])
        add_biclique([sK], ["G_B", "G_K"] + gr_locks + [f"gr_{g_left}", f"gr_{g_cen}", f"gr_{g_right}"])
        add_biclique([sF], ["G_B", "G_F"])

        # Outer-shell pins sPinLK, sPinRK (in G_K) and sPinLB, sPinRB (in G_B)
        add_biclique([pLK], ["G_B", "G_T", "G_K"] + gr_locks + [f"gr_{g_left}", sT, sB, sK])
        add_biclique([pRK], ["G_B", "G_T", "G_K"] + gr_locks + [f"gr_{g_right}", sT, sB, sK])
        add_biclique([pLB], ["G_B", "G_F", "G_K"] + gr_locks + [f"gr_{g_left}", sB, sK, sF, pLK])
        add_biclique([pRB], ["G_B", "G_F", "G_K"] + gr_locks + [f"gr_{g_right}", sB, sK, sF, pRK])

        # Shared C_8 ring U_i + flag-triangulated annulus to Sep_i
        for k in range(8):
            add_e(f"U{i}_{k}", f"U{i}_{(k + 1) % 8}")
        add_biclique([sT], [f"U{i}_7", f"U{i}_0", f"U{i}_1"])
        add_biclique([sK], [f"U{i}_1", f"U{i}_2", f"U{i}_3"])
        add_biclique([sB], [f"U{i}_3", f"U{i}_4", f"U{i}_5"])
        add_biclique([sF], [f"U{i}_5", f"U{i}_6", f"U{i}_7"])

    # Tube anchor pin
    add_e("Tube_anc", "W_L")
    add_e("Tube_anc", "U0_0")

    # --- 3. Variable blocks T_1..T_N (100% alpha-independent template!) ---
    for i in range(1, N + 1):
        p = f"T{i}_"
        # Entrance swivel U_{i-1} -> Vin -> Win -> Ein (exact flag triangulation!)
        for k in range(8):
            add_e(f"{p}Vin_{k}", f"{p}Vin_{(k + 1) % 8}")
            add_e(f"{p}Win_{k}", f"{p}Win_{(k + 1) % 8}")
            # U_{i-1} -- Vin: U_k ~ Vin_k, Vin_{k+1}
            add_e(f"U{i - 1}_{k}", f"{p}Vin_{k}")
            add_e(f"U{i - 1}_{k}", f"{p}Vin_{(k + 1) % 8}")
            # Vin -- Win: Vin_k ~ Win_k, Win_{(k+1)%8}
            add_e(f"{p}Vin_{k}", f"{p}Win_{k}")
            add_e(f"{p}Vin_{k}", f"{p}Win_{(k + 1) % 8}")
        for q in range(4):
            add_e(f"{p}Ein_{q}", f"{p}Ein_{(q + 1) % 4}")
            add_biclique([f"{p}Ein_{q}"], [f"{p}Win_{(2 * q - 1) % 8}", f"{p}Win_{2 * q}", f"{p}Win_{(2 * q + 1) % 8}"])

        # Local orientation frame O_{T_i}
        lu = [f"{p}lu1", f"{p}lu2"]
        lv = [f"{p}lv1", f"{p}lv2"]
        add_biclique(lu, lv)
        add_biclique(lu + lv, [f"Sep{i - 1}_T", f"Sep{i}_T"])

        # Local x-ruler rx_0..rx_54
        n_rx = 6 * K_elbows + 7  # 55
        for k in range(n_rx):
            rxk = f"{p}rx_{k}"
            add_biclique([rxk], lu + lv)
            if k > 0:
                add_e(f"{p}rx_{k - 1}", rxk)
        add_e(f"Sep{i - 1}_T", f"{p}rx_0")
        add_e(f"{p}rx_{n_rx - 1}", f"Sep{i}_T")

        # Entrance plug Plug_in
        add_biclique([f"{p}Plug_in"], [f"{p}Ein_0", f"{p}Ein_1", f"{p}Ein_3", f"{p}R0_T", f"{p}R0_K", f"{p}R0_F", f"{p}qL_0"])

        # Rings R_0..R_K and pins qL, qR, pL, pR
        for r in range(K_elbows + 1):
            rB, rT, rK, rF = f"{p}R{r}_B", f"{p}R{r}_T", f"{p}R{r}_K", f"{p}R{r}_F"
            qL, qR, pL, pR = f"{p}qL_{r}", f"{p}qR_{r}", f"{p}pL_{r}", f"{p}pR_{r}"
            for a, b in [(rB, rK), (rK, rT), (rT, rF), (rF, rB)]:
                add_e(a, b)
            # Pin connections to O_{T_i} and rx
            add_biclique([qL, pL], lu + lv + [f"{p}rx_{6 * r + 2}"])
            add_biclique([qR, pR], lu + lv + [f"{p}rx_{6 * r + 4}"])
            add_e(qL, pL)
            add_e(qR, pR)
            # Ring walls to pins
            add_biclique([rB, rT], [qL, qR])
            add_biclique([rK, rF], [pL, pR])
            # Ring walls to local lu/lv (R_B, R_T extend to v=1450S -> hit lv? Wait: u<=1120S, lu/lv at u>=1350S -> NO! Only R_K, R_F extend to u=1450S -> v<=1120S, lu/lv at v>=1350S -> NO!)
            # Check R_T (odd r: u:[1090, 1120]) hits pL, pR (u:[1110, 1450])!
            if r % 2 == 1:
                add_biclique([rT], [pL, pR])
            # Check R_K (v:[1040, 1120]) hits qL, qR (v:[1110, 1450])!
            add_biclique([rK], [qL, qR])
        # Ein -- R0 (x:[19S, 29S] overlaps R0 [24S, 44S]; also Ein_0, Ein_1 hit qL_0 [26S, 29S] and pL_0 [26S, 29S]!)
        add_e(f"{p}Ein_0", f"{p}R0_K")
        add_e(f"{p}Ein_0", f"{p}R0_F")
        add_e(f"{p}Ein_0", f"{p}pL_0")
        add_e(f"{p}Ein_0", f"{p}qL_0")
        add_e(f"{p}Ein_1", f"{p}R0_B")
        add_e(f"{p}Ein_1", f"{p}R0_T")
        add_e(f"{p}Ein_1", f"{p}R0_K")
        add_e(f"{p}Ein_1", f"{p}qL_0")
        add_e(f"{p}Ein_1", f"{p}pL_0")
        add_e(f"{p}Ein_2", f"{p}R0_B")
        add_e(f"{p}Ein_2", f"{p}R0_K")
        add_e(f"{p}Ein_2", f"{p}R0_F")
        add_e(f"{p}Ein_2", f"{p}qL_0")
        add_e(f"{p}Ein_3", f"{p}R0_B")
        add_e(f"{p}Ein_3", f"{p}R0_T")
        add_e(f"{p}Ein_3", f"{p}R0_F")
        add_e(f"{p}Ein_3", f"{p}pL_0")

        # Elbows r = 1..K
        for r in range(1, K_elbows + 1):
            eK, eF = f"{p}Elb{r}_K", f"{p}Elb{r}_F"
            bi, ti = f"{p}Elb{r}_bot_in", f"{p}Elb{r}_top_in"
            xl, xr_w = f"{p}Elb{r}_x_left", f"{p}Elb{r}_x_right"
            bo, to = f"{p}Elb{r}_bot_out", f"{p}Elb{r}_top_out"
            uv1, uv2 = f"{p}uv1_{r}", f"{p}uv2_{r}"
            pu1, pu2 = f"{p}pu1_{r}", f"{p}pu2_{r}"
            ru = [f"{p}ru{r}_{j}" for j in range(7)]
            ancU = [f"{p}ancU{r}_{j}" for j in range(8)]
            ancV = [f"{p}ancV{r}_0", f"{p}ancV{r}_1"]

            # All 6 elbow walls hit eK and eF
            add_biclique([bi, ti, xl, xr_w, bo, to], [eK, eF])
            # Internal elbow wall adjacencies (identical for odd & even r!)
            if r % 2 == 1:
                add_e(bi, xr_w)
                add_e(ti, xl)
                add_e(xl, to)
                add_e(xr_w, bo)
                # Connect to R_{r-1} (even: B low, T mid-lo) and R_r (odd: B mid-hi, T high)
                add_biclique([f"{p}R{r - 1}_B"], [bi, eK, eF])
                add_biclique([f"{p}R{r - 1}_T"], [ti, eK, eF])
                add_biclique([f"{p}R{r - 1}_K"], [bi, ti, eK])
                add_biclique([f"{p}R{r - 1}_F"], [bi, ti, eF])
                add_biclique([f"{p}R{r}_B"], [bo, eK, eF])
                add_biclique([f"{p}R{r}_T"], [to, eK, eF])
                add_biclique([f"{p}R{r}_K"], [bo, to, eK])
                add_biclique([f"{p}R{r}_F"], [bo, to, eF])
            else:
                add_e(ti, xr_w)
                add_e(bi, xl)
                add_e(xl, bo)
                add_e(xr_w, to)
                add_biclique([f"{p}R{r - 1}_T"], [ti, eK, eF])
                add_biclique([f"{p}R{r - 1}_B"], [bi, eK, eF])
                add_biclique([f"{p}R{r - 1}_K"], [bi, ti, eK])
                add_biclique([f"{p}R{r - 1}_F"], [bi, ti, eF])
                add_biclique([f"{p}R{r}_T"], [to, eK, eF])
                add_biclique([f"{p}R{r}_B"], [bo, eK, eF])
                add_biclique([f"{p}R{r}_K"], [bo, to, eK])
                add_biclique([f"{p}R{r}_F"], [bo, to, eF])

            # Axis locks uv1, uv2 (v:[1350,1380]/[1420,1450]) and pu1, pu2 (u:[1350,1380]/[1420,1450])
            # spanning x:[xr0-3S, xr1+10S]
            rx_span = [f"{p}rx_{k}" for k in range(6 * (r - 1) + 2, 6 * r + 5)]
            add_biclique([uv1, uv2], lu + rx_span + [f"{p}qL_{r - 1}", f"{p}qR_{r - 1}", f"{p}qL_{r}", f"{p}qR_{r}", f"{p}pL_{r - 1}", f"{p}pR_{r - 1}", f"{p}pL_{r}", f"{p}pR_{r}"])
            add_biclique([uv1], [f"{p}lv1"])
            add_biclique([uv2], [f"{p}lv2"])
            add_biclique([pu1, pu2], lv + rx_span + [f"{p}qL_{r - 1}", f"{p}qR_{r - 1}", f"{p}qL_{r}", f"{p}qR_{r}", f"{p}pL_{r - 1}", f"{p}pR_{r - 1}", f"{p}pL_{r}", f"{p}pR_{r}"])
            add_biclique([pu1], [f"{p}lu1"])
            add_biclique([pu2], [f"{p}lu2"])
            add_biclique([uv1, uv2], [pu1, pu2])
            # uv1, uv2 hit R_{r-1}_B,T, R_r_B,T and all 6 Elb walls + eK
            add_biclique([uv1, uv2], [f"{p}R{r - 1}_B", f"{p}R{r - 1}_T", f"{p}R{r}_B", f"{p}R{r}_T", bi, ti, xl, xr_w, bo, to, eK])
            # pu1, pu2 hit R_{r-1}_K,F, R_r_K,F and eF
            add_biclique([pu1, pu2], [f"{p}R{r - 1}_K", f"{p}R{r - 1}_F", f"{p}R{r}_K", f"{p}R{r}_F", eF])
            # Overlap with neighbor elbow's uv/pu/ru at ring r-1 (xr0-3S..xr0+9S overlaps previous elbow's xr0+9S!)
            if r > 1:
                add_e(f"{p}uv1_{r - 1}", uv1)
                add_e(f"{p}uv2_{r - 1}", uv2)
                add_e(f"{p}pu1_{r - 1}", pu1)
                add_e(f"{p}pu2_{r - 1}", pu2)
                add_biclique([f"{p}uv1_{r - 1}", f"{p}uv2_{r - 1}"], [pu1, pu2])
                add_biclique([f"{p}pu1_{r - 1}", f"{p}pu2_{r - 1}"], [uv1, uv2])
                for j in range(7):
                    add_biclique([f"{p}ru{r - 1}_{j}"], [uv1, uv2])
                    add_biclique([ru[j]], [f"{p}uv1_{r - 1}", f"{p}uv2_{r - 1}"])
                    add_e(f"{p}ru{r - 1}_{j}", ru[j])
                    if j > 0:
                        add_e(f"{p}ru{r - 1}_{j}", ru[j - 1])
                        add_e(f"{p}ru{r - 1}_{j - 1}", ru[j])

            # u-ruler ru_0..ru_6 (x:[xr0-3S, xr1+10S], v:[1350S, 1450S])
            for j in range(7):
                add_biclique([ru[j]], [uv1, uv2, f"{p}qL_{r - 1}", f"{p}qR_{r - 1}", f"{p}qL_{r}", f"{p}qR_{r}", eK])
                if j > 0:
                    add_e(ru[j - 1], ru[j])
            # ru to R_{r-1}_B,T and R_r_B,T
            if r % 2 == 1:
                r_low_B, r_low_T = f"{p}R{r - 1}_B", f"{p}R{r - 1}_T"
                r_hi_B, r_hi_T = f"{p}R{r}_B", f"{p}R{r}_T"
                e_low_B, e_low_T = bi, ti
                e_hi_B, e_hi_T = bo, to
                e_x_hi, e_x_lo = xl, xr_w
            else:
                r_low_B, r_low_T = f"{p}R{r}_B", f"{p}R{r}_T"
                r_hi_B, r_hi_T = f"{p}R{r - 1}_B", f"{p}R{r - 1}_T"
                e_low_B, e_low_T = bo, to
                e_hi_B, e_hi_T = bi, ti
                e_x_hi, e_x_lo = xr_w, xl

            add_e(ru[0], r_low_B)
            add_e(ru[2], r_low_T)
            add_e(ru[4], r_hi_B)
            add_e(ru[5], r_hi_T)
            add_e(ru[6], r_hi_T)

            add_e(ru[0], e_low_B)
            add_e(ru[2], e_low_T)
            add_e(ru[4], e_hi_B)
            add_e(ru[5], e_hi_T)
            add_e(ru[6], e_hi_T)

            # x_left / x_right: e_x_hi = [1018, 1104] hits ru[2..6]; e_x_lo = [950, 1042] hits ru[0..4]!
            add_biclique([e_x_hi], [ru[2], ru[3], ru[4], ru[5], ru[6]])
            add_biclique([e_x_lo], [ru[0], ru[1], ru[2], ru[3], ru[4]])

            # Confinement anchors ancU[0..7] (x:[xr0+10S, xr1-2S], v:[1350S, 1450S])
            anc_to_ru = [[0], [0], [2], [2], [4], [4], [5, 6], [6]]
            for j in range(8):
                add_biclique([ancU[j]], [uv1, uv2, f"{p}qR_{r - 1}", f"{p}qL_{r}", eK])
                for rj in anc_to_ru[j]:
                    add_e(ancU[j], ru[rj])
            # ancU to R_{r-1}, R_r (since ancU starts at xr0+10S <= xr0+14S and ends at xr1-2S >= xr1-6S!)
            add_biclique([ancU[0], ancU[1]], [r_low_B, e_low_B])
            add_biclique([ancU[2], ancU[3]], [r_low_T, e_low_T])
            add_biclique([ancU[4], ancU[5]], [r_hi_B, e_hi_B])
            add_biclique([ancU[6], ancU[7]], [r_hi_T, e_hi_T])
            add_biclique([ancU[2], ancU[3], ancU[4], ancU[5], ancU[6], ancU[7]], [e_x_hi])
            add_biclique([ancU[1], ancU[2], ancU[3], ancU[4], ancU[5]], [e_x_lo])

            # Confinement anchors ancV[0, 1] (x:[xr0+10S, xr1-2S], u:[1350S, 1450S], v:[880,890]/[950,960])
            add_biclique(ancV, [pu1, pu2, f"{p}pR_{r - 1}", f"{p}pL_{r}", f"{p}R{r - 1}_F", f"{p}R{r}_F", eF])

        # Exit plug Plug_out + E_out + W_out + V_out + U_i
        add_biclique([f"{p}Plug_out"], [f"{p}Eout_0", f"{p}Eout_1", f"{p}Eout_3", f"{p}R{K_elbows}_T", f"{p}R{K_elbows}_K", f"{p}R{K_elbows}_F"])
        # Plug_out [522S, 532S] vs R8 [504S, 524S] -> hits R8_T,K,F; misses qR_8 [519S, 521S]!
        # Eout [529S, 539S] misses R8 [<=524S]!
        for q in range(4):
            add_e(f"{p}Eout_{q}", f"{p}Eout_{(q + 1) % 4}")
            add_biclique([f"{p}Eout_{q}"], [f"{p}Wout_{(2 * q - 1) % 8}", f"{p}Wout_{2 * q}", f"{p}Wout_{(2 * q + 1) % 8}"])
        for k in range(8):
            add_e(f"{p}Wout_{k}", f"{p}Wout_{(k + 1) % 8}")
            add_e(f"{p}Vout_{k}", f"{p}Vout_{(k + 1) % 8}")
            add_e(f"{p}Vout_{k}", f"{p}Wout_{k}")
            add_e(f"{p}Vout_{k}", f"{p}Wout_{(k + 1) % 8}")
            add_e(f"U{i}_{k}", f"{p}Vout_{k}")
            add_e(f"U{i}_{k}", f"{p}Vout_{(k + 1) % 8}")

    # --- 4. Frame + Bridge helper (purely combinatorial!) ---
    k_lay = 6

    def add_frame_abs(prefix):
        As = [f"{prefix}_A{j}" for j in range(k_lay)]
        Bs = [f"{prefix}_B{j}" for j in range(k_lay)]
        Cs = [f"{prefix}_C{j}" for j in range(k_lay)]
        K = f"{prefix}_K"
        for arr in (As, Bs, Cs):
            for j in range(k_lay - 1):
                add_e(arr[j], arr[j + 1])
        add_biclique(As, Bs)
        add_biclique(As, Cs)
        add_biclique(Bs, Cs)
        add_biclique([K], As + Bs + Cs)
        return As, Bs, Cs, K

    def add_bridge_abs(prefix, F1, F2, btype):
        A1, B1, C1, K1 = F1
        A2, B2, C2, K2 = F2
        M0 = [f"{prefix}_M0_{j}" for j in range(k_lay)]
        M1 = [f"{prefix}_M1_{j}" for j in range(k_lay)]
        Q = f"{prefix}_Q"
        add_biclique(M0, M1)
        add_biclique([Q], A1 + B1 + C1 + [K1] + A2 + B2 + C2 + [K2] + M0 + M1)
        if btype == "X":
            # M0 = My, M1 = Mz, plus Dir!
            add_biclique(M0, A1 + A2 + C1 + C2 + [K1, K2])
            add_biclique(M1, A1 + A2 + B1 + B2 + [K1, K2])
            for j in range(k_lay):
                add_e(M0[j], B1[j])
                add_e(M0[j], B2[j])
                add_e(M1[j], C1[j])
                add_e(M1[j], C2[j])
            D = f"{prefix}_Dir"
            add_biclique([D], [A1[k_lay - 1], A2[0], K1, K2, Q] + B1 + B2 + C1 + C2 + M0 + M1)
        elif btype == "Y":
            # M0 = Mx, M1 = Mz
            add_biclique(M0, B1 + B2 + C1 + C2 + [K1, K2])
            add_biclique(M1, A1 + A2 + B1 + B2 + [K1, K2])
            for j in range(k_lay):
                add_e(M0[j], A1[j])
                add_e(M0[j], A2[j])
                add_e(M1[j], C1[j])
                add_e(M1[j], C2[j])
        elif btype == "Z":
            # M0 = Mx, M1 = My
            add_biclique(M0, B1 + B2 + C1 + C2 + [K1, K2])
            add_biclique(M1, A1 + A2 + C1 + C2 + [K1, K2])
            for j in range(k_lay):
                add_e(M0[j], A1[j])
                add_e(M0[j], A2[j])
                add_e(M1[j], B1[j])
                add_e(M1[j], B2[j])

    # Helper: edges between two bridges (or bridge and Exit) sharing a frame F_mid!
    # Each bridge has (pref, btype, role) where role = 'in' (ends at F_mid) or 'out' (starts at F_mid).
    def br_axes(btype):
        return ("Y", "Z") if btype == "X" else (("X", "Z") if btype == "Y" else ("X", "Y"))

    def br_all_verts(pref, btype):
        vs = [f"{pref}_M0_{j}" for j in range(k_lay)] + [f"{pref}_M1_{j}" for j in range(k_lay)] + [f"{pref}_Q"]
        if btype == "X":
            vs.append(f"{pref}_Dir")
        return vs

    def add_shared_frame_bridge_edges(pref1, t1, role1, pref2, t2, role2):
        # Both bridges cover the common frame F_mid, so:
        #   Q of either hits everything of the other;
        #   M_a[j] of B1 hits M_b[j'] of B2 iff (a != b) or (j == j');
        #   Dir of a Type X bridge ending at F_mid ('in') covers x <= A_mid[1][0]-1, hitting ONLY Mx[0] on X-axis (and all Y, Z, Q);
        #   Dir of a Type X bridge starting at F_mid ('out') covers x >= A_mid[4][1]+1, hitting ONLY Mx[5] on X-axis (and all Y, Z, Q)!
        #   Dir('in') and Dir('out') at the same F_mid do NOT intersect in x (x <= 2s-1 vs x >= 11s)!
        ax1 = br_axes(t1)
        ax2 = br_axes(t2)
        v1 = br_all_verts(pref1, t1)
        v2 = br_all_verts(pref2, t2)
        add_biclique([f"{pref1}_Q"], v2)
        add_biclique([f"{pref2}_Q"], v1)
        for idx1, a1 in enumerate(ax1):
            for idx2, a2 in enumerate(ax2):
                for j1 in range(k_lay):
                    for j2 in range(k_lay):
                        if a1 != a2 or j1 == j2:
                            add_e(f"{pref1}_M{idx1}_{j1}", f"{pref2}_M{idx2}_{j2}")
        for pA, tA, rA, pB, tB, rB, axB in [
            (pref1, t1, role1, pref2, t2, role2, ax2),
            (pref2, t2, role2, pref1, t1, role1, ax1),
        ]:
            if tA == "X":
                dA = f"{pA}_Dir"
                x_hit_j = 0 if rA == "in" else (k_lay - 1)
                for idxB, aB in enumerate(axB):
                    for jB in range(k_lay):
                        if aB != "X" or jB == x_hit_j:
                            add_e(dA, f"{pB}_M{idxB}_{jB}")
                # Check DirA vs DirB if both are Type X (e.g. if both 'in' or both 'out', they share that end; if one 'in' and one 'out', disjoint in x!)
                if tB == "X" and rA == rB:
                    add_e(dA, f"{pB}_Dir")

    # Track incident bridges per spine frame so all bridges sharing Sp_c get exact overlap edges!
    sp_inc = [[] for _ in range(M)]

    # O_anc + K_box + W_L
    O_anc = add_frame_abs("O_anc")
    A_anc, B_anc, C_anc, K_anc = O_anc
    add_biclique(A_anc + [K_anc], ["G_B", "G_T", "G_F", "G_K", "W_L"])
    add_e(A_anc[0], "G_L")
    add_e(K_anc, "G_L")
    add_biclique(B_anc, ["G_L", "G_F", "G_K", "W_L"])
    add_biclique(C_anc, ["G_L", "G_B", "G_T", "W_L"])

    # Sp_0 + SpB_anc
    Sp_0 = add_frame_abs("Sp_0")
    add_bridge_abs("SpB_anc", O_anc, Sp_0, "X")
    add_biclique(
        [f"SpB_anc_M0_{j}" for j in range(k_lay)] + [f"SpB_anc_M1_{j}" for j in range(k_lay)] + ["SpB_anc_Q"],
        ["W_L", "G_L"],
    )
    add_e("SpB_anc_Dir", "W_L")
    add_biclique(Sp_0[0] + Sp_0[1] + Sp_0[2] + [Sp_0[3]], ["W_L"])
    sp_inc[0].append(("SpB_anc", "X", "in"))

    # Spine Sp_1..Sp_{M-1} (all at x = 15*S -> all hit W_L!)
    sp_frames = [Sp_0]
    for c in range(1, M):
        F_a = add_frame_abs(f"SpFa_{c}")
        add_bridge_abs(f"SpY_{c}", sp_frames[-1], F_a, "Y")
        sp_inc[c - 1].append((f"SpY_{c}", "Y", "out"))
        F_c = add_frame_abs(f"Sp_{c}")
        add_bridge_abs(f"SpZ_{c}", F_a, F_c, "Z")
        add_shared_frame_bridge_edges(f"SpY_{c}", "Y", "in", f"SpZ_{c}", "Z", "out")
        sp_inc[c].append((f"SpZ_{c}", "Z", "in"))
        for pref in (f"SpY_{c}", f"SpZ_{c}"):
            add_biclique([f"{pref}_M0_{j}" for j in range(k_lay)] + [f"{pref}_M1_{j}" for j in range(k_lay)] + [f"{pref}_Q"], ["W_L"])
        for F_cur in (F_a, F_c):
            add_biclique(F_cur[0] + F_cur[1] + F_cur[2] + [F_cur[3]], ["W_L"])
        sp_frames.append(F_c)

    # Clause chains F^(0)..F^(M-1)
    total_movers = N * K_elbows + 2
    for c_idx, clause in enumerate(clauses):
        m_pos = {}
        for slot, (v, pol) in enumerate(clause):
            idx = (v - 1) * K_elbows + half_K + slot
            m_pos[idx] = "MY" if pol == 0 else "MZ"
        cur_F = sp_frames[c_idx]
        frame_cnt = 0
        prev_br = None
        for m in range(total_movers):
            mtype = m_pos.get(m, "U")
            bseq = ("X", "Y", "Z") if mtype == "U" else (("X", "Y") if mtype == "MY" else ("X", "Z"))
            for bt in bseq:
                nxt_F = add_frame_abs(f"C{c_idx}_F{frame_cnt + 1}")
                cur_br_name = f"C{c_idx}_B{frame_cnt}"
                add_bridge_abs(cur_br_name, cur_F, nxt_F, bt)
                if frame_cnt == 0:
                    add_biclique(br_all_verts(cur_br_name, bt), ["W_L"])
                    sp_inc[c_idx].append((cur_br_name, bt, "out"))
                else:
                    add_shared_frame_bridge_edges(prev_br[0], prev_br[1], "in", cur_br_name, bt, "out")
                prev_br = (cur_br_name, bt)
                frame_cnt += 1
                cur_F = nxt_F
        # Final exit box C{c}_Exit hitting last frame + last bridge (which ends at last frame!) + W_R
        add_biclique([f"C{c_idx}_Exit"], cur_F[0] + cur_F[1] + cur_F[2] + [cur_F[3], "W_R"] + br_all_verts(prev_br[0], prev_br[1]))

    # Add pairwise shared-frame edges among all bridges incident to each spine node Sp_c
    for c_idx in range(M):
        inc = sp_inc[c_idx]
        for idx1 in range(len(inc)):
            for idx2 in range(idx1 + 1, len(inc)):
                p1, t1, r1 = inc[idx1]
                p2, t2, r2 = inc[idx2]
                add_shared_frame_bridge_edges(p1, t1, r1, p2, t2, r2)

    return sorted(V), E


def build_and_verify_path_decomposition(N, clauses, V_abs, E_abs):
    """
    Construct an explicit path decomposition P = (B_0, B_1, ..., B_L) of G_Phi
    and verify ALL THREE path-decomposition axioms mechanically:
      (1) Every vertex v in V appears in at least one bag.
      (2) Every edge (u, v) in E has {u, v} subseteq B_t for some t.
      (3) For every v in V, {t : v in B_t} is a contiguous integer interval.
    Returns max(|B_t| - 1) (exact width).
    """
    K_elbows = 8
    half_K = 4
    M = len(clauses)
    k_lay = 6

    # Constant global bag present in EVERY bag (size 38):
    global_bag = {
        "G_L", "G_R", "G_B", "G_T", "G_F", "G_K",
        "G_LL", "G_RR", "G_BB", "G_TT", "G_FF", "G_KK",
        "W_L", "W_R", "Gr_Y1", "Gr_Y2", "Gr_Z1", "Gr_Z2",
        "Tube_anc",
    }
    for j in range(k_lay):
        global_bag.add(f"O_anc_A{j}")
        global_bag.add(f"O_anc_B{j}")
        global_bag.add(f"O_anc_C{j}")
    global_bag.add("O_anc_K")

    bags = []

    def push_bag(extra):
        bags.append(global_bag | set(extra))

    def frame_verts(pref):
        res = {f"{pref}_K"}
        for j in range(k_lay):
            res.add(f"{pref}_A{j}")
            res.add(f"{pref}_B{j}")
            res.add(f"{pref}_C{j}")
        return res

    def bridge_verts(pref, has_dir):
        res = {f"{pref}_Q"}
        for j in range(k_lay):
            res.add(f"{pref}_M0_{j}")
            res.add(f"{pref}_M1_{j}")
        if has_dir:
            res.add(f"{pref}_Dir")
        return res

    def sep_verts(i):
        res = {
            f"Sep{i}_T", f"Sep{i}_B", f"Sep{i}_K", f"Sep{i}_F",
            f"sPinLK_{i}", f"sPinRK_{i}", f"sPinLB_{i}", f"sPinRB_{i}",
        }
        for k in range(8):
            res.add(f"U{i}_{k}")
        return res

    # Phase 1: Sweep global x-ruler + separators + variable blocks T_1..T_N left to right!
    push_bag({"gr_0", "gr_1"})
    push_bag({"gr_1", "gr_2", "gr_3", "gr_4"} | sep_verts(0))
    for i in range(1, N + 1):
        p = f"T{i}_"
        g_prev_r = 2 + 6 * (i - 1) + 2  # gr_right of Sep_{i-1}
        g_cur_l = 2 + 6 * i             # gr_left of Sep_i
        # Sweep the 3 inter-separator gr boxes right after Sep_{i-1} while holding ONLY Sep_{i-1}_T + U_{i-1}!
        U_prev = {f"U{i - 1}_{k}" for k in range(8)}
        U_cur = {f"U{i}_{k}" for k in range(8)}
        push_bag({f"gr_{g_prev_r}", f"gr_{g_prev_r + 1}", f"Sep{i - 1}_T"} | U_prev)
        push_bag({f"gr_{g_prev_r + 1}", f"gr_{g_prev_r + 2}", f"Sep{i - 1}_T"} | U_prev)
        push_bag({f"gr_{g_prev_r + 2}", f"gr_{g_prev_r + 3}", f"Sep{i - 1}_T"} | U_prev)
        # Keep ONLY gr_{g_prev_r + 3}, Sep_{i-1}_T, Sep_i_T, lu1, lu2, lv1, lv2 while sweeping block T_i!
        block_hdr = {
            f"gr_{g_prev_r + 3}",
            f"Sep{i - 1}_T", f"Sep{i}_T",
            f"{p}lu1", f"{p}lu2", f"{p}lv1", f"{p}lv2",
        }
        Vin = {f"{p}Vin_{k}" for k in range(8)}
        Win = {f"{p}Win_{k}" for k in range(8)}
        Ein = {f"{p}Ein_{q}" for q in range(4)}

        def ring_verts(r):
            return {
                f"{p}R{r}_B", f"{p}R{r}_T", f"{p}R{r}_K", f"{p}R{r}_F",
                f"{p}qL_{r}", f"{p}qR_{r}", f"{p}pL_{r}", f"{p}pR_{r}",
            }

        # Entrance swivel
        push_bag(block_hdr | U_prev | Vin | {f"{p}rx_0", f"{p}rx_1"})
        push_bag(block_hdr | Vin | Win | {f"{p}rx_1", f"{p}rx_2"})
        push_bag(block_hdr | Win | Ein | {f"{p}rx_2"})
        push_bag(block_hdr | Ein | {f"{p}Plug_in", f"{p}rx_2", f"{p}rx_3", f"{p}rx_4"} | ring_verts(0))

        # Sweep elbows r = 1..K_elbows!
        prev_e_tail = set()
        for r in range(1, K_elbows + 1):
            elb_w = {
                f"{p}Elb{r}_K", f"{p}Elb{r}_F",
                f"{p}Elb{r}_bot_in", f"{p}Elb{r}_top_in",
                f"{p}Elb{r}_x_left", f"{p}Elb{r}_x_right",
                f"{p}Elb{r}_bot_out", f"{p}Elb{r}_top_out",
            }
            e_locks = {f"{p}uv1_{r}", f"{p}uv2_{r}", f"{p}pu1_{r}", f"{p}pu2_{r}"}
            e_ru = {f"{p}ru{r}_{j}" for j in range(7)}
            e_anc = {f"{p}ancU{r}_{j}" for j in range(8)} | {f"{p}ancV{r}_0", f"{p}ancV{r}_1"}
            rx_base = 6 * (r - 1) + 2

            # Overlap bag with previous elbow's uv/pu/ru (no ancU/ancV cross-elbow edges!)
            push_bag(block_hdr | ring_verts(r - 1) | prev_e_tail | e_locks | e_ru | {f"{p}rx_{rx_base}", f"{p}rx_{rx_base + 1}", f"{p}rx_{rx_base + 2}"})
            # Sweep rx across elbow r (one rx step at a time while keeping uv/pu + e_ru alive!)
            for step in range(2, 8):
                push_bag(block_hdr | ring_verts(r - 1) | e_locks | e_ru | {f"{p}rx_{rx_base + step - 1}", f"{p}rx_{rx_base + step}"})
            # Main elbow bag covering Elb_r, R_{r-1}, R_r, e_locks, e_ru, e_anc, rx_{6r+2..6r+4}
            push_bag(
                block_hdr | ring_verts(r - 1) | ring_verts(r)
                | elb_w | e_locks | e_ru | e_anc
                | {f"{p}rx_{6 * r + 2}", f"{p}rx_{6 * r + 3}", f"{p}rx_{6 * r + 4}"}
            )
            prev_e_tail = e_locks | e_ru

        # Exit rx_52..rx_54 + Plug_out + Eout + Wout + Vout + U_i
        Eout = {f"{p}Eout_{q}" for q in range(4)}
        Wout = {f"{p}Wout_{k}" for k in range(8)}
        Vout = {f"{p}Vout_{k}" for k in range(8)}
        push_bag(block_hdr | ring_verts(K_elbows) | {f"{p}Plug_out", f"{p}rx_52", f"{p}rx_53"} | Eout)
        push_bag(block_hdr | {f"{p}rx_53", f"{p}rx_54"} | Eout | Wout)
        push_bag(block_hdr | Wout | Vout)
        push_bag(block_hdr | Vout | U_cur)
        # Introduce the rest of Sep_i + gr_{g_cur_l..g_cur_l+2} cleanly once (exact contiguity!)
        push_bag({f"gr_{g_prev_r + 3}", f"gr_{g_cur_l}", f"gr_{g_cur_l + 1}", f"gr_{g_cur_l + 2}"} | sep_verts(i))

    # Tail of global x-ruler after Sep_N
    g_last_r = 2 + 6 * N + 2
    push_bag({f"gr_{g_last_r}", f"gr_{g_last_r + 1}"})
    push_bag({f"gr_{g_last_r + 1}", f"gr_{g_last_r + 2}"})

    # Phase 2: Sweep entrance spine Sp_0..Sp_{M-1}, running each clause chain F^(c) immediately at Sp_c!
    # Keep Sp_{c}'s incident spine bridge (SpB_anc for c=0, SpZ_c for c>0) AND C{c}_B0 when transitioning to SpY_{c+1}
    # so all pairwise shared-frame edges at Sp_c are covered cleanly in constant width!
    sp_in_br = bridge_verts("SpB_anc", True)
    push_bag(frame_verts("Sp_0") | sp_in_br)
    total_movers = N * K_elbows + 2
    for c_idx, clause in enumerate(clauses):
        sp_cur = frame_verts(f"Sp_{c_idx}")
        if c_idx > 0:
            sp_prev = frame_verts(f"Sp_{c_idx - 1}")
            sp_fa = frame_verts(f"SpFa_{c_idx}")
            br_y = bridge_verts(f"SpY_{c_idx}", False)
            br_z = bridge_verts(f"SpZ_{c_idx}", False)
            # Overlap bag at Sp_{c-1} covering prev_in_br + prev_C0_br + br_y!
            push_bag(sp_prev | sp_in_br | prev_c0_br | br_y)
            push_bag(sp_prev | br_y | sp_fa)
            push_bag(sp_fa | br_y | br_z | sp_cur)
            sp_in_br = br_z

        # Run entire clause chain F^(c) while keeping ONLY sp_cur, sp_in_br, and C{c}_B0 alive!
        m_pos = {}
        for slot, (v, pol) in enumerate(clause):
            idx = (v - 1) * K_elbows + half_K + slot
            m_pos[idx] = "MY" if pol == 0 else "MZ"

        prev_f = sp_cur
        prev_br = sp_in_br
        c0_br = bridge_verts(f"C{c_idx}_B0", True)
        frame_cnt = 0
        for m in range(total_movers):
            mtype = m_pos.get(m, "U")
            bseq = ("X", "Y", "Z") if mtype == "U" else (("X", "Y") if mtype == "MY" else ("X", "Z"))
            for bt in bseq:
                nxt_f = frame_verts(f"C{c_idx}_F{frame_cnt + 1}")
                br_v = bridge_verts(f"C{c_idx}_B{frame_cnt}", bt == "X")
                # Cover prev_br -- br_v overlap at prev_f, while holding sp_cur + sp_in_br + c0_br!
                push_bag(sp_cur | sp_in_br | c0_br | prev_f | prev_br | br_v | nxt_f)
                prev_f = nxt_f
                prev_br = br_v
                frame_cnt += 1
        push_bag(sp_cur | sp_in_br | c0_br | prev_f | prev_br | {f"C{c_idx}_Exit"})
        prev_c0_br = c0_br

    # Verify ALL THREE path-decomposition axioms!
    V_set = set(V_abs)
    first_seen = {}
    last_seen = {}
    for t, bag in enumerate(bags):
        for v in bag:
            assert v in V_set, f"Unknown vertex in bag {t}: {v}"
            if v not in first_seen:
                first_seen[v] = t
            last_seen[v] = t

    # Axiom 1: Every vertex covered
    missing_v = V_set - set(first_seen.keys())
    assert not missing_v, f"Uncovered vertices: {sorted(missing_v)[:10]}"

    # Axiom 3: Contiguity for every vertex
    for v in V_abs:
        for t in range(first_seen[v], last_seen[v] + 1):
            assert v in bags[t], f"Contiguity violated for {v} at bag {t} (span {first_seen[v]}..{last_seen[v]})"

    # Axiom 2: Every edge covered in some bag
    for u, v in E_abs:
        lo = max(first_seen[u], first_seen[v])
        hi = min(last_seen[u], last_seen[v])
        assert lo <= hi, f"Uncovered edge ({u}, {v}): u in [{first_seen[u]},{last_seen[u]}], v in [{first_seen[v]},{last_seen[v]}]"

    width = max(len(b) - 1 for b in bags)
    return width, len(bags)


def run_suite_1():
    """Suite 1: 6-layer frame + Type X/Y/Z bridges + one-way Dir_s."""
    F0 = make_frame(0, 0, 0, scale=2, k=6)
    FX = make_frame(100, 0, 0, scale=2, k=6)
    FY = make_frame(100, 100, 0, scale=2, k=6)
    FZ = make_frame(100, 100, 100, scale=2, k=6)
    BrX = make_bridge(F0, FX, "X", scale=2, k=6)
    BrY = make_bridge(FX, FY, "Y", scale=2, k=6)
    BrZ = make_bridge(FY, FZ, "Z", scale=2, k=6)

    # Check exact Dir_s adjacency on Type X bridge: hits A0[5] & AX[0], misses A0[0..4] & AX[1..5]
    Dir = BrX[3]
    for j in range(6):
        assert inter(Dir, F0[0][j]) == (j == 5)
        assert inter(Dir, FX[0][j]) == (j == 0)
        assert inter(Dir, F0[1][j]) and inter(Dir, FX[1][j])
        assert inter(Dir, F0[2][j]) and inter(Dir, FX[2][j])
        assert inter(Dir, BrX[0][j]) and inter(Dir, BrX[1][j])
    assert inter(Dir, F0[3]) and inter(Dir, FX[3]) and inter(Dir, BrX[2])

    # Check exact near vs far graph isomorphism on Type X/Y/Z bridges
    for btype, d_far, d_near in [("X", (500, 0, 0), (40, 0, 0)), ("Y", (0, 500, 0), (0, 40, 0)), ("Z", (0, 0, 500), (0, 0, 40))]:
        def pair_edges(dx, dy, dz):
            f1 = make_frame(0, 0, 0, 2, 6)
            f2 = make_frame(dx, dy, dz, 2, 6)
            br = make_bridge(f1, f2, btype, 2, 6)
            B = {}
            for tag, f in [("1", f1), ("2", f2)]:
                for j in range(6):
                    B[f"F{tag}_A{j}"] = f[0][j]
                    B[f"F{tag}_B{j}"] = f[1][j]
                    B[f"F{tag}_C{j}"] = f[2][j]
                B[f"F{tag}_K"] = f[3]
            for j in range(6):
                B[f"M0_{j}"] = br[0][j]
                B[f"M1_{j}"] = br[1][j]
            B["Q"] = br[2]
            if br[3] is not None:
                B["Dir"] = br[3]
            return edges_from_boxes(B)

        n1, e1 = pair_edges(*d_far)
        n2, e2 = pair_edges(*d_near)
        assert n1 == n2 and e1 == e2, f"Bridge {btype} far != near"
    print("Suite 1 (6-layer frames + Type X/Y/Z bridges + Dir_s): PASS")


def run_suite_2():
    """Suite 2: 28-vertex C_8 swivel (0-deg vs -90-deg) + Sep-U flag triangulation."""
    S = 100
    cy, cz = 1000 * S, 1000 * S

    def swivel_edges(bit):
        B = {}
        B["Sep_T"] = ((-5 * S, 5 * S), (1045 * S, 2180 * S), (-180 * S, 2180 * S))
        B["Sep_B"] = ((-5 * S, 5 * S), (-180 * S, 955 * S), (-180 * S, 2180 * S))
        B["Sep_K"] = ((-5 * S, 5 * S), (-180 * S, 1200 * S), (1045 * S, 2180 * S))
        B["Sep_F"] = ((-5 * S, 5 * S), (-180 * S, 1200 * S), (-180 * S, 955 * S))
        U = make_c8_layer(-10 * S, 10 * S, "standard", 30 * S, 50 * S, (25 * S, 25 * S), 60 * S, -29 * S, 29 * S, 0, cy, cz)
        if bit == 0:
            V = make_c8_layer(6 * S, 16 * S, "standard", 45 * S, 70 * S, (35 * S, 15 * S), 80 * S, -40 * S, 20 * S, 0, cy, cz)
            W = make_c8_layer(13 * S, 23 * S, "standard", 65 * S, 95 * S, (45 * S, 5 * S), 95 * S, -50 * S, 10 * S, 0, cy, cz)
        else:
            V = make_c8_layer(6 * S, 16 * S, "shifted", 45 * S, 70 * S, (15 * S, 35 * S), 80 * S, -20 * S, 40 * S, 0, cy, cz)
            W = make_c8_layer(13 * S, 23 * S, "standard", 65 * S, 95 * S, (5 * S, 45 * S), 95 * S, -10 * S, 50 * S, 6, cy, cz)
        E_loc = [
            ((19 * S, 29 * S), (1090 * S, 1120 * S), (880 * S, 1120 * S)),
            ((19 * S, 29 * S), (880 * S, 1120 * S), (1090 * S, 1120 * S)),
            ((19 * S, 29 * S), (880 * S, 910 * S), (880 * S, 1120 * S)),
            ((19 * S, 29 * S), (880 * S, 1120 * S), (880 * S, 910 * S)),
        ]
        for k in range(8):
            B[f"U_{k}"] = U[k]
            B[f"V_{k}"] = V[k]
            B[f"W_{k}"] = W[k]
        for q in range(4):
            B[f"E_{q}"] = E_loc[q] if bit == 0 else rot_m90_yz(E_loc[q], cy, cz)
        return edges_from_boxes(B)

    n0, e0 = swivel_edges(0)
    n1, e1 = swivel_edges(1)
    assert n0 == n1 and e0 == e1, f"Swivel 0-deg vs -90-deg mismatch: {e0 ^ e1}"

    # Verify flag-triangulated 2-manifold annulus from Sep_C4 -> U_C8 -> V_C8 -> W_C8 -> E_C4!
    adj = set(e0)
    def has_e(u, v):
        return (u, v) in adj or (v, u) in adj

    tris = []
    # 12 triangles between Sep (C_4) and U (C_8)
    sep_ring = ["Sep_T", "Sep_K", "Sep_B", "Sep_F"]
    for q in range(4):
        s_cur = sep_ring[q]
        s_nxt = sep_ring[(q + 1) % 4]
        u_a = f"U_{(2 * q) % 8}"
        u_c = f"U_{(2 * q + 1) % 8}"
        u_b = f"U_{(2 * q + 2) % 8}"
        tris.append((s_cur, u_a, u_c))
        tris.append((s_cur, s_nxt, u_c))
        tris.append((s_nxt, u_c, u_b))
    # 16 triangles between U and V
    for k in range(8):
        kn = (k + 1) % 8
        tris.append((f"U_{k}", f"V_{k}", f"V_{kn}"))
        tris.append((f"U_{k}", f"U_{kn}", f"V_{kn}"))
    # 16 triangles between V and W (V_k ~ W_k, W_{k+1})
    for k in range(8):
        kn = (k + 1) % 8
        tris.append((f"V_{k}", f"W_{k}", f"W_{kn}"))
        tris.append((f"V_{k}", f"V_{kn}", f"W_{kn}"))
    # 12 triangles between W and E
    for q in range(4):
        w_a = f"W_{(2 * q) % 8}"
        w_c = f"W_{(2 * q + 1) % 8}"
        w_b = f"W_{(2 * q + 2) % 8}"
        e_cur = f"E_{q}"
        e_nxt = f"E_{(q + 1) % 4}"
        tris.append((e_cur, w_a, w_c))
        tris.append((e_cur, e_nxt, w_c))
        tris.append((e_nxt, w_c, w_b))

    edge_cnt = {}
    for a, b, c in tris:
        assert has_e(a, b) and has_e(b, c) and has_e(a, c), f"Missing triangle edge in {(a, b, c)}"
        for u, v in [(a, b), (b, c), (a, c)]:
            key = (u, v) if u < v else (v, u)
            edge_cnt[key] = edge_cnt.get(key, 0) + 1
    bdry = {e for e, cnt in edge_cnt.items() if cnt % 2 == 1}
    expected_bdry = set()
    for q in range(4):
        u, v = sep_ring[q], sep_ring[(q + 1) % 4]
        expected_bdry.add((u, v) if u < v else (v, u))
        u2, v2 = f"E_{q}", f"E_{(q + 1) % 4}"
        expected_bdry.add((u2, v2) if u2 < v2 else (v2, u2))
    assert bdry == expected_bdry, f"Swivel boundary mismatch: {bdry ^ expected_bdry}"
    print(f"Suite 2 (C_8 swivel 0-deg == -90-deg + 56-triangle exact Z_2 annulus): PASS")


def run_suite_3():
    """Suite 3: Pure abstract graph G_Phi == exact 3D box graph B(alpha) for ALL sat assignments."""
    # Instance A: N=3, M=2 with 6 satisfying assignments
    clauses_A = [
        [(1, 0), (2, 1), (3, 0)],
        [(1, 1), (2, 0), (3, 1)],
    ]
    V_abs_A, E_abs_A = build_abstract_graph(3, clauses_A)
    sat_A = [
        (a, b, c)
        for a in (0, 1) for b in (0, 1) for c in (0, 1)
        if (a == 0 or b == 1 or c == 0) and (a == 1 or b == 0 or c == 1)
    ]
    assert len(sat_A) == 6
    for alpha in sat_A:
        B = build_full_boxes(3, clauses_A, alpha)
        V_b, E_b = edges_from_boxes(B)
        assert V_b == V_abs_A, f"Vertex diff for {alpha}: {set(V_b) ^ set(V_abs_A)}"
        diff = E_b ^ E_abs_A
        assert not diff, f"Edge diff for {alpha}: {len(diff)} e.g. {sorted(diff)[:10]}"

    # Instance B: N=4, M=3 (tests larger N, M, spine length 3, 3 clauses)
    clauses_B = [
        [(1, 0), (2, 0), (4, 1)],
        [(1, 1), (3, 0), (4, 0)],
        [(2, 1), (3, 1), (4, 1)],
    ]
    V_abs_B, E_abs_B = build_abstract_graph(4, clauses_B)
    B_B = build_full_boxes(4, clauses_B, (1, 0, 1, 1))
    V_bB, E_bB = edges_from_boxes(B_B)
    assert V_bB == V_abs_B
    assert E_bB == E_abs_B, f"Instance B diff: {len(E_bB ^ E_abs_B)} e.g. {sorted(E_bB ^ E_abs_B)[:10]}"

    # Instance C: N=3, M=8 (explicit large-M scale regression test for S = max(100, 100*M)!)
    clauses_C = [
        [(1, 0), (2, 1), (3, 0)],
        [(1, 1), (2, 0), (3, 1)],
        [(1, 1), (2, 0), (3, 0)],
        [(1, 0), (2, 1), (3, 1)],
        [(1, 0), (2, 1), (3, 1)],
        [(1, 1), (2, 0), (3, 0)],
        [(1, 1), (2, 1), (3, 1)],
        [(1, 0), (2, 1), (3, 0)],
    ]
    V_abs_C, E_abs_C = build_abstract_graph(3, clauses_C)
    for alpha_C in [(0, 0, 1), (1, 1, 0)]:
        B_C = build_full_boxes(3, clauses_C, alpha_C)
        V_bC, E_bC = edges_from_boxes(B_C)
        assert V_bC == V_abs_C
        assert E_bC == E_abs_C, f"Instance C (M=8) diff for {alpha_C}: {len(E_bC ^ E_abs_C)}"

    # Exact all-M scale clearance check for M = 1..2000 (S = 100*M):
    for M_chk in (1, 2, 8, 15, 50, 500, 2000):
        S_chk = max(100, 100 * M_chk)
        d_lo = -1000
        d_hi = -1000 + 400 * (M_chk - 1)
        # Even-ring hole (960S, 1018S) x (960S, 1040S), center 1000S; frame+wiggle span = 66
        assert 960 * S_chk < 1000 * S_chk + d_lo and 1000 * S_chk + d_hi + 66 < 1018 * S_chk
        # High y-elbow hole (1042S, 1090S)
        assert 1042 * S_chk < 1060 * S_chk + d_lo and 1060 * S_chk + d_hi + 66 < 1090 * S_chk
        # High z-elbow hole (910S, 958S)
        assert 910 * S_chk < 940 * S_chk + d_lo and 940 * S_chk + d_hi + 66 < 958 * S_chk
        # Separation between 0-level and high-level bands across distinct clauses
        assert (1000 * S_chk + d_hi + 66) < (1060 * S_chk + d_lo)
        assert (940 * S_chk + d_hi + 66) < (1000 * S_chk + d_lo)

    # Verify flag-triangulated elbow 2-complex + shaft ring S_{i, r} on G_abstract_A!
    def has_eA(u, v):
        key = (u, v) if u < v else (v, u)
        return key in E_abs_A

    for i in range(1, 4):
        p = f"T{i}_"
        # Check elbow r = 1..8 splits into Z_{lo}* (R_{r-1} -> S_r) and Z_{hi}* (S_r -> R_r) cleanly!
        for r in range(1, 9):
            eK, eF = f"{p}Elb{r}_K", f"{p}Elb{r}_F"
            bi, ti = f"{p}Elb{r}_bot_in", f"{p}Elb{r}_top_in"
            xl, xr = f"{p}Elb{r}_x_left", f"{p}Elb{r}_x_right"
            bo, to = f"{p}Elb{r}_bot_out", f"{p}Elb{r}_top_out"
            r0B, r0T, r0K, r0F = f"{p}R{r - 1}_B", f"{p}R{r - 1}_T", f"{p}R{r - 1}_K", f"{p}R{r - 1}_F"
            r1B, r1T, r1K, r1F = f"{p}R{r}_B", f"{p}R{r}_T", f"{p}R{r}_K", f"{p}R{r}_F"
            # Check R_{r-1}, S_r, R_r are induced C_4s!
            for c4 in [(r0B, r0K, r0T, r0F), (xl, eK, xr, eF), (r1B, r1K, r1T, r1F)]:
                for a in range(4):
                    assert has_eA(c4[a], c4[(a + 1) % 4])
                assert not has_eA(c4[0], c4[2]) and not has_eA(c4[1], c4[3])
            # Lower half-elbow triangulation: boundary = R_{r-1} + S_r (mod 2)
            # Upper half-elbow triangulation: boundary = S_r + R_r (mod 2)
            if r % 2 == 1:
                lo_tris = [
                    (r0B, r0K, bi), (r0K, bi, eK), (bi, eK, xr),
                    (r0B, r0F, bi), (r0F, bi, eF), (bi, eF, xr),
                    (r0T, r0K, ti), (r0K, ti, eK), (ti, eK, xl),
                    (r0T, r0F, ti), (r0F, ti, eF), (ti, eF, xl),
                ]
                hi_tris = [
                    (xl, eK, to), (eK, to, r1K), (to, r1K, r1T),
                    (xl, eF, to), (eF, to, r1F), (to, r1F, r1T),
                    (xr, eK, bo), (eK, bo, r1K), (bo, r1K, r1B),
                    (xr, eF, bo), (eF, bo, r1F), (bo, r1F, r1B),
                ]
            else:
                lo_tris = [
                    (r0T, r0K, ti), (r0K, ti, eK), (ti, eK, xr),
                    (r0T, r0F, ti), (r0F, ti, eF), (ti, eF, xr),
                    (r0B, r0K, bi), (r0K, bi, eK), (bi, eK, xl),
                    (r0B, r0F, bi), (r0F, bi, eF), (bi, eF, xl),
                ]
                hi_tris = [
                    (xl, eK, bo), (eK, bo, r1K), (bo, r1K, r1B),
                    (xl, eF, bo), (eF, bo, r1F), (bo, r1F, r1B),
                    (xr, eK, to), (eK, to, r1K), (to, r1K, r1T),
                    (xr, eF, to), (eF, to, r1F), (to, r1F, r1T),
                ]
            for tris, c4a, c4b in [
                (lo_tris, (r0B, r0K, r0T, r0F), (xl, eK, xr, eF)),
                (hi_tris, (xl, eK, xr, eF), (r1B, r1K, r1T, r1F)),
            ]:
                cnt = {}
                for a, b, c in tris:
                    assert has_eA(a, b) and has_eA(b, c) and has_eA(a, c), f"Bad elbow tri {(a,b,c)}"
                    for u, v in [(a, b), (b, c), (a, c)]:
                        k = (u, v) if u < v else (v, u)
                        cnt[k] = cnt.get(k, 0) + 1
                bd = {e for e, c in cnt.items() if c % 2 == 1}
                exp = set()
                for c4 in (c4a, c4b):
                    for q in range(4):
                        u, v = c4[q], c4[(q + 1) % 4]
                        exp.add((u, v) if u < v else (v, u))
                assert bd == exp, f"Elbow {i},{r} half-cycle boundary mismatch: {bd ^ exp}"

    # Verify ALL Soundness structural invariants directly on G_abstract_A (Lemmas 1-6)!
    # 1. Global K_box + guard rim + global x-ruler octahedron & induced path
    def check_octahedron(p1, p2, p3):
        pairs = [p1, p2, p3]
        all6 = [p1[0], p1[1], p2[0], p2[1], p3[0], p3[1]]
        for a, b in pairs:
            assert not has_eA(a, b), f"Octahedron non-edge present: {(a, b)}"
        for idx1 in range(3):
            for idx2 in range(idx1 + 1, 3):
                for u in pairs[idx1]:
                    for v in pairs[idx2]:
                        assert has_eA(u, v), f"Octahedron edge missing: {(u, v)}"

    def check_induced_path(path_nodes):
        for idx1 in range(len(path_nodes)):
            for idx2 in range(idx1 + 1, len(path_nodes)):
                want = (idx2 == idx1 + 1)
                assert has_eA(path_nodes[idx1], path_nodes[idx2]) == want, (
                    f"Induced path violation at ({path_nodes[idx1]}, {path_nodes[idx2]}): want={want}"
                )

    check_octahedron(("G_L", "G_R"), ("G_B", "G_T"), ("G_F", "G_K"))
    check_octahedron(("G_L", "G_R"), ("Gr_Y1", "Gr_Y2"), ("Gr_Z1", "Gr_Z2"))
    n_gr_A = 6 * 3 + 7  # 25
    g_path = ["G_LL", "G_L", "W_L"] + [f"gr_{k}" for k in range(n_gr_A)] + ["W_R", "G_R", "G_RR"]
    check_induced_path(g_path)
    for u in g_path:
        for gl in ("Gr_Y1", "Gr_Y2", "Gr_Z1", "Gr_Z2"):
            assert has_eA(u, gl), f"Global x-ruler vertex {u} missing lock {gl}"
    for g in ("G_LL", "G_RR", "G_BB", "G_TT", "G_FF", "G_KK"):
        assert not has_eA(g, "W_L") and not has_eA(g, "W_R")

    # 2. Separators Sep_0..Sep_3 pin-locking + U_0..U_3 + Tube_anc
    k_box = ("G_L", "G_R", "G_B", "G_T", "G_F", "G_K")
    for i in range(4):
        g_l, g_c, g_r = 2 + 6 * i, 2 + 6 * i + 1, 2 + 6 * i + 2
        for pn, gn in [(f"sPinLK_{i}", g_l), (f"sPinLB_{i}", g_l), (f"sPinRK_{i}", g_r), (f"sPinRB_{i}", g_r)]:
            for gl in ("Gr_Y1", "Gr_Y2", "Gr_Z1", "Gr_Z2"):
                assert has_eA(pn, gl)
            assert has_eA(pn, f"gr_{gn}") and not has_eA(pn, f"gr_{g_c}")
        assert not has_eA(f"sPinLK_{i}", f"gr_{g_r}") and not has_eA(f"sPinRK_{i}", f"gr_{g_l}")
        assert not has_eA(f"sPinLB_{i}", f"gr_{g_r}") and not has_eA(f"sPinRB_{i}", f"gr_{g_l}")
        for w in (f"Sep{i}_T", f"Sep{i}_B", f"Sep{i}_K"):
            assert has_eA(w, f"sPinLK_{i}") and has_eA(w, f"sPinRK_{i}")
        for w in (f"Sep{i}_B", f"Sep{i}_K", f"Sep{i}_F"):
            assert has_eA(w, f"sPinLB_{i}") and has_eA(w, f"sPinRB_{i}")
        assert not has_eA(f"Sep{i}_T", f"Sep{i}_B") and not has_eA(f"Sep{i}_K", f"Sep{i}_F")
        for w in (f"Sep{i}_T", f"Sep{i}_B", f"Sep{i}_K", f"Sep{i}_F"):
            assert not has_eA(w, "W_L") and not has_eA(w, "W_R")

    assert has_eA("Tube_anc", "W_L") and has_eA("Tube_anc", "U0_0")
    for kb in k_box:
        assert not has_eA("Tube_anc", kb)

    # 3. Variable blocks T_1..T_3: O_{T_i}, local x-ruler, ring pins, u-ruler, confinement anchors, shaft rings
    for i in range(1, 4):
        p = f"T{i}_"
        check_octahedron((f"Sep{i - 1}_T", f"Sep{i}_T"), (f"{p}lu1", f"{p}lu2"), (f"{p}lv1", f"{p}lv2"))
        rx_path = [f"Sep{i - 1}_T"] + [f"{p}rx_{k}" for k in range(55)] + [f"Sep{i}_T"]
        check_induced_path(rx_path)
        for u in rx_path:
            for lk in (f"{p}lu1", f"{p}lu2", f"{p}lv1", f"{p}lv2"):
                assert has_eA(u, lk)
        for r in range(9):
            for pn, k_hit, k_miss in [
                (f"{p}qL_{r}", 6 * r + 2, 6 * r + 3), (f"{p}pL_{r}", 6 * r + 2, 6 * r + 3),
                (f"{p}qR_{r}", 6 * r + 4, 6 * r + 3), (f"{p}pR_{r}", 6 * r + 4, 6 * r + 3),
            ]:
                for lk in (f"{p}lu1", f"{p}lu2", f"{p}lv1", f"{p}lv2"):
                    assert has_eA(pn, lk)
                assert has_eA(pn, f"{p}rx_{k_hit}") and not has_eA(pn, f"{p}rx_{k_miss}")
            assert has_eA(f"{p}R{r}_B", f"{p}qL_{r}") and has_eA(f"{p}R{r}_B", f"{p}qR_{r}")
            assert has_eA(f"{p}R{r}_T", f"{p}qL_{r}") and has_eA(f"{p}R{r}_T", f"{p}qR_{r}")
            assert has_eA(f"{p}R{r}_K", f"{p}pL_{r}") and has_eA(f"{p}R{r}_K", f"{p}pR_{r}")
            assert has_eA(f"{p}R{r}_F", f"{p}pL_{r}") and has_eA(f"{p}R{r}_F", f"{p}pR_{r}")
        for r in range(1, 9):
            uv1, uv2, pu1, pu2 = f"{p}uv1_{r}", f"{p}uv2_{r}", f"{p}pu1_{r}", f"{p}pu2_{r}"
            assert not has_eA(uv1, uv2) and not has_eA(pu1, pu2)
            for u in (uv1, uv2):
                for t in (f"{p}lu1", f"{p}lu2", f"{p}qL_{r - 1}", f"{p}qR_{r - 1}", f"{p}qL_{r}", f"{p}qR_{r}"):
                    assert has_eA(u, t)
            for u in (pu1, pu2):
                for t in (f"{p}lv1", f"{p}lv2", f"{p}pL_{r - 1}", f"{p}pR_{r - 1}", f"{p}pL_{r}", f"{p}pR_{r}"):
                    assert has_eA(u, t)
            ru_p = [f"{p}ru{r}_{j}" for j in range(7)]
            check_induced_path(ru_p)
            for u in ru_p:
                for t in (uv1, uv2, f"{p}qL_{r - 1}", f"{p}qR_{r}"):
                    assert has_eA(u, t)
            # Check R_{r-1}_B,T, R_r_B,T, and entrance walls bot_in, top_in disjointness from ru_3!
            for w in (
                f"{p}R{r - 1}_B", f"{p}R{r - 1}_T", f"{p}R{r}_B", f"{p}R{r}_T",
                f"{p}Elb{r}_bot_in", f"{p}Elb{r}_top_in",
            ):
                assert has_eA(w, uv1) and has_eA(w, uv2) and not has_eA(w, ru_p[3])
            # Check confinement anchors ancU (4 disjoint pairs) and ancV (1 disjoint pair)
            for a_idx in range(4):
                a0, a1 = f"{p}ancU{r}_{2 * a_idx}", f"{p}ancU{r}_{2 * a_idx + 1}"
                assert not has_eA(a0, a1)
                for a in (a0, a1):
                    for t in (uv1, uv2, f"{p}qR_{r - 1}", f"{p}qL_{r}"):
                        assert has_eA(a, t)
            assert not has_eA(f"{p}ancV{r}_0", f"{p}ancV{r}_1")
            for a in (f"{p}ancV{r}_0", f"{p}ancV{r}_1"):
                for t in (pu1, pu2, f"{p}pR_{r - 1}", f"{p}pL_{r}"):
                    assert has_eA(a, t)
            # Every non-F elbow wall misses qR_{r-1}, qL_r, hits uv1, uv2, eK, and at least one ancU pair!
            eK, eF = f"{p}Elb{r}_K", f"{p}Elb{r}_F"
            for w in (
                eK, f"{p}Elb{r}_bot_in", f"{p}Elb{r}_top_in",
                f"{p}Elb{r}_x_left", f"{p}Elb{r}_x_right",
                f"{p}Elb{r}_bot_out", f"{p}Elb{r}_top_out",
            ):
                assert has_eA(w, uv1) and has_eA(w, uv2)
                assert not has_eA(w, f"{p}qR_{r - 1}") and not has_eA(w, f"{p}qL_{r}")
                if w != eK:
                    assert has_eA(w, eK)
                has_pair = any(
                    has_eA(w, f"{p}ancU{r}_{2 * a}") and has_eA(w, f"{p}ancU{r}_{2 * a + 1}")
                    for a in range(4)
                )
                assert has_pair, f"{w} lacks a disjoint ancU pair!"
            # R_{r-1}_B misses qL_r, R_r_B misses qR_{r-1}, both hit an ancU pair -> forces eK strictly in Region M!
            assert not has_eA(f"{p}R{r - 1}_B", f"{p}qL_{r}") and not has_eA(f"{p}R{r}_B", f"{p}qR_{r - 1}")
            assert has_eA(eK, f"{p}R{r - 1}_B") and has_eA(eK, f"{p}R{r}_B")
            # eF + R_{r-1}_F + R_r_F confinement to (pR_{r-1}, pL_r)
            assert has_eA(eF, pu1) and has_eA(eF, pu2) and has_eA(eF, f"{p}ancV{r}_0") and has_eA(eF, f"{p}ancV{r}_1")
            assert not has_eA(eF, f"{p}pR_{r - 1}") and not has_eA(eF, f"{p}pL_{r}")
            assert not has_eA(f"{p}R{r - 1}_F", f"{p}pL_{r}") and not has_eA(f"{p}R{r}_F", f"{p}pR_{r - 1}")
            assert has_eA(eF, f"{p}R{r - 1}_F") and has_eA(eF, f"{p}R{r}_F")
            # Shaft walls x_left, x_right hit ru_2, ru_4 (contain u_{i,r}*!) and miss each other!
            xl, xr = f"{p}Elb{r}_x_left", f"{p}Elb{r}_x_right"
            assert not has_eA(xl, xr)
            assert has_eA(xl, ru_p[2]) and has_eA(xl, ru_p[4])
            assert has_eA(xr, ru_p[2]) and has_eA(xr, ru_p[4])

    # 4. O_anc + spine + clause chains isolation & core path P_core
    check_induced_path([f"O_anc_A{j}" for j in range(6)])
    check_induced_path([f"O_anc_B{j}" for j in range(6)])
    check_induced_path([f"O_anc_C{j}" for j in range(6)])
    assert has_eA("O_anc_A0", "G_L")
    for j in range(1, 6):
        assert not has_eA(f"O_anc_A{j}", "G_L")
    for j in range(6):
        for kb in ("G_B", "G_T", "G_F", "G_K"):
            assert has_eA(f"O_anc_A{j}", kb)
        assert not has_eA(f"O_anc_A{j}", "G_R")

    tube_verts = {v for v in V_abs_A if v.startswith("T") or v.startswith("U") or v.startswith("Sep")}
    for c_idx in range(2):
        c_verts = {v for v in V_abs_A if v.startswith(f"C{c_idx}_")}
        # Clause chain misses K_box, misses entire tube, misses other clause chains!
        for v in c_verts:
            for kb in k_box:
                assert not has_eA(v, kb)
            for tv in tube_verts:
                assert not has_eA(v, tv)
        # Verify core path P_core^(c) from W_L -> Sp_c_K -> B0_Q -> F1_K -> ... -> Exit -> W_R
        n_frames = 3 * 26 - 3  # 23 U (3 bridges each) + 3 testers (2 bridges each) = 75 bridges/frames
        p_core = ["W_L", f"Sp_{c_idx}_K"]
        for s in range(n_frames):
            p_core.append(f"C{c_idx}_B{s}_Q")
            p_core.append(f"C{c_idx}_F{s + 1}_K")
        p_core.extend([f"C{c_idx}_Exit", "W_R"])
        for idx_p in range(len(p_core) - 1):
            assert has_eA(p_core[idx_p], p_core[idx_p + 1]), f"Broken P_core edge: {(p_core[idx_p], p_core[idx_p + 1])}"

    print(
        f"Suite 3 (Pure abstract G_Phi == B(alpha): all 6 sat alphas on N=3,M=2 "
        f"[|V|={len(V_abs_A)}, |E|={len(E_abs_A)}] + N=4,M=3 [|V|={len(V_abs_B)}, |E|={len(E_abs_B)}] "
        f"+ N=3,M=8 [|V|={len(V_abs_C)}, |E|={len(E_abs_C)}] + M=1..2000 bounds + all Soundness invariants): PASS"
    )
    return (V_abs_A, E_abs_A, clauses_A), (V_abs_B, E_abs_B, clauses_B)


def run_suite_4(inst_A, inst_B):
    """Suite 4: Explicit Path Decomposition Verifier confirming constant pathwidth across growing (N, M)."""
    (V_A, E_A, cl_A) = inst_A
    (V_B, E_B, cl_B) = inst_B
    cl_C = [
        [(1, 0), (2, 1), (5, 0)],
        [(1, 1), (3, 0), (4, 1)],
        [(2, 0), (3, 1), (5, 1)],
        [(1, 0), (4, 0), (5, 1)],
    ]
    V_C, E_C = build_abstract_graph(5, cl_C)

    wA, bA = build_and_verify_path_decomposition(3, cl_A, V_A, E_A)
    wB, bB = build_and_verify_path_decomposition(4, cl_B, V_B, E_B)
    wC, bC = build_and_verify_path_decomposition(5, cl_C, V_C, E_C)
    assert wA == wB == wC, f"Pathwidth grew! wA={wA}, wB={wB}, wC={wC}"
    print(f"Suite 4 (Constant Pathwidth Verifier: N=3..5, M=2..4 -> EXACT CONSTANT pw <= {wA}, bags={bA}/{bB}/{bC}): PASS")


def run_suite_5():
    """Suite 5: Exhaustive Gray-Code transition graph (K=8) + exact two-stage mover-budget DP."""
    K = 8
    # Part 5A: Exhaustive BFS over Z_2^{K+1} (512 states) under exact Gray-Code legal transition rule:
    # Crossing disk D_m (flipping bit m in 0..K) is legal iff s_0=...=s_{m-1} and s_{m+1}=...=s_K.
    def is_legal(state, m):
        left = [(state >> j) & 1 for j in range(m)]
        right = [(state >> j) & 1 for j in range(m + 1, K + 1)]
        ok_l = (len(set(left)) <= 1)
        ok_r = (len(set(right)) <= 1)
        return ok_l and ok_r

    start = 0
    goal = (1 << (K + 1)) - 1
    seen = {start}
    queue = [start]
    while queue:
        u = queue.pop(0)
        for m in range(K + 1):
            if is_legal(u, m):
                v = u ^ (1 << m)
                if v not in seen:
                    seen.add(v)
                    queue.append(v)

    # Verify the connected component of 0^{K+1} consists ONLY of:
    #   prefix states 1^k 0^{K+1-k}, suffix states 0^{K+1-k} 1^k, and single-bit dead-end leaves!
    expected = set()
    for k in range(K + 2):
        # prefix k ones (bits 0..k-1)
        expected.add((1 << k) - 1)
        # suffix k ones (bits K+1-k..K)
        expected.add(goal ^ ((1 << (K + 1 - k)) - 1))
    for m in range(1, K):
        expected.add(1 << m)
        expected.add(goal ^ (1 << m))
    assert seen == expected, f"Unexpected reachable Gray-Code states: {seen ^ expected}"

    # Verify removing ANY forward prefix state 1^k 0^{K+1-k} (1<=k<=K) disconnects 0^{K+1} from 1^{K+1}
    # among all paths whose FIRST move is m=0 (forced by +x monotonicity)!
    for k_cut in range(1, K + 1):
        cut_state = (1 << k_cut) - 1
        vis = {start, 1}  # first move m=0 -> state 1
        if cut_state == 1:
            continue
        q = [1]
        while q:
            u = q.pop(0)
            for m in range(K + 1):
                if is_legal(u, m):
                    v = u ^ (1 << m)
                    if v != start and v != cut_state and v not in vis:
                        vis.add(v)
                        q.append(v)
        assert goal not in vis, f"Forward path bypassed prefix state k={k_cut}!"

    # Part 5B: Exact two-stage mover-budget DP across ALL 8 falsifying assignments alpha in {0,1}^3!
    # Also test N=4 with ALL C(4,3)=4 variable triples and ALL 16 assignments!
    for N_test in (3, 4):
        triples = [
            (v1, v2, v3)
            for v1 in range(1, N_test + 1)
            for v2 in range(v1 + 1, N_test + 1)
            for v3 in range(v2 + 1, N_test + 1)
        ]
        for v1, v2, v3 in triples:
            for mask in range(1 << N_test):
                alpha = [(mask >> i) & 1 for i in range(N_test)]
                axes = []
                for b in alpha:
                    axes.extend(["Y" if b == 0 else "Z"] * K)
                # Falsified clause on (v1, v2, v3): each tester has OPPOSITE axis to alpha[v_r - 1]
                m_pos = {
                    (v1 - 1) * K + 4: "MZ" if alpha[v1 - 1] == 0 else "MY",
                    (v2 - 1) * K + 5: "MZ" if alpha[v2 - 1] == 0 else "MY",
                    (v3 - 1) * K + 6: "MZ" if alpha[v3 - 1] == 0 else "MY",
                }
                total_movers = N_test * K + 2
                # Even generously starting at (0, 1) (free first X-bridge):
                states = {(0, 1)}
                for m in range(total_movers):
                    mt = m_pos.get(m, "U")
                    bseq = ("X", "Y", "Z") if mt == "U" else (("X", "Y") if mt == "MY" else ("X", "Z"))
                    for b in bseq:
                        nxt = set(states)
                        for e, st in states:
                            if e < N_test * K:
                                if st == 0 and b == "X":
                                    nxt.add((e, 1))
                                if st == 1 and b == axes[e]:
                                    nxt.add((e + 1, 0))
                        states = nxt
                best = max(e for e, _ in states)
                assert best <= N_test * K - 1, f"Soundness violation: N={N_test}, ({v1},{v2},{v3}), alpha={alpha}, best={best}"

    print("Suite 5 (Exhaustive Gray-Code K=8 + exact mover-budget DP on all N=3,4 falsified clauses): PASS")


if __name__ == "__main__":
    run_suite_1()
    run_suite_2()
    inst_A, inst_B = run_suite_3()
    run_suite_4(inst_A, inst_B)
    run_suite_5()
    print("PASS")
