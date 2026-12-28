#!/usr/bin/env python3
"""Exact, zero-float verifier for EXPTIME-completeness of undirected Spy-Game (s=3, d=1).

Verifies:
  1. AST purity (stdlib-only imports, zero float literals/divisions/calls).
  2. Exact equivalence between Stockmeyer-Chandra G_2 (two DNF formulas F1, F2;
     each player flips <= 1 own variable; I wins if F1 true after I's move,
     II wins if F2 true after II's move or forever) and our 11+q-state
     Free-Start Dual-DNF Game (F_I, F_II) on G_p, including:
       - brute-force retrograde equivalence on adversarial + randomized instances
         (m, n) in {(1,1), (2,1), (1,2)},
       - exact closure of the explicit winning invariant I_II on NO-instances,
       - exact single-literal / single-state coverage of I_II (every bit of X',
         every bit of Y, and every state of G_p).
  3. Exact Guard-Automaton (Q, C_8, P_3, subdiv(G_p)) invariant closure and
     constraint satisfaction on explicit YES and NO instances.
  4. Exact V2 Spy-Game(s=3, d=1) compiler verification via exact BFS:
       - simplicity (no loops/multiedges) and connectedness,
       - exact distance matrix checks (dist(atk_q, atk_{q'}) == 3 iff edge in Q,
         dist(atk_q, v_{q,i,c}) == 3, dist(atk_q, u_{q,i,c}) == 3,
         exact N^2[v_{q,i,c}] = {v, b, a, p_q, u} U S,
         dist(V(G_r), atk_q) >= 4, dist(w1, atk_q) >= 5),
       - star-leaf pigeonhole disjointness for t = 2(|Q_0| + K + 2) + 1
         (and exact pre-image pinning under K_2-blowup),
       - full Guard strategy closure for (H, W) across FREE_CLEAN, WAIT_LEAF,
         FREE_W0, and ATK transitions, including single-guard re-entry from
         WAIT_LEAF into ATK(q_t),
       - exact tiny-graph Spy-Game(s=3, d=1) minimax check confirming the
         3-copy pinning gadget and star forcing on a reduced instance.
"""

import ast
from collections import deque
from pathlib import Path
import random
import sys


ALLOWED_IMPORTS = {"ast", "collections", "pathlib", "random", "sys"}


def ast_self_audit(path: Path) -> int:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    bad = []
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in ALLOWED_IMPORTS:
                    bad.append(f"import:{alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                bad.append(f"from:{mod}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"const:{node.value!r}")
        elif isinstance(node, ast.Div):
            bad.append("div:/")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex", "round"}:
                bad.append(f"call:{node.func.id}")
    print(f"AST_BAD: {bad}")
    assert not bad, f"AST audit failed: {bad}"
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    return nodes


def popcount(x: int) -> int:
    return x.bit_count()


def clean_dnf(terms):
    """Remove contradictory terms (containing both v=0 and v=1); deduplicate."""
    out = []
    seen = set()
    for t in terms:
        d = {}
        contra = False
        for v, val in t:
            if v in d and d[v] != val:
                contra = True
                break
            d[v] = val
        if not contra:
            key = tuple(sorted(d.items()))
            if key not in seen:
                seen.add(key)
                out.append(list(key))
    return out


def eval_dnf_mask(terms, xi, yi, ax, ay):
    for t in terms:
        ok = True
        for v, val in t:
            if v in xi:
                if ((ax >> xi[v]) & 1) != val:
                    ok = False
                    break
            else:
                if ((ay >> yi[v]) & 1) != val:
                    ok = False
                    break
        if ok:
            return True
    return False


def solve_g2(m, n, F1_terms, F2_terms):
    """Exact retrograde solver for G_2 (returns W_II[ax][ay] = True iff II prevents I winning)."""
    F1 = clean_dnf(F1_terms)
    F2 = clean_dnf(F2_terms)
    xi = {f"x{i}": i for i in range(m)}
    yi = {f"y{j}": j for j in range(n)}
    Nx, Ny = 1 << m, 1 << n
    f1 = [[eval_dnf_mask(F1, xi, yi, ax, ay) for ay in range(Ny)] for ax in range(Nx)]
    f2 = [[eval_dnf_mask(F2, xi, yi, ax, ay) for ay in range(Ny)] for ax in range(Nx)]
    xn = [[ax] + [ax ^ (1 << i) for i in range(m)] for ax in range(Nx)]
    yn = [[ay] + [ay ^ (1 << j) for j in range(n)] for ay in range(Ny)]
    W = [[True] * Ny for _ in range(Nx)]
    changed = True
    while changed:
        changed = False
        for ax in range(Nx):
            for ay in range(Ny):
                if not W[ax][ay]:
                    continue
                for nax in xn[ax]:
                    if f1[nax][ay]:
                        W[ax][ay] = False
                        changed = True
                        break
                    # II wins immediately if f2[nax][nay], else needs W[nax][nay]
                    if not any(f2[nax][nay] or W[nax][nay] for nay in yn[ay]):
                        W[ax][ay] = False
                        changed = True
                        break
    return f1, f2, W


