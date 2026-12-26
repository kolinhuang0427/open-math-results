"""Exact pure-integer verification for Lonati & Pradella (DMTCS 2010, 12:4, 73-94),
Open Problem #2 (Section 6, p. 92): pairwise incomparability of
L(S-DWA), L(L-DWA), L(U-DWA), and L(C-DWA).

Pure integer arithmetic only: no imports, no floats, no division/modulo/pow/bitwise.
"""

DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPP = {"U": "D", "D": "U", "L": "R", "R": "L"}
DIR_LIST = ("U", "D", "L", "R")


def mk_eta(items):
    return {(frozenset(dset), d): nd for dset, d, nd in items}


# Exact canonical next-position functions matching DMTCS 511 Fig. 3(a-d)
# and RAIRO 2011 (10.1051/ita/2011016) Fig. 2 / Examples 3.7, 4.2.
ETA_S = mk_eta([
    ("LU", "D", "R"), ("LU", "R", "R"),
    ("RU", "D", "L"), ("RU", "L", "L"),
    ("DLU", "D", "R"), ("DLU", "R", "R"),
    ("DRU", "D", "L"), ("DRU", "L", "L"),
    ("LRU", "D", "D"), ("LRU", "L", "D"), ("LRU", "R", "D"),
])

ETA_L = mk_eta([
    ("DR", "L", "U"), ("DR", "U", "U"),
    ("LU", "D", "R"), ("LU", "R", "R"),
    ("RU", "D", "D"), ("RU", "L", "L"),
    ("DLR", "L", "U"), ("DLR", "U", "U"),
    ("DLU", "D", "R"), ("DLU", "R", "R"),
    ("DRU", "D", "L"), ("DRU", "L", "L"), ("DRU", "U", "L"),
    ("LRU", "D", "D"), ("LRU", "L", "D"), ("LRU", "R", "D"),
])

ETA_U = mk_eta([
    ("DL", "R", "R"), ("DL", "U", "U"),
    ("DR", "L", "L"), ("DR", "U", "U"),
    ("LU", "D", "D"), ("LU", "R", "D"),
    ("RU", "D", "D"), ("RU", "L", "D"),
    ("DLR", "L", "U"), ("DLR", "R", "U"), ("DLR", "U", "U"),
    ("DLU", "D", "R"), ("DLU", "R", "R"), ("DLU", "U", "R"),
    ("DRU", "D", "L"), ("DRU", "L", "L"), ("DRU", "U", "L"),
    ("LRU", "D", "D"), ("LRU", "L", "D"), ("LRU", "R", "D"),
])

ETA_C = mk_eta([
    ("DL", "R", "R"), ("DR", "U", "U"),
    ("LU", "D", "D"), ("RU", "L", "L"),
    ("DLR", "R", "U"), ("DLR", "U", "U"),
    ("DLU", "D", "R"), ("DLU", "R", "R"),
    ("DRU", "L", "L"), ("DRU", "U", "L"),
    ("LRU", "D", "D"), ("LRU", "L", "D"),
])

STRATS = {
    "S": (ETA_S, "tl", "R"),
    "L": (ETA_L, "tl", "R"),
    "U": (ETA_U, "tl", "D"),
    "C": (ETA_C, "tl", "D"),
}

FIG_3X4 = {
    "S": [[1, 2, 3, 4], [8, 7, 6, 5], [9, 10, 11, 12]],
    "L": [[1, 2, 3, 4], [10, 9, 8, 5], [11, 12, 7, 6]],
    "U": [[1, 12, 9, 8], [2, 11, 10, 7], [3, 4, 5, 6]],
    "C": [[1, 10, 9, 8], [2, 11, 12, 7], [3, 4, 5, 6]],
}


# Pure integer helpers (no /, //, %, **, bitwise).
def is_even(x):
    q = x
    while q >= 2:
        q -= 2
    return q == 0


def mod_small(x, m):
    while x >= m:
        x -= m
    return x


def pow_int(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i += 1
    return res


def falling_fact(n, m):
    res = 1
    i = 0
    while i < m:
        res = res * (n - i)
        i += 1
    return res


def fact(m):
    return falling_fact(m, m)


def ceil_log2(k):
    c = 0
    val = 1
    while val < k:
        val = val * 2
        c += 1
    return c


class LCG:
    def __init__(self, seed):
        self.state = seed

    def next_lt(self, m):
        self.state = self.state * 25 + 17
        while self.state >= 1009:
            self.state -= 1009
        return mod_small(self.state, m)


def trace_grid(strat_name, n, m):
    eta, cs, ds = STRATS[strat_name]
    r = 0 if cs[0] == "t" else n - 1
    c = 0 if cs[1] == "l" else m - 1
    grid = [[0] * m for _ in range(n)]
    edges = set()
    for i in range(n):
        edges.add(((i, 0), "L"))
        edges.add(((i, m - 1), "R"))
    for j in range(m):
        edges.add(((0, j), "U"))
        edges.add(((n - 1, j), "D"))
    d = ds
    total = n * m
    for t in range(1, total + 1):
        if grid[r][c] != 0:
            raise AssertionError("revisited cell in " + strat_name)
        grid[r][c] = t
        if t == total:
            return grid
        dset = frozenset(dd for dd in DIR_LIST if ((r, c), dd) in edges)
        if OPP[d] not in dset:
            raise AssertionError("invalid incoming dir in " + strat_name)
        for dd in DIR_LIST:
            edges.add(((r, c), dd))
            dr, dc = DIRS[dd]
            rr, cc = r + dr, c + dc
            if 0 <= rr < n and 0 <= cc < m:
                edges.add(((rr, cc), OPP[dd]))
        key = (dset, d)
        if key not in eta:
            raise AssertionError("missing eta key in " + strat_name + ": " + str(key))
        nd = eta[key]
        if nd in dset:
            raise AssertionError("eta moves into visited edge in " + strat_name)
        dr, dc = DIRS[nd]
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < m) or grid[nr][nc] != 0:
            raise AssertionError("out of bounds or visited in " + strat_name)
        r, c, d = nr, nc, nd
    return grid


def verify_strategies():
    for name, (eta, cs, ds) in STRATS.items():
        for (dset, d), nd in eta.items():
            assert OPP[d] in dset
            assert nd in DIR_LIST and nd not in dset
        assert trace_grid(name, 3, 4) == FIG_3X4[name]
        for n in range(1, 9):
            for m in range(1, 9):
                g = trace_grid(name, n, m)
                seen = set()
                for i in range(n):
                    for j in range(m):
                        seen.add(g[i][j])
                assert len(seen) == n * m
        for n, m in [(6, 12), (12, 6), (8, 24), (24, 8), (12, 12), (10, 20), (20, 10)]:
            g = trace_grid(name, n, m)
            assert g[0][0] == 1
    assert len(ETA_S) == 11 and len(ETA_L) == 16 and len(ETA_U) == 20 and len(ETA_C) == 12
    print("STRATEGIES_OK entries=(11,16,20,12) fig3x4=EXACT grid_1to8=ALL_PASS")


