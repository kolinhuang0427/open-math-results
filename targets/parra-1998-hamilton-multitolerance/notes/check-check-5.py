"""Independent pure-int/Fraction verifier (check-5) for targets/gomo-1982-hamilton-tolerance/.

Written strictly from TARGET.md, PROOF.md, and cached arXiv:1412.1543v2 TeX
BEFORE reading the author's verify.py.
Uses pure Python int and fractions.Fraction only (zero float, zero complex, zero ast.Div).
"""

import ast
from fractions import Fraction
import random
import time

from pysat.solvers import Cadical195


# ---------------------------------------------------------------------------
# 0. Self-AST purity audit
# ---------------------------------------------------------------------------

def audit_self(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=filepath)
    banned = {"float", "complex", "Decimal", "truediv"}
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            violations.append((node.lineno, f"literal {node.value!r}"))
        elif isinstance(node, ast.Div):
            violations.append((node.lineno, "ast.Div"))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append((node.lineno, "/="))
        elif isinstance(node, ast.Name) and node.id in banned:
            violations.append((node.lineno, f"name {node.id}"))
        elif isinstance(node, ast.Attribute) and node.attr in banned:
            violations.append((node.lineno, f"attr {node.attr}"))
    if violations:
        raise AssertionError(f"AST purity audit failed: {violations}")


# ---------------------------------------------------------------------------
# 1. Exact Lemma 1 construction & BOTH geometric adjacency checkers
# ---------------------------------------------------------------------------

def build_lemma1_rep(p, q, I_list, J_list):
    """Build exact rational multitolerance representation from PROOF.md Lemma 1.
    I_list[j] = (a_min, a_max) with 1 <= a_min <= a_max <= p.
    J_list[j] = (w_min, w_max) with 1 <= w_min <= w_max <= q, or None for empty.
    Returns (V_U_dict, V_B_dict, shadow_pts, shadow_segs, Delta_sh).
    """
    M = len(I_list)
    assert len(J_list) == M
    Delta = Fraction(10 * (p + q + 4))
    V_U = {}
    for s in range(1, p + 1):
        V_U[("A", s)] = (Fraction(s), Fraction(2 * s) + Delta)
    for t in range(1, q + 1):
        V_U[("W", t)] = (Fraction(-t), Fraction(-t, 2) + Delta)

    V_B = {}
    for j_idx in range(M):
        j = j_idx + 1
        amin, amax = I_list[j_idx]
        assert 1 <= amin <= amax <= p
        eps = Fraction(j, 8 * (M + 2))
        a0 = Fraction(amin) - Fraction(1, 4) - eps
        a1 = Fraction(amax) + Fraction(1, 4) + eps
        if J_list[j_idx] is None:
            w0 = Fraction(q + 1) - Fraction(1, 4) - eps
            w1 = Fraction(q + 1) + Fraction(1, 4) + eps
        else:
            wmin, wmax = J_list[j_idx]
            assert 1 <= wmin <= wmax <= q
            w0 = Fraction(wmin) - Fraction(1, 4) - eps
            w1 = Fraction(wmax) + Fraction(1, 4) + eps
        assert Fraction(5, 8) < a0 < a1 < Fraction(p) + Fraction(3, 8)
        assert Fraction(5, 8) < w0 < w1 < Fraction(q) + Fraction(11, 8)

        mj = (2 * a0 + Fraction(1, 2) * w0) * Fraction((a0 + w0).denominator, (a0 + w0).numerator)
        y0 = (Fraction(3, 2) * a0 * w0) * Fraction((a0 + w0).denominator, (a0 + w0).numerator)
        assert Fraction(1, 2) < mj < 2 and y0 > 0
        # Check exact inverse identities
        assert y0 * Fraction((2 - mj).denominator, (2 - mj).numerator) == a0
        assert y0 * Fraction((mj - Fraction(1, 2)).denominator, (mj - Fraction(1, 2)).numerator) == w0

        u2 = a1
        v2 = y0 + mj * a1
        v1 = -Fraction(1, 2) * w1
        u1 = (v1 - y0) * Fraction(mj.denominator, mj.numerator)

        lj = u1
        rtj = u2
        ltj = v1 + Delta
        rj = v2 + Delta
        assert lj < rtj < ltj < rj, f"Ordering fail: {lj}, {rtj}, {ltj}, {rj}"
        V_B[("K", j)] = (lj, ltj, rtj, rj)

    # Compute Delta_sh = max r_v - min l_v and Mertzios 2D shadow representation
    all_l = [iv[0] for iv in V_U.values()] + [iv[0] for iv in V_B.values()]
    all_r = [iv[1] for iv in V_U.values()] + [iv[3] for iv in V_B.values()]
    Delta_sh = max(all_r) - min(all_l)
    shadow_pts = {}
    for v, (lv, rv) in V_U.items():
        assert rv > lv
        shadow_pts[v] = (lv, Delta_sh - (rv - lv))
    shadow_segs = {}
    for v, (lv, ltv, rtv, rv) in V_B.items():
        p1 = (lv, Delta_sh - (ltv - lv))
        p2 = (rtv, Delta_sh - (rv - rtv))
        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]
        assert dx > 0
        slope = dy * Fraction(dx.denominator, dx.numerator)
        assert Fraction(-1) < slope < Fraction(1, 2)
        shadow_segs[v] = (p1, p2)

    return V_U, V_B, shadow_pts, shadow_segs, Delta_sh


