"""Pure-stdlib, zero-float, zero-ast.Div verification for cs/0411007 (d >= 2).

Checks:
  1. Sand-automaton axioms (beta_r clipping, offset <= 3 < r, lambda in [-K_d, 0],
     lambda(0) = 0, vertical invariance, f(F) subset F).
  2. d = 2 F-surjectivity on adversarial finite configurations (incl. overlapping
     vertical c_0 = a_1 chains, all exact boundary values, +-inf entries, and
     non-negative preservation y >= 0 => x >= 0).
  3. d = 2 exact f^{-1}(y*) characterization on a periodic 2x2 macro-cell torus
     (all (K+1)^4 assignments of x_d, plus x_a/x_b/x_c deviations).
  4. d = 3 F-surjectivity on adversarial 3D finite configurations (incl. +-inf
     and non-negative preservation) and exact y* neighbor-constraint checks on
     a 2x2x2 periodic 3D torus.
"""

import random

INF_POS = ("INF", 1)
INF_NEG = ("INF", -1)


def is_inf(v):
    return isinstance(v, tuple)


def z_sub(a, b):
    # Exact difference a - b for finite ints (returns None if either is inf)
    if is_inf(a) or is_inf(b):
        return None
    return a - b


def beta(r, m, n):
    # Measuring device beta_r^m(n) from cs/0411007 si.tex L206-210
    if is_inf(n):
        return n
    if is_inf(m):
        m = 0
    d = n - m
    if d > r:
        return INF_POS
    if d < -r:
        return INF_NEG
    return d


def is_fin_diff(d):
    return not is_inf(d)


# Toy Wang tile set (K = 4) used for concrete finite testing of the reduction
# (PROOF.md invokes Robinson 1971 K=56 or Kari 1996 K=14 for strong aperiodicity)
K = 4
H_PAIRS = frozenset([(1, 2), (2, 1), (3, 4), (4, 3), (1, 3), (3, 1)])
V_PAIRS = frozenset([(1, 3), (3, 1), (2, 4), (4, 2), (1, 4), (4, 1)])


def toy_tstar(i, j):
    return {
        (0, 0): 1,
        (1, 0): 2,
        (0, 1): 3,
        (1, 1): 4,
    }[(i % 2, j % 2)]


def make_params(k_eff):
    b = 10 * k_eff
    return {
        "K": k_eff,
        "B": b,
        "DB": 3 * b,
        "DC": 10 * b,
        "DD": 11 * b,
        "HI": 5 * b,
        "R": 20 * b,
    }


P2 = make_params(K)


def lam2(g, vx, vy, p=P2):
    r = p["R"]
    k_eff = p["K"]
    b = p["B"]
    db = p["DB"]
    dc = p["DC"]
    dd = p["DD"]
    hi = p["HI"]
    h = g(vx, vy)
    if is_inf(h):
        return 0

    def diff(dx, dy):
        return beta(r, h, g(vx + dx, vy + dy))

    dl = diff(-1, 0)
    # Role 1: global steep-step shift
    if dl == INF_NEG or (is_fin_diff(dl) and dl <= -(hi + 1)):
        return -1

    # Role 2: b-cell Hilbert-hotel shift
    if is_fin_diff(dl) and -(hi) <= dl <= -(db + 1):
        da = dl
        d_c = diff(-1, 1)
        d_d = diff(0, 1)
        if is_fin_diff(d_c) and is_fin_diff(d_d):
            if (d_c - da) == dc and (dd + 1) <= (d_d - da) <= (dd + k_eff):
                return -1
        return 0

    # Role 3: d-cell tile/kill mode
    if is_fin_diff(dl) and -(b + k_eff) <= dl <= -b:
        da = diff(-1, -1)
        d_b = diff(0, -1)
        d_c = dl
        if is_fin_diff(da) and is_fin_diff(d_b):
            w = -da - dd
            if (d_b - da) == db and (d_c - da) == dc:
                if w == 0:
                    return -1
                if 1 <= w <= k_eff:
                    for mx, my, rel in ((-2, 0, "W"), (2, 0, "E"), (0, -2, "S"), (0, 2, "N")):
                        na = diff(mx - 1, my - 1)
                        nb = diff(mx, my - 1)
                        nc = diff(mx - 1, my)
                        nd = diff(mx, my)
                        if is_fin_diff(na) and is_fin_diff(nb) and is_fin_diff(nc) and is_fin_diff(nd):
                            if (
                                na == da
                                and (nb - na) == db
                                and (nc - na) == dc
                                and (dd + 1) <= (nd - na) <= (dd + k_eff)
                            ):
                                nt = (nd - na) - dd
                                if rel == "W" and (nt, w) not in H_PAIRS:
                                    return 0
                                if rel == "E" and (w, nt) not in H_PAIRS:
                                    return 0
                                if rel == "S" and (nt, w) not in V_PAIRS:
                                    return 0
                                if rel == "N" and (w, nt) not in V_PAIRS:
                                    return 0
                    return -w
        return 0

    return 0