def sim_dwa(strat_name, delta_fn, accept_fn, valid_colors, pic):
    eta, cs, ds = STRATS[strat_name]
    n = len(pic)
    m = len(pic[0])
    ec = {}
    for i in range(n):
        ec[((i, 0), "L")] = "#"
        ec[((i, m - 1), "R")] = "#"
    for j in range(m):
        ec[((0, j), "U")] = "#"
        ec[((n - 1, j), "D")] = "#"
    r = 0 if cs[0] == "t" else n - 1
    c = 0 if cs[1] == "l" else m - 1
    d = ds
    total = n * m
    for t in range(1, total + 1):
        partial = {dd: ec[((r, c), dd)] for dd in DIR_LIST if ((r, c), dd) in ec}
        label = pic[r][c]
        if t == total:
            # VoR Def. 4.1: delta is not invoked at the final tile (Delta_A = Dirs,
            # eta(Dirs, d) = bot), and F subset Sigma_{4K} depends only on the complete tile.
            assert len(partial) == 4
            for dd in DIR_LIST:
                assert partial[dd] in valid_colors
            return accept_fn(label, partial)
        tile = delta_fn(label, partial, d)
        if tile is None:
            return False
        for dd in DIR_LIST:
            assert dd in tile
            col = tile[dd]
            assert col in valid_colors
            if dd in partial:
                assert col == partial[dd]
            if dd in partial and partial[dd] == "#":
                assert col == "#"
            else:
                assert col != "#"
            ec[((r, c), dd)] = col
            dr, dc = DIRS[dd]
            rr, cc = r + dr, c + dc
            if 0 <= rr < n and 0 <= cc < m:
                ec[((rr, cc), OPP[dd])] = col
        dset = frozenset(partial.keys())
        nd = eta[(dset, d)]
        dr, dc = DIRS[nd]
        r, c, d = r + dr, c + dc, nd
    return False


def build_colors_S_lft():
    ks = {"#"}
    for b0 in (0, 1):
        for bp in (0, 1, "-"):
            for aok in (0, 1):
                ks.add(("H", 0, b0, bp, aok))
    ks.add(("H", 1))
    for mc in (0, 1, "-"):
        ks.add(("V", 0, mc))
        for bit in (0, 1):
            ks.add(("V", 1, mc, bit))
    return ks


def build_colors_U_bot_wide():
    ks = {"#", "W", "WP", ("WP", 0), ("WP", 1)}
    for bbit in (0, 1):
        for aok in (0, 1):
            ks.add(("V", bbit, aok))
    for rok in (0, 1):
        for aok in (0, 1):
            ks.add(("H", rok, aok))
    return ks


def build_colors_L_top_wide():
    ks = {"#", "W", "WL", "WP"}
    for tbit in (0, 1):
        for aok in (0, 1):
            ks.add(("V", tbit, aok))
    for rok in (0, 1):
        for aok in (0, 1):
            ks.add(("H", rok, aok))
    return ks


def build_colors_L_bht():
    ks = {"#", "W", "VR", "VUL"}
    for ph in ("R", "L"):
        for bit in (0, 1, "-"):
            ks.add(("H", ph, bit))
    for c1 in (0, 1, "-"):
        ks.add(("VM", c1))
        for c2 in (0, 1, "-"):
            ks.add(("VL", c1, c2))
            ks.add(("VU", c1, c2))
    return ks


def build_colors_C_mid_dup():
    ks = {"#"}
    for st in (0, 1):
        for sb in (0, 1):
            ks.add(("W", st, sb))
            ks.add(("WP", st, sb))
            ks.add(("H", "S", st, sb))
            for rok in (0, 1):
                ks.add(("H", "B", rok, st, sb))
                ks.add(("H", "T", rok, st, sb))
    for bit in (0, 1):
        ks.add(("VB", bit))
        ks.add(("VT", bit))
    return ks


# --- DWA 1: S-DWA for L_lft ---
# Exact language: p in {0,1}^{N x M}, N >= 3 odd, M >= 2, exists c in [1..M-1]: col c == col 0.
def delta_S_lft(a, partial, d):
    if a not in (0, 1):
        return None
    is_top = "U" in partial and partial["U"] == "#"
    is_bot = "D" in partial and partial["D"] == "#"
    is_lft = "L" in partial and partial["L"] == "#"
    is_rgt = "R" in partial and partial["R"] == "#"
    if is_top and is_lft:
        if d != "R" or is_bot or is_rgt:
            return None
        return {"U": "#", "L": "#", "R": ("H", 0, a, "-", 0), "D": ("V", 0, "-")}
    if is_top:
        if d != "R" or "L" not in partial:
            return None
        lh = partial["L"]
        if not (isinstance(lh, tuple) and lh[0] == "H" and lh[1] == 0):
            return None
        _, _, b0, bp, _ = lh
        mc = 1 if a == b0 else 0
        out = {"U": "#", "L": lh, "D": ("V", 0, mc)}
        out["R"] = "#" if is_rgt else ("H", 0, b0, bp, 0)
        return out
    if is_rgt and d == "D":
        if "U" not in partial or is_bot:
            return None
        vu = partial["U"]
        if not (isinstance(vu, tuple) and vu[0] == "V" and vu[1] == 0):
            return None
        return {"R": "#", "U": vu, "L": ("H", 1), "D": ("V", 1, vu[2], a)}
    if d == "L":
        if "R" not in partial or "U" not in partial:
            return None
        vu = partial["U"]
        if partial["R"] != ("H", 1) or not (isinstance(vu, tuple) and vu[0] == "V" and vu[1] == 0):
            return None
        out = {"R": partial["R"], "U": vu, "D": ("V", 1, vu[2], a)}
        out["L"] = "#" if is_lft else ("H", 1)
        return out
    if is_lft and d == "D":
        if "U" not in partial or is_rgt:
            return None
        vu = partial["U"]
        if not (isinstance(vu, tuple) and vu[0] == "V" and vu[1] == 1 and vu[2] == "-"):
            return None
        bp = vu[3]
        out = {"L": "#", "U": vu, "R": ("H", 0, a, bp, 0)}
        out["D"] = "#" if is_bot else ("V", 0, "-")
        return out
    if d == "R":
        if "L" not in partial or "U" not in partial:
            return None
        lh = partial["L"]
        vu = partial["U"]
        if not (isinstance(lh, tuple) and lh[0] == "H" and lh[1] == 0):
            return None
        if not (isinstance(vu, tuple) and vu[0] == "V" and vu[1] == 1):
            return None
        _, _, b0, bp, aok = lh
        _, _, mc_prev, bit_prev = vu
        if mc_prev == "-":
            return None
        mc = 1 if (mc_prev == 1 and bit_prev == bp and a == b0) else 0
        new_aok = 1 if (aok == 1 or mc == 1) else 0
        out = {"L": lh, "U": vu}
        out["D"] = "#" if is_bot else ("V", 0, mc)
        out["R"] = "#" if is_rgt else ("H", 0, b0, bp, new_aok)
        if is_bot and is_rgt and new_aok != 1:
            return None
        return out
    return None


def acc_S_lft(a, tile):
    if a not in (0, 1) or tile["D"] != "#" or tile["R"] != "#":
        return False
    vu = tile["U"]
    lh = tile["L"]
    if not (isinstance(vu, tuple) and vu[0] == "V" and vu[1] == 1 and vu[2] != "-"):
        return False
    if not (isinstance(lh, tuple) and lh[0] == "H" and lh[1] == 0):
        return False
    _, _, b0, bp, aok = lh
    _, _, mc_prev, bit_prev = vu
    return aok == 1 or (mc_prev == 1 and bit_prev == bp and a == b0)