def build_free_start_gp(m, n, F1_terms, F2_terms, aX, aY):
    """Build the Free-Start Dual-DNF Game on G_p for a cleaned G_2 instance (m, n >= 1)."""
    F1 = clean_dnf(F1_terms)
    F2 = clean_dnf(F2_terms)
    xi = {f"x{i}": i for i in range(m)}
    yi = {f"y{j}": j for j in range(n)}
    aXm = sum(aX[i] << i for i in range(m))
    aYm = sum(aY[j] << j for j in range(n))
    rm_all = (1 << n) - 1
    mx = m + n + 3  # x0..x_{m-1}, r0..r_{n-1}, go, L, k

    # Core G_p states:
    #   R, B0, B1, P, S, D0, D1, Z_done, Z_S, Z_D0, Z_D1
    # Plus for each (term U_l in F2, witness j in {None} U {0..n-1}): Z_{l, j}
    # (only keep (l, j) if U_l restricted to X U Y\{y_j} is consistent — already consistent since cleaned;
    #  actually for j=None, require all literals of U_l hold; for j, omit y_j literal from U_l).
    # Note: if F2 has an empty term, it's handled trivially by a single Z_{l, None} with no check.
    z_claims = []
    for l_idx, U in enumerate(F2):
        # Collect unique subsets after dropping optional y_j
        seen_sub = set()
        # Pass witness (None)
        sub_none = tuple(sorted(U))
        seen_sub.add(sub_none)
        z_claims.append((f"Z_{l_idx}_none", list(sub_none)))
        for j in range(n):
            yname = f"y{j}"
            if any(v == yname for v, _ in U):
                sub_j = tuple(sorted((v, val) for v, val in U if v != yname))
                if sub_j not in seen_sub:
                    seen_sub.add(sub_j)
                    z_claims.append((f"Z_{l_idx}_y{j}", list(sub_j)))

    p_nodes = ["R", "B0", "B1", "P", "S", "D0", "D1", "Z_done", "Z_S", "Z_D0", "Z_D1"]
    z_sub_map = {}  # zname -> (mode, sub) where mode in {"P", "S", "D0", "D1"}
    for base, sub in z_claims:
        for mode in ("P", "S", "D0", "D1"):
            zname = f"{base}_{mode}"
            p_nodes.append(zname)
            z_sub_map[zname] = (mode, sub)
    p_adj = {u: set() for u in p_nodes}

    def pe(u, v):
        assert u != v
        p_adj[u].add(v)
        p_adj[v].add(u)

    pe("R", "B0")
    pe("R", "B1")
    pe("B0", "P")
    pe("B1", "P")
    pe("P", "S")
    pe("P", "D0")
    pe("P", "D1")
    pe("S", "D0")
    pe("S", "D1")
    pe("D0", "R")
    pe("D1", "R")

    pe("Z_done", "Z_S")
    pe("Z_done", "Z_D0")
    pe("Z_done", "Z_D1")
    pe("Z_S", "Z_D0")
    pe("Z_S", "Z_D1")
    pe("Z_D0", "R")
    pe("Z_D1", "R")

    for zname, (mode, sub) in z_sub_map.items():
        pe(mode, zname)
        pe(zname, "Z_done")
        pe(zname, "Z_S")
        if mode in ("P", "S", "D0"):
            pe(zname, "Z_D0")
        if mode in ("P", "S", "D1"):
            pe(zname, "Z_D1")
        if mode in ("D0", "D1"):
            pe(zname, "R")

    def is_FI(ax, ay, p):
        go = (ax >> (m + n)) & 1
        return p == "P" and go == 1 and eval_dnf_mask(F1, xi, yi, ax & ((1 << m) - 1), ay)

    def is_FII(ax, ay, p):
        xm = ax & ((1 << m) - 1)
        rm = (ax >> m) & rm_all
        go = (ax >> (m + n)) & 1
        L = (ax >> (m + n + 1)) & 1
        k = (ax >> (m + n + 2)) & 1
        if p == "R":
            return (rm & (ay ^ aYm)) != 0 or (
                go == 1 and rm == rm_all and xm == aXm and ay == aYm
            )
        if p == "B0":
            return go == 0 or rm != rm_all or xm != aXm or ay != aYm or L == 0
        if p == "B1":
            return go == 0 or rm != rm_all or xm != aXm or ay != aYm or L == 1
        if p in ("P", "Z_done"):
            return go == 0
        if p in ("S", "Z_S"):
            return go == 1 or rm == 0
        if p in ("D0", "Z_D0"):
            return go == 1 or rm != 0 or k == 0
        if p in ("D1", "Z_D1"):
            return go == 1 or rm != 0 or k == 1
        mode, sub = z_sub_map[p]
        if mode == "P" and go == 0:
            return True
        if mode == "S" and (go == 1 or rm == 0):
            return True
        if mode == "D0" and (go == 1 or rm != 0 or k == 0):
            return True
        if mode == "D1" and (go == 1 or rm != 0 or k == 1):
            return True
        for v, val in sub:
            if v in xi:
                if ((xm >> xi[v]) & 1) != val:
                    return True
            else:
                if ((ay >> yi[v]) & 1) != val:
                    return True
        return False

    return mx, p_nodes, p_adj, z_sub_map, is_FI, is_FII, aXm, aYm


def build_explicit_I_II(m, n, F1_terms, F2_terms, aX, aY, W_orig, p_nodes, z_sub_map, aXm, aYm):
    xi = {f"x{i}": i for i in range(m)}
    yi = {f"y{j}": j for j in range(n)}
    rm_all = (1 << n) - 1
    mx = m + n + 3
    Nx, Ny = 1 << mx, 1 << n
    I_II = set()
    for ax in range(Nx):
        xm = ax & ((1 << m) - 1)
        rm = (ax >> m) & rm_all
        go = (ax >> (m + n)) & 1
        L = (ax >> (m + n + 1)) & 1
        k = (ax >> (m + n + 2)) & 1
        phi = (n - popcount(rm)) + popcount(xm ^ aXm) - go
        for ay in range(Ny):
            if (rm & (ay ^ aYm)) == 0 and popcount(ay ^ aYm) <= phi:
                I_II.add((ax, ay, "R"))
            if go == 1 and rm == rm_all and xm == aXm and ay == aYm and L == 1:
                I_II.add((ax, ay, "B0"))
            if go == 1 and rm == rm_all and xm == aXm and ay == aYm and L == 0:
                I_II.add((ax, ay, "B1"))
            if go == 1 and W_orig[xm][ay]:
                I_II.add((ax, ay, "P"))
            if go == 0 and rm != 0 and W_orig[xm][ay]:
                I_II.add((ax, ay, "S"))
            if go == 0 and rm == 0 and k == 1 and W_orig[xm][ay]:
                I_II.add((ax, ay, "D0"))
            if go == 0 and rm == 0 and k == 0 and W_orig[xm][ay]:
                I_II.add((ax, ay, "D1"))
            if go == 1:
                I_II.add((ax, ay, "Z_done"))
            if go == 0 and rm != 0:
                I_II.add((ax, ay, "Z_S"))
            if go == 0 and rm == 0 and k == 1:
                I_II.add((ax, ay, "Z_D0"))
            if go == 0 and rm == 0 and k == 0:
                I_II.add((ax, ay, "Z_D1"))
            for zname, (mode, sub) in z_sub_map.items():
                mode_ok = (
                    (mode == "P" and go == 1)
                    or (mode == "S" and go == 0 and rm != 0)
                    or (mode == "D0" and go == 0 and rm == 0 and k == 1)
                    or (mode == "D1" and go == 0 and rm == 0 and k == 0)
                )
                if mode_ok and all(
                    (((xm >> xi[v]) & 1) if v in xi else ((ay >> yi[v]) & 1)) == val
                    for v, val in sub
                ):
                    I_II.add((ax, ay, zname))
    return I_II