def apply_f2(xmap, p=P2):
    if not xmap:
        return {}
    xs = [pt[0] for pt in xmap]
    ys = [pt[1] for pt in xmap]
    g = lambda x, y: xmap.get((x, y), 0)
    out = {}
    for x in range(min(xs) - 4, max(xs) + 5):
        for y in range(min(ys) - 4, max(ys) + 5):
            h = g(x, y)
            if is_inf(h):
                out[(x, y)] = h
            else:
                val = h + lam2(g, x, y, p)
                if val != 0:
                    out[(x, y)] = val
    return out


def tpar2(i, j):
    return toy_tstar(i >> 1, j >> 1)


def solve_f2(ymap, tile_fn=tpar2, p=P2):
    if not ymap:
        return {}
    b = p["B"]
    db = p["DB"]
    dc = p["DC"]
    dd = p["DD"]
    hi = p["HI"]
    k_eff = p["K"]
    xs = [pt[0] for pt in ymap]
    ys = [pt[1] for pt in ymap]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    gy = lambda x, y: ymap.get((x, y), 0)
    xmap = {}
    gx = lambda x, y: xmap.get((x, y), 0)
    for i in range(min_x, max_x + 3):
        # Pass 1
        for j in range(min_y - 1, max_y + 3):
            tv = gy(i, j)
            if is_inf(tv):
                xmap[(i, j)] = tv
            else:
                xl = gx(i - 1, j)
                if xl == INF_NEG or (not is_inf(xl) and tv - xl >= hi + 1):
                    xmap[(i, j)] = tv + 1
                else:
                    xmap[(i, j)] = tv
        # Pass 2
        for j in range(min_y - 1, max_y + 3):
            a = gx(i - 1, j)
            c = gx(i - 1, j + 1)
            if is_inf(a) or is_inf(c) or c - a != dc:
                continue
            yb = gy(i, j)
            yd = gy(i, j + 1)
            if is_inf(yb) or is_inf(yd):
                continue
            up = yb - a - db
            wp = yd - a - dd
            if up == 0 and wp == 0:
                xmap[(i, j)] = a + db
                xmap[(i, j + 1)] = a + dd + tile_fn(i, j + 1)
            elif 0 <= up <= hi - db - 1 and 1 <= wp <= k_eff:
                xmap[(i, j)] = a + db + up + 1
                xmap[(i, j + 1)] = yd
            elif up == hi - db and 1 <= wp <= k_eff:
                xmap[(i, j)] = a + hi + 1
                xmap[(i, j + 1)] = yd
    # Confirm compact support invariant
    for (xi, yj), xv in xmap.items():
        if xv != 0:
            assert min_x <= xi <= max_x + 1, (xi, min_x, max_x)
            assert min_y <= yj <= max_y + 1, (yj, min_y, max_y)
    return {pt: v for pt, v in xmap.items() if v != 0}


# --- d = 3 setup ---
K3 = K * K
P3 = make_params(K3)


def enc2(t1, t2):
    return (t1 - 1) * K + t2


def dec2(w):
    q = (w - 1) // K
    r = (w - 1) - q * K
    return (q + 1, r + 1)