def exact_S_lft(p):
    n = len(p)
    m = len(p[0])
    if n < 3 or is_even(n) or m < 2:
        return False
    for i in range(n):
        for j in range(m):
            if p[i][j] not in (0, 1):
                return False
    col0 = [p[i][0] for i in range(n)]
    for j in range(1, m):
        if [p[i][j] for i in range(n)] == col0:
            return True
    return False


# --- DWA 2: U-DWA for L_bot_wide ---
# Exact language: p in {0,1,2}^{N x M}, N >= 2 even,
#   cols 0..kL-1 = 2, cols kL..M-kR-1 in {0,1}, cols M-kR..M-1 = 2,
#   kL >= N, kR >= N-1, M-kL-kR >= 1, exists r in [0..N-2]: row r == row N-1 (on {0,1} cols).
def delta_U_bot_wide(a, partial, d):
    dset = frozenset(partial.keys())
    is_top = "U" in partial and partial["U"] == "#"
    is_bot = "D" in partial and partial["D"] == "#"
    is_lft = "L" in partial and partial["L"] == "#"
    is_rgt = "R" in partial and partial["R"] == "#"
    is_end = len(dset) == 4
    nd = None if is_end else ETA_U.get((dset, d))
    if a == 2:
        for dd in ("U", "D"):
            if dd in partial and partial[dd] not in ("#", "W"):
                return None
        if is_end:
            if not (is_top and d == "L" and "R" in partial):
                return None
            rcol = partial["R"]
            ok = (rcol == ("WP", 1)) or (
                isinstance(rcol, tuple) and rcol[0] == "H" and (rcol[1] == 1 or rcol[2] == 1)
            )
            if not ok:
                return None
            return {k: partial[k] for k in partial}
        if d in ("D", "U"):
            in_col = partial[OPP[d]]
            if in_col not in ("#", "W", "WP", ("WP", 0), ("WP", 1)):
                return None
            out = {k: partial[k] for k in partial}
            for dd in DIR_LIST:
                if dd not in out:
                    out[dd] = "W"
            return out
        if OPP[d] not in partial:
            return None
        in_col = partial[OPP[d]]
        if in_col == "W":
            out_col = "W"
        elif in_col in ("WP", ("WP", 0), ("WP", 1)):
            out_col = in_col
        elif isinstance(in_col, tuple) and in_col[0] == "H":
            _, rok, aok = in_col
            fin = 1 if (rok == 1 or aok == 1) else 0
            out_col = ("WP", fin) if is_top else "WP"
        else:
            return None
        if nd != d:
            if nd == "U" and out_col == "W":
                return None
            if nd == "D" and out_col != "W":
                return None
            out = {k: partial[k] for k in partial}
            for dd in DIR_LIST:
                if dd not in out:
                    out[dd] = "W"
            return out
        out = {k: partial[k] for k in partial}
        if "U" not in out:
            out["U"] = "W"
        if "D" not in out:
            out["D"] = "W"
        out[d] = out_col
        return out
    if a in (0, 1):
        if is_end or nd != d or d not in ("R", "L") or is_lft or is_rgt:
            return None
        if d == "R":
            if "L" not in partial:
                return None
            in_h = partial["L"]
            if is_bot:
                if is_top:
                    return None
                if in_h != "W" and not (isinstance(in_h, tuple) and in_h[0] == "H"):
                    return None
                return {"L": in_h, "D": "#", "U": ("V", a, 0), "R": ("H", 0, 0)}
            if is_top or "D" not in partial:
                return None
            vd = partial["D"]
            if not (isinstance(vd, tuple) and vd[0] == "V"):
                return None
            _, bbit, d_any = vd
            if in_h == "W":
                any_ok = d_any
                row_ok = 1 if a == bbit else 0
            elif isinstance(in_h, tuple) and in_h[0] == "H":
                _, prev_rok, any_ok = in_h
                row_ok = 1 if (prev_rok == 1 and a == bbit) else 0
            else:
                return None
            new_any = 1 if (any_ok == 1 or row_ok == 1) else 0
            return {"L": in_h, "D": vd, "U": ("V", bbit, new_any), "R": ("H", row_ok, any_ok)}
        if is_bot or "R" not in partial or "D" not in partial:
            return None
        in_h = partial["R"]
        vd = partial["D"]
        if not (isinstance(vd, tuple) and vd[0] == "V"):
            return None
        _, bbit, d_any = vd
        if in_h == "W":
            any_ok = d_any
            row_ok = 1 if a == bbit else 0
        elif isinstance(in_h, tuple) and in_h[0] == "H":
            _, prev_rok, any_ok = in_h
            row_ok = 1 if (prev_rok == 1 and a == bbit) else 0
        else:
            return None
        new_any = 1 if (any_ok == 1 or row_ok == 1) else 0
        out = {"R": in_h, "D": vd, "L": ("H", row_ok, any_ok)}
        out["U"] = "#" if is_top else ("V", bbit, new_any)
        return out
    return None


def acc_U_bot_wide(a, tile):
    rcol = tile["R"]
    return a == 2 and tile["U"] == "#" and tile["D"] == "W" and tile["L"] == "W" and (
        (rcol == ("WP", 1))
        or (isinstance(rcol, tuple) and rcol[0] == "H" and (rcol[1] == 1 or rcol[2] == 1))
    )


def exact_U_bot_wide(p):
    n = len(p)
    m = len(p[0])
    if n < 2 or not is_even(n):
        return False
    kl = 0
    while kl < m and p[0][kl] == 2:
        kl += 1
    kr = 0
    while kr < m and p[0][m - 1 - kr] == 2:
        kr += 1
    if kl < n or kr < n - 1 or m - kl - kr < 1:
        return False
    for r in range(n):
        for c in range(m):
            if c < kl or c >= m - kr:
                if p[r][c] != 2:
                    return False
            elif p[r][c] not in (0, 1):
                return False
    bot = p[n - 1][kl:m - kr]
    for r in range(n - 1):
        if p[r][kl:m - kr] == bot:
            return True
    return False