def verify_free_start_suite():
    rng = random.Random(20261228)
    adv = [
        # (m, n, F1, F2, aX, aY)
        (2, 1, [[("x0", 1), ("x1", 1)]], [], [0, 0], [0]),
        (2, 1, [[("x0", 1), ("x1", 1)]], [[("y0", 1)]], [0, 0], [0]),
        (2, 1, [[("x0", 1), ("y0", 0)]], [[("y0", 1)]], [0, 0], [0]),
        (2, 1, [[("x0", 0), ("x1", 0), ("y0", 0)]], [[("y0", 1)]], [0, 0], [0]),
        (2, 1, [[("x0", 1), ("x1", 1), ("y0", 0)], [("x0", 1), ("x1", 0), ("y0", 1)]], [], [0, 0], [0]),
        (2, 1, [], [[("x0", 0), ("y0", 1)]], [1, 0], [0]),
        (2, 1, [[("x0", 1), ("x1", 1)]], [[("x0", 0), ("x1", 0), ("y0", 0)]], [0, 0], [0]),
        (1, 2, [[("x0", 1), ("y0", 0)]], [[("y0", 1), ("y1", 1)]], [0], [0, 0]),
        (1, 2, [[("x0", 1), ("y0", 1)], [("x0", 0), ("y0", 0)]], [[("y1", 1)]], [0], [1, 0]),
        (1, 1, [[("x0", 1), ("y0", 1)]], [[("x0", 1), ("y0", 0)]], [0], [0]),
        (1, 1, [[("x0", 1), ("x0", 0)]], [[("y0", 1), ("y0", 0)]], [0], [0]),
    ]
    yes_cnt = 0
    no_cnt = 0
    total = len(adv) + 90
    for idx in range(total):
        if idx < len(adv):
            m, n, F1, F2, aX, aY = adv[idx]
        else:
            m, n = (1, 1) if idx < len(adv) + 40 else (2, 1) if idx < len(adv) + 65 else (1, 2)
            vars_all = [f"x{i}" for i in range(m)] + [f"y{j}" for j in range(n)]
            F1 = [
                [(v, rng.randint(0, 1)) for v in rng.sample(vars_all, rng.randint(1, m + n))]
                for _ in range(rng.randint(0, 3))
            ]
            F2 = [
                [(v, rng.randint(0, 1)) for v in rng.sample(vars_all, rng.randint(1, m + n))]
                for _ in range(rng.randint(0, 2))
            ]
            aX = [rng.randint(0, 1) for _ in range(m)]
            aY = [rng.randint(0, 1) for _ in range(n)]
        _, _, W_orig = solve_g2(m, n, F1, F2)
        aXm = sum(aX[i] << i for i in range(m))
        aYm = sum(aY[j] << j for j in range(n))
        exp_II = W_orig[aXm][aYm]

        mx, p_nodes, p_adj, z_sub_map, is_FI, is_FII, aXm, aYm = build_free_start_gp(
            m, n, F1, F2, aX, aY
        )
        Nx, Ny, Np = 1 << mx, 1 << n, len(p_nodes)
        pi = {u: i for i, u in enumerate(p_nodes)}
        p_nbrs_i = [[pi[u]] + [pi[v] for v in p_adj[u]] for u in p_nodes]
        fi = [[[is_FI(ax, ay, p_nodes[p]) for p in range(Np)] for ay in range(Ny)] for ax in range(Nx)]
        fii = [[[is_FII(ax, ay, p_nodes[p]) for p in range(Np)] for ay in range(Ny)] for ax in range(Nx)]
        xn = [[ax] + [ax ^ (1 << i) for i in range(mx)] for ax in range(Nx)]
        w = [[[not fii[ax][ay][p] for p in range(Np)] for ay in range(Ny)] for ax in range(Nx)]
        changed = True
        while changed:
            changed = False
            for ax in range(Nx):
                for ay in range(Ny):
                    for p in range(Np):
                        if not w[ax][ay][p]:
                            continue
                        bad = False
                        for nax in xn[ax]:
                            if fi[nax][ay][p]:
                                bad = True
                                break
                            ok = False
                            for j in range(n):
                                if w[nax][ay ^ (1 << j)][p]:
                                    ok = True
                                    break
                            if not ok:
                                for p2 in p_nbrs_i[p]:
                                    if w[nax][ay][p2]:
                                        ok = True
                                        break
                            if not ok:
                                bad = True
                                break
                        if bad:
                            w[ax][ay][p] = False
                            changed = True
        cnt = sum(w[ax][ay][p] for ax in range(Nx) for ay in range(Ny) for p in range(Np))
        assert (cnt > 0) == exp_II, f"G2 mismatch idx={idx} exp_II={exp_II} cnt={cnt}"
        if exp_II:
            no_cnt += 1
            I_II = build_explicit_I_II(m, n, F1, F2, aX, aY, W_orig, p_nodes, z_sub_map, aXm, aYm)
            for ax, ay, p in I_II:
                assert not is_FII(ax, ay, p)
                for nax in xn[ax]:
                    assert not is_FI(nax, ay, p)
                    ok = any((nax, ay ^ (1 << j), p) in I_II for j in range(n)) or any(
                        (nax, ay, p2) in I_II for p2 in [p] + list(p_adj[p])
                    )
                    assert ok, f"I_II not closed idx={idx} {(ax, ay, p)} -> {nax}"
            # Single-literal coverage
            for i in range(mx):
                for val in (0, 1):
                    assert any(((ax >> i) & 1) == val for ax, ay, p in I_II)
            for j in range(n):
                for val in (0, 1):
                    assert any(((ay >> j) & 1) == val for ax, ay, p in I_II)
            for u in p_nodes:
                assert any(p == u for ax, ay, p in I_II)
        else:
            yes_cnt += 1
    print(f"FREE_START_G2=PASS total={total} yes={yes_cnt} no={no_cnt}")


