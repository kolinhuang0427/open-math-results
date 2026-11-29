#!/usr/bin/env python3
"""
Exact verification script for PROOF.md:
NEXP-Completeness of Deciding Non-Trivial and Non-Essentially-Unary Polymorphisms
(Chen-Larose 2016 / ACM TOCT 2017, arXiv:1604.00932v2, Section 8, L2161-2186).

Uses ONLY exact integer / Boolean / SAT (Glucose4) logic — zero floating-point operations.
Prints PASS and exits 0 on success; raises AssertionError on any discrepancy.
"""

from itertools import combinations, permutations, product
from pysat.solvers import Glucose4


# ==============================================================================
# Suite 1: Lemma 2 — Exact low-arity rigidity of B_0(4) for k = 1, 2, 3
# ==============================================================================

B0_4 = {(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (2, 1)}


def check_pol_k_nontrivial(n: int, rels: list[set[tuple[int, ...]]], k: int) -> bool:
    """Return True iff (range(n); rels) admits a non-trivial k-ary polymorphism."""
    pts = list(product(range(n), repeat=k))
    pidx = {t: i for i, t in enumerate(pts)}
    g = Glucose4()

    def V(i: int, val: int) -> int:
        return 1 + i * n + val

    for i in range(len(pts)):
        g.add_clause([V(i, val) for val in range(n)])
        for v1 in range(n):
            for v2 in range(v1 + 1, n):
                g.add_clause([-V(i, v1), -V(i, v2)])

    # Non-trivial: differs from every projection pi_c
    for c in range(k):
        g.add_clause([-V(i, pts[i][c]) for i in range(len(pts))])

    for R in rels:
        ar = len(next(iter(R)))
        seen = set()
        for cols in product(R, repeat=k):
            rows = [pidx[tuple(cols[j][r] for j in range(k))] for r in range(ar)]
            if ar == 1:
                cl = tuple(sorted({V(rows[0], t[0]) for t in R}))
                if cl not in seen:
                    seen.add(cl)
                    g.add_clause(list(cl))
            elif ar == 2:
                r0, r1 = rows
                for v0 in range(n):
                    outs = sorted({t[1] for t in R if t[0] == v0})
                    cl = (-V(r0, v0),) + tuple(V(r1, v1) for v1 in outs)
                    if cl not in seen:
                        seen.add(cl)
                        g.add_clause(list(cl))
            else:
                raise ValueError(f"Unsupported arity {ar}")

    ok = g.solve()
    g.delete()
    return ok


def suite_1_b0_4_rigidity() -> None:
    # Check Pol_1, Pol_2, Pol_3 of B_0(4) via exact SAT
    for k in (1, 2, 3):
        assert not check_pol_k_nontrivial(4, [B0_4], k), f"B0(4) unexpectedly had k={k} pol"

    # Directly verify all explicit witnesses used in the pen-and-paper proof of Lemma 2
    Np = {x: {y for (a, y) in B0_4 if a == x} for x in range(4)}
    Nm = {y: {x for (x, b) in B0_4 if b == y} for y in range(4)}
    assert Np == {0: {1, 2}, 1: {2}, 2: {1, 3}, 3: {0}}
    assert Nm == {0: {3}, 1: {0, 2}, 2: {0, 1}, 3: {2}}

    # Minority (y, y, y) and Maltsev (y, x, y) killer: cols (0,1), (2,1), (2,3) -> (0, 3) not in B0_4
    def eval_minor_pattern(row: tuple[int, int, int], pattern: tuple[str, str, str]) -> int:
        # pattern = (f(x,x,y), f(x,y,x), f(y,x,x)) with each entry in {'x', 'y'}
        a, b, c = row
        if a == b == c:
            return a
        if a == b:
            return a if pattern[0] == "x" else c
        if a == c:
            return a if pattern[1] == "x" else b
        if b == c:
            return b if pattern[2] == "x" else a
        raise AssertionError(f"Expected non-injective row, got {row}")

    cols_mm = ((0, 1), (2, 1), (2, 3))
    assert set(cols_mm) <= B0_4
    row1_mm = tuple(c[0] for c in cols_mm)
    row2_mm = tuple(c[1] for c in cols_mm)
    for pat in (("y", "y", "y"), ("y", "x", "y")):
        out_mm = (eval_minor_pattern(row1_mm, pat), eval_minor_pattern(row2_mm, pat))
        assert out_mm == (0, 3) and out_mm not in B0_4

    # Majority killer on (0, 1, 2): intersection of Nm[1], Nm[2], Np[0] is empty
    assert {(0, 1), (1, 2), (2, 1)} <= B0_4
    assert {(0, 2), (1, 2), (2, 3)} <= B0_4
    assert {(3, 0), (0, 1), (0, 2)} <= B0_4
    assert (Nm[1] & Nm[2] & Np[0]) == set()

    # Check Lemma 3 gluing on n = 5 for k = 1, 2, 3
    B4_5 = []
    for T in combinations(range(5), 4):
        B4_5.append({(T[a], T[b]) for (a, b) in B0_4})
    for k in (1, 2, 3):
        assert not check_pol_k_nontrivial(5, B4_5, k)


# ==============================================================================
# Suite 2: Lemma 1 — Generalized Swierczkowski / Couceiro-Lehtonen (k=4, |A|=2,3)
# ==============================================================================

def suite_2_generalized_swierczkowski() -> None:
    """Verify via SAT that for |A| in {2, 3} and k = 4, every 4-ary operation whose
    variable-identification minors are all essentially at most unary is itself essentially at most unary."""
    for s in (2, 3):
        pts4 = list(product(range(s), repeat=4))
        pidx4 = {t: i for i, t in enumerate(pts4)}
        pts3 = list(product(range(s), repeat=3))
        g = Glucose4()

        def V(i: int, val: int) -> int:
            return 1 + i * s + val

        next_aux = 1 + len(pts4) * s

        for i in range(len(pts4)):
            g.add_clause([V(i, val) for val in range(s)])
            for v1 in range(s):
                for v2 in range(v1 + 1, s):
                    g.add_clause([-V(i, v1), -V(i, v2)])

        # Enforce: for each pair (a, b) in C(4, 2), minor f_{a=b} depends on at most 1 coordinate!
        # That means: exists dep in {0, 1, 2} (among the 3 remaining coords) such that
        # whenever u, v in A^3 have u[dep] == v[dep], m(u) == m(v).
        for a, b in combinations(range(4), 2):
            rem = [c for c in range(4) if c != b]

            def minor_idx(u3: tuple[int, int, int]) -> int:
                lst = [0, 0, 0, 0]
                for pos, idx in enumerate(rem):
                    lst[idx] = u3[pos]
                lst[b] = lst[a]
                return pidx4[tuple(lst)]

            dep_vars = []
            for dep in range(3):
                dv = next_aux
                next_aux += 1
                dep_vars.append(dv)
                # dv => for all u3 < v3 with u3[dep] == v3[dep], f(minor(u3)) == f(minor(v3))
                for i1 in range(len(pts3)):
                    u3 = pts3[i1]
                    idx1 = minor_idx(u3)
                    for i2 in range(i1 + 1, len(pts3)):
                        v3 = pts3[i2]
                        if u3[dep] == v3[dep]:
                            idx2 = minor_idx(v3)
                            for val in range(s):
                                g.add_clause([-dv, -V(idx1, val), V(idx2, val)])
                                g.add_clause([-dv, V(idx1, val), -V(idx2, val)])
            g.add_clause(dep_vars)

        # Enforce: f itself is NOT essentially at most unary!
        # For every coord c in {0, 1, 2, 3}, there exists a pair (u, v) with u[c] == v[c] and f(u) != f(v).
        for c in range(4):
            diff_vars = []
            for i1 in range(len(pts4)):
                u = pts4[i1]
                for i2 in range(i1 + 1, len(pts4)):
                    v = pts4[i2]
                    if u[c] == v[c]:
                        # diff_var => f(u) != f(v), i.e. for all val: not (V(i1,val) and V(i2,val))
                        dv = next_aux
                        next_aux += 1
                        diff_vars.append(dv)
                        for val in range(s):
                            g.add_clause([-dv, -V(i1, val), -V(i2, val)])
            g.add_clause(diff_vars)

        assert not g.solve(), f"Counterexample to Lemma 1 found for |A|={s}, k=4!"
        g.delete()


# ==============================================================================
# Suite 3: Lemma 4 — 1-Tape NTM -> ExpTile Cook-Levin reduction
# ==============================================================================

def build_exptile_from_ntm(
    states: list[str],
    gamma: list[str],
    delta: list[tuple[str, str, str, str, int]],
    q0: str,
    q_acc: str,
    word: list[str],
    m: int,
):
    """Exact implementation of Lemma 4's NTM -> ExpTile reduction."""
    assert len(word) >= 1
    r = len(word)
    assert (1 << m) >= r + 5
    w_pad = list(word) + ["_"]  # w_r = blank "_"
    # Extended alphabet Lambda = gamma u delta u {"#"}
    delta_set = set(delta)
    gamma_set = set(gamma)
    lam = list(gamma) + list(delta) + ["#"]

    # Valid 3-cell windows W_valid
    W_valid = []
    for a in lam:
        for b in lam:
            if b == "#":
                continue
            for c in lam:
                n_head = (1 if a in delta_set else 0) + (1 if b in delta_set else 0) + (1 if c in delta_set else 0)
                if n_head > 1:
                    continue
                if a == "#" and b in delta_set and b[4] == -1:
                    continue
                if c == "#" and b in delta_set and b[4] == +1:
                    continue
                W_valid.append((a, b, c))

    def locally_consistent(win, bp):
        a, b, c = win
        if b in delta_set:
            q, sig, qp, sigp, d = b
            if d == 0:
                return (bp in delta_set) and (bp[0] == qp) and (bp[1] == sigp)
            else:
                return bp == sigp
        # b in gamma
        if a in delta_set and a[4] == +1:
            return (bp in delta_set) and (bp[0] == a[2]) and (bp[1] == b)
        if c in delta_set and c[4] == -1:
            return (bp in delta_set) and (bp[0] == c[2]) and (bp[1] == b)
        return bp == b

    delta0 = [t for t in delta if t[0] == q0 and t[1] == ">" and t[4] in (0, +1)]
    assert len(delta0) >= 1

    Q = []
    win_of = {}
    for t in delta0:
        Q.append(("R0", 0, t))
        win_of[("R0", 0, t)] = ("#", t, w_pad[0])
        Q.append(("R0", 1, t))
        win_of[("R0", 1, t)] = (t, w_pad[0], w_pad[1])
    for i in range(2, r + 1):
        Q.append(("R0", i))
        win_of[("R0", i)] = (w_pad[i - 2], w_pad[i - 1], w_pad[i])
    Q.append(("R0", r + 1))
    win_of[("R0", r + 1)] = (w_pad[r - 1], "_", "_")
    Q.append(("R0", "blk"))
    win_of[("R0", "blk")] = ("_", "_", "_")
    Q.append(("R0", "end"))
    win_of[("R0", "end")] = ("_", "_", "#")

    body_tiles = []
    for w3 in W_valid:
        bt = ("B", w3[0], w3[1], w3[2])
        Q.append(bt)
        body_tiles.append(bt)
        win_of[bt] = w3

    q_idx = {t: i for i, t in enumerate(Q)}

    # Build H_adj
    H_adj = set()
    for t in delta0:
        H_adj.add((q_idx[("R0", 0, t)], q_idx[("R0", 1, t)]))
        H_adj.add((q_idx[("R0", 1, t)], q_idx[("R0", 2)]))
    for i in range(2, r + 1):
        H_adj.add((q_idx[("R0", i)], q_idx[("R0", i + 1)]))
    H_adj.add((q_idx[("R0", r + 1)], q_idx[("R0", "blk")]))
    H_adj.add((q_idx[("R0", "blk")], q_idx[("R0", "blk")]))
    H_adj.add((q_idx[("R0", "blk")], q_idx[("R0", "end")]))

    # Index body tiles by (a', b') for fast H_adj construction
    by_ab = {}
    for bt in body_tiles:
        _, a, b, c = bt
        if a != "#":
            by_ab.setdefault((a, b), []).append(q_idx[bt])
    for bt in body_tiles:
        _, a, b, c = bt
        if c == "#":
            continue
        i_bt = q_idx[bt]
        for j_bt in by_ab.get((b, c), ()):
            H_adj.add((i_bt, j_bt))

    # Build V_adj: index body tiles by (a_is_hash, c_is_hash, b')
    body_by_flags = {}
    for bt in body_tiles:
        _, a, b, c = bt
        body_by_flags.setdefault((a == "#", c == "#", b), []).append(q_idx[bt])

    V_adj = set()
    for t in Q:
        w3 = win_of[t]
        i_t = q_idx[t]
        a_h = w3[0] == "#"
        c_h = w3[2] == "#"
        for bp in lam:
            if bp == "#":
                continue
            if locally_consistent(w3, bp):
                for j_bt in body_by_flags.get((a_h, c_h, bp), ()):
                    V_adj.add((i_t, j_bt))

    Q_start = {q_idx[("R0", 0, t)] for t in delta0}
    Q_right = {q_idx[("R0", "end")]}
    Q_acc = {
        q_idx[bt]
        for bt in body_tiles
        if bt[1] == "#" and bt[2] in delta_set and bt[2][0] == q_acc and bt[2][1] == ">"
    }
    return Q, H_adj, V_adj, Q_start, Q_right, Q_acc


def solve_exptile_sat(m: int, q: int, H_adj: set[tuple[int, int]], V_adj: set[tuple[int, int]], Q_start, Q_right, Q_acc) -> bool:
    """Solve an ExpTile instance on a 2^m x 2^m grid via exact SAT."""
    side = 1 << m
    g = Glucose4()

    def V(x: int, y: int, c: int) -> int:
        return 1 + (y * side + x) * q + c

    # Restrict per-cell reachable domains via simple forward/backward arc consistency first (keeps SAT tiny)
    H_out = [set() for _ in range(q)]
    H_in = [set() for _ in range(q)]
    for u, v in H_adj:
        H_out[u].add(v)
        H_in[v].add(u)
    V_out = [set() for _ in range(q)]
    V_in = [set() for _ in range(q)]
    for u, v in V_adj:
        V_out[u].add(v)
        V_in[v].add(u)

    dom = [[set(range(q)) for _ in range(side)] for _ in range(side)]
    dom[0][0] &= set(Q_start)
    dom[0][side - 1] &= set(Q_right)
    dom[side - 1][0] &= set(Q_acc)

    changed = True
    while changed:
        changed = False
        for y in range(side):
            for x in range(side):
                cur = dom[y][x]
                if not cur:
                    g.delete()
                    return False
                if x + 1 < side:
                    allowed = set()
                    for c in cur:
                        allowed |= H_out[c]
                    nd = dom[y][x + 1] & allowed
                    if len(nd) < len(dom[y][x + 1]):
                        dom[y][x + 1] = nd
                        changed = True
                if x > 0:
                    allowed = set()
                    for c in cur:
                        allowed |= H_in[c]
                    nd = dom[y][x - 1] & allowed
                    if len(nd) < len(dom[y][x - 1]):
                        dom[y][x - 1] = nd
                        changed = True
                if y + 1 < side:
                    allowed = set()
                    for c in cur:
                        allowed |= V_out[c]
                    nd = dom[y + 1][x] & allowed
                    if len(nd) < len(dom[y + 1][x]):
                        dom[y + 1][x] = nd
                        changed = True
                if y > 0:
                    allowed = set()
                    for c in cur:
                        allowed |= V_in[c]
                    nd = dom[y - 1][x] & allowed
                    if len(nd) < len(dom[y - 1][x]):
                        dom[y - 1][x] = nd
                        changed = True

    # Encode pruned domains into SAT
    var_map = {}
    nv = 1
    for y in range(side):
        for x in range(side):
            d = sorted(dom[y][x])
            if not d:
                g.delete()
                return False
            for c in d:
                var_map[(x, y, c)] = nv
                nv += 1
            g.add_clause([var_map[(x, y, c)] for c in d])
            for i in range(len(d)):
                for j in range(i + 1, len(d)):
                    g.add_clause([-var_map[(x, y, d[i])], -var_map[(x, y, d[j])]])

    for y in range(side):
        for x in range(side):
            if x + 1 < side:
                for c1 in dom[y][x]:
                    outs = [var_map[(x + 1, y, c2)] for c2 in dom[y][x + 1] if (c1, c2) in H_adj]
                    g.add_clause([-var_map[(x, y, c1)]] + outs)
            if y + 1 < side:
                for c1 in dom[y][x]:
                    outs = [var_map[(x, y + 1, c2)] for c2 in dom[y + 1][x] if (c1, c2) in V_adj]
                    g.add_clause([-var_map[(x, y, c1)]] + outs)

    ok = g.solve()
    g.delete()
    return ok


def suite_3_ntm_to_exptile() -> None:
    """Verify Lemma 4 on a concrete nondeterministic 1-tape TM accepting {w in {0,1}* : w contains a '1'}
    (nondeterministically skips or accepts on seeing '1', then rewinds left to '>' in q_acc) on an 8x8 grid (m=3)."""
    states = ["q0", "q_scan", "q_acc", "q_rej"]
    gamma = [">", "0", "1", "_"]
    delta = [
        # Start at '>' -> move right into q_scan
        ("q0", ">", "q_scan", ">", +1),
        # In q_scan:
        # On '0': move right
        ("q_scan", "0", "q_scan", "0", +1),
        # On '1': NONDETERMINISTIC choice: either move right in q_scan, OR accept (move left to rewind!)
        ("q_scan", "1", "q_scan", "1", +1),
        ("q_scan", "1", "q_acc", "1", -1),
        # On '_': reject
        ("q_scan", "_", "q_rej", "_", 0),
        ("q_scan", ">", "q_rej", ">", 0),
    ]
    # Add normalized transitions for q_acc (rewind left to '>', then loop) and q_rej (loop) and fallback q0
    for sig in gamma:
        if sig == ">":
            delta.append(("q_acc", ">", "q_acc", ">", 0))
        else:
            delta.append(("q_acc", sig, "q_acc", sig, -1))
        delta.append(("q_rej", sig, "q_rej", sig, 0))
        if sig != ">":
            delta.append(("q0", sig, "q_rej", sig, 0))

    # Test on m = 3 (8x8 grid, supports r <= 3):
    # Accepting inputs: ["1"], ["0", "1"], ["1", "0"], ["0", "0", "1"]
    # Rejecting inputs: ["0"], ["0", "0"], ["0", "0", "0"]
    for w, expected in [
        (["1"], True),
        (["0", "1"], True),
        (["1", "0"], True),
        (["0", "0", "1"], True),
        (["0"], False),
        (["0", "0"], False),
        (["0", "0", "0"], False),
    ]:
        Q, H_adj, V_adj, Q_start, Q_right, Q_acc = build_exptile_from_ntm(
            states, gamma, delta, "q0", "q_acc", w, m=3
        )
        got = solve_exptile_sat(3, len(Q), H_adj, V_adj, Q_start, Q_right, Q_acc)
        assert got == expected, f"NTM->ExpTile mismatch on w={w}: got {got}, expected {expected}"


# ==============================================================================
# Suite 4: Lemmas 5 & 6 — Full binary structure H_I (all relations arity 2!)
# ==============================================================================

def build_H_tile_binary(
    m: int,
    q: int,
    H_adj: set[tuple[int, int]],
    V_adj: set[tuple[int, int]],
    Q_start: set[int],
    Q_right: set[int],
    Q_acc: set[int],
):
    """Exact implementation of Section 5's binary relational structure H_I."""
    M = 2 * m
    s0, s1, s2 = 0, 1, 2
    a = [3 + 2 * i for i in range(M)]
    b = [3 + 2 * i + 1 for i in range(M)]
    Q = [3 + 2 * M + c for c in range(q)]
    n = 3 + 2 * M + q
    H = list(range(n))
    A_addr = [x for pair in zip(a, b) for x in pair]
    k = M + 3

    def valid_subset(x_int: int, y_int: int) -> set[int]:
        S = {s0, s1, s2}
        for j in range(m):
            S.add(b[j] if ((x_int >> j) & 1) else a[j])
        for j in range(m):
            S.add(b[m + j] if ((y_int >> j) & 1) else a[m + j])
        return S

    rels: dict[str, set[tuple[int, int]]] = {}

    # 1. B_0(T) for every 4-subset T in C(H, 4)
    for T in combinations(H, 4):
        rels[f"B0_{T}"] = {(T[u], T[v]) for (u, v) in B0_4}

    # 2. Corner boundary diagonals (strictly binary!)
    side = 1 << m
    U_start = valid_subset(0, 0) | {Q[c] for c in Q_start}
    U_right = valid_subset(side - 1, 0) | {Q[c] for c in Q_right}
    U_acc = valid_subset(0, side - 1) | {Q[c] for c in Q_acc}
    rels["D_start"] = {(v, v) for v in U_start}
    rels["D_right"] = {(v, v) for v in U_right}
    rels["D_acc"] = {(v, v) for v in U_acc}

    # 3. Value-clamping relations
    rels["E_clamp_1"] = {(v, v) for v in A_addr + [s2]} | {(s0, s1), (s1, s1)} | {(c, s1) for c in Q}
    rels["E_clamp_2"] = {(v, v) for v in A_addr + [s1]} | {(s0, s2), (s2, s2)} | {(c, s2) for c in Q}

    # 4. Missing-element killers
    F_list = [("s0", {s0}), ("s1", {s1}), ("s2", {s2})] + [(f"pair{i}", {a[i], b[i]}) for i in range(M)]
    for fname, F in F_list:
        W = [v for v in H if v not in F]
        for v in W:
            wv = W[0] if W[0] != v else W[1]
            rels[f"E_kill_{fname}_{v}"] = {(v, v)} | {(w, wv) for w in W if w != v}

    # 5. Color-coordinate fixers
    for c in Q:
        rels[f"E_fixQ_{c}"] = {(c, c)} | {(v, s1) for v in H}

    # 6. Color-in-subset killers
    Q2 = {(c1, c2) for c1 in Q for c2 in Q}
    s0Q = {(s0, c) for c in Q}
    for c in Q:
        rels[f"E_noQ_{c}"] = {(v, v) for v in H} | {(c, s1)} | s0Q | Q2

    # 7. Duplicate-bit killers
    for i in range(M):
        rels[f"E_noBoth_{i}"] = {(v, v) for v in H if v != b[i]} | {(b[i], a[i])} | s0Q | Q2

    # 8. Horizontal increment relations E_hor_j
    H_adj_Q = {(Q[u], Q[v]) for (u, v) in H_adj}
    for j in range(m):
        dom = {s0, s1, s2} | {b[r] for r in range(j)} | {a[j]} | {a[r] for r in range(j + 1, M)} | {b[r] for r in range(j + 1, M)}
        edges = set()
        for v in dom:
            if v in (s0, s1, s2):
                edges.add((v, v))
            elif v in b[:j]:
                idx = b.index(v)
                edges.add((b[idx], a[idx]))
            elif v == a[j]:
                edges.add((a[j], b[j]))
            else:
                edges.add((v, v))
        rels[f"E_hor_{j}"] = edges | H_adj_Q

    # 9. Vertical increment relations E_ver_j
    V_adj_Q = {(Q[u], Q[v]) for (u, v) in V_adj}
    for j in range(m):
        dom = (
            {s0, s1, s2}
            | {a[r] for r in range(m)}
            | {b[r] for r in range(m)}
            | {b[m + r] for r in range(j)}
            | {a[m + j]}
            | {a[m + r] for r in range(j + 1, m)}
            | {b[m + r] for r in range(j + 1, m)}
        )
        edges = set()
        for v in dom:
            if v in (s0, s1, s2):
                edges.add((v, v))
            elif v in b[m : m + j]:
                idx = b.index(v)
                edges.add((b[idx], a[idx]))
            elif v == a[m + j]:
                edges.add((a[m + j], b[m + j]))
            else:
                edges.add((v, v))
        rels[f"E_ver_{j}"] = edges | V_adj_Q

    # Verify every single relation is strictly binary!
    for rname, R in rels.items():
        assert len(R) > 0 and all(len(t) == 2 for t in R), f"{rname} not binary!"

    return H, k, s0, s1, s2, a, b, Q, valid_subset, rels


def verify_order_independent_semiproj_preserves_all(H, k, f_eval, rels) -> None:
    """Exhaustively check that an order-independent k-ary semiprojection f_eval (depending only
    on (u_0, frozenset(u))) preserves EVERY binary relation in rels across ALL 2xk matrices."""
    for rname, R in rels.items():
        p0_set = {t[0] for t in R}
        p1_set = {t[1] for t in R}
        if len(p0_set) < k and len(p1_set) < k:
            continue  # every row is non-injective by pigeonhole
        by0 = {x: [t for t in R if t[0] == x] for x in H}
        by1 = {y: [t for t in R if t[1] == y] for y in H}
        # Check every matrix where row 0 is injective (by symmetry of cols 2..k, canonical sorted tail suffices)
        if len(p0_set) >= k:
            for S in combinations(sorted(p0_set), k):
                for u0 in S:
                    u_canon = (u0,) + tuple(x for x in S if x != u0)
                    for cols in product(*(by0[x] for x in u_canon)):
                        r0 = tuple(c[0] for c in cols)
                        r1 = tuple(c[1] for c in cols)
                        assert (f_eval(r0), f_eval(r1)) in R, f"Failed {rname} (row0 inj) on {cols}"
        # Check every matrix where row 1 is injective
        if len(p1_set) >= k:
            for S in combinations(sorted(p1_set), k):
                for v0 in S:
                    v_canon = (v0,) + tuple(y for y in S if y != v0)
                    for cols in product(*(by1[y] for y in v_canon)):
                        r0 = tuple(c[0] for c in cols)
                        r1 = tuple(c[1] for c in cols)
                        assert (f_eval(r0), f_eval(r1)) in R, f"Failed {rname} (row1 inj) on {cols}"


def compute_collision_domains(H, rels, kp):
    """For every kp-subset S and first coordinate u0 in S, compute the exact intersection of
    all unary domains forced by collision matrices (and diagonal relations) in rels."""
    bin_info = []
    diag_sets = []
    for rname, R in rels.items():
        if rname.startswith("B0_"):
            continue
        if rname.startswith("D_"):
            diag_sets.append({t[0] for t in R})
            continue
        out_n = {x: {y for (a_, y) in R if a_ == x} for x in H}
        in_n = {y: {x for (x, b_) in R if b_ == y} for y in H}
        bin_info.append((out_n, in_n))

    non_triv = []
    for S in combinations(H, kp):
        S_set = set(S)
        for u0 in S:
            dom = set(H)
            for U in diag_sets:
                if S_set <= U:
                    dom &= U
            for out_n, in_n in bin_info:
                if all(out_n[x] for x in S):
                    for w in out_n[u0]:
                        all1 = all(len(out_n[x]) == 1 for x in S if x != u0)
                        imgs = [next(iter(out_n[x])) for x in S if x != u0] if all1 else []
                        if not (all1 and len(set(imgs)) == kp - 1 and w not in imgs):
                            dom &= in_n[w]
            if dom != {u0}:
                non_triv.append((u0, S, sorted(dom)))
    return non_triv


def suite_4_full_binary_reduction() -> None:
    # 4a. m = 1, q = 2 (n = 9, k = 5): YES checkerboard instance
    H, k, s0, s1, s2, a, b, Q, valid_subset, rels_yes = build_H_tile_binary(
        m=1, q=2, H_adj={(0, 1), (1, 0)}, V_adj={(0, 1), (1, 0)}, Q_start={0}, Q_right={1}, Q_acc={1}
    )
    assert len(H) == 9 and k == 5
    tiling_yes = {frozenset(valid_subset(x, y)): Q[(x + y) % 2] for x in range(2) for y in range(2)}

    def f_yes(t):
        if len(set(t)) == k and t[0] == s0:
            S = frozenset(t)
            if S in tiling_yes:
                return tiling_yes[S]
        return t[0]

    verify_order_independent_semiproj_preserves_all(H, k, f_yes, rels_yes)

    # 4b. m = 1, q = 2 (n = 9, k = 5): NO impossible 2x2 instance
    # H_adj = {(0, 1)}, V_adj = {(0, 0), (1, 0)}, Q_start = {0}, Q_right = {1}, Q_acc = {0}:
    # (0,0)=0 => (1,0)=1 => (1,1)=0; while (0,0)=0 => (0,1)=0 => (1,1)=1 (contradiction!)
    H, k, s0, s1, s2, a, b, Q, valid_subset, rels_no = build_H_tile_binary(
        m=1, q=2, H_adj={(0, 1)}, V_adj={(0, 0), (1, 0)}, Q_start={0}, Q_right={1}, Q_acc={0}
    )

    # Check ALL arities kp in {4, 5, 6, 7, 8, 9} for rels_no:
    for kp in range(4, len(H) + 1):
        nt = compute_collision_domains(H, rels_no, kp)
        if kp != 5:
            assert nt == [], f"Unexpected active pair at kp={kp}: {nt}"
        else:
            assert len(nt) == 4
            # Now run FULL exact SAT over ALL 4 * 4! = 96 active ordered 5-tuples (u_0=s0, tail perm of S(x,y)\{s0})
            # enforcing E_hor_0, E_ver_0, and corner diagonals D_start, D_right, D_acc!
            valid_list = [(x, y, valid_subset(x, y)) for x in range(2) for y in range(2)]
            active_tuples = []
            for x, y, S in valid_list:
                tail = sorted(S - {s0})
                for p in permutations(tail):
                    active_tuples.append((s0,) + p)
            tidx = {t: i for i, t in enumerate(active_tuples)}
            vals = [s0] + Q  # {0, 7, 8}
            g = Glucose4()

            def V_(i, val_i):
                return 1 + i * len(vals) + val_i

            for i, tup in enumerate(active_tuples):
                g.add_clause([V_(i, vi) for vi in range(len(vals))])
                for v1 in range(len(vals)):
                    for v2 in range(v1 + 1, len(vals)):
                        g.add_clause([-V_(i, v1), -V_(i, v2)])
            # Non-trivial: at least one active tuple != s0
            g.add_clause([-V_(i, 0) for i in range(len(active_tuples))])

            # Corner diagonals
            for dname in ("D_start", "D_right", "D_acc"):
                U = {t[0] for t in rels_no[dname]}
                for i, tup in enumerate(active_tuples):
                    if set(tup) <= U:
                        for vi, v in enumerate(vals):
                            if v not in U:
                                g.add_clause([-V_(i, vi)])

            # Horizontal & vertical relations
            for ename in ("E_hor_0", "E_ver_0"):
                R = rels_no[ename]
                out_map = {x: [y for (a_, y) in R if a_ == x] for x in H}
                for i, tup in enumerate(active_tuples):
                    if all(len(out_map[x]) == 1 for x in tup):
                        tup2 = tuple(out_map[x][0] for x in tup)
                        j = tidx[tup2]
                        for v1i, v1 in enumerate(vals):
                            outs = [V_(j, v2i) for v2i, v2 in enumerate(vals) if (v1, v2) in R]
                            g.add_clause([-V_(i, v1i)] + outs)
            assert not g.solve(), "NO instance unexpectedly admitted a 5-ary semiprojection!"
            g.delete()

    # 4c. m = 2, q = 2 (n = 13, k = 7, Corollary 2 instance):
    # Verify collision domains isolate EXACTLY 2^4 = 16 pairs at k'=7 and 0 at all other k' in {4..13},
    # and verify the explicit 7-ary checkerboard semiprojection preserves ALL non-B0 binary relations
    # (and B0 relations trivially hold by pigeonhole since 4 < 7)!
    H2, k2, s0, s1, s2, a2, b2, Q2, valid_subset2, rels2 = build_H_tile_binary(
        m=2, q=2, H_adj={(0, 1), (1, 0)}, V_adj={(0, 1), (1, 0)}, Q_start={0}, Q_right={1}, Q_acc={1}
    )
    assert len(H2) == 13 and k2 == 7
    for kp in range(4, len(H2) + 1):
        nt = compute_collision_domains(H2, rels2, kp)
        expected = 16 if kp == 7 else 0
        assert len(nt) == expected, f"m=2 kp={kp}: got {len(nt)}, expected {expected}"

    tiling2 = {frozenset(valid_subset2(x, y)): Q2[(x + y) % 2] for x in range(4) for y in range(4)}

    def f_yes2(t):
        if len(set(t)) == k2 and t[0] == s0:
            S = frozenset(t)
            if S in tiling2:
                return tiling2[S]
        return t[0]

    # Verify f_yes2 preserves all relations of rels2!
    # For non-B0 relations, check all matrices with an active row (and for E_noQ / E_noBoth, check every valid subset directly)
    for rname, R in rels2.items():
        if rname.startswith("B0_"):
            assert len({t[0] for t in R}) == 4 < k2 and len({t[1] for t in R}) == 4 < k2
            continue
        by0 = {x: [t for t in R if t[0] == x] for x in H2}
        by1 = {y: [t for t in R if t[1] == y] for y in H2}
        for S_fs in tiling2:
            u_canon = (s0,) + tuple(sorted(S_fs - {s0}))
            if all(by0[x] for x in u_canon):
                for cols in product(*(by0[x] for x in u_canon)):
                    r0 = tuple(c[0] for c in cols)
                    r1 = tuple(c[1] for c in cols)
                    assert (f_yes2(r0), f_yes2(r1)) in R, f"m=2 failed {rname} row0 on {cols}"
            if all(by1[y] for y in u_canon):
                for cols in product(*(by1[y] for y in u_canon)):
                    r0 = tuple(c[0] for c in cols)
                    r1 = tuple(c[1] for c in cols)
                    assert (f_yes2(r0), f_yes2(r1)) in R, f"m=2 failed {rname} row1 on {cols}"


def main() -> None:
    suite_1_b0_4_rigidity()
    suite_2_generalized_swierczkowski()
    suite_3_ntm_to_exptile()
    suite_4_full_binary_reduction()
    print("PASS")


if __name__ == "__main__":
    main()