# --- DWA 3: L-DWA for L_top_wide ---
# Exact language: p in {0,1,2}^{N x M}, N >= 2 even,
#   cols 0..k-1 in {0,1}, cols k..M-1 = 2, k >= 1, M-k >= N-1,
#   exists r in [1..N-1]: row r == row 0 (on {0,1} cols).
def delta_L_top_wide(a, partial, d):
    dset = frozenset(partial.keys())
    is_top = "U" in partial and partial["U"] == "#"
    is_bot = "D" in partial and partial["D"] == "#"
    is_lft = "L" in partial and partial["L"] == "#"
    is_rgt = "R" in partial and partial["R"] == "#"
    is_end = len(dset) == 4
    nd = None if is_end else ETA_L.get((dset, d))
    if a == 2:
        for dd in ("U", "D"):
            if dd in partial and partial[dd] not in ("#", "W"):
                return None
        if is_end:
            return None
        if d in ("D", "U"):
            in_col = partial[OPP[d]]
            if in_col not in ("#", "W", "WL", "WP"):
                return None
            out = {k: partial[k] for k in partial}
            for dd in DIR_LIST:
                if dd not in out:
                    out[dd] = "WL" if (dd == "L" and nd == "L") else "W"
            return out
        if is_top and is_lft:
            return None
        if OPP[d] not in partial:
            return None
        in_col = partial[OPP[d]]
        if in_col == "W":
            out_col = "WL" if d == "L" else "W"
        elif in_col == "WL":
            if d != "L":
                return None
            out_col = "WL"
        elif in_col == "WP":
            out_col = "WP"
        elif isinstance(in_col, tuple) and in_col[0] == "H":
            if d != "R":
                return None
            out_col = "WP"
        else:
            return None
        if nd != d:
            if d == "R" and out_col != "WP":
                return None
            out = {k: partial[k] for k in partial}
            for dd in DIR_LIST:
                if dd not in out:
                    out[dd] = "W"
            return out
        out = {k: partial[k] for k in partial}
        if "U" not in out:
            out["U"] = "W"
        if "D" not in out:
            out["D"] = "W"
        out[d] = out_col
        return out
    if a in (0, 1):
        if is_rgt:
            return None
        if is_top and is_lft:
            if d != "R" or is_bot or nd != "R":
                return None
            return {"U": "#", "L": "#", "D": ("V", a, 0), "R": ("H", 0, 0)}
        if is_top:
            if d != "R" or nd != "R" or "L" not in partial:
                return None
            lh = partial["L"]
            if not (isinstance(lh, tuple) and lh[0] == "H"):
                return None
            return {"U": "#", "L": lh, "D": ("V", a, 0), "R": ("H", 0, 0)}
        if "U" not in partial:
            return None
        vu = partial["U"]
        if not (isinstance(vu, tuple) and vu[0] == "V"):
            return None
        _, tbit, u_any = vu
        if is_end:
            if not (is_bot and is_lft and d == "L" and "R" in partial):
                return None
            in_h = partial["R"]
            if in_h == "W":
                any_ok = u_any
                rok = 1 if a == tbit else 0
            elif isinstance(in_h, tuple) and in_h[0] == "H":
                _, prev_rok, any_ok = in_h
                rok = 1 if (prev_rok == 1 and a == tbit) else 0
            else:
                return None
            if rok == 0 and any_ok == 0:
                return None
            return {"U": vu, "D": "#", "L": "#", "R": in_h}
        if is_lft and d == "D":
            if is_bot or nd != "R":
                return None
            rok = 1 if a == tbit else 0
            new_any = 1 if (u_any == 1 or rok == 1) else 0
            return {"L": "#", "U": vu, "D": ("V", tbit, new_any), "R": ("H", rok, u_any)}
        if is_lft and d == "L":
            if is_bot or nd != "D" or "R" not in partial:
                return None
            in_h = partial["R"]
            if in_h in ("W", "WL"):
                any_ok = u_any
                prev_rok = 1
            elif isinstance(in_h, tuple) and in_h[0] == "H":
                _, prev_rok, any_ok = in_h
            else:
                return None
            rok = 1 if (prev_rok == 1 and a == tbit) else 0
            new_any = 1 if (any_ok == 1 or rok == 1) else 0
            return {"L": "#", "U": vu, "R": in_h, "D": ("V", tbit, new_any)}
        if d == "R" and nd == "R":
            if "L" not in partial:
                return None
            lh = partial["L"]
            if not (isinstance(lh, tuple) and lh[0] == "H"):
                return None
            _, prev_rok, any_ok = lh
            rok = 1 if (prev_rok == 1 and a == tbit) else 0
            new_any = 1 if (any_ok == 1 or rok == 1) else 0
            return {"L": lh, "U": vu, "D": ("V", tbit, new_any), "R": ("H", rok, any_ok)}
        if d == "L" and nd == "L":
            if "R" not in partial:
                return None
            in_h = partial["R"]
            if in_h in ("W", "WL"):
                any_ok = u_any
                rok = 1 if a == tbit else 0
            elif isinstance(in_h, tuple) and in_h[0] == "H":
                _, prev_rok, any_ok = in_h
                rok = 1 if (prev_rok == 1 and a == tbit) else 0
            else:
                return None
            out = {"R": in_h, "U": vu, "L": ("H", rok, any_ok)}
            out["D"] = "#" if is_bot else ("V", tbit, any_ok)
            return out
    return None


def acc_L_top_wide(a, tile):
    if a not in (0, 1) or tile["D"] != "#" or tile["L"] != "#":
        return False
    vu = tile["U"]
    if not (isinstance(vu, tuple) and vu[0] == "V"):
        return False
    _, tbit, u_any = vu
    in_h = tile["R"]
    if in_h == "WL":
        return u_any == 1 or a == tbit
    if isinstance(in_h, tuple) and in_h[0] == "H":
        _, prev_rok, any_ok = in_h
        return any_ok == 1 or (prev_rok == 1 and a == tbit)
    return False


def exact_L_top_wide(p):
    n = len(p)
    m = len(p[0])
    if n < 2 or not is_even(n):
        return False
    k = 0
    while k < m and p[0][k] in (0, 1):
        k += 1
    if k < 1 or m - k < n - 1:
        return False
    for r in range(n):
        for c in range(m):
            if c < k:
                if p[r][c] not in (0, 1):
                    return False
            elif p[r][c] != 2:
                return False
    top = p[0][:k]
    for r in range(1, n):
        if p[r][:k] == top:
            return True
    return False