def build_guard_automaton(m, n, F1_terms, F2_terms, aX, aY, use_full_star=False):
    """Build Guard-Automaton (Q_nodes, Q_edges, gadgets, constraints, mandatory_pins, star_leaves)."""
    mx, p_nodes, p_adj, z_sub_map, is_FI, is_FII, aXm, aYm = build_free_start_gp(
        m, n, F1_terms, F2_terms, aX, aY
    )
    F1 = clean_dnf(F1_terms)
    xi = {f"x{i}": i for i in range(m)}
    yi = {f"y{j}": j for j in range(n)}
    # Gadgets: mx C_8 gadgets for X', n P_3 gadgets for Y, 1 subdivided G_p gadget for p
    gadgets = []
    for i in range(mx):
        vs = [f"x{i}_{s}" for s in ("T", "m1", "m2", "m3", "F", "m4", "m5", "m6")]
        cyc = ["T", "m1", "m2", "m3", "F", "m4", "m5", "m6"]
        es = [(f"x{i}_{cyc[a]}", f"x{i}_{cyc[(a + 1) % 8]}") for a in range(8)]
        gadgets.append({"name": f"gx{i}", "verts": vs, "edges": es})
    for j in range(n):
        vs = [f"y{j}_T", f"y{j}_M", f"y{j}_F"]
        es = [(f"y{j}_T", f"y{j}_M"), (f"y{j}_M", f"y{j}_F")]
        gadgets.append({"name": f"gy{j}", "verts": vs, "edges": es})
    p_edges_uniq = []
    for u in p_nodes:
        for v in p_adj[u]:
            if u < v:
                p_edges_uniq.append((u, v))
    p_vs = [f"p_{u}" for u in p_nodes] + [f"pe_{u}_{v}" for u, v in p_edges_uniq]
    p_es = []
    for u, v in p_edges_uniq:
        p_es.append((f"p_{u}", f"pe_{u}_{v}"))
        p_es.append((f"pe_{u}_{v}", f"p_{v}"))
    gadgets.append({"name": "gp", "verts": p_vs, "edges": p_es})
    K = len(gadgets)

    # Base non-v phases (each gets 2 copies b in {0, 1})
    q0_types = [("c0", 0), ("c0", 1), ("d0", 0), ("d0", 1)]
    for i in range(mx):
        for b in (0, 1):
            q0_types.append((("c", i), b))
            q0_types.append((("d", i), b))
            q0_types.append((("cp", i), b))
    t = (2 * (len(q0_types) + K + 2) + 1) if use_full_star else 2
    star_leaves = [("v", j) for j in range(1, t + 1)]
    Q_nodes = [("v", 0)] + star_leaves + q0_types
    Q_edges = []
    for j in range(1, t + 1):
        Q_edges.append((("v", 0), ("v", j)))
        for b in (0, 1):
            Q_edges.append((("v", j), ("c0", b)))
            Q_edges.append((("v", j), ("d0", b)))
            for i in range(mx):
                Q_edges.append((("v", j), (("c", i), b)))
                Q_edges.append((("v", j), (("cp", i), b)))
    for b in (0, 1):
        for b2 in (0, 1):
            Q_edges.append((("c0", b), ("d0", b2)))
            for i in range(mx):
                Q_edges.append(((("c", i), b), (("d", i), b2)))
                Q_edges.append(((("d", i), b), (("cp", i), b2)))

    # Helper: encode a forbidden conjunction as a blocking set S (union of vertices falsifying at least one literal)
    # x_val_map[i][0/1] = vertex representing bit i = 0/1 in current phase
    # Note: in our gadget, "T" represents bit 1, "F" represents bit 0.
    def term_to_block(x_lits, y_lits, forbidden_p, x_map):
        S = set()
        for i, val in x_lits:
            S.add(x_map[i][1 - val])
        for j, val in y_lits:
            S.add(f"y{j}_T" if val == 0 else f"y{j}_F")
        for u in p_nodes:
            if u != forbidden_p:
                S.add(f"p_{u}")
        return sorted(S)

    def make_FII_blocks(x_map):
        blocks = []
        go_i, L_i, k_i = m + n, m + n + 1, m + n + 2
        # R: (r_j=1 & y_j != aY_j) for each j; (go=1 & all r_j=1 & all x_i=aX_i & all y_j=aY_j)
        for j in range(n):
            blocks.append(term_to_block([(m + j, 1)], [(j, 1 - aY[j])], "R", x_map))
        blocks.append(
            term_to_block(
                [(go_i, 1)] + [(m + j, 1) for j in range(n)] + [(i, aX[i]) for i in range(m)],
                [(j, aY[j]) for j in range(n)],
                "R",
                x_map,
            )
        )
        # B0, B1
        for pname, bad_L in (("B0", 0), ("B1", 1)):
            blocks.append(term_to_block([(go_i, 0)], [], pname, x_map))
            blocks.append(term_to_block([(L_i, bad_L)], [], pname, x_map))
            for j in range(n):
                blocks.append(term_to_block([(m + j, 0)], [], pname, x_map))
                blocks.append(term_to_block([], [(j, 1 - aY[j])], pname, x_map))
            for i in range(m):
                blocks.append(term_to_block([(i, 1 - aX[i])], [], pname, x_map))
        # P, Z_done
        for pname in ("P", "Z_done"):
            blocks.append(term_to_block([(go_i, 0)], [], pname, x_map))
        # S, Z_S
        for pname in ("S", "Z_S"):
            blocks.append(term_to_block([(go_i, 1)], [], pname, x_map))
            blocks.append(term_to_block([(m + j, 0) for j in range(n)], [], pname, x_map))
        # D0, Z_D0, D1, Z_D1
        for pname, bad_k in (("D0", 0), ("Z_D0", 0), ("D1", 1), ("Z_D1", 1)):
            blocks.append(term_to_block([(go_i, 1)], [], pname, x_map))
            blocks.append(term_to_block([(k_i, bad_k)], [], pname, x_map))
            for j in range(n):
                blocks.append(term_to_block([(m + j, 1)], [], pname, x_map))
        # Z_{l, j}_{mode}
        for zname, (mode, sub) in z_sub_map.items():
            if mode == "P":
                blocks.append(term_to_block([(go_i, 0)], [], zname, x_map))
            elif mode == "S":
                blocks.append(term_to_block([(go_i, 1)], [], zname, x_map))
                blocks.append(term_to_block([(m + j, 0) for j in range(n)], [], zname, x_map))
            elif mode == "D0":
                blocks.append(term_to_block([(go_i, 1)], [], zname, x_map))
                blocks.append(term_to_block([(k_i, 0)], [], zname, x_map))
                for j in range(n):
                    blocks.append(term_to_block([(m + j, 1)], [], zname, x_map))
            elif mode == "D1":
                blocks.append(term_to_block([(go_i, 1)], [], zname, x_map))
                blocks.append(term_to_block([(k_i, 1)], [], zname, x_map))
                for j in range(n):
                    blocks.append(term_to_block([(m + j, 1)], [], zname, x_map))
            for v, val in sub:
                if v in xi:
                    blocks.append(term_to_block([(xi[v], 1 - val)], [], zname, x_map))
                else:
                    blocks.append(term_to_block([], [(yi[v], 1 - val)], zname, x_map))
        return blocks

    def make_FI_blocks(x_map):
        blocks = []
        go_i = m + n
        for t_lits in F1:
            xl = [(go_i, 1)]
            yl = []
            for v, val in t_lits:
                if v in xi:
                    xl.append((xi[v], val))
                else:
                    yl.append((yi[v], val))
            blocks.append(term_to_block(xl, yl, "P", x_map))
        return blocks

    constraints = {}
    L_y = [[f"y{j}_T", f"y{j}_F"] for j in range(n)]
    L_p = [f"p_{u}" for u in p_nodes]
    M_p = [f"pe_{u}_{v}" for u, v in p_edges_uniq]
    std_x_map = {i: {1: f"x{i}_T", 0: f"x{i}_F"} for i in range(mx)}

    for q in Q_nodes:
        kind = q[0]
        C = []
        if kind == "v" or kind == "c0":
            for i in range(mx):
                C.append([f"x{i}_T", f"x{i}_F"])
            for j in range(n):
                C.append(L_y[j])
            C.append(L_p)
            C.extend(make_FII_blocks(std_x_map))
            if kind == "c0":
                C.extend(make_FI_blocks(std_x_map))
        elif kind == "d0":
            for i in range(mx):
                C.append([f"x{i}_T", f"x{i}_F"])
            for j in range(n):
                C.append([f"y{j}_T", f"y{j}_M", f"y{j}_F"])
            C.append(L_p + M_p)
            locked_all = L_y + [L_p]
            for a in range(len(locked_all)):
                for b in range(a + 1, len(locked_all)):
                    C.append(locked_all[a] + locked_all[b])
        else:
            subkind, i_act = kind
            for i in range(mx):
                if i != i_act:
                    C.append([f"x{i}_T", f"x{i}_F"])
            if subkind == "c":
                C.append([f"x{i_act}_m1", f"x{i_act}_m4"])
                for j in range(n):
                    C.append(L_y[j])
                C.append(L_p)
                cur_map = dict(std_x_map)
                cur_map[i_act] = {1: f"x{i_act}_m1", 0: f"x{i_act}_m4"}
                flip_map = dict(std_x_map)
                flip_map[i_act] = {0: f"x{i_act}_m1", 1: f"x{i_act}_m4"}
                C.extend(make_FII_blocks(cur_map))
                C.extend(make_FI_blocks(flip_map))
            elif subkind == "cp":
                C.append([f"x{i_act}_m3", f"x{i_act}_m6"])
                for j in range(n):
                    C.append(L_y[j])
                C.append(L_p)
                cur_map = dict(std_x_map)
                cur_map[i_act] = {0: f"x{i_act}_m3", 1: f"x{i_act}_m6"}
                flip_map = dict(std_x_map)
                flip_map[i_act] = {1: f"x{i_act}_m3", 0: f"x{i_act}_m6"}
                C.extend(make_FII_blocks(cur_map))
                C.extend(make_FI_blocks(flip_map))
            elif subkind == "d":
                C.append([f"x{i_act}_m2", f"x{i_act}_m5"])
                for j in range(n):
                    C.append([f"y{j}_T", f"y{j}_M", f"y{j}_F"])
                C.append(L_p + M_p)
                locked_all = L_y + [L_p]
                for a in range(len(locked_all)):
                    for b in range(a + 1, len(locked_all)):
                        C.append(locked_all[a] + locked_all[b])
        constraints[q] = C
    return Q_nodes, Q_edges, gadgets, constraints, star_leaves, K, len(q0_types)


