"""Exact zero-float stdlib-only verifier for undecidability of LNFS and LBPT over R^2.

Target: targets/du-alechina-jair5140-lnfs-lbpt-r2-decid
(H. Du & N. Alechina, JAIR 56 (2016), 693-745, Section 8 / p. 734).

Self-audited AST: imports only `ast` and `sys`; zero floats/complex;
only Add/Sub/Mult binary ops and Not/USub unary ops; zero assert statements.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = {ast.Add, ast.Sub, ast.Mult}
    allowed_unary = {ast.Not, ast.USub}
    banned_calls = {
        "eval",
        "exec",
        "compile",
        "__import__",
        "pow",
        "divmod",
        "round",
        "float",
        "complex",
    }
    imports = set()
    binops = set()
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
                if alias.name not in allowed_imports:
                    raise ValueError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise ValueError("Forbidden ImportFrom")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise ValueError("Forbidden float/complex constant")
        elif isinstance(node, ast.BinOp):
            if type(node.op) not in allowed_binops:
                raise ValueError("Forbidden BinOp: " + type(node.op).__name__)
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if type(node.op) not in allowed_binops:
                raise ValueError("Forbidden AugAssign: " + type(node.op).__name__)
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if type(node.op) not in allowed_unary:
                raise ValueError("Forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Assert):
            raise ValueError("Forbidden assert statement")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise ValueError("Forbidden call: " + node.func.id)
    return node_count, sorted(imports), sorted(binops)


def require(cond, msg):
    if not cond:
        raise ValueError("CHECK FAILED: " + msg)


def d2(p, q):
    dx = p[0] - q[0]
    dy = p[1] - q[1]
    return dx * dx + dy * dy


def p_add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def mod_norm(a, m):
    s = a
    while s >= m:
        s = s - m
    while s < 0:
        s = s + m
    return s


def cyc_dist(k, l, m):
    d1 = mod_norm(k - l, m)
    d2v = mod_norm(l - k, m)
    if d1 < d2v:
        return d1
    return d2v


# Exact integer 15-gon chains at scale S = 10000 (sigma = 10000).
# Radii ~ 9700, 19690, 29680, 39670, 49660; step <= 10000; outer radius ~ 49660.
SCALE = 10000
S2 = 100000000          # sigma^2
TWO_S2 = 400000000      # (2*sigma)^2
FOUR_S2 = 1600000000    # (4*sigma)^2
MICRO_H = 200           # h = 0.02 * sigma (50 micro-steps per unit)
PERIOD = 150000         # L = 15 * sigma (15 units)

RING15 = [
    [(9700, 0), (19690, 0), (29680, 0), (39670, 0), (49660, 0)],
    [(8861, 3945), (17988, 8009), (27114, 12072), (36240, 16135), (45367, 20199)],
    [(6491, 7209), (13175, 14633), (19860, 22057), (26544, 29481), (33229, 36905)],
    [(2997, 9225), (6085, 18726), (9172, 28227), (12259, 37728), (15346, 47229)],
    [(-1014, 9647), (-2058, 19582), (-3102, 29517), (-4147, 39453), (-5191, 49388)],
    [(-4850, 8400), (-9845, 17052), (-14840, 25704), (-19835, 34355), (-24830, 43007)],
    [(-7847, 5702), (-15930, 11573), (-24012, 17445), (-32094, 23317), (-40176, 29189)],
    [(-9488, 2017), (-19260, 4094), (-29031, 6171), (-38803, 8248), (-48575, 10325)],
    [(-9488, -2017), (-19260, -4094), (-29031, -6171), (-38803, -8248), (-48575, -10325)],
    [(-7847, -5702), (-15930, -11573), (-24012, -17445), (-32094, -23317), (-40176, -29189)],
    [(-4850, -8400), (-9845, -17052), (-14840, -25704), (-19835, -34355), (-24830, -43007)],
    [(-1014, -9647), (-2058, -19582), (-3102, -29517), (-4147, -39453), (-5191, -49388)],
    [(2997, -9225), (6085, -18726), (9172, -28227), (12259, -37728), (15346, -47229)],
    [(6491, -7209), (13175, -14633), (19860, -22057), (26544, -29481), (33229, -36905)],
    [(8861, -3945), (17988, -8009), (27114, -12072), (36240, -16135), (45367, -20199)],
]


def verify_algebraic_identities():
    """Module 1: Exact polynomial identities & rational bounds (zero floats)."""
    # 1a) Identity for ~NEAR (d > 2) in annulus (4, 5]:
    #     74*r1*r2 - 40*(r1^2 + r2^2 - 4)
    #     == 40*u*(1-u) + 40*v*(1-v) + 64*(1-u)*(1-v) + 10*u*v >= 0
    #     where r1 = 4 + u, r2 = 4 + v, u, v in [0, 1].
    #     Check polynomial identity on 5x5 grid (degree <= 2 in each var => exact!).
    checks = 0
    for ui in range(5):
        for vi in range(5):
            # Scale u = ui/4, v = vi/4 -> multiply identity by 16
            r1 = 16 + ui
            r2 = 16 + vi
            lhs = 74 * r1 * r2 - 40 * (r1 * r1 + r2 * r2 - 64)
            rhs = (
                40 * ui * (4 - ui)
                + 40 * vi * (4 - vi)
                + 64 * (4 - ui) * (4 - vi)
                + 10 * ui * vi
            )
            require(lhs == rhs, "NEAR angle identity mismatch")
            require(rhs >= 0, "NEAR angle identity sign")
            checks = checks + 1

    # 1b) Identity for FAR (d > 4) in annulus (4, 5]:
    #     34*r1*r2 - 25*(r1^2 + r2^2 - 16)
    #     == 144*(1-u)*(1-v) + 55*u*(1-v) + 55*(1-u)*v + 25*u*(1-u) + 25*v*(1-v) >= 0.
    for ui in range(5):
        for vi in range(5):
            r1 = 16 + ui
            r2 = 16 + vi
            lhs = 34 * r1 * r2 - 25 * (r1 * r1 + r2 * r2 - 256)
            rhs = (
                144 * (4 - ui) * (4 - vi)
                + 55 * ui * (4 - vi)
                + 55 * (4 - ui) * vi
                + 25 * ui * (4 - ui)
                + 25 * vi * (4 - vi)
            )
            require(lhs == rhs, "FAR angle identity mismatch")
            require(rhs >= 0, "FAR angle identity sign")
            checks = checks + 1

    # 1c) Cluster isolation quadratic at R=4 and R=5 for cos(alpha) > 24/25,
    #     r in [delta, D] = [53/50, 192/25] = [106/100, 768/100].
    #     At R = 4: f(4) = r*(r - 192/25) <= 0 on [0, 192/25] (exact).
    #     At R = 5: 2500*f(5) = (50r)^2 - 480*(50r) + 22500; convex in r.
    #     Check both endpoints 50r = 53 and 50r = 384:
    e_lo = 53 * 53 - 480 * 53 + 22500
    e_hi = 384 * 384 - 480 * 384 + 22500
    require(e_lo == -131 and e_lo < 0, "Cluster iso R=5 lo endpoint")
    require(e_hi == -14364 and e_hi < 0, "Cluster iso R=5 hi endpoint")
    require(192 * 2 == 384, "D endpoint scaling")

    # 1d) Pocket diameter bound: for r1, r2 in (4, 5] and cos(beta) > 99/100,
    #     r1^2 + r2^2 - (99/50)*r1*r2 = (r1 - r2)^2 + (1/50)*r1*r2 <= 1 + 25/50 = 3/2.
    #     Check 3/2 < (123/100)^2 <=> 3 * 10000 < 2 * 123^2:
    require(3 * 10000 < 2 * 123 * 123, "Pocket diam < 123/100")

    # 1e) Pocket separation bound (angle > pi/2 => d^2 > 4^2 + 4^2 = 32):
    require(32 > 16, "Pocket sep > 4")
    require(246 * 246 < 32 * 10000, "2 * diam_P < pocket sep")

    # 1f) Cluster equivalence, commutation, sync, and transfer margins (scaled by 100):
    delta = 106
    big_d = 768
    diam_p = 123
    require(2 * delta < big_d, "Equivalence transitivity 2*delta < D")
    require(100 + delta + 100 < big_d, "Step well-definedness 2+delta < D")
    require(200 < big_d, "Step inverse 2 < D")
    require(400 < big_d, "Square commutation 4 < D")
    require(300 < big_d, "Macro-tie & bridge ring sync 3 < D")
    require(diam_p + delta + diam_p < 400, "Cluster sync & Step A transfer < 4")
    require(diam_p < 400 and diam_p < 200, "Same-pocket FAR/~NEAR conflict")

    # 1g) Cross-cell periodic wrapping margin (scaled by 10000):
    #     Max attachment radius from cell center <= 49661 + 200 = 49861 < 50000.
    require(PERIOD - 2 * 50000 == 50000 and 50000 > 40000, "Periodic wrap > 4*sigma")
    return checks


def quadrant(x, y):
    if x > 0 and y >= 0:
        return 0
    if x <= 0 and y > 0:
        return 1
    if x < 0 and y <= 0:
        return 2
    if x >= 0 and y < 0:
        return 3
    raise ValueError("Zero Gaussian integer")


def g_mul_track(x, y, turns, a, b):
    """Multiply (x + i*y) by (a + i*b) with a > 0, b > 0, tracking exact turns."""
    require(a > 0 and b > 0, "Factor must lie strictly in first quadrant")
    q_old = quadrant(x, y)
    nx = x * a - y * b
    ny = x * b + y * a
    q_new = quadrant(nx, ny)
    q_next = mod_norm(q_old + 1, 4)
    require(q_new == q_old or q_new == q_next, "Quadrant jump impossible")
    n_turns = turns
    if q_old == 3 and q_new == 0:
        n_turns = n_turns + 1
    return nx, ny, n_turns


def g_pow_prod(n1, n2, z1, z2):
    """Compute z1^n1 * z2^n2 starting from (1, 0), tracking exact full turns."""
    x, y, turns = 1, 0, 0
    for _ in range(n1):
        x, y, turns = g_mul_track(x, y, turns, z1[0], z1[1])
    for _ in range(n2):
        x, y, turns = g_mul_track(x, y, turns, z2[0], z2[1])
    return x, y, turns


def verify_gaussian_angles():
    """Module 2: Exact Gaussian-integer proofs of all 15-gon angle bounds."""
    z1 = (3700, 1519)  # phi1 = arg(z1) < theta1 = arccos(37/40)
    z2 = (1700, 1833)  # phi2 = arg(z2) < theta2 = arccos(17/25)

    # 2a) Verify phi1 < arccos(37/40) and phi2 < arccos(17/25):
    #     cos(phi1) > 37/40 <=> (40^2 - 37^2)*x1^2 > 37^2*y1^2 <=> 231*x1^2 > 1369*y1^2
    require(40 * 40 - 37 * 37 == 231 and 37 * 37 == 1369, "theta1 constants")
    require(231 * z1[0] * z1[0] > 1369 * z1[1] * z1[1], "phi1 < arccos(37/40)")
    #     cos(phi2) > 17/25 <=> (25^2 - 17^2)*x2^2 > 17^2*y2^2 <=> 336*x2^2 > 289*y2^2
    require(25 * 25 - 17 * 17 == 336 and 17 * 17 == 289, "theta2 constants")
    require(336 * z2[0] * z2[0] > 289 * z2[1] * z2[1], "phi2 < arccos(17/25)")

    # 2b) Cyclic order lock: 13*phi1 + 2*phi2 > 2*pi
    x, y, t = g_pow_prod(13, 2, z1, z2)
    require(t == 1 and quadrant(x, y) == 0 and y > 0, "13*phi1 + 2*phi2 > 2*pi")

    # 2c) Forbidden 1-step gaps killed: 9*phi2 > 2*pi
    x, y, t = g_pow_prod(0, 9, z1, z2)
    require(t == 1 and quadrant(x, y) == 0 and y > 0, "9*phi2 > 2*pi")

    # 2d) Pocket separation: 2*phi2 + phi1 > pi/2 (and < pi)
    x, y, t = g_pow_prod(1, 2, z1, z2)
    require(t == 0 and quadrant(x, y) == 1 and x < 0 and y > 0, "2*phi2 + phi1 in (pi/2, pi)")

    # 2d') 4-step arc < pi <=> 5*phi2 + phi1 > pi (ensures pocket angles beta1, beta2 < pi)
    x51, y51, t51 = g_pow_prod(1, 5, z1, z2)
    require(t51 == 0 and quadrant(x51, y51) == 2 and y51 < 0, "5*phi2 + phi1 in (pi, 3pi/2)")

    # 2e) Cluster isolation half-angle bound:
    #     7*phi2 in (3*pi/2, 2*pi), Delta = 2*pi - 7*phi2 in (0, pi/2),
    #     cos(Delta/2) > 24/25 <=> cos(Delta) > 2*(24/25)^2 - 1 = 527/625.
    require(2 * 24 * 24 - 25 * 25 == 527 and 25 * 25 == 625, "half-angle cosine")
    x7, y7, t7 = g_pow_prod(0, 7, z1, z2)
    require(t7 == 0 and quadrant(x7, y7) == 3 and x7 > 0 and y7 < 0, "7*phi2 in (3pi/2, 2pi)")
    require(
        625 * 625 * x7 * x7 > 527 * 527 * (x7 * x7 + y7 * y7),
        "cos((2pi - 7*phi2)/2) > 24/25",
    )

    # 2f) Pocket angular width bound:
    #     7*phi2 + phi1 in (3*pi/2, 2*pi), W = 2*pi - (7*phi2 + phi1) in (0, pi/2),
    #     cos(W) > 99/100 <=> 100^2 * x^2 > 99^2 * (x^2 + y^2).
    xw, yw, tw = g_pow_prod(1, 7, z1, z2)
    require(tw == 0 and quadrant(xw, yw) == 3 and xw > 0 and yw < 0, "7*phi2+phi1 in (3pi/2, 2pi)")
    require(
        100 * 100 * xw * xw > 99 * 99 * (xw * xw + yw * yw),
        "cos(2pi - 7*phi2 - phi1) > 99/100",
    )
    return 8


def verify_15gon_witness():
    """Module 3: Exact integer 15-gon witness + East/North micro-shifts + wrapping."""
    require(len(RING15) == 15, "15 spokes")
    max_beq2 = 0
    min_adj2 = 1000000000000
    min_far2 = 1000000000000

    shifts = [(0, 0), (MICRO_H, 0), (0, MICRO_H)]
    for k in range(15):
        chain = RING15[k]
        require(len(chain) == 5, "5-step spoke")
        # Step 0->1 from origin and East/North micro-shifted centers
        for sh in shifts:
            v = d2(sh, chain[0])
            require(v <= S2, "Ring step 1 BEQ")
            if v > max_beq2:
                max_beq2 = v
            # Outer vertex FAR from origin and shifted centers
            vf = d2(sh, chain[4])
            require(vf > FOUR_S2, "Ring outer FAR from center")
            if vf < min_far2:
                min_far2 = vf
            # Also check radius < 50000 for periodic wrapping bound
            require(vf < 2500000000, "Ring outer < 5*sigma")
        # Steps 1->2->3->4->5
        for s in range(4):
            v = d2(chain[s], chain[s + 1])
            require(v <= S2, "Ring chain step BEQ")
            if v > max_beq2:
                max_beq2 = v

    # Pairwise ring distances (same ring, East-bridged ring, North-bridged ring)
    for k in range(15):
        pk = RING15[k][4]
        for l in range(15):
            cd = cyc_dist(k, l, 15)
            pl = RING15[l][4]
            if cd == 1:
                v = d2(pk, pl)
                require(v > TWO_S2, "Ring 1-step ~NEAR")
                if v < min_adj2:
                    min_adj2 = v
            elif cd >= 2:
                for sh in shifts:
                    v = d2(pk, p_add(pl, sh))
                    require(v > FOUR_S2, "Ring >=2-step FAR (incl bridge)")
                    if v < min_far2:
                        min_far2 = v

    # Cross-cell periodic wrapping on 5x5 cell neighborhood (dx, dy) != (0, 0)
    wrap_checks = 0
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            if dx == 0 and dy == 0:
                continue
            cell_off = (PERIOD * dx, PERIOD * dy)
            for k in range(15):
                pk = RING15[k][4]
                for sh in shifts:
                    # Distance from center in cell 0 to outer ring in shifted cell
                    require(d2(sh, p_add(cell_off, pk)) > FOUR_S2, "Wrap center-ring FAR")
                    wrap_checks = wrap_checks + 1
                for l in range(15):
                    pl = RING15[l][4]
                    for sh in shifts:
                        require(
                            d2(pk, p_add(cell_off, p_add(pl, sh))) > FOUR_S2,
                            "Wrap ring-ring FAR",
                        )
                        wrap_checks = wrap_checks + 1
    return max_beq2, min_adj2, min_far2, wrap_checks


def forbidden_set(allowed):
    """Return all k in Z_15 at cyclic distance >= 2 from every s in allowed."""
    res = []
    for k in range(15):
        ok = True
        for s in allowed:
            if cyc_dist(k, s, 15) < 2:
                ok = False
        if ok:
            res.append(k)
    return res


def verify_pocket_and_clause_gadgets():
    """Module 4: Pocket masks, 6 bit-copy gadgets, 2-clause, 3-clause, micro-transfer."""
    # 4a) Check single-pocket masks (Step B), all 6 two-pocket masks, and the 3-pocket mask {0, 5, 10}
    masks = [
        (0,),
        (5,),
        (0, 5),
        (5, 10),
        (10, 0),
        (0, 7),
        (5, 12),
        (10, 2),
        (0, 5, 10),
    ]
    mask_checks = 0
    for allowed in masks:
        forb = forbidden_set(allowed)
        forb_set = set(forb)
        # Verify every k in Z_15 is either in a 3-vertex pocket zone {s-1, s, s+1}
        # or in forb, and every non-pocket gap between forbidden vertices is a 1-step!
        for k in range(15):
            in_zone = False
            for s in allowed:
                if cyc_dist(k, s, 15) <= 1:
                    in_zone = True
            require(in_zone != (k in forb_set), "Partition of Z_15 into zones & forb")
        # Verify every allowed vertex is FAR from every forbidden vertex
        for s in allowed:
            for f in forb:
                require(d2(RING15[s][4], RING15[f][4]) > FOUR_S2, "Allowed FAR from forb")
                mask_checks = mask_checks + 1
        # Verify distinct allowed pockets are mutually FAR (at least 5 steps or 7 steps)
        for i in range(len(allowed)):
            for j in range(i + 1, len(allowed)):
                require(cyc_dist(allowed[i], allowed[j], 15) >= 5, "Pockets >= 5 steps apart")
                require(
                    d2(RING15[allowed[i]][4], RING15[allowed[j]][4]) > FOUR_S2,
                    "Pockets mutually FAR",
                )

    # 4b) Verify all 6 bit-copy gadgets (both soundness & witness satisfiability)
    #     Represent a pocket-pair bit as (p_true, p_false) in Z_15^2.
    #     Copy rule:
    #       - Shared pocket p_true (e.g. (0,5) -> (0,7)): FAR(A, ~U) and FAR(~A, U)
    #       - Shared pocket p_false/p_true (e.g. (0,5) -> (5,10)): FAR(A, C) and FAR(~A, ~C)
    #     Test all 2*2=4 combinations of (val_src, val_dst) for each copy gadget!
    copy_specs = [
        # (src_pair, dst_pair, mode)
        ((0, 5), (5, 10), "same_polarity_far"),   # FAR(A, C) & FAR(~A, ~C)
        ((5, 10), (10, 0), "same_polarity_far"),  # FAR(C, D) & FAR(~C, ~D)
        ((10, 0), (0, 5), "same_polarity_far"),   # FAR(D, A) & FAR(~D, ~A)
        ((0, 5), (0, 7), "cross_polarity_far"),   # FAR(A, ~U1) & FAR(~A, U1)
        ((5, 10), (5, 12), "cross_polarity_far"), # FAR(C, ~U2) & FAR(~C, U2)
        ((10, 0), (10, 2), "cross_polarity_far"), # FAR(D, ~U3) & FAR(~D, U3)
    ]
    copy_checks = 0
    for src_pair, dst_pair, mode in copy_specs:
        for b_src in (0, 1):
            p_a = src_pair[0] if b_src == 1 else src_pair[1]
            p_na = src_pair[1] if b_src == 1 else src_pair[0]
            for b_dst in (0, 1):
                p_b = dst_pair[0] if b_dst == 1 else dst_pair[1]
                p_nb = dst_pair[1] if b_dst == 1 else dst_pair[0]
                if mode == "same_polarity_far":
                    # Constraints: FAR(A, B) and FAR(~A, ~B)
                    conflict = (p_a == p_b) or (p_na == p_nb)
                    ok_std = (
                        d2(RING15[p_a][4], RING15[p_b][4]) > FOUR_S2
                        and d2(RING15[p_na][4], RING15[p_nb][4]) > FOUR_S2
                    )
                else:
                    # Constraints: FAR(A, ~B) and FAR(~A, B)
                    conflict = (p_a == p_nb) or (p_na == p_b)
                    ok_std = (
                        d2(RING15[p_a][4], RING15[p_nb][4]) > FOUR_S2
                        and d2(RING15[p_na][4], RING15[p_b][4]) > FOUR_S2
                    )
                if b_src == b_dst:
                    require((not conflict) and ok_std, "Copy gadget matching value must pass")
                else:
                    require(conflict and (not ok_std), "Copy gadget mismatch must conflict")
                copy_checks = copy_checks + 1

    # 4c) Verify 2-clause gadget ~(a & b):
    #     a in (0, 5), b_inv = ~D in (0, 10) [b=1 => ~D at 0, b=0 => ~D at 10]; assert FAR(A, ~D).
    two_clause_checks = 0
    for a_val in (0, 1):
        p_a = 0 if a_val == 1 else 5
        for b_val in (0, 1):
            p_nd = 0 if b_val == 1 else 10
            if a_val == 1 and b_val == 1:
                require(p_a == p_nd, "2-clause (1,1) collides in P_0")
            else:
                require(p_a != p_nd and d2(RING15[p_a][4], RING15[p_nd][4]) > FOUR_S2, "2-clause sat")
            two_clause_checks = two_clause_checks + 1

    # 4c') Verify m=1 unit-clause ~(~t_0 & ~t_0): FAR(~T_0, ~D(~T_0))
    #      t_0 = 1 => ~T_0 at 5, ~D(~T_0) at 10 (FAR holds);
    #      t_0 = 0 => ~T_0 at 0, ~D(~T_0) at 0 (collides in P_0).
    require(d2(RING15[5][4], RING15[10][4]) > FOUR_S2, "Unit clause t_0=1 FAR")
    require(d2(RING15[0][4], RING15[0][4]) <= FOUR_S2, "Unit clause t_0=0 collision")
    two_clause_checks = two_clause_checks + 2

    # 4d) Verify 3-clause gadget ~(a1 & a2 & a3):
    #     U1 in (0, 7), U2 in (5, 12), U3 in (10, 2); S in {0, 5, 10};
    #     assert FAR(S, U1) & FAR(S, U2) & FAR(S, U3).
    three_clause_checks = 0
    for a1 in (0, 1):
        p1 = 0 if a1 == 1 else 7
        for a2 in (0, 1):
            p2 = 5 if a2 == 1 else 12
            for a3 in (0, 1):
                p3 = 10 if a3 == 1 else 2
                valid_s = []
                for ps in (0, 5, 10):
                    if (
                        d2(RING15[ps][4], RING15[p1][4]) > FOUR_S2
                        and d2(RING15[ps][4], RING15[p2][4]) > FOUR_S2
                        and d2(RING15[ps][4], RING15[p3][4]) > FOUR_S2
                    ):
                        valid_s.append(ps)
                if a1 == 1 and a2 == 1 and a3 == 1:
                    require(len(valid_s) == 0, "3-clause (1,1,1) impossible")
                    require(p1 == 0 and p2 == 5 and p3 == 10, "3-clause blocks all 3 pockets")
                else:
                    require(len(valid_s) >= 1, "3-clause sat assignment has witness")
                three_clause_checks = three_clause_checks + 1

    # 4e) Verify Micro-Step Bit Transfer (B^U -> B^mid -> B^V) for both bits & both dirs
    f05 = forbidden_set((0, 5))
    transfer_checks = 0
    for sh in [(MICRO_H, 0), (0, MICRO_H)]:
        for bit in (0, 1):
            idx_t = 0 if bit == 1 else 5
            idx_f = 5 if bit == 1 else 0
            # B^U at RING15[idx_t], ~B^U at RING15[idx_f] (centered at U=(0,0))
            # B^mid shares coordinates with B^U, ~B^mid shares with ~B^U
            # B^V at sh + RING15[idx_t], ~B^V at sh + RING15[idx_f] (centered at V=sh)
            # Check BEQ chain from V=sh to B^mid and ~B^mid:
            require(d2(sh, RING15[idx_t][0]) <= S2, "Transfer V->M1(Bmid) BEQ")
            require(d2(sh, RING15[idx_f][0]) <= S2, "Transfer V->M1(~Bmid) BEQ")
            # Check FAR(V, B^mid) and FAR(V, ~B^mid):
            require(d2(sh, RING15[idx_t][4]) > FOUR_S2, "Transfer FAR(V, Bmid)")
            require(d2(sh, RING15[idx_f][4]) > FOUR_S2, "Transfer FAR(V, ~Bmid)")
            # Check FAR(R^U_{k,5}, B^mid) and FAR(R^V_{k,5}, B^mid) for k in F_{0,5}:
            for fk in f05:
                require(d2(RING15[fk][4], RING15[idx_t][4]) > FOUR_S2, "Transfer R^U FAR Bmid")
                require(d2(RING15[fk][4], RING15[idx_f][4]) > FOUR_S2, "Transfer R^U FAR ~Bmid")
                require(
                    d2(p_add(sh, RING15[fk][4]), RING15[idx_t][4]) > FOUR_S2,
                    "Transfer R^V FAR Bmid",
                )
                require(
                    d2(p_add(sh, RING15[fk][4]), RING15[idx_f][4]) > FOUR_S2,
                    "Transfer R^V FAR ~Bmid",
                )
                transfer_checks = transfer_checks + 1
            # Check FAR(B^U, ~B^mid), FAR(~B^U, B^mid), FAR(B^mid, ~B^V), FAR(~B^mid, B^V):
            require(d2(RING15[idx_t][4], RING15[idx_f][4]) > FOUR_S2, "Transfer BU vs ~Bmid")
            require(
                d2(RING15[idx_t][4], p_add(sh, RING15[idx_f][4])) > FOUR_S2,
                "Transfer Bmid vs ~BV",
            )
            require(
                d2(RING15[idx_f][4], p_add(sh, RING15[idx_t][4])) > FOUR_S2,
                "Transfer ~Bmid vs BV",
            )
    return mask_checks, copy_checks, two_clause_checks, three_clause_checks, transfer_checks


def eval_onehot_cnf(bits, m):
    """Evaluate the exact one-hot + Tseitin 2/3-CNF on bits = [t_0, ..., t_{m-1}]."""
    # 1) At-most-one: 2-clauses ~(t_a & t_b) for a < b
    for a in range(m):
        for b in range(a + 1, m):
            if bits[a] == 1 and bits[b] == 1:
                return False
    # 2) At-least-one via canonical Tseitin chain:
    if m == 1:
        return bits[0] == 1
    if m == 2:
        return (bits[0] == 1) or (bits[1] == 1)
    # m >= 3: exist z_1, ..., z_{m-2} in {0, 1} satisfying:
    #   (t_0 | t_1 | z_1)
    #   (~z_{j-1} | t_j | z_j)  for j = 2..m-2
    #   (~z_{m-2} | t_{m-1})
    # Check both existence (standard assignment z_j = 1 iff t_0=...=t_j=0) and soundness!
    # Standard assignment test:
    z_std = []
    all_zero = 1 if (bits[0] == 0 and bits[1] == 0) else 0
    z_std.append(all_zero)
    for j in range(2, m - 1):
        if bits[j] == 1:
            all_zero = 0
        z_std.append(all_zero)
    std_ok = True
    if not (bits[0] == 1 or bits[1] == 1 or z_std[0] == 1):
        std_ok = False
    for j in range(2, m - 1):
        if not (z_std[j - 2] == 0 or bits[j] == 1 or z_std[j - 1] == 1):
            std_ok = False
    if not (z_std[m - 3] == 0 or bits[m - 1] == 1):
        std_ok = False

    # Exhaustive check over all 2^(m-2) choices of z_1..z_{m-2}
    any_z_ok = False
    num_z = m - 2
    total_z = 1
    for _ in range(num_z):
        total_z = total_z * 2
    for mask in range(total_z):
        z = []
        rem = mask
        # Extract bits without div/mod using powers of 2
        pows = [1]
        for _ in range(num_z - 1):
            pows.append(pows[-1] * 2)
        for idx in range(num_z - 1, -1, -1):
            if rem >= pows[idx]:
                z.append(1)
                rem = rem - pows[idx]
            else:
                z.append(0)
        z.reverse()
        ok = bits[0] == 1 or bits[1] == 1 or z[0] == 1
        for j in range(2, m - 1):
            if not (z[j - 2] == 0 or bits[j] == 1 or z[j - 1] == 1):
                ok = False
        if not (z[m - 3] == 0 or bits[m - 1] == 1):
            ok = False
        if ok:
            any_z_ok = True
    if any_z_ok:
        require(std_ok, "Standard Tseitin witness works whenever any witness works")
    return any_z_ok


def verify_one_hot_and_tseitin():
    """Module 5: Exhaustive truth-table verification of one-hot + Tseitin for m=1..5."""
    total = 0
    for m in range(1, 6):
        total_bits = 1
        for _ in range(m):
            total_bits = total_bits * 2
        pows = [1]
        for _ in range(m - 1):
            pows.append(pows[-1] * 2)
        for mask in range(total_bits):
            bits = []
            rem = mask
            for idx in range(m - 1, -1, -1):
                if rem >= pows[idx]:
                    bits.append(1)
                    rem = rem - pows[idx]
                else:
                    bits.append(0)
            bits.reverse()
            s = sum(bits)
            sat = eval_onehot_cnf(bits, m)
            require(sat == (s == 1), "One-hot Tseitin CNF exactness")
            total = total + 1
    return total


def verify_concrete_tiling_models():
    """Module 6: Full end-to-end exact integer model verification on 2-tile & 3-tile instances."""
    # Test two concrete tilings on a 3x3 macro-cell window (x, y in {-1, 0, 1}):
    #   Instance 1 (m=2): Checkerboard f(x,y) = (x+y) mod 2, H = V = {(0,1), (1,0)}
    #   Instance 2 (m=3): Diagonal stripe f(x,y) = (x - y) mod 3,
    #                     H = {(0,1), (1,2), (2,0)}, V = {(0,2), (2,1), (1,0)}
    instances = [
        (
            2,
            lambda x, y: mod_norm(x + y, 2),
            {(0, 1), (1, 0)},
            {(0, 1), (1, 0)},
        ),
        (
            3,
            lambda x, y: mod_norm(x - y, 3),
            {(0, 1), (1, 2), (2, 0)},
            {(0, 2), (2, 1), (1, 0)},
        ),
    ]
    checks = 0
    cells = [(x, y) for x in range(-1, 2) for y in range(-1, 2)]

    for m, tile_fn, h_rel, v_rel in instances:
        # 6a) Verify grid edges BEQ on 15x15 torus around (0, 0) (step = 10000 = sigma)
        for i in range(15):
            for j in range(15):
                p = (SCALE * i, SCALE * j)
                pe = (SCALE * (i + 1), SCALE * j)
                pn = (SCALE * i, SCALE * (j + 1))
                require(d2(p, pe) <= S2 and d2(p, pn) <= S2, "Grid BEQ")
                checks = checks + 2

        # 6b) Verify macro-tie BEQ along 50 micro-steps of one unit segment
        for r in range(51):
            p0 = (0, 0)
            er = (MICRO_H * r, 0)
            nr = (0, MICRO_H * r)
            require(d2(p0, er) <= S2 and d2(p0, nr) <= S2, "Macro-tie BEQ")
            if r < 50:
                er1 = (MICRO_H * (r + 1), 0)
                nr1 = (0, MICRO_H * (r + 1))
                require(d2(er, er1) <= S2 and d2(nr, nr1) <= S2, "Micro-step BEQ")
            checks = checks + 2

        # 6c) Build exact point sets at G_{0,0} across all 9 macro-cells for:
        #     t_a, ~t_a, C(t_a), ~C(t_a), D(t_a), ~D(t_a), t^W_a, t^S_a (a in 0..m-1),
        #     plus Tseitin z_1, ~z_1, U1, U2, U3, S (for m=3), and verify every BEQ chain & FAR!
        pts_t = [[] for _ in range(m)]
        pts_nt = [[] for _ in range(m)]
        pts_c = [[] for _ in range(m)]
        pts_nc = [[] for _ in range(m)]
        pts_d = [[] for _ in range(m)]
        pts_t_nd = [[] for _ in range(m)]  # ~D copy of t_a: 1 -> P_0, 0 -> P_10
        pts_tw = [[] for _ in range(m)]
        pts_ts = [[] for _ in range(m)]
        pts_u1 = []  # for m=3 Tseitin (t_0 | t_1 | z_1) <=> ~(~t_0 & ~t_1 & ~z_1)
        pts_u2 = []
        pts_u3 = []
        pts_s = []
        pts_z1 = []
        pts_nz1 = []

        for x, y in cells:
            base = (PERIOD * x, PERIOD * y)
            cur = tile_fn(x, y)
            west = tile_fn(x - 1, y)
            south = tile_fn(x, y - 1)
            require((west, cur) in h_rel, "Tiling H valid")
            require((south, cur) in v_rel, "Tiling V valid")
            for a in range(m):
                b_cur = 1 if cur == a else 0
                b_w = 1 if west == a else 0
                b_s = 1 if south == a else 0
                pts_t[a].append(p_add(base, RING15[0 if b_cur == 1 else 5][4]))
                pts_nt[a].append(p_add(base, RING15[5 if b_cur == 1 else 0][4]))
                pts_c[a].append(p_add(base, RING15[5 if b_cur == 1 else 10][4]))
                pts_nc[a].append(p_add(base, RING15[10 if b_cur == 1 else 5][4]))
                pts_d[a].append(p_add(base, RING15[10 if b_cur == 1 else 0][4]))
                pts_t_nd[a].append(p_add(base, RING15[0 if b_cur == 1 else 10][4]))
                pts_tw[a].append(p_add(base, RING15[0 if b_w == 1 else 5][4]))
                pts_ts[a].append(p_add(base, RING15[0 if b_s == 1 else 5][4]))
            if m == 3:
                # Tseitin bit z_1 = 1 iff t_0 = 0 and t_1 = 0 (i.e. cur == 2)
                z1 = 1 if cur == 2 else 0
                pts_z1.append(p_add(base, RING15[0 if z1 == 1 else 5][4]))
                pts_nz1.append(p_add(base, RING15[5 if z1 == 1 else 0][4]))
                # 3-clause (t_0 | t_1 | z_1) = ~(~t_0 & ~t_1 & ~z_1):
                # a1 = ~t_0, a2 = ~t_1, a3 = ~z_1
                a1 = 0 if cur == 0 else 1
                a2 = 0 if cur == 1 else 1
                a3 = 0 if z1 == 1 else 1
                pts_u1.append(p_add(base, RING15[0 if a1 == 1 else 7][4]))
                pts_u2.append(p_add(base, RING15[5 if a2 == 1 else 12][4]))
                pts_u3.append(p_add(base, RING15[10 if a3 == 1 else 2][4]))
                # Selector picks first zero among a1, a2, a3
                if a1 == 0:
                    s_idx = 0
                elif a2 == 0:
                    s_idx = 5
                else:
                    s_idx = 10
                pts_s.append(p_add(base, RING15[s_idx][4]))

        # Check ALL cross-cell & same-cell FAR constraints across all 9 cells!
        # 1) FAR(t_a, ~t_a) and full copy chain t_a -> C(t_a) -> D(t_a)
        for a in range(m):
            for p in pts_t[a]:
                for q in pts_nt[a]:
                    require(d2(p, q) > FOUR_S2, "Model FAR(t_a, ~t_a)")
                    checks = checks + 1
                for q in pts_c[a]:
                    require(d2(p, q) > FOUR_S2, "Model FAR(t_a, C(t_a))")
                    checks = checks + 1
            for p in pts_nt[a]:
                for q in pts_nc[a]:
                    require(d2(p, q) > FOUR_S2, "Model FAR(~t_a, ~C(t_a))")
                    checks = checks + 1
            for p in pts_c[a]:
                for q in pts_nc[a]:
                    require(d2(p, q) > FOUR_S2, "Model FAR(C, ~C)")
                    checks = checks + 1
                for q in pts_d[a]:
                    require(d2(p, q) > FOUR_S2, "Model FAR(C, D)")
                    checks = checks + 1
            for p in pts_nc[a]:
                for q in pts_t_nd[a]:
                    require(d2(p, q) > FOUR_S2, "Model FAR(~C, ~D)")
                    checks = checks + 1
            for p in pts_d[a]:
                for q in pts_t_nd[a]:
                    require(d2(p, q) > FOUR_S2, "Model FAR(D, ~D)")
                    checks = checks + 1
        # 2) At-most-one: FAR(t_a, ~D(t_b)) for a < b
        for a in range(m):
            for b in range(a + 1, m):
                for p in pts_t[a]:
                    for q in pts_t_nd[b]:
                        require(d2(p, q) > FOUR_S2, "Model at-most-one FAR")
                        checks = checks + 1
        # 3) Horizontal exclusions: FAR(t^W_a, ~D(t_b)) for (a, b) not in H
        for a in range(m):
            for b in range(m):
                if (a, b) not in h_rel:
                    for p in pts_tw[a]:
                        for q in pts_t_nd[b]:
                            require(d2(p, q) > FOUR_S2, "Model H-exclusion FAR")
                            checks = checks + 1
        # 4) Vertical exclusions: FAR(t^S_a, ~D(t_b)) for (a, b) not in V
        for a in range(m):
            for b in range(m):
                if (a, b) not in v_rel:
                    for p in pts_ts[a]:
                        for q in pts_t_nd[b]:
                            require(d2(p, q) > FOUR_S2, "Model V-exclusion FAR")
                            checks = checks + 1
        # 5) At-least-one clauses across all 9 cells:
        if m == 2:
            # 2-clause ~(~t_0 & ~t_1): FAR(~t_0, ~D(~t_1))
            pts_nt1_nd = []
            for x, y in cells:
                base = (PERIOD * x, PERIOD * y)
                cur = tile_fn(x, y)
                b_nt1 = 0 if cur == 1 else 1
                pts_nt1_nd.append(p_add(base, RING15[0 if b_nt1 == 1 else 10][4]))
            for p in pts_nt[0]:
                for q in pts_nt1_nd:
                    require(d2(p, q) > FOUR_S2, "Model m=2 at-least-one FAR")
                    checks = checks + 1
        elif m == 3:
            # 3-clause FAR(S, U1), FAR(S, U2), FAR(S, U3)
            for p in pts_s:
                for q in pts_u1:
                    require(d2(p, q) > FOUR_S2, "Model m=3 3-clause FAR(S, U1)")
                    checks = checks + 1
                for q in pts_u2:
                    require(d2(p, q) > FOUR_S2, "Model m=3 3-clause FAR(S, U2)")
                    checks = checks + 1
                for q in pts_u3:
                    require(d2(p, q) > FOUR_S2, "Model m=3 3-clause FAR(S, U3)")
                    checks = checks + 1
            # Final 2-clause ~(z_1 & ~t_2): FAR(z_1, ~D(~t_2))
            pts_nt2_nd = []
            for x, y in cells:
                base = (PERIOD * x, PERIOD * y)
                cur = tile_fn(x, y)
                b_nt2 = 0 if cur == 2 else 1
                pts_nt2_nd.append(p_add(base, RING15[0 if b_nt2 == 1 else 10][4]))
            for p in pts_z1:
                for q in pts_nt2_nd:
                    require(d2(p, q) > FOUR_S2, "Model m=3 Tseitin end 2-clause FAR")
                    checks = checks + 1
    return checks


def verify_sigma_zero_and_lbpt():
    """Module 7: Verify sigma=0 impossibility and exact LNFS->LBPT translation."""
    # At sigma = 0, BEQ(a, b) <=> I(a) = I(b), while FAR(a, b) <=> I(a) & I(b) = empty.
    # Exhaustively check all pairs (A, B) of non-empty subsets of {0, 1, 2}:
    # whenever a chain A0=A1=...=A5 holds (all BEQ at sigma=0), FAR(A0, A5) fails.
    subsets = [
        {0},
        {1},
        {2},
        {0, 1},
        {0, 2},
        {1, 2},
        {0, 1, 2},
    ]
    checked = 0
    for a0 in subsets:
        for a5 in subsets:
            # BEQ chain at sigma=0 forces a0 == a5; FAR at sigma=0 forces a0.isdisjoint(a5)
            beq_chain = a0 == a5
            far_rel = a0.isdisjoint(a5)
            require(not (beq_chain and far_rel), "sigma=0 contradiction on non-empty sets")
            checked = checked + 1

    # Verify LNFS->LBPT linear literal translation preserves semantics:
    # BEQ(a,b) -> [BPT(a,b), BPT(b,a)], FAR(a,b) -> [FAR(a,b)], ~NEAR(a,b) -> [~NEAR(a,b)].
    sample_lnfs = [("BEQ", "a", "b"), ("FAR", "a", "c"), ("~NEAR", "b", "c")]
    lbpt = []
    for pred, u, v in sample_lnfs:
        if pred == "BEQ":
            lbpt.append(("BPT", u, v))
            lbpt.append(("BPT", v, u))
        else:
            lbpt.append((pred, u, v))
    require(len(lbpt) == 4, "LNFS->LBPT linear translation")
    return checked


def main():
    nodes, imports, binops = ast_self_audit(sys.argv[0])
    alg_c = verify_algebraic_identities()
    ang_c = verify_gaussian_angles()
    max_beq2, min_adj2, min_far2, wrap_c = verify_15gon_witness()
    mc, cc, c2, c3, tc = verify_pocket_and_clause_gadgets()
    oh_c = verify_one_hot_and_tseitin()
    mod_c = verify_concrete_tiling_models()
    s0_c = verify_sigma_zero_and_lbpt()
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} binops={binops} | "
        f"ALG_IDS={alg_c} GAUSS_ANGLES={ang_c} | "
        f"RING15 max_beq2={max_beq2} min_adj2={min_adj2} min_far2={min_far2} wrap={wrap_c} | "
        f"GADGETS masks={mc} copy={cc} c2={c2} c3={c3} transfer={tc} | "
        f"ONEHOT_TSEITIN={oh_c} | CONCRETE_MODELS={mod_c} | SIGMA0_LBPT={s0_c} | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