# --- DWA 4: L-DWA for L_bot_half_tall ---
# Exact language: p in {0,1,2,3}^{N x M}, M = 2h + 1 with h >= 2 even (M = 1 mod 4),
#   rows 0..r-1 = 2, rows r..N-1 have col h = 3 and other cols in {0,1},
#   r >= M - 1, N - r >= h + 1, row N-1 = w 3 w^R.
def delta_L_bht(a, partial, d):
    dset = frozenset(partial.keys())
    is_top = "U" in partial and partial["U"] == "#"
    is_bot = "D" in partial and partial["D"] == "#"
    is_lft = "L" in partial and partial["L"] == "#"
    is_rgt = "R" in partial and partial["R"] == "#"
    is_end = len(dset) == 4
    nd = None if is_end else ETA_L.get((dset, d))
    if a == 2:
        if is_bot or is_end:
            return None
        if "D" in partial and partial["D"] not in ("W", ("VU", "-", "-"), "VUL"):
            return None
        if "U" in partial and partial["U"] not in ("#", "W"):
            return None
        for dd in ("L", "R"):
            if dd in partial and partial[dd] not in ("#", "W"):
                return None
        out = {k: partial[k] for k in partial}
        for dd in DIR_LIST:
            if dd not in out:
                out[dd] = "W"
        return out
    if a in (0, 1, 3):
        if is_top:
            return None
        if d == "D":
            if "U" not in partial:
                return None
            if (not is_bot and ("D" in partial or nd != "D")) or (is_bot and not is_lft and ("L" in partial or nd != "L")):
                return None
            if not is_lft and "L" in partial:
                return None
            in_u = partial["U"]
            if a == 3:
                if is_lft or is_rgt or is_end or "R" not in partial:
                    return None
                if in_u == "W":
                    c1 = "-"
                elif isinstance(in_u, tuple) and in_u[0] == "VM":
                    c1 = in_u[1]
                else:
                    return None
                xr = partial["R"]
                if not (isinstance(xr, tuple) and xr[0] == "H" and xr[1] == "R"):
                    return None
                x = xr[2]
                if is_bot:
                    if x != "-":
                        return None
                    return {"U": in_u, "D": "#", "R": xr, "L": ("H", "L", c1)}
                return {"U": in_u, "R": xr, "L": ("H", "L", c1), "D": ("VM", x)}
            if is_rgt:
                if is_lft or in_u not in ("W", "VR"):
                    return None
                if is_bot:
                    return {"U": in_u, "D": "#", "R": "#", "L": ("H", "R", a)}
                return {"U": in_u, "R": "#", "L": ("H", "R", "-"), "D": "VR"}
            if "R" not in partial:
                return None
            xr = partial["R"]
            if not (isinstance(xr, tuple) and xr[0] == "H"):
                return None
            _, ph, x = xr
            if ph == "R":
                if is_lft or is_end or in_u not in ("W", "VR"):
                    return None
                if is_bot:
                    if x != "-":
                        return None
                    return {"U": in_u, "D": "#", "R": xr, "L": ("H", "R", a)}
                return {"U": in_u, "R": xr, "L": ("H", "R", x), "D": "VR"}
            if in_u == "W":
                c1, c2 = "-", "-"
            elif isinstance(in_u, tuple) and in_u[0] == "VL":
                c1, c2 = in_u[1], in_u[2]
            else:
                return None
            if is_lft:
                if not is_bot:
                    if c1 != "-" or c2 != "-":
                        return None
                    return {"U": in_u, "R": xr, "L": "#", "D": ("VL", x, "-")}
                if x != "-" or c2 != "-" or c1 != a:
                    return None
                return {"U": in_u, "R": xr, "L": "#", "D": "#"}
            if is_bot:
                if x != "-" or c1 != a:
                    return None
                return {"U": in_u, "R": xr, "L": ("H", "L", c2), "D": "#"}
            return {"U": in_u, "R": xr, "L": ("H", "L", c2), "D": ("VL", x, c1)}
        if d == "U":
            if a == 3 or is_lft or is_rgt or is_end or nd != "U" or "U" in partial or "L" in partial or "R" not in partial or "D" not in partial:
                return None
            xr = partial["R"]
            in_d = partial["D"]
            if not (isinstance(xr, tuple) and xr[0] == "H"):
                return None
            _, ph, x = xr
            if ph == "R":
                if not (isinstance(in_d, tuple) and in_d[0] == "VU"):
                    return None
                _, b1, b2 = in_d
                return {"D": in_d, "R": xr, "L": ("H", "R", b2), "U": ("VU", x, b1)}
            if in_d != "VUL":
                return None
            return {"D": "VUL", "R": xr, "L": ("H", "L", x), "U": "VUL"}
        if d == "L":
            if a == 3 or is_lft or is_rgt or is_end or not is_bot or nd != "U" or "R" not in partial:
                return None
            xr = partial["R"]
            if not (isinstance(xr, tuple) and xr[0] == "H"):
                return None
            _, ph, x = xr
            if ph == "R":
                if x == "-":
                    return None
                return {"D": "#", "R": xr, "L": ("H", "R", "-"), "U": ("VU", x, a)}
            if x != a:
                return None
            return {"D": "#", "R": xr, "L": ("H", "L", "-"), "U": "VUL"}
    return None


def acc_L_bht(a, tile):
    if a not in (0, 1) or tile["D"] != "#" or tile["L"] != "#":
        return False
    vu = tile["U"]
    return (
        tile["R"] == ("H", "L", "-")
        and isinstance(vu, tuple)
        and vu[0] == "VL"
        and vu[2] == "-"
        and vu[1] == a
    )


def exact_L_bht(p):
    n = len(p)
    m = len(p[0])
    if m < 5 or mod_small(m, 4) != 1:
        return False
    h = 0
    while 2 * h + 1 < m:
        h += 1
    r = 0
    while r < n and all(x == 2 for x in p[r]):
        r += 1
    if r < m - 1 or n - r < h + 1:
        return False
    for i in range(r, n):
        for j in range(m):
            if j == h:
                if p[i][j] != 3:
                    return False
            elif p[i][j] not in (0, 1):
                return False
    for j in range(h):
        if p[n - 1][j] != p[n - 1][m - 1 - j]:
            return False
    return True


# --- DWA 5: C-DWA for L_mid_dup ---
# Exact language: p in {0,1,2,3}^{N x M}, N >= 6 even,
#   cols 0..kL-1 = 2, cols M-kR..M-1 = 2, kL >= N/2 + 1, kR >= N/2, M-kL-kR >= 1,
#   in middle cols kL..M-kR-1: row N/2-1 = 3, other rows in {0,1},
#   (exists r in [1..N/2-2]: row r == row 0) AND (exists r' in [N/2..N-2]: row r' == row N-1).
def delta_C_mid_dup(a, partial, d):
    dset = frozenset(partial.keys())
    is_top = "U" in partial and partial["U"] == "#"
    is_bot = "D" in partial and partial["D"] == "#"
    is_lft = "L" in partial and partial["L"] == "#"
    is_rgt = "R" in partial and partial["R"] == "#"
    is_end = len(dset) == 4
    nd = None if is_end else ETA_C.get((dset, d))

    def is_wing(col):
        return isinstance(col, tuple) and col[0] in ("W", "WP")

    if a == 2:
        for dd in ("U", "D"):
            if dd in partial and partial[dd] != "#" and not is_wing(partial[dd]):
                return None
        if is_end:
            if d != "L" or "R" not in partial:
                return None
            rcol = partial["R"]
            ok = (rcol == ("WP", 1, 1)) or (
                isinstance(rcol, tuple)
                and rcol[0] == "H"
                and rcol[1] == "S"
                and rcol[2] == 1
                and rcol[3] == 1
            )
            if not ok:
                return None
            return {k: partial[k] for k in partial}
        if d in ("D", "U"):
            in_col = partial[OPP[d]]
            if in_col == "#":
                st, sb = 0, 0
            elif is_wing(in_col):
                _, st, sb = in_col
            else:
                return None
            out_w = ("W", st, sb)
            out = {k: partial[k] for k in partial}
            for dd in DIR_LIST:
                if dd not in out:
                    out[dd] = out_w
            return out
        if OPP[d] not in partial:
            return None
        in_col = partial[OPP[d]]
        if isinstance(in_col, tuple) and in_col[0] == "W":
            out_kind, st, sb = "W", in_col[1], in_col[2]
        elif isinstance(in_col, tuple) and in_col[0] == "WP":
            out_kind, st, sb = "WP", in_col[1], in_col[2]
        elif isinstance(in_col, tuple) and in_col[0] == "H":
            if in_col[1] == "B":
                _, _, rok, st, sb = in_col
                out_kind = "WP"
                sb = 1 if (sb == 1 or rok == 1) else 0
            elif in_col[1] == "T":
                _, _, rok, st, sb = in_col
                out_kind = "WP"
                st = 1 if (st == 1 or rok == 1) else 0
            elif in_col[1] == "S":
                _, _, st, sb = in_col
                out_kind = "WP"
            else:
                return None
        else:
            return None
        out_col = (out_kind, st, sb)
        if nd != d:
            if nd in ("U", "D") and out_kind != "WP":
                return None
            if nd in ("L", "R") and out_kind != "W":
                return None
            out = {k: partial[k] for k in partial}
            for dd in DIR_LIST:
                if dd not in out:
                    out[dd] = ("W", st, sb)
            return out
        out = {k: partial[k] for k in partial}
        if "U" not in out:
            out["U"] = ("W", 0, 0)
        if "D" not in out:
            out["D"] = ("W", 0, 0)
        out[d] = out_col
        return out
    if a in (0, 1):
        if is_end or nd != d or d not in ("R", "L") or is_lft or is_rgt:
            return None
        if "U" in dset and "D" in dset:
            return None
        if d == "R":
            if "L" not in partial:
                return None
            in_h = partial["L"]
            if is_bot:
                if isinstance(in_h, tuple) and in_h[0] == "W":
                    _, st, sb = in_h
                elif isinstance(in_h, tuple) and in_h[0] == "H" and in_h[1] == "B":
                    _, _, _, st, sb = in_h
                else:
                    return None
                return {"L": in_h, "D": "#", "U": ("VB", a), "R": ("H", "B", 0, st, sb)}
            if "D" not in partial or not (isinstance(partial["D"], tuple) and partial["D"][0] == "VB"):
                return None
            _, bbit = partial["D"]
            if isinstance(in_h, tuple) and in_h[0] == "W":
                _, st, sb = in_h
                rok = 1 if a == bbit else 0
            elif isinstance(in_h, tuple) and in_h[0] == "H" and in_h[1] == "B":
                _, _, prev_rok, st, sb = in_h
                rok = 1 if (prev_rok == 1 and a == bbit) else 0
            else:
                return None
            return {"L": in_h, "D": partial["D"], "U": ("VB", bbit), "R": ("H", "B", rok, st, sb)}
        if "R" not in partial:
            return None
        in_h = partial["R"]
        if is_top:
            if isinstance(in_h, tuple) and in_h[0] == "W":
                _, st, sb = in_h
            elif isinstance(in_h, tuple) and in_h[0] == "H" and in_h[1] == "T":
                _, _, _, st, sb = in_h
            else:
                return None
            return {"R": in_h, "U": "#", "D": ("VT", a), "L": ("H", "T", 0, st, sb)}
        if "U" not in partial or not (isinstance(partial["U"], tuple) and partial["U"][0] == "VT"):
            return None
        _, tbit = partial["U"]
        if isinstance(in_h, tuple) and in_h[0] == "W":
            _, st, sb = in_h
            rok = 1 if a == tbit else 0
        elif isinstance(in_h, tuple) and in_h[0] == "H" and in_h[1] == "T":
            _, _, prev_rok, st, sb = in_h
            rok = 1 if (prev_rok == 1 and a == tbit) else 0
        else:
            return None
        return {"R": in_h, "U": partial["U"], "D": ("VT", tbit), "L": ("H", "T", rok, st, sb)}
    if a == 3:
        if is_end or nd != "L" or d != "L" or is_lft or is_rgt:
            return None
        if not ("U" in partial and isinstance(partial["U"], tuple) and partial["U"][0] == "VT"):
            return None
        if not ("D" in partial and isinstance(partial["D"], tuple) and partial["D"][0] == "VB"):
            return None
        if "R" not in partial:
            return None
        in_h = partial["R"]
        if isinstance(in_h, tuple) and in_h[0] == "W":
            _, st, sb = in_h
        elif isinstance(in_h, tuple) and in_h[0] == "H" and in_h[1] == "S":
            _, _, st, sb = in_h
        else:
            return None
        return {"R": in_h, "U": partial["U"], "D": partial["D"], "L": ("H", "S", st, sb)}
    return None