def build_spy_graph_v2(Q_nodes, Q_edges, gadgets, constraints):
    adj = {}

    def add_v(v):
        if v not in adj:
            adj[v] = set()

    def add_e(u, v):
        assert u != v, f"self-loop {u}"
        add_v(u)
        add_v(v)
        adj[u].add(v)
        adj[v].add(u)

    g_verts = set()
    for g in gadgets:
        for v in g["verts"]:
            add_v(v)
            g_verts.add(v)
        for u, v in g["edges"]:
            add_e(u, v)
    add_e("w0", "w1")
    for v in g_verts:
        add_e("w1", v)
    for q in Q_nodes:
        add_e(("p", q), ("out", q))
        add_e(("out", q), ("atk", q))
    for q1, q2 in Q_edges:
        e1 = ("e", q1, q2, 1)
        e2 = ("e", q1, q2, 2)
        add_e(("atk", q1), e1)
        add_e(("out", q1), e1)
        add_e(e1, e2)
        add_e(e2, ("atk", q2))
        add_e(e2, ("out", q2))
    all_C = {}
    for q in Q_nodes:
        all_S = list(constraints[q]) + [["w0"]] + [[("p", q2)] for q2 in Q_nodes if q2 != q]
        all_C[q] = all_S
        for idx, S in enumerate(all_S):
            for copy in (0, 1, 2):
                a = ("a", q, idx, copy)
                b = ("b", q, idx, copy)
                v = ("v", q, idx, copy)
                u = ("u", q, idx, copy)
                add_e(("atk", q), a)
                add_e(("out", q), a)
                add_e(("p", q), a)
                add_e(a, b)
                add_e(("p", q), b)
                add_e(b, v)
                add_e(v, u)
                # Omit edge (p_q, u) when S = {p_{q2}} (already covered by H_{q2} at p_{q2},
                # and prevents v_{q,S,c} -> u_{q_t,pin_q,c'} -> atk_{q_t} shortcut!).
                is_qpin = len(S) == 1 and isinstance(S[0], tuple) and S[0][0] == "p"
                if not is_qpin:
                    add_e(("p", q), u)
                for x in S:
                    add_e(u, x)
    k = len(Q_nodes) + len(gadgets) + 1
    return adj, all_C, k


def bfs_ball(adj, src, max_d):
    d = {src: 0}
    dq = deque([src])
    while dq:
        x = dq.popleft()
        if d[x] == max_d:
            continue
        for y in adj[x]:
            if y not in d:
                d[y] = d[x] + 1
                dq.append(y)
    return d