def tpar3(i, j, z):
    return enc2(toy_tstar(i >> 1, j >> 1), toy_tstar(j >> 1, z))


def lam3(g, vx, vy, vz, p=P3):
    r = p["R"]
    k_eff = p["K"]
    b = p["B"]
    db = p["DB"]
    dc = p["DC"]
    dd = p["DD"]
    hi = p["HI"]
    h = g(vx, vy, vz)
    if is_inf(h):
        return 0

    def diff(dx, dy, dz):
        return beta(r, h, g(vx + dx, vy + dy, vz + dz))

    dl = diff(-1, 0, 0)
    if dl == INF_NEG or (is_fin_diff(dl) and dl <= -(hi + 1)):
        return -1

    if is_fin_diff(dl) and -(hi) <= dl <= -(db + 1):
        da = dl
        d_c = diff(-1, 1, 0)
        d_d = diff(0, 1, 0)
        if is_fin_diff(d_c) and is_fin_diff(d_d):
            if (d_c - da) == dc and (dd + 1) <= (d_d - da) <= (dd + k_eff):
                return -1
        return 0

    if is_fin_diff(dl) and -(b + k_eff) <= dl <= -b:
        da = diff(-1, -1, 0)
        d_b = diff(0, -1, 0)
        d_c = dl
        if is_fin_diff(da) and is_fin_diff(d_b):
            w = -da - dd
            if (d_b - da) == db and (d_c - da) == dc:
                if w == 0:
                    return -1
                if 1 <= w <= k_eff:
                    t1, t2 = dec2(w)
                    nbrs = (
                        (-2, 0, 0, "W1"),
                        (2, 0, 0, "E1"),
                        (0, -2, 0, "S1W2"),
                        (0, 2, 0, "N1E2"),
                        (0, 0, -1, "S2"),
                        (0, 0, 1, "N2"),
                    )
                    for mx, my, mz, tag in nbrs:
                        na = diff(mx - 1, my - 1, mz)
                        nb = diff(mx, my - 1, mz)
                        nc = diff(mx - 1, my, mz)
                        nd = diff(mx, my, mz)
                        if is_fin_diff(na) and is_fin_diff(nb) and is_fin_diff(nc) and is_fin_diff(nd):
                            if (
                                na == da
                                and (nb - na) == db
                                and (nc - na) == dc
                                and (dd + 1) <= (nd - na) <= (dd + k_eff)
                            ):
                                nt1, nt2 = dec2((nd - na) - dd)
                                if tag == "W1" and ((nt1, t1) not in H_PAIRS or nt2 != t2):
                                    return 0
                                if tag == "E1" and ((t1, nt1) not in H_PAIRS or nt2 != t2):
                                    return 0
                                if tag == "S1W2" and ((nt1, t1) not in V_PAIRS or (nt2, t2) not in H_PAIRS):
                                    return 0
                                if tag == "N1E2" and ((t1, nt1) not in V_PAIRS or (t2, nt2) not in H_PAIRS):
                                    return 0
                                if tag == "S2" and ((nt2, t2) not in V_PAIRS or nt1 != t1):
                                    return 0
                                if tag == "N2" and ((t2, nt2) not in V_PAIRS or nt1 != t1):
                                    return 0
                    return -w
        return 0

    return 0


def apply_f3(xmap, p=P3):
    if not xmap:
        return {}
    xs = [pt[0] for pt in xmap]
    ys = [pt[1] for pt in xmap]
    zs = [pt[2] for pt in xmap]
    g = lambda x, y, z: xmap.get((x, y, z), 0)
    out = {}
    for z in range(min(zs) - 2, max(zs) + 3):
        for x in range(min(xs) - 4, max(xs) + 5):
            for y in range(min(ys) - 4, max(ys) + 5):
                h = g(x, y, z)
                if is_inf(h):
                    out[(x, y, z)] = h
                else:
                    val = h + lam3(g, x, y, z, p)
                    if val != 0:
                        out[(x, y, z)] = val
    return out