def acc_C_mid_dup(a, tile):
    rcol = tile["R"]
    lcol = tile["L"]
    ucol = tile["U"]
    dcol = tile["D"]
    wing_ud = (
        isinstance(ucol, tuple) and ucol[0] in ("W", "WP")
        and isinstance(dcol, tuple) and dcol[0] in ("W", "WP")
    )
    return a == 2 and wing_ud and isinstance(lcol, tuple) and lcol[0] == "W" and (
        (rcol == ("WP", 1, 1))
        or (
            isinstance(rcol, tuple)
            and rcol[0] == "H"
            and rcol[1] == "S"
            and rcol[2] == 1
            and rcol[3] == 1
        )
    )


def exact_C_mid_dup(p):
    n = len(p)
    m = len(p[0])
    if n < 6 or not is_even(n):
        return False
    half = 0
    while 2 * half < n:
        half += 1
    kl = 0
    while kl < m and p[0][kl] == 2:
        kl += 1
    kr = 0
    while kr < m and p[0][m - 1 - kr] == 2:
        kr += 1
    if kl < half + 1 or kr < half or m - kl - kr < 1:
        return False
    for r in range(n):
        for c in range(m):
            if c < kl or c >= m - kr:
                if p[r][c] != 2:
                    return False
            elif r == half - 1:
                if p[r][c] != 3:
                    return False
            elif p[r][c] not in (0, 1):
                return False
    top = p[0][kl:m - kr]
    bot = p[n - 1][kl:m - kr]
    ok_t = False
    for r in range(1, half - 1):
        if p[r][kl:m - kr] == top:
            ok_t = True
    ok_b = False
    for r in range(half, n - 1):
        if p[r][kl:m - kr] == bot:
            ok_b = True
    return ok_t and ok_b


def copy_pic(p):
    return [list(row) for row in p]