def inv_frac(q):
    return Fraction(q.denominator, q.numerator)


def model1_interval_tol_adj(V_U, V_B):
    """Exact adjacency check under Parra/GT/Mertzios interval-and-tolerant-points model.
    Also verifies strictness (interior containment for edges, positive gap for non-edges).
    """
    adj = set()

    def exists_nested_in_VU(b_iv, u_iv):
        # exists lam in [0, 1]: I_b(lam) subseteq I_u
        # I_b(lam) = [l + (rt - l)*lam, lt + (r - lt)*lam]
        l, lt, rt, r = b_iv
        lu, ru = u_iv
        lo = Fraction(0)
        hi = Fraction(1)
        # l + (rt - l)*lam >= lu
        a1 = rt - l
        assert a1 > 0
        lo = max(lo, (lu - l) * inv_frac(a1))
        # lt + (r - lt)*lam <= ru
        a2 = r - lt
        assert a2 > 0
        hi = min(hi, (ru - lt) * inv_frac(a2))
        assert lo != hi, "Boundary tie detected in V_B x V_U!"
        return lo < hi

    def exists_nested_BB(b1, b2):
        # exists lam1, lam2 in [0, 1]: l1 + a1*lam1 >= l2 + a2*lam2 AND lt1 + c1*lam1 <= lt2 + c2*lam2
        # Check feasibility of 2D linear system by plugging all 4 corners of lam2 in {0, 1} / interval intersection!
        l1, lt1, rt1, r1 = b1
        l2, lt2, rt2, r2 = b2
        a1, c1 = rt1 - l1, r1 - lt1
        a2, c2 = rt2 - l2, r2 - lt2
        # For fixed lam2 in [0, 1], feasible lam1 interval is [L(lam2), U(lam2)] where:
        # L(lam2) = max(0, (l2 - l1 + a2*lam2)/a1)
        # U(lam2) = min(1, (lt2 - lt1 + c2*lam2)/c1)
        # Need exists lam2 in [0, 1] with L(lam2) <= U(lam2), i.e., all 4 inequalities simultaneously:
        # 0 <= 1 (true), 0 <= (lt2-lt1+c2*lam2)/c1, (l2-l1+a2*lam2)/a1 <= 1, (l2-l1+a2*lam2)/a1 <= (lt2-lt1+c2*lam2)/c1
        lo = Fraction(0)
        hi = Fraction(1)
        # lt2 - lt1 + c2*lam2 >= 0
        lo = max(lo, (lt1 - lt2) * inv_frac(c2))
        # l2 - l1 + a2*lam2 <= a1
        hi = min(hi, (a1 + l1 - l2) * inv_frac(a2))
        # (a2*c1 - c2*a1)*lam2 <= a1*(lt2-lt1) - c1*(l2-l1)
        coeff = a2 * c1 - c2 * a1
        rhs = a1 * (lt2 - lt1) - c1 * (l2 - l1)
        if coeff > 0:
            hi = min(hi, rhs * inv_frac(coeff))
        elif coeff < 0:
            lo = max(lo, rhs * inv_frac(coeff))
        else:
            if rhs < 0:
                return False
            assert rhs > 0, "Degenerate tie in V_B x V_B"
        assert lo != hi, "Boundary tie detected in V_B x V_B!"
        return lo < hi

    b_keys = list(V_B.keys())
    u_keys = list(V_U.keys())
    for bv in b_keys:
        for uv in u_keys:
            if exists_nested_in_VU(V_B[bv], V_U[uv]):
                adj.add((bv, uv))
                adj.add((uv, bv))
    for i in range(len(b_keys)):
        u = b_keys[i]
        for j in range(i + 1, len(b_keys)):
            v = b_keys[j]
            if exists_nested_BB(V_B[u], V_B[v]) or exists_nested_BB(V_B[v], V_B[u]):
                adj.add((u, v))
                adj.add((v, u))
    return adj