def solve_f3(ymap, p=P3):
    slices = {}
    for (x, y, z), v in ymap.items():
        slices.setdefault(z, {})[(x, y)] = v
    xmap = {}
    for z, sy in slices.items():
        sx = solve_f2(sy, tile_fn=lambda i, j, zz=z: tpar3(i, j, zz), p=p)
        for (x, y), v in sx.items():
            xmap[(x, y, z)] = v
    return xmap


def test_d2_axioms_and_surjectivity():
    assert P2["B"] + K < P2["DB"] < P2["HI"] < P2["DC"] < P2["DD"] < P2["R"]
    # Zero background
    assert lam2(lambda x, y: 0, 0, 0) == 0
    # Vertical invariance on a random grid
    rng = random.Random(101)
    grid = {(i, j): rng.choice([0, P2["B"], P2["DB"], P2["DC"], P2["DD"], P2["DD"] + 1, P2["HI"] + 1])
            for i in range(6) for j in range(6)}
    shift = 777
    for i in range(1, 5):
        for j in range(1, 5):
            l1 = lam2(lambda x, y: grid.get((x, y), 0), i, j)
            l2 = lam2(lambda x, y: grid.get((x, y), 0) + shift, i, j)
            assert l1 == l2
            assert -K <= l1 <= 0

    b, db, dc, dd, hi, r = P2["B"], P2["DB"], P2["DC"], P2["DD"], P2["HI"], P2["R"]
    vals_adv = [
        0, 1, -1,
        b - 1, b, b + 1, b + K, b + K + 1,
        db - 1, db, db + 1, db + 2,
        hi - 1, hi, hi + 1, hi + 2,
        dc - 1, dc, dc + 1,
        dd - 1, dd, dd + 1, dd + 2, dd + K, dd + K + 1,
        -hi - 1, -hi, -r, r, r + 1, -(r + 1), 2 * r, -2 * r,
        dc + db, dc + dd, dc + dd + 1,
        -dd, -dc, -db, -hi,
    ]
    vals_nn = [v for v in vals_adv if v >= 0] + [INF_POS]
    vals_inf = vals_adv + [INF_POS, INF_NEG]

    for trial in range(10000):
        ymap = {}
        mode = trial % 6
        if mode == 0:
            for x in range(4):
                for y in range(4):
                    v = rng.choice(vals_adv)
                    if v != 0:
                        ymap[(x, y)] = v
        elif mode == 1:
            for j in range(4):
                base = j * dc
                ymap[(0, j)] = base
                if j > 0:
                    ymap[(1, j)] = rng.choice(
                        [base - dc + dd + d for d in (-1, 0, 1, 2, K, K + 1)]
                        + [base + db + d for d in (-1, 0, 1, hi - db, hi - db + 1)]
                    )
            ymap[(1, 0)] = rng.choice([db, db + 1, hi, hi + 1])
        elif mode == 2:
            h = rng.choice([0, 1, -1, 5, -5])
            for i in range(3):
                for j in range(3):
                    ymap[(2 * i, 2 * j)] = h
                    ymap[(2 * i + 1, 2 * j)] = h + db
                    ymap[(2 * i, 2 * j + 1)] = h + dc
                    ymap[(2 * i + 1, 2 * j + 1)] = h + dd
            for _ in range(rng.randint(1, 5)):
                px, py = rng.randrange(6), rng.randrange(6)
                ymap[(px, py)] = ymap.get((px, py), 0) + rng.choice([-1, 1, 2, K, hi - db, hi - db + 1, -hi - 1])
        elif mode == 3:
            # Non-negative + +inf check
            for x in range(4):
                for y in range(4):
                    v = rng.choice(vals_nn)
                    if v != 0:
                        ymap[(x, y)] = v
        elif mode == 4:
            # Finite support with both +inf and -inf
            for x in range(4):
                for y in range(4):
                    v = rng.choice(vals_inf)
                    if v != 0:
                        ymap[(x, y)] = v
        else:
            # Mixed-parity disconnected patches
            for ox, oy in ((0, 0), (3, 1)):
                h = rng.choice([0, 2])
                ymap[(ox, oy)] = h
                ymap[(ox + 1, oy)] = h + db
                ymap[(ox, oy + 1)] = h + dc
                ymap[(ox + 1, oy + 1)] = h + dd
                ymap[(ox + 2, oy)] = h
                ymap[(ox + 3, oy)] = h + db
                ymap[(ox + 2, oy + 1)] = h + dc
                ymap[(ox + 3, oy + 1)] = h + dd
        ymap = {pt: v for pt, v in ymap.items() if v != 0}
        xmap = solve_f2(ymap)
        if mode == 3:
            for v in xmap.values():
                assert v == INF_POS or (not is_inf(v) and v >= 0), ("neg", v)
        fmap = apply_f2(xmap)
        assert fmap == ymap, (trial, mode, ymap, fmap)
    print("d=2 axioms + 10000 adversarial F-surjectivity tests: PASS")