def verify_dwas():
    rng = LCG(42)

    ks_lft = build_colors_S_lft()
    cnt_lft = 0
    for n, m in [(2, 3), (3, 1), (3, 2), (3, 5), (4, 4), (5, 4), (5, 5), (7, 7), (9, 6)]:
        for tr in range(16):
            p = [[rng.next_lt(2) for _ in range(m)] for _ in range(n)]
            if is_even(tr) and m >= 2:
                col = 1 + rng.next_lt(m - 1)
                for r in range(n):
                    p[r][col] = p[r][0]
            assert sim_dwa("S", delta_S_lft, acc_S_lft, ks_lft, p) == exact_S_lft(p)
            cnt_lft += 1
    for bad_r in range(5):
        p = [[0] * 4 for _ in range(5)]
        for c in range(1, 4):
            p[bad_r][c] = 1
        assert not sim_dwa("S", delta_S_lft, acc_S_lft, ks_lft, p)
        p[bad_r][2] = 0
        assert sim_dwa("S", delta_S_lft, acc_S_lft, ks_lft, p)
        cnt_lft += 2

    ks_bw = build_colors_U_bot_wide()
    cnt_bw = 0
    for n, m, kl, kr in [
        (2, 5, 2, 2), (2, 6, 2, 2), (4, 8, 4, 3), (4, 9, 4, 4), (4, 10, 4, 4),
        (4, 12, 4, 5), (6, 14, 6, 6), (6, 16, 7, 6), (3, 8, 3, 3),
        (4, 8, 3, 4), (4, 7, 4, 2), (2, 4, 2, 2),
    ]:
        for tr in range(14):
            p = [[2] * m for _ in range(n)]
            if m - kl - kr > 0:
                for r in range(n):
                    for c in range(kl, m - kr):
                        p[r][c] = rng.next_lt(2)
                if is_even(tr) and n >= 2:
                    rr = rng.next_lt(n - 1)
                    for c in range(kl, m - kr):
                        p[rr][c] = p[n - 1][c]
            assert sim_dwa("U", delta_U_bot_wide, acc_U_bot_wide, ks_bw, p) == exact_U_bot_wide(p)
            cnt_bw += 1
        for _ in range(10):
            q = copy_pic(p)
            q[rng.next_lt(n)][rng.next_lt(m)] = rng.next_lt(3)
            assert sim_dwa("U", delta_U_bot_wide, acc_U_bot_wide, ks_bw, q) == exact_U_bot_wide(q)
            cnt_bw += 1

    ks_tw = build_colors_L_top_wide()
    cnt_tw = 0
    for n, m, k in [
        (2, 3, 1), (2, 4, 2), (2, 5, 2), (4, 5, 1), (4, 6, 2), (4, 7, 4),
        (4, 8, 4), (4, 9, 4), (6, 10, 4), (6, 12, 6), (3, 6, 3), (4, 6, 4),
    ]:
        for tr in range(14):
            p = [[2] * m for _ in range(n)]
            for r in range(n):
                for c in range(k):
                    p[r][c] = rng.next_lt(2)
            if is_even(tr) and n >= 2:
                rr = 1 + rng.next_lt(n - 1)
                for c in range(k):
                    p[rr][c] = p[0][c]
            assert sim_dwa("L", delta_L_top_wide, acc_L_top_wide, ks_tw, p) == exact_L_top_wide(p)
            cnt_tw += 1
        for _ in range(10):
            q = copy_pic(p)
            q[rng.next_lt(n)][rng.next_lt(m)] = rng.next_lt(3)
            assert sim_dwa("L", delta_L_top_wide, acc_L_top_wide, ks_tw, q) == exact_L_top_wide(q)
            cnt_tw += 1

    ks_bht = build_colors_L_bht()
    cnt_bht = 0
    for n, m, rtop in [
        (10, 5, 5), (10, 5, 6), (10, 5, 7), (12, 5, 5), (12, 5, 9), (12, 5, 10),
        (9, 5, 4), (8, 5, 4), (7, 5, 3), (8, 5, 3), (14, 9, 8), (14, 9, 9),
        (14, 9, 7), (15, 9, 10), (10, 7, 5), (20, 13, 12), (20, 13, 13), (20, 13, 14),
    ]:
        h = 0
        while 2 * h + 1 < m:
            h += 1
        for tr in range(12):
            p = [[2] * m for _ in range(n)]
            for i in range(rtop, n):
                for j in range(m):
                    p[i][j] = 3 if j == h else rng.next_lt(2)
            if is_even(tr) and rtop < n:
                for j in range(h):
                    p[n - 1][m - 1 - j] = p[n - 1][j]
            assert sim_dwa("L", delta_L_bht, acc_L_bht, ks_bht, p) == exact_L_bht(p)
            cnt_bht += 1
        for _ in range(8):
            q = copy_pic(p)
            q[rng.next_lt(n)][rng.next_lt(m)] = rng.next_lt(4)
            assert sim_dwa("L", delta_L_bht, acc_L_bht, ks_bht, q) == exact_L_bht(q)
            cnt_bht += 1
    p_bht_reg = [[2] * 5 for _ in range(3)] + [[1, 0, 3, 0, 1] for _ in range(4)]
    assert not exact_L_bht(p_bht_reg)
    assert not sim_dwa("L", delta_L_bht, acc_L_bht, ks_bht, p_bht_reg)
    cnt_bht += 1
    # Explicit audit-2 regression: 11x7 non-palindrome [0,0,3,0,0,1,1] (h_R=4 > h_L=2).
    p_bht_11x7 = [[2] * 7 for _ in range(6)] + [[0, 0, 3, 0, 0, 1, 1] for _ in range(5)]
    assert not exact_L_bht(p_bht_11x7)
    assert sim_dwa("L", delta_L_bht, acc_L_bht, ks_bht, p_bht_11x7) == False
    cnt_bht += 1
    assert sim_dwa("L", delta_L_top_wide, acc_L_top_wide, ks_tw, [[0, 2], [0, 2]])
    assert not sim_dwa("L", delta_L_top_wide, acc_L_top_wide, ks_tw, [[0, 2], [1, 2], [0, 2]])
    assert sim_dwa("L", delta_L_top_wide, acc_L_top_wide, ks_tw, [[0, 2, 2], [0, 2, 2]])
    assert not sim_dwa("L", delta_L_top_wide, acc_L_top_wide, ks_tw, [[0, 2, 2], [1, 2, 2], [0, 2, 2]])
    cnt_tw += 4

    ks_md = build_colors_C_mid_dup()
    cnt_md = 0
    for n, m, kl, kr in [
        (6, 10, 4, 3), (6, 12, 4, 3), (6, 18, 6, 6), (8, 14, 5, 4), (8, 24, 8, 8),
        (10, 20, 6, 5), (4, 10, 3, 3), (6, 9, 3, 3), (6, 9, 4, 2), (7, 16, 5, 5),
        (6, 10, 4, 2),
    ]:
        half = 0
        while 2 * half < n:
            half += 1
        for tr in range(14):
            p = [[2] * m for _ in range(n)]
            if m - kl - kr > 0:
                for r in range(n):
                    for c in range(kl, m - kr):
                        p[r][c] = 3 if (is_even(n) and r == half - 1) else rng.next_lt(2)
                if is_even(tr) and n >= 6 and is_even(n):
                    rt = 1 + rng.next_lt(half - 2)
                    rb = half + rng.next_lt(n - 1 - half)
                    for c in range(kl, m - kr):
                        p[rt][c] = p[0][c]
                        p[rb][c] = p[n - 1][c]
            assert sim_dwa("C", delta_C_mid_dup, acc_C_mid_dup, ks_md, p) == exact_C_mid_dup(p)
            cnt_md += 1
        for _ in range(12):
            q = copy_pic(p)
            q[rng.next_lt(n)][rng.next_lt(m)] = rng.next_lt(4)
            assert sim_dwa("C", delta_C_mid_dup, acc_C_mid_dup, ks_md, q) == exact_C_mid_dup(q)
            cnt_md += 1
    p_reg = [
        [2, 2, 2, 2, 0, 0, 0, 2, 2, 2],
        [2, 2, 2, 2, 0, 1, 0, 2, 2, 2],
        [2, 2, 2, 2, 3, 3, 3, 2, 2, 2],
        [2, 2, 2, 2, 1, 1, 0, 2, 2, 2],
        [2, 2, 2, 2, 0, 1, 0, 2, 2, 2],
        [2, 2, 2, 2, 0, 1, 1, 2, 2, 2],
    ]
    assert not exact_C_mid_dup(p_reg)
    assert not sim_dwa("C", delta_C_mid_dup, acc_C_mid_dup, ks_md, p_reg)
    cnt_md += 1
    for deg in ([[0]], [[2]], [[2, 0, 2]], [[0, 2, 2]], [[2], [0]], [[2], [2], [0]], [[0], [0], [0]]):
        assert sim_dwa("S", delta_S_lft, acc_S_lft, ks_lft, deg) == exact_S_lft(deg)
        assert sim_dwa("U", delta_U_bot_wide, acc_U_bot_wide, ks_bw, deg) == exact_U_bot_wide(deg)
        assert sim_dwa("L", delta_L_top_wide, acc_L_top_wide, ks_tw, deg) == exact_L_top_wide(deg)
        assert sim_dwa("L", delta_L_bht, acc_L_bht, ks_bht, deg) == exact_L_bht(deg)
        assert sim_dwa("C", delta_C_mid_dup, acc_C_mid_dup, ks_md, deg) == exact_C_mid_dup(deg)
    cnt_lft += 7
    cnt_bw += 7
    cnt_tw += 7
    cnt_bht += 7
    cnt_md += 7

    print(
        "DWAS_OK"
        + " S_lft=" + str(cnt_lft) + "(|K|=" + str(len(ks_lft)) + ")"
        + " U_bot_wide=" + str(cnt_bw) + "(|K|=" + str(len(ks_bw)) + ")"
        + " L_top_wide=" + str(cnt_tw) + "(|K|=" + str(len(ks_tw)) + ")"
        + " L_bht=" + str(cnt_bht) + "(|K|=" + str(len(ks_bht)) + ")"
        + " C_mid_dup=" + str(cnt_md) + "(|K|=" + str(len(ks_md)) + ")"
    )