def model2_shadow_adj(shadow_pts, shadow_segs):
    """Exact adjacency check under Mertzios (SIDMA 2016, Lemmas shadow-correctness-lem-1 & 2)."""
    adj = set()

    def point_in_shadow_of_seg(pt, seg):
        # exists lam in [0, 1] with t = p1 + lam*(p2 - p1) such that pt_x <= t_x AND pt_y - pt_x <= t_y - t_x
        px, py = pt
        (x1, y1), (x2, y2) = seg
        d_px = x2 - x1
        d_diag = (y2 - x2) - (y1 - x1)
        lo = Fraction(0)
        hi = Fraction(1)
        if d_px > 0:
            lo = max(lo, (px - x1) * inv_frac(d_px))
        elif d_px < 0:
            hi = min(hi, (px - x1) * inv_frac(d_px))
        elif px > x1:
            return False
        rhs = (py - px) - (y1 - x1)
        if d_diag > 0:
            lo = max(lo, rhs * inv_frac(d_diag))
        elif d_diag < 0:
            hi = min(hi, rhs * inv_frac(d_diag))
        elif rhs > 0:
            return False
        assert lo != hi, "Boundary tie in shadow point-in-segment!"
        return lo < hi

    def seg_hits_shadow(seg1, seg2):
        # exists lam1, lam2 in [0, 1] with t1(lam1) in S_{t2(lam2)}
        # i.e. t1_x <= t2_x AND t1_y - t1_x <= t2_y - t2_x
        (x1, y1), (x2, y2) = seg1
        (u1, v1), (u2, v2) = seg2
        dx1, dd1 = x2 - x1, (y2 - x2) - (y1 - x1)
        dx2, dd2 = u2 - u1, (v2 - u2) - (v1 - u1)
        # Note dx1, dx2 > 0 and dd1, dd2 < 0 (since slope = 1 - m < 1!)
        assert dx1 > 0 and dx2 > 0 and dd1 < 0 and dd2 < 0
        # For fixed lam2 in [0, 1]: x1 + dx1*lam1 <= u1 + dx2*lam2 AND (y1-x1) + dd1*lam1 <= (v1-u1) + dd2*lam2
        # Since dd1 < 0, second is lam1 >= ((v1-u1) - (y1-x1) + dd2*lam2) / dd1
        lo = Fraction(0)
        hi = Fraction(1)
        # 0 <= (u1 - x1 + dx2*lam2)/dx1
        lo = max(lo, (x1 - u1) * inv_frac(dx2))
        # ((v1-u1) - (y1-x1) + dd2*lam2)/dd1 <= 1  <=>  (v1-u1) - (y1-x1) + dd2*lam2 >= dd1
        hi = min(hi, (dd1 - (v1 - u1) + (y1 - x1)) * inv_frac(dd2))
        # ((v1-u1) - (y1-x1) + dd2*lam2)/dd1 <= (u1 - x1 + dx2*lam2)/dx1
        # Multiply by dx1 * (-dd1) > 0:
        # dx1 * (-(v1-u1) + (y1-x1) - dd2*lam2) <= (-dd1) * (u1 - x1 + dx2*lam2)
        coeff = (-dd1) * dx2 + dx1 * dd2  # wait: check sign! move lam2 to LHS: (dx1*(-dd2) + dd1*dx2)*lam2 <= ...
        # Let's redo cleanly: RHS - LHS >= 0:
        # (u1 - x1 + dx2*lam2)/dx1 - ((v1-u1) - (y1-x1) + dd2*lam2)/dd1 >= 0
        # Multiply by dx1 * (-dd1) > 0:
        # (-dd1)*(u1 - x1) + dx1*((v1-u1) - (y1-x1)) + ((-dd1)*dx2 + dx1*dd2)*lam2 >= 0
        c_lam = (-dd1) * dx2 + dx1 * dd2
        const = (-dd1) * (u1 - x1) + dx1 * ((v1 - u1) - (y1 - x1))
        if c_lam > 0:
            lo = max(lo, (-const) * inv_frac(c_lam))
        elif c_lam < 0:
            hi = min(hi, (-const) * inv_frac(c_lam))
        else:
            if const < 0:
                return False
            assert const > 0
        assert lo != hi, "Boundary tie in shadow seg-in-seg!"
        return lo < hi

    b_keys = list(shadow_segs.keys())
    u_keys = list(shadow_pts.keys())
    for bv in b_keys:
        for uv in u_keys:
            if point_in_shadow_of_seg(shadow_pts[uv], shadow_segs[bv]):
                adj.add((bv, uv))
                adj.add((uv, bv))
    for i in range(len(b_keys)):
        u = b_keys[i]
        for j in range(i + 1, len(b_keys)):
            v = b_keys[j]
            if seg_hits_shadow(shadow_segs[v], shadow_segs[u]) or seg_hits_shadow(shadow_segs[u], shadow_segs[v]):
                adj.add((u, v))
                adj.add((v, u))
    return adj