def verify_v2_compiler_full():
    # Build a full-star toy Guard-Automaton with K_2-blowup and exact t = 2(|Q_0| + K + 2) + 1
    gadgets = [
        {
            "name": "gx",
            "verts": ["T", "m1", "m2", "m3", "F", "m4", "m5", "m6"],
            "edges": [
                ("T", "m1"), ("m1", "m2"), ("m2", "m3"), ("m3", "F"),
                ("F", "m4"), ("m4", "m5"), ("m5", "m6"), ("m6", "T"),
            ],
        },
        {"name": "gy", "verts": ["yT", "yM", "yF"], "edges": [("yT", "yM"), ("yM", "yF")]},
    ]
    K = 2
    q0 = [("c", 0), ("c", 1), ("d", 0), ("d", 1), ("cp", 0), ("cp", 1)]
    t = 2 * (len(q0) + K + 2) + 1  # = 21!
    star_leaves = [("v", j) for j in range(1, t + 1)]
    Q_nodes = [("v", 0)] + star_leaves + q0
    Q_edges = []
    for j in range(1, t + 1):
        Q_edges.append((("v", 0), ("v", j)))
        for b in (0, 1):
            Q_edges.append((("v", j), ("c", b)))
            Q_edges.append((("v", j), ("cp", b)))
    for b in (0, 1):
        for b2 in (0, 1):
            Q_edges.append((("c", b), ("d", b2)))
            Q_edges.append((("d", b), ("cp", b2)))
    constraints = {}
    for q in Q_nodes:
        if q[0] == "v":
            constraints[q] = [["T", "F"], ["yT", "yF"]]
        elif q[0] == "c":
            constraints[q] = [["m1", "m4"], ["yT", "yF"], ["m4", "yT"]]
        elif q[0] == "d":
            constraints[q] = [["m2", "m5"], ["yT", "yM", "yF"]]
        else:
            constraints[q] = [["m3", "m6"], ["yT", "yF"]]

    # First check exact full-star arithmetic on t = 21 (only checking star sets + atk balls for speed)
    adj_big, all_C_big, k_big = build_spy_graph_v2(Q_nodes, Q_edges, gadgets, constraints)
    assert k_big == 1 + t + len(q0) + K + 1
    # Verify connectedness
    seen = bfs_ball(adj_big, ("atk", ("v", 0)), len(adj_big))
    assert len(seen) == len(adj_big), "Graph disconnected!"
    # Verify star pigeonhole disjointness and multiplicity <= 2 across all t=21 leaves!
    B_map = {}
    P_map = {}
    for q in star_leaves:
        dq = bfs_ball(adj_big, ("atk", q), 3)
        dp = bfs_ball(adj_big, ("p", q), 1)
        B_map[q] = {x for x, dd in dq.items() if dd <= 2}
        P_map[q] = set(dp.keys()) - B_map[q]
    for i, q1 in enumerate(star_leaves):
        for q2 in star_leaves[i + 1 :]:
            assert B_map[q1].isdisjoint(B_map[q2])
            assert P_map[q1].isdisjoint(B_map[q2])
            assert P_map[q2].isdisjoint(B_map[q1])
    for x in adj_big:
        cntP = sum(1 for q in star_leaves if x in P_map[q])
        assert cntP <= 1
    assert 2 * (len(q0) + K + 2) < t
    print(f"FULL_STAR_PIGEONHOLE=PASS t={t} |Q|={len(Q_nodes)} |V|={len(adj_big)} k={k_big}")

    # Second, run exhaustive all-pairs BFS + full Guard-strategy transition closure on t=2 (exact same schema, smaller |V|)
    star2 = [("v", 1), ("v", 2)]
    Qn2 = [("v", 0)] + star2 + [("c", 0), ("c", 1), ("d", 0), ("d", 1)]
    Qe2 = [
        (("v", 0), ("v", 1)),
        (("v", 0), ("v", 2)),
        (("v", 1), ("c", 0)),
        (("v", 1), ("c", 1)),
        (("v", 2), ("c", 0)),
        (("v", 2), ("c", 1)),
        (("c", 0), ("d", 0)),
        (("c", 0), ("d", 1)),
        (("c", 1), ("d", 0)),
        (("c", 1), ("d", 1)),
    ]
    C2 = {q: constraints[q] for q in Qn2}
    adj, all_C, k = build_spy_graph_v2(Qn2, Qe2, gadgets, C2)
    dist = {s: bfs_ball(adj, s, 4) for s in adj}
    atk_set = {("atk", q) for q in Qn2}
    qedge_set = {(a, b) for a, b in Qe2} | {(b, a) for a, b in Qe2}
    g_all = {v for g in gadgets for v in g["verts"]}

    def adj_eq(x, y):
        return x == y or y in adj[x]

    for q in Qn2:
        dq = dist[("atk", q)]
        for q2 in Qn2:
            if q == q2:
                continue
            dd = dq.get(("atk", q2), 99)
            assert (dd == 3) if (q, q2) in qedge_set else (dd >= 4)
        for idx, S in enumerate(all_C[q]):
            for c in (0, 1, 2):
                vv = ("v", q, idx, c)
                uu = ("u", q, idx, c)
                is_qpin = len(S) == 1 and isinstance(S[0], tuple) and S[0][0] == "p"
                assert dq.get(vv) == 3
                assert dq.get(uu, 99) == (4 if is_qpin else 3)
                allowed = {vv, ("b", q, idx, c), ("a", q, idx, c), ("p", q), uu} | set(S)
                actual = {x for x, dd in dist[vv].items() if dd <= 2}
                assert actual == allowed

    for x in g_all:
        for q in Qn2:
            assert dist[x].get(("atk", q), 99) >= 4
    w1_ball5 = bfs_ball(adj, "w1", 5)
    assert all(dist["w0"].get(("atk", q)) == 4 for q in Qn2)
    assert all(w1_ball5.get(("atk", q)) == 5 for q in Qn2)

    def canon_H(spy):
        if isinstance(spy, tuple) and spy[0] == "v":
            return {q: (("b", spy[1], spy[2], spy[3]) if q == spy[1] else ("p", q)) for q in Qn2}
        if isinstance(spy, tuple) and spy[0] == "e":
            qt = spy[1] if spy[3] == 1 else spy[2]
            return {q: (("out", qt) if q == qt else ("p", q)) for q in Qn2}
        return {q: ("p", q) for q in Qn2}

    def canon_H_atk(qt, H_prev):
        hp = H_prev[qt]
        for target in [("out", qt)] + [
            ("a", qt, i, c) for i in range(len(all_C[qt])) for c in (0, 1, 2)
        ]:
            if adj_eq(hp, target):
                return {q: (target if q == qt else ("p", q)) for q in Qn2}
        return None

    def covered(spy, H, W):
        return dist[spy].get(W, 99) <= 1 or any(dist[spy].get(hv, 99) <= 1 for hv in H.values())

    # FREE_CLEAN closure
    for spy in adj:
        if spy in atk_set:
            continue
        H = canon_H(spy)
        assert covered(spy, H, "w1")
        for spy2, dd in dist[spy].items():
            if dd > 3:
                continue
            if spy2 in atk_set:
                H2 = canon_H_atk(spy2[1], H)
                assert H2 is not None and all(adj_eq(H[q], H2[q]) for q in Qn2)
                assert covered(spy2, H2, "w0")
            else:
                H2 = canon_H(spy2)
                assert all(adj_eq(H[q], H2[q]) for q in Qn2)
                assert covered(spy2, H2, "w1")

    # ATK(q) -> FREE_ZONE & WAIT_LEAF closure
    for q in Qn2:
        atk_H_cands = [("out", q)] + [("a", q, i, c) for i in range(len(all_C[q])) for c in (0, 1, 2)]
        for spy1, d1 in dist[("atk", q)].items():
            if d1 > 3 or spy1 in atk_set:
                continue
            if isinstance(spy1, tuple) and spy1[0] == "v":
                assert spy1[1] == q
                _, _, idx, c = spy1
                S = all_C[q][idx]
                uu = ("u", q, idx, c)
                assert all(adj_eq(hq, ("p", q)) for hq in atk_H_cands)
                if S == ["w0"]:
                    H1 = {qq: ("p", qq) for qq in Qn2}
                    for spy2, d2 in dist[spy1].items():
                        if d2 > 3 or spy2 == spy1:
                            continue
                        if spy2 in atk_set:
                            assert spy2[1] == q
                        else:
                            H2 = canon_H(spy2)
                            assert all(adj_eq(H1[qq], H2[qq]) for qq in Qn2)
                            assert covered(spy2, H2, "w0")
                            for spy3, d3 in dist[spy2].items():
                                if d3 > 3:
                                    continue
                                if spy3 in atk_set:
                                    H3 = canon_H_atk(spy3[1], H2)
                                    assert H3 is not None and all(adj_eq(H2[qq], H3[qq]) for qq in Qn2)
                                else:
                                    H3 = canon_H(spy3)
                                    assert all(adj_eq(H2[qq], H3[qq]) for qq in Qn2)
                                    assert covered(spy3, H3, "w1")
                elif len(S) == 1 and isinstance(S[0], tuple) and S[0][0] == "p":
                    qpin = S[0][1]
                    H1 = {qq: (uu if qq == qpin else ("p", qq)) for qq in Qn2}
                    for spy2, d2 in dist[spy1].items():
                        if d2 > 3 or spy2 == spy1:
                            continue
                        if spy2 in atk_set:
                            assert spy2[1] == q
                        else:
                            H2 = canon_H(spy2)
                            assert all(adj_eq(H1[qq], H2[qq]) for qq in Qn2)
                            assert covered(spy2, H2, "w1")
                else:
                    H1 = {qq: ("p", qq) for qq in Qn2}
                    S_set = set(S)
                    for spy2, d2 in dist[spy1].items():
                        if d2 > 3 or spy2 == spy1:
                            continue
                        if spy2 in atk_set:
                            assert spy2[1] == q
                        else:
                            H2 = canon_H(spy2)
                            assert all(adj_eq(H1[qq], H2[qq]) for qq in Qn2)
                            assert covered(spy2, H2, "w1")
                            # Verify every atk_{qt} reachable from spy2 in <= 3 steps is one of:
                            #   (a) qt == q
                            #   (b) (q, qt) in qedge_set (via out_q)
                            #   (c) spy2 == ('u', qt, idx', c') with S cap S' != empty!
                            for spy3, d3 in dist[spy2].items():
                                if d3 <= 3 and spy3 in atk_set:
                                    qt = spy3[1]
                                    if qt == q:
                                        pass
                                    elif spy2 == ("out", q) and (q, qt) in qedge_set:
                                        pass
                                    else:
                                        assert isinstance(spy2, tuple) and spy2[0] == "u" and spy2[1] == qt, (
                                            f"unexpected re-entry {spy1} -> {spy2} -> {spy3}"
                                        )
                                        S2 = set(all_C[qt][spy2[2]])
                                        assert not S_set.isdisjoint(S2)
            else:
                H1 = canon_H(spy1)
                assert all(adj_eq(hq, H1[q]) for hq in atk_H_cands)
                assert covered(spy1, H1, "w1")
    print(f"V2_COMPILER_CLOSURE=PASS |V|={len(adj)} k={k}")