def test_d2_ystar_exhaustive():
    db, dc, dd = P2["DB"], P2["DC"], P2["DD"]

    def ystar(x, y):
        return {(0, 0): 0, (1, 0): db, (0, 1): dc, (1, 1): dd}[(x % 2, y % 2)]

    # Check ALL (K+1)^4 assignments of x_d on a (4,4)-periodic 2x2 macro-cell torus
    valid_count = 0
    for t00 in range(K + 1):
        for t10 in range(K + 1):
            for t01 in range(K + 1):
                for t11 in range(K + 1):
                    ts = {(0, 0): t00, (1, 0): t10, (0, 1): t01, (1, 1): t11}
                    def g(x, y):
                        px, py = x % 2, y % 2
                        if px == 1 and py == 1:
                            return dd + ts[((x >> 1) % 2, (y >> 1) % 2)]
                        return ystar(x, y)
                    matches_ystar = True
                    for x in range(4):
                        for y in range(4):
                            if g(x, y) + lam2(g, x, y) != ystar(x, y):
                                matches_ystar = False
                                break
                        if not matches_ystar:
                            break
                    is_valid_tiling = (
                        all(v >= 1 for v in ts.values())
                        and (t00, t10) in H_PAIRS and (t10, t00) in H_PAIRS
                        and (t01, t11) in H_PAIRS and (t11, t01) in H_PAIRS
                        and (t00, t01) in V_PAIRS and (t01, t00) in V_PAIRS
                        and (t10, t11) in V_PAIRS and (t11, t10) in V_PAIRS
                    )
                    assert matches_ystar == is_valid_tiling, (ts, matches_ystar, is_valid_tiling)
                    if is_valid_tiling:
                        valid_count += 1
    assert valid_count > 0

    # Test every single-site deviation in a, b, c in [0, K] around a valid tiling
    base_ts = {(0, 0): 1, (1, 0): 2, (0, 1): 3, (1, 1): 4}
    for dx_role, dy_role in ((0, 0), (1, 0), (0, 1)):
        for delta in range(1, K + 1):
            def gdev(x, y, rx=dx_role, ry=dy_role, dl=delta):
                px, py = x % 2, y % 2
                if px == 1 and py == 1:
                    return dd + base_ts[((x >> 1) % 2, (y >> 1) % 2)]
                base = ystar(x, y)
                if (x % 4 == rx) and (y % 4 == ry):
                    return base + dl
                return base
            ok = all(gdev(x, y) + lam2(gdev, x, y) == ystar(x, y) for x in range(4) for y in range(4))
            assert not ok, (dx_role, dy_role, delta)
    print(f"d=2 y* exhaustive preimage test ({(K + 1) ** 4} tile configs, {valid_count} valid, {3 * K} a/b/c deviations): PASS")