def target_split_adj(p, q, I_list, J_list):
    M = len(I_list)
    adj = set()
    for i in range(M):
        for j in range(i + 1, M):
            adj.add((("K", i + 1), ("K", j + 1)))
            adj.add((("K", j + 1), ("K", i + 1)))
    for j_idx in range(M):
        kv = ("K", j_idx + 1)
        amin, amax = I_list[j_idx]
        for s in range(amin, amax + 1):
            adj.add((kv, ("A", s)))
            adj.add((("A", s), kv))
        if J_list[j_idx] is not None:
            wmin, wmax = J_list[j_idx]
            for t in range(wmin, wmax + 1):
                adj.add((kv, ("W", t)))
                adj.add((("W", t), kv))
    return adj


def test_lemma1():
    rng = random.Random(14121543)
    cases = [
        (1, 1, [(1, 1)], [None]),
        (1, 1, [(1, 1)], [(1, 1)]),
        (2, 2, [(1, 2), (1, 1), (2, 2)], [None, (1, 1), (1, 2)]),
        (3, 3, [(1, 3), (2, 2), (1, 2), (2, 3)], [(1, 3), (2, 2), None, (1, 1)]),
    ]
    for _ in range(36):
        p = rng.randint(1, 10)
        q = rng.randint(1, 14)
        M = rng.randint(1, 18)
        I_list = []
        J_list = []
        for _j in range(M):
            a1 = rng.randint(1, p)
            a2 = rng.randint(a1, p)
            I_list.append((a1, a2))
            if rng.randint(0, 3) == 0:
                J_list.append(None)
            else:
                w1 = rng.randint(1, q)
                w2 = rng.randint(w1, q)
                J_list.append((w1, w2))
        cases.append((p, q, I_list, J_list))

    max_bits = 0
    for p, q, I_list, J_list in cases:
        V_U, V_B, sp, ss, _ = build_lemma1_rep(p, q, I_list, J_list)
        adj1 = model1_interval_tol_adj(V_U, V_B)
        adj2 = model2_shadow_adj(sp, ss)
        adj_t = target_split_adj(p, q, I_list, J_list)
        assert adj1 == adj_t, f"Model 1 mismatch p={p}, q={q}, M={len(I_list)}"
        assert adj2 == adj_t, f"Model 2 shadow mismatch p={p}, q={q}, M={len(I_list)}"
        # Check bit-length bound O(log(p+q+M))
        M = len(I_list)
        for vals in list(V_U.values()) + list(V_B.values()):
            for fr in vals:
                max_bits = max(max_bits, abs(fr.numerator).bit_length(), fr.denominator.bit_length())
                assert fr.denominator <= 1000 * ((M + 2) ** 2) * (p + q + 4)
                assert abs(fr.numerator) <= 20000 * ((M + 2) ** 2) * ((p + q + 4) ** 2)

    print(f"[PASS] Check 1: Lemma 1 ({len(cases)} configs incl. empty/singleton/nested; Model 1 == Model 2 shadow == target, strict inequalities, max_bits={max_bits})")