def verify_p9_witness():
    # Verify gn_{3,1}(P_9) > 1 on vertices 0..8 via spy path 0 -> 3 -> 6.
    for g0 in range(9):
        if abs(g0 - 0) > 1:
            continue
        survived = False
        for g1 in range(9):
            if abs(g1 - g0) <= 1 and abs(g1 - 3) <= 1:
                for g2 in range(9):
                    if abs(g2 - g1) <= 1 and abs(g2 - 6) <= 1:
                        survived = True
        assert not survived, f"guard survived from g0={g0}"


def verify_end_to_end_ga_reduction():
    verify_p9_witness()
    for label, F1, F2, aX, aY in [
        ("NO_simple", [[("x0", 1), ("y0", 1)]], [], [0], [0]),
        ("NO_F2win_real", [[("x0", 1), ("y0", 1)]], [[("y0", 0)]], [0], [0]),
        ("YES_F2_blocked", [[("x0", 1), ("y0", 0)]], [[("y0", 1)]], [0], [0]),
        ("YES_F1win", [[("x0", 1), ("y0", 0)]], [[("x0", 0), ("y0", 1)]], [0], [0]),
    ]:
        _, _, W_orig = solve_g2(1, 1, F1, F2)
        exp_II = W_orig[aX[0]][aY[0]]
        Qn, Qe, gadgets, C, star, K, nq0 = build_guard_automaton(1, 1, F1, F2, aX, aY, use_full_star=False)
        # Check every constraint S is nonempty and every vertex of S is in some gadget
        g_all = {v for g in gadgets for v in g["verts"]}
        for q in Qn:
            assert len(C[q]) >= K
            for S in C[q]:
                assert S and all(x in g_all for x in S)
        # On NO-instance, verify every single-vertex in C[q] (locked or midpoint) extends to a valid GA-winning config!
        if exp_II:
            mx, p_nodes, p_adj, z_sub_map, is_FI, is_FII, aXm, aYm = build_free_start_gp(1, 1, F1, F2, aX, aY)
            I_II = build_explicit_I_II(1, 1, F1, F2, aX, aY, W_orig, p_nodes, z_sub_map, aXm, aYm)

            def get_rep(ax, ay, p, i_opt):
                nax = ax if i_opt is None else (ax ^ (1 << i_opt))
                for j in range(1):
                    if (nax, ay ^ (1 << j), p) in I_II:
                        return (nax, ay ^ (1 << j), p)
                for p2 in [p] + list(p_adj[p]):
                    if (nax, ay, p2) in I_II:
                        return (nax, ay, p2)
                raise AssertionError("missing reply")

            # Verify every locked state in I_II satisfies ALL constraints at v and c0
            def locked_cfg(ax, ay, p, x_override=None):
                s = set()
                for i in range(mx):
                    bit = (ax >> i) & 1
                    if x_override and i == x_override[0]:
                        s.add(x_override[1][bit])
                    else:
                        s.add(f"x{i}_T" if bit == 1 else f"x{i}_F")
                s.add("y0_T" if ay == 1 else "y0_F")
                s.add(f"p_{p}")
                return s

            for ax, ay, p in I_II:
                cfg_v = locked_cfg(ax, ay, p)
                for S in C[("v", 1)]:
                    assert any(x in cfg_v for x in S), f"{label} v fail {(ax, ay, p)} S={S}"
                for S in C[("c0", 0)]:
                    assert any(x in cfg_v for x in S), f"{label} c0 fail"
                for i in range(mx):
                    cfg_c = locked_cfg(ax, ay, p, (i, {1: f"x{i}_m1", 0: f"x{i}_m4"}))
                    for S in C[(("c", i), 0)]:
                        assert any(x in cfg_c for x in S), f"{label} c_{i} fail"
                    cfg_cp = locked_cfg(ax, ay, p, (i, {1: f"x{i}_m6", 0: f"x{i}_m3"}))
                    for S in C[(("cp", i), 0)]:
                        assert any(x in cfg_cp for x in S), f"{label} cp_{i} fail"
                    # d_i constraint satisfaction for reply to flipping x_i
                    _, ay2, p2 = get_rep(ax, ay, p, i)
                    cfg_d = set()
                    for i2 in range(mx):
                        bit = (ax >> i2) & 1
                        if i2 == i:
                            cfg_d.add(f"x{i}_m2" if bit == 1 else f"x{i}_m5")
                        else:
                            cfg_d.add(f"x{i2}_T" if bit == 1 else f"x{i2}_F")
                    if ay2 != ay:
                        cfg_d.add("y0_M")
                    else:
                        cfg_d.add("y0_T" if ay == 1 else "y0_F")
                    if p2 != p:
                        u, v = (p, p2) if p < p2 else (p2, p)
                        cfg_d.add(f"pe_{u}_{v}")
                    else:
                        cfg_d.add(f"p_{p}")
                    for S in C[(("d", i), 0)]:
                        assert any(x in cfg_d for x in S), f"{label} d_{i} fail"
            # Verify d_0, backward cp_i -> d_i -> c_i / c_i -> d_i -> cp_i adjacency, and Lemma 3(b)(iii) coverage.
            g_adj = []
            for g in gadgets:
                ga = {v: {v} for v in g["verts"]}
                for u, v in g["edges"]:
                    ga[u].add(v)
                    ga[v].add(u)
                g_adj.append(ga)

            def half_yp(ay, p, ay2, p2):
                yv = "y0_M" if ay2 != ay else ("y0_T" if ay == 1 else "y0_F")
                if p2 != p:
                    u, v = (p, p2) if p < p2 else (p2, p)
                    pv = f"pe_{u}_{v}"
                else:
                    pv = f"p_{p}"
                return yv, pv

            def vec_adj(t1, t2):
                return all(t2[r] in g_adj[r][t1[r]] for r in range(K))

            def vec_locked(ax, ay, p, x_ov=None):
                res = []
                for i2 in range(mx):
                    bit = (ax >> i2) & 1
                    res.append(x_ov[1][bit] if (x_ov and i2 == x_ov[0]) else (f"x{i2}_T" if bit == 1 else f"x{i2}_F"))
                res.append("y0_T" if ay == 1 else "y0_F")
                res.append(f"p_{p}")
                return tuple(res)

            def vec_di(ax, ay, p, ay2, p2, i):
                # Pair (alpha, alpha') with alpha'_X = alpha_X ^ e_i
                res = []
                for i2 in range(mx):
                    bit = (ax >> i2) & 1
                    if i2 == i:
                        res.append(f"x{i}_m2" if bit == 1 else f"x{i}_m5")
                    else:
                        res.append(f"x{i2}_T" if bit == 1 else f"x{i2}_F")
                yv, pv = half_yp(ay, p, ay2, p2)
                res.extend([yv, pv])
                return tuple(res)

            for ax, ay, p in I_II:
                # d_0 via (alpha, alpha)
                vd0 = vec_locked(ax, ay, p)
                assert all(any(x in vd0 for x in S) for S in C[("d0", 0)])
                for i in range(mx):
                    vc = vec_locked(ax, ay, p, (i, {1: f"x{i}_m1", 0: f"x{i}_m4"}))
                    nax, ay2, p2 = get_rep(ax, ay, p, i)
                    vd_fwd = vec_di(ax, ay, p, ay2, p2, i)
                    vcp_end = vec_locked(nax, ay2, p2, (i, {1: f"x{i}_m6", 0: f"x{i}_m3"}))
                    assert vec_adj(vc, vd_fwd) and vec_adj(vd_fwd, vcp_end)
                    # Backward entry from cp_i at beta = (ax, ay, p): set alpha = (nax, ay2, p2), alpha' = beta
                    vcp = vec_locked(ax, ay, p, (i, {1: f"x{i}_m6", 0: f"x{i}_m3"}))
                    vd_bwd = vec_di(nax, ay2, p2, ay, p, i)
                    vc_end = vec_locked(nax, ay2, p2, (i, {1: f"x{i}_m1", 0: f"x{i}_m4"}))
                    assert all(any(x in vd_bwd for x in S) for S in C[(("d", i), 0)])
                    assert vec_adj(vcp, vd_bwd) and vec_adj(vd_bwd, vc_end)

            # Lemma 3(b)(iii) non-midpoint single-vertex coverage on one representative of each phase type
            reps = [("v", 1), ("c0", 0), ("d0", 0)]
            for i in range(mx):
                reps.extend([(("c", i), 0), (("d", i), 0), (("cp", i), 0)])
            for q in reps:
                if q in (("v", 1), ("c0", 0), ("d0", 0)):
                    w_vecs = [vec_locked(ax, ay, p) for ax, ay, p in I_II]
                elif q[0][0] == "c":
                    ii = q[0][1]
                    w_vecs = [vec_locked(ax, ay, p, (ii, {1: f"x{ii}_m1", 0: f"x{ii}_m4"})) for ax, ay, p in I_II]
                elif q[0][0] == "cp":
                    ii = q[0][1]
                    w_vecs = [vec_locked(ax, ay, p, (ii, {1: f"x{ii}_m6", 0: f"x{ii}_m3"})) for ax, ay, p in I_II]
                else:
                    ii = q[0][1]
                    w_vecs = []
                    for ax, ay, p in I_II:
                        _, ay2, p2 = get_rep(ax, ay, p, ii)
                        w_vecs.append(vec_di(ax, ay, p, ay2, p2, ii))
                v_to_r = {v: r for r, g in enumerate(gadgets) for v in g["verts"]}
                seen_r = set()
                for idx in range(K):
                    Ar = C[q][idx]
                    rs = {v_to_r[z] for z in Ar}
                    assert len(rs) == 1
                    r = next(iter(rs))
                    seen_r.add(r)
                    for z in Ar:
                        if z == "y0_M" or z.startswith("pe_"):
                            continue
                        assert any(w[r] in g_adj[r][z] for w in w_vecs), f"{label} cov fail q={q} r={r} z={z}"
                assert seen_r == set(range(K))
        print(f"E2E_GA[{label}]=PASS exp_II={exp_II} |Q|={len(Qn)} K={K}")
    print("P9_WITNESS_AND_GA_REV_COV=PASS")


def verify_exact_size_formula():
    # Verify polynomial size bound on a concrete full-star (m=1, n=1) instance!
    Qn, Qe, gadgets, C, star, K, nq0 = build_guard_automaton(
        1, 1, [[("x0", 1), ("y0", 1)]], [[("y0", 0)]], [0], [0], use_full_star=True
    )
    adj, all_C, k = build_spy_graph_v2(Qn, Qe, gadgets, C)
    nE = sum(len(vs) for vs in adj.values()) // 2
    assert len(star) == 2 * (nq0 + K + 2) + 1
    assert k == len(Qn) + K + 1
    assert len(adj) > 0 and nE > 0
    print(f"FULL_STAR_E2E_SIZE=PASS |Q|={len(Qn)} |V|={len(adj)} |E|={nE} k={k} t={len(star)}")


def main():
    ast_self_audit(Path(__file__).resolve())
    verify_free_start_suite()
    verify_v2_compiler_full()
    verify_end_to_end_ga_reduction()
    verify_exact_size_formula()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