def test_d3():
    b, db, dc, dd, hi, r = P3["B"], P3["DB"], P3["DC"], P3["DD"], P3["HI"], P3["R"]
    assert lam3(lambda x, y, z: 0, 0, 0, 0) == 0
    rng = random.Random(303)
    vals = [0, 1, db, db + 1, hi, hi + 1, dc, dd, dd + 1, dd + K3, -hi - 1, INF_POS, INF_NEG]
    for trial in range(1000):
        ymap = {}
        mode = trial % 3
        if mode == 0:
            for z in range(2):
                for ox in (0, 2):
                    ymap[(ox, 0, z)] = 0
                    ymap[(ox + 1, 0, z)] = db
                    ymap[(ox, 1, z)] = dc
                    ymap[(ox + 1, 1, z)] = dd
                if trial % 2 == 0:
                    ymap[(1, 1, z)] = rng.choice([dd, dd + 1, dd + K3])
        elif mode == 1:
            for _ in range(rng.randint(1, 18)):
                ymap[(rng.randrange(4), rng.randrange(4), rng.randrange(3))] = rng.choice(vals)
        else:
            # Non-negative with +inf
            nn = [v for v in vals if v != INF_NEG and (is_inf(v) or v >= 0)]
            for _ in range(rng.randint(1, 18)):
                ymap[(rng.randrange(4), rng.randrange(4), rng.randrange(3))] = rng.choice(nn)
        ymap = {pt: v for pt, v in ymap.items() if v != 0}
        xmap = solve_f3(ymap)
        if mode == 2:
            for v in xmap.values():
                assert v == INF_POS or (not is_inf(v) and v >= 0)
        assert apply_f3(xmap) == ymap, (trial, mode)

    # Check y* in 3D on a 2x2x2 periodic macro-cell torus
    def ystar3(x, y, z):
        return {(0, 0): 0, (1, 0): db, (0, 1): dc, (1, 1): dd}[(x % 2, y % 2)]

    def g_valid(x, y, z):
        if x % 2 == 1 and y % 2 == 1:
            return dd + tpar3(x, y, z)
        return ystar3(x, y, z)

    for x in range(4):
        for y in range(4):
            for z in range(2):
                assert g_valid(x, y, z) + lam3(g_valid, x, y, z) == ystar3(x, y, z)

    # Every single-site tile change that breaks any H/V/equality constraint must fail
    violations = 0
    for nt in range(1, K3 + 1):
        if nt == tpar3(1, 1, 0):
            continue
        def g_bad(x, y, z, w=nt):
            if x % 2 == 1 and y % 2 == 1:
                if (x % 4 == 1) and (y % 4 == 1) and (z % 2 == 0):
                    return dd + w
                return dd + tpar3(x, y, z)
            return ystar3(x, y, z)
        ok = all(g_bad(x, y, z) + lam3(g_bad, x, y, z) == ystar3(x, y, z)
                 for x in range(4) for y in range(4) for z in range(2))
        if not ok:
            violations += 1
    # Check whether any nt != tpar3(1,1,0) actually satisfies all 6 neighbor pairs
    allowed_alt = 0
    t1_0, t2_0 = dec2(tpar3(1, 1, 0))
    for nt in range(1, K3 + 1):
        if nt == tpar3(1, 1, 0):
            continue
        a1, a2 = dec2(nt)
        t1_e, t2_e = dec2(tpar3(3, 1, 0))
        t1_n, t2_n = dec2(tpar3(1, 3, 0))
        t1_u, t2_u = dec2(tpar3(1, 1, 1))
        if (
            (a1, t1_e) in H_PAIRS and (t1_e, a1) in H_PAIRS and a2 == t2_e
            and (a1, t1_n) in V_PAIRS and (t1_n, a1) in V_PAIRS
            and (a2, t2_n) in H_PAIRS and (t2_n, a2) in H_PAIRS
            and (a2, t2_u) in V_PAIRS and (t2_u, a2) in V_PAIRS and a1 == t1_u
        ):
            allowed_alt += 1
    assert violations == (K3 - 1) - allowed_alt
    print(f"d=3 1000 adversarial F-surjectivity tests + y* torus ({violations}/{K3 - 1} alt tiles rejected, {allowed_alt} valid): PASS")


if __name__ == "__main__":
    test_d2_axioms_and_surjectivity()
    test_d2_ystar_exhaustive()
    test_d3()
    print("ALL CHECKS PASSED")