# ---------------------------------------------------------------------------
# 2. Exact SAT + lazy subtour solvers for Hamiltonian Cycle & Path
# ---------------------------------------------------------------------------

def solve_ham_cycle(verts, adj):
    """Exact edge-var + lazy subtour elimination using Cadical195.
    Returns list of vertices forming a valid Hamiltonian cycle, or None.
    """
    n = len(verts)
    vmap = {v: i for i, v in enumerate(verts)}
    edges = []
    inc = [[] for _ in range(n)]
    for (u, v) in adj:
        iu, iv = vmap[u], vmap[v]
        if iu < iv:
            eid = len(edges) + 1
            edges.append((iu, iv))
            inc[iu].append(eid)
            inc[iv].append(eid)
    if any(len(inc[i]) < 2 for i in range(n)):
        return None
    solver = Cadical195()
    next_var = len(edges) + 1

    def add_exactly_2(lits):
        nonlocal next_var
        d = len(lits)
        # At least 2: standard Sinz sequential counter for sum(x) >= 2 and sum(x) <= 2
        if d == 2:
            solver.add_clause([lits[0]])
            solver.add_clause([lits[1]])
            return
        if d == 3:
            a, b, c = lits
            solver.add_clause([a, b])
            solver.add_clause([a, c])
            solver.add_clause([b, c])
            solver.add_clause([-a, -b, -c])
            return
        # General: sequential counter s[i][k] = at least k+1 among lits[0..i], k in {0, 1, 2}
        # Want s[d-1][1] True and s[d-1][2] False
        s = [[next_var + 3 * i + k for k in range(3)] for i in range(d)]
        next_var += 3 * d
        # i = 0
        x0 = lits[0]
        solver.add_clause([-x0, s[0][0]])
        solver.add_clause([-s[0][0], x0])
        solver.add_clause([-s[0][1]])
        solver.add_clause([-s[0][2]])
        for i in range(1, d):
            xi = lits[i]
            # k = 0: s[i][0] <-> s[i-1][0] or xi
            solver.add_clause([-s[i - 1][0], s[i][0]])
            solver.add_clause([-xi, s[i][0]])
            solver.add_clause([-s[i][0], s[i - 1][0], xi])
            # k = 1, 2: s[i][k] <-> s[i-1][k] or (s[i-1][k-1] and xi)
            for k in (1, 2):
                solver.add_clause([-s[i - 1][k], s[i][k]])
                solver.add_clause([-s[i - 1][k - 1], -xi, s[i][k]])
                solver.add_clause([-s[i][k], s[i - 1][k], s[i - 1][k - 1]])
                solver.add_clause([-s[i][k], s[i - 1][k], xi])
        solver.add_clause([s[d - 1][1]])
        solver.add_clause([-s[d - 1][2]])

    for i in range(n):
        add_exactly_2(inc[i])

    # Lazy subtour elimination
    while solver.solve():
        model = set(l for l in solver.get_model() if l > 0)
        cadj = [[] for _ in range(n)]
        for idx, (u, v) in enumerate(edges, start=1):
            if idx in model:
                cadj[u].append(v)
                cadj[v].append(u)
        seen = [False] * n
        comps = []
        for s_v in range(n):
            if seen[s_v]:
                continue
            comp = []
            stack = [s_v]
            seen[s_v] = True
            while stack:
                u = stack.pop()
                comp.append(u)
                for w in cadj[u]:
                    if not seen[w]:
                        seen[w] = True
                        stack.append(w)
            comps.append(comp)
        if len(comps) == 1:
            # Extract cycle order & verify!
            cyc = [0]
            prev, cur = -1, 0
            while len(cyc) < n:
                nxts = [w for w in cadj[cur] if w != prev]
                prev, cur = cur, nxts[0]
                cyc.append(cur)
            assert (verts[cyc[-1]], verts[cyc[0]]) in adj
            for i in range(n - 1):
                assert (verts[cyc[i]], verts[cyc[i + 1]]) in adj
            solver.delete()
            return [verts[i] for i in cyc]
        # Block every subtour component via exact cut clause (at least one edge must leave comp)
        for comp in comps:
            cset = set(comp)
            cut_e = [idx for idx, (u, v) in enumerate(edges, start=1) if (u in cset) != (v in cset)]
            if not cut_e:
                solver.delete()
                return None
            solver.add_clause(cut_e)
    solver.delete()
    return None