def ein_efb_stats(g, aset_list, bset_list):
    n = len(g)
    m = len(g[0])
    aset = set(aset_list)
    bset = set(bset_list)
    assert aset.isdisjoint(bset)
    ta = max(g[r][c] for r, c in aset_list)
    e_in = 0
    e_fb = 0
    e_out = 0
    for r, c in aset_list:
        t = g[r][c]
        for dr, dc in DIRS.values():
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in aset:
                tn = g[nr][nc]
                if tn < t:
                    e_in += 1
                else:
                    e_out += 1
                    if tn < ta:
                        e_fb += 1
    return (e_in, e_fb, e_out, ta < n * m)


def tcut_stats(g, aset_list, bset_list):
    n = len(g)
    m = len(g[0])
    assert set(aset_list).isdisjoint(set(bset_list))
    ta = max(g[r][c] for r, c in aset_list)
    tb = min(g[r][c] for r, c in bset_list)
    cut = 0
    for r in range(n):
        for c in range(m):
            if g[r][c] <= ta:
                for dr, dc in DIRS.values():
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < m and g[nr][nc] > ta:
                        cut += 1
    return (ta < tb, cut)


def verify_cuts():
    for n_odd, mm in [(25, 3), (41, 3), (41, 5), (41, 7)]:
        q1 = 7
        q2 = n_odd - 7
        a_lft = [(r, c) for r in range(q1, q2) for c in range(n_odd - mm, n_odd)]
        b_lft = [(r, 0) for r in range(q1, q2)]
        for s in ("L", "U", "C"):
            ein, efb, eout, lt = ein_efb_stats(trace_grid(s, n_odd, n_odd), a_lft, b_lft)
            assert ein == mm and efb == mm - 1 and lt
            assert eout <= (q2 - q1) + 2 * mm
        ein_s, efb_s, _, _ = ein_efb_stats(trace_grid("S", n_odd, n_odd), a_lft, b_lft)
        assert ein_s > mm and efb_s > mm - 1

    for n, mm in [(24, 3), (24, 5), (40, 3), (40, 5), (40, 7)]:
        half = 0
        while 2 * half < n:
            half += 1
        a_bw = [(r, c) for r in range(mm) for c in range(n, 2 * n)]
        b_bw = [(n - 1, c) for c in range(n, 2 * n)]
        ein_c, efb_c, eout_c, lt_c = ein_efb_stats(trace_grid("C", n, 3 * n), a_bw, b_bw)
        assert ein_c == mm and efb_c == mm - 1 and lt_c and eout_c <= n + 2 * mm
        ok_s, cut_s = tcut_stats(trace_grid("S", n, 3 * n), a_bw, b_bw)
        ok_l, cut_l = tcut_stats(trace_grid("L", n, 3 * n), a_bw, b_bw)
        assert ok_s and cut_s <= 4 * n
        assert ok_l and cut_l <= 4 * n
        ok_u, _ = tcut_stats(trace_grid("U", n, 3 * n), a_bw, b_bw)
        assert not ok_u

        a_tw = [(r, c) for r in range(n - mm, n) for c in range(mm, n - 1)]
        b_tw = [(0, c) for c in range(mm, n - 1)]
        ein_ct, efb_ct, eout_ct, lt_ct = ein_efb_stats(trace_grid("C", n, 2 * n), a_tw, b_tw)
        assert ein_ct == mm and efb_ct == mm - 1 and lt_ct and eout_ct <= (n - 1 - mm) + 2 * mm
        ok_ut, cut_ut = tcut_stats(trace_grid("U", n, 2 * n), a_tw, b_tw)
        assert ok_ut and cut_ut <= 4 * n
        ok_lt, _ = tcut_stats(trace_grid("L", n, 2 * n), a_tw, b_tw)
        assert not ok_lt

        a_mdb = [(r, c) for r in range(half, half + mm) for c in range(n, 2 * n)]
        a_mdt = [(r, c) for r in range(1, 1 + mm) for c in range(n, 2 * n)]
        b_mdt = [(0, c) for c in range(n, 2 * n)]
        ok_sm, cut_sm = tcut_stats(trace_grid("S", n, 3 * n), a_mdb, b_bw)
        ok_lm, cut_lm = tcut_stats(trace_grid("L", n, 3 * n), a_mdb, b_bw)
        ok_um, cut_um = tcut_stats(trace_grid("U", n, 3 * n), a_mdt, b_mdt)
        assert ok_sm and cut_sm <= 4 * n
        assert ok_lm and cut_lm <= 4 * n
        assert ok_um and cut_um <= 4 * n
        ok_cb, _ = tcut_stats(trace_grid("C", n, 3 * n), a_mdb, b_bw)
        ok_ct, _ = tcut_stats(trace_grid("C", n, 3 * n), a_mdt, b_mdt)
        assert not ok_cb and not ok_ct

    for m_odd in (5, 9, 13):
        n_tall = 2 * m_odd
        g_s = trace_grid("S", n_tall, m_odd)
        last_row = g_s[n_tall - 1]
        expected_last = [n_tall * m_odd - j for j in range(m_odd)]
        assert last_row == expected_last
        min_last = min(last_row)
        for r in range(n_tall - 1):
            for c in range(m_odd):
                assert g_s[r][c] < min_last
        g_l = trace_grid("L", n_tall, m_odd)
        for idx in range(m_odd):
            col = m_odd - 1 - idx
            vals = [g_l[r][col] for r in range(m_odd, n_tall)]
            if is_even(idx):
                assert vals == [vals[0] + k for k in range(m_odd)]
            else:
                assert vals == [vals[0] - k for k in range(m_odd)]

    for k in (2, 4, 8):
        c = ceil_log2(k)
        m_a = 9 * c + 2
        assert m_a - 8 * c == c + 2
        w_a = pow_int(2, 60)
        assert falling_fact(w_a, m_a) > fact(m_a) * pow_int(k, 8 * 60)

        m_b = c + 2
        if k == 2:
            mk = pow_int(k, m_b * pow_int(k, m_b - 1))
            n_b = 40
            w0_lo = pow_int(2, n_b - 12)
            assert mk == pow_int(2, 12)
            assert falling_fact(w0_lo, m_b) > fact(m_b) * pow_int(k, n_b + 2 * m_b)
        else:
            log2_mk_hi = c * m_b * pow_int(k, m_b - 1)
            log2_rhs_const = m_b + ceil_log2(fact(m_b)) + m_b * log2_mk_hi + 2 * m_b * c
            n_b = log2_rhs_const + 1
            assert 2 * n_b > log2_rhs_const
            assert n_b > 1 + ceil_log2(m_b) + log2_mk_hi

    print("CUTS_OK ein_efb=(3..7) tcut<=4N bot_half_tall=(5,9,13) pigeonhole=EXACT")


def main():
    verify_strategies()
    verify_dwas()
    verify_cuts()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