def solve_ham_path(verts, adj):
    """Reduce HP to HC by adding one universal apex vertex connected to all verts!"""
    apex = ("__APEX__", 0)
    new_verts = list(verts) + [apex]
    new_adj = set(adj)
    for v in verts:
        new_adj.add((apex, v))
        new_adj.add((v, apex))
    cyc = solve_ham_cycle(new_verts, new_adj)
    if cyc is None:
        return None
    idx = cyc.index(apex)
    path = cyc[idx + 1:] + cyc[:idx]
    assert len(path) == len(verts) and set(path) == set(verts)
    for i in range(len(path) - 1):
        assert (path[i], path[i + 1]) in adj
    return path


def random_cubic_bipartite(n, rng):
    """Generate a random simple 3-regular bipartite graph on n + n vertices."""
    while True:
        # Take 3 random permutations of [0..n-1] and reject if any edge duplicates
        perms = [list(range(n)) for _ in range(3)]
        for pm in perms:
            rng.shuffle(pm)
        edges = set()
        ok = True
        for pm in perms:
            for i in range(n):
                e = (i, pm[i])
                if e in edges:
                    ok = False
                    break
                edges.add(e)
            if not ok:
                break
        if ok:
            return sorted(edges)


def build_H_nonham_with_hp():
    """20-vertex 2-edge-connected cubic bipartite graph: HP=YES, HC=NO!
    3 copies of (K_{3,3} - e), each leaving 1 X-port and 1 Y-port of deg 2,
    connected to x_star (X, deg 3 -> 3 Y-ports) and y_star (Y, deg 3 -> 3 X-ports).
    Deleting {x_star, y_star} leaves 3 components -> NO Hamiltonian cycle!
    """
    edges = []
    # Copy c in {0, 1, 2}: X = {3c, 3c+1, 3c+2}, Y = {3c, 3c+1, 3c+2}; drop edge (3c, 3c)
    for c in range(3):
        base = 3 * c
        for i in range(3):
            for j in range(3):
                if i == 0 and j == 0:
                    continue
                edges.append((base + i, base + j))
        # Connect X-port (base) to y_star (9) and Y-port (base) to x_star (9)
        edges.append((base, 9))
        edges.append((9, base))
    # Verify 3-regular bipartite on n = 10
    xd = [0] * 10
    yd = [0] * 10
    for u, v in edges:
        xd[u] += 1
        yd[v] += 1
    assert all(d == 3 for d in xd) and all(d == 3 for d in yd)
    assert len(edges) == len(set(edges)) == 30
    return 10, edges


def test_theorems_1_and_2():
    # Build suite of cubic bipartite graphs: K_{3,3}, Q_3, 2 x K_{3,3}, H_20 (HP=YES, HC=NO), + 10 random
    suite = []
    # K_{3,3}
    suite.append(("K_{3,3}", 3, [(i, j) for i in range(3) for j in range(3)], [0]))
    # Q_3 (n = 4)
    q3 = [(i, i) for i in range(4)] + [(0, 1), (0, 2), (1, 3), (2, 3), (3, 1), (3, 2), (2, 0), (1, 0)]
    suite.append(("Q_3", 4, sorted(set(q3)), [0]))
    # 2 x K_{3,3} (disconnected, n = 6)
    d2k = [(i, j) for i in range(3) for j in range(3)] + [(3 + i, 3 + j) for i in range(3) for j in range(3)]
    suite.append(("2xK_{3,3}", 6, d2k, [0]))
    # H_20 (HP=YES, HC=NO): test BOTH non-cut split x_1=0 AND cut-vertex split x_1=9!
    n20, e20 = build_H_nonham_with_hp()
    suite.append(("H_20", n20, e20, [0, 9]))

    rng = random.Random(19802016)
    for idx in range(10):
        n = rng.choice([4, 5, 6])
        suite.append((f"rand_{idx}(n={n})", n, random_cubic_bipartite(n, rng), [0]))

    hc_yes = hc_no = hp_checked = 0
    for name, n, H_edges, split_verts in suite:
        # Build H vertex & adj set
        H_verts = [("X", i) for i in range(n)] + [("Y", j) for j in range(n)]
        H_adj = set()
        nbrs_Y = [[] for _ in range(n)]
        for u, v in H_edges:
            H_adj.add((("X", u), ("Y", v)))
            H_adj.add((("Y", v), ("X", u)))
            nbrs_Y[v].append(u)
        assert all(len(nb) == 3 and len(set(nb)) == 3 for nb in nbrs_Y)

        hc_H = solve_ham_cycle(H_verts, H_adj) is not None
        hp_H = solve_ham_path(H_verts, H_adj) is not None
        if name == "H_20":
            assert (not hc_H) and hp_H, "H_20 must have HP=YES and HC=NO!"
        if hc_H:
            hc_yes += 1
        else:
            hc_no += 1

        # --- Theorem 1: Hamiltonian Cycle on G_H ---
        I_hc = []
        J_hc = []
        for i in range(n):
            for r_alpha in nbrs_Y[i]:
                I_hc.append((r_alpha + 1, r_alpha + 1))
                J_hc.append((2 * i + 1, 2 * i + 2))
        VU1, VB1, sp1, ss1, _ = build_lemma1_rep(n, 2 * n, I_hc, J_hc)
        adj1_m1 = model1_interval_tol_adj(VU1, VB1)
        adj1_m2 = model2_shadow_adj(sp1, ss1)
        adj1_t = target_split_adj(n, 2 * n, I_hc, J_hc)
        assert adj1_m1 == adj1_m2 == adj1_t
        v1 = list(VU1.keys()) + list(VB1.keys())
        hc_GH = solve_ham_cycle(v1, adj1_t) is not None
        assert hc_GH == hc_H, f"Theorem 1 HC mismatch on {name}: GH={hc_GH}, H={hc_H}"

        # --- Theorem 2: Hamiltonian Path on G_H^{path} ---
        for sv in split_verts:
            # Relabel X so sv becomes index 0 (x_1)
            relabel = list(range(n))
            relabel[0], relabel[sv] = relabel[sv], relabel[0]
            # relabel[old] = new (0-indexed)
            I_hp = []
            J_hp = []
            for i in range(n):
                for r_old in nbrs_Y[i]:
                    r_new = relabel[r_old]  # 0..n-1
                    if r_new == 0:
                        I_hp.append((2, 3))
                    else:
                        pos = r_new + 4  # r_alpha in [2..n] -> pos = r_alpha + 3 in [5..n+3]
                        I_hp.append((pos, pos))
                    J_hp.append((2 * i + 1, 2 * i + 2))
            # k_s and k_t
            I_hp.append((1, 2))
            J_hp.append(None)
            I_hp.append((3, 4))
            J_hp.append(None)

            VU2, VB2, sp2, ss2, _ = build_lemma1_rep(n + 3, 2 * n, I_hp, J_hp)
            adj2_m1 = model1_interval_tol_adj(VU2, VB2)
            adj2_m2 = model2_shadow_adj(sp2, ss2)
            adj2_t = target_split_adj(n + 3, 2 * n, I_hp, J_hp)
            assert adj2_m1 == adj2_m2 == adj2_t
            v2 = list(VU2.keys()) + list(VB2.keys())
            hp_GH = solve_ham_path(v2, adj2_t) is not None
            assert hp_GH == hc_H, f"Theorem 2 HP mismatch on {name} (split={sv}): GH_path={hp_GH}, H_HC={hc_H}"
            hp_checked += 1

    print(
        f"[PASS] Check 2: Theorems 1 & 2 full-graph SAT ({len(suite)} graphs: {hc_yes} HC-YES, {hc_no} HC-NO "
        f"incl. 2xK_3,3 & H_20[HP=YES,HC=NO], {hp_checked} HP twin-split checks; Model 1 == Model 2 shadow == target)"
    )


def main():
    t0 = time.monotonic_ns()
    audit_self(__file__)
    print("[PASS] Check 0: Self-AST purity audit (zero float, zero complex, zero ast.Div)")
    test_lemma1()
    test_theorems_1_and_2()
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"\nALL INDEPENDENT CHECKS PASSED in {elapsed_ms} ms (pure int/Fraction, zero float/complex/ast.Div).")


if __name__ == "__main__":
    main()
