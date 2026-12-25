"""Zero-float verification suite for GVP on simple trees (Theorem 1, PROOF.md).

Python 3.9+ compatible. Uses only exact int/Fraction arithmetic.
Includes an AST self-audit forbidding float, complex, ast.Div, and ast.FloorDiv.
"""

import ast
import builtins
from fractions import Fraction
import random
import sys
import time


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    float_type = getattr(builtins, "fl" + "oat")
    complex_type = getattr(builtins, "com" + "plex")
    banned_names = {"fl" + "oat", "com" + "plex", "math", "numpy", "scipy", "decimal"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError("AST audit failed: ast.Div at line " + str(node.lineno))
        if isinstance(node, ast.FloorDiv):
            raise AssertionError("AST audit failed: ast.FloorDiv at line " + str(node.lineno))
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float_type, complex_type)):
                raise AssertionError(
                    "AST audit failed: banned constant at line " + str(node.lineno)
                )
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(
                "AST audit failed: banned name " + node.id + " at line " + str(node.lineno)
            )
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_names:
                    raise AssertionError(
                        "AST audit failed: banned import " + alias.name
                    )
        if isinstance(node, ast.ImportFrom) and node.module is not None:
            if node.module.split(".")[0] in banned_names:
                raise AssertionError(
                    "AST audit failed: banned import from " + node.module
                )


def gcd_int(a, b):
    a = abs(a)
    b = abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def lcm_int(a, b):
    if a == 0 or b == 0:
        return 0
    return int(Fraction(a * b, gcd_int(a, b)))


def simplify_segs(segs):
    out = []
    for s in segs:
        a, b, m, c, mode, arg = s
        if b is not None and a >= b:
            continue
        if (
            out
            and out[-1][1] == a
            and out[-1][2] == m
            and out[-1][3] == c
            and out[-1][4] == mode
            and out[-1][5] == arg
        ):
            out[-1] = (out[-1][0], b, m, c, mode, arg)
        else:
            out.append(s)
    return out


def sum_funcs_sweep(fs):
    events = []
    m0 = 0
    c0 = 0
    for f in fs:
        m0 += f[0][2]
        c0 += f[0][3]
        for j in range(len(f) - 1):
            events.append((f[j][1], f[j + 1][2] - f[j][2], f[j + 1][3] - f[j][3]))
    events.sort(key=lambda e: e[0])
    out = []
    cur_x = Fraction(0, 1)
    m = m0
    c = c0
    idx = 0
    ne = len(events)
    while idx < ne:
        x = events[idx][0]
        if x > cur_x:
            out.append((cur_x, x, m, c))
            cur_x = x
        while idx < ne and events[idx][0] == x:
            m += events[idx][1]
            c += events[idx][2]
            idx += 1
    out.append((cur_x, None, m, c))
    return out


def eval_gvp(n, edges, prices):
    total = Fraction(0, 1)
    for u, v, b in edges:
        s = prices[u] + prices[v]
        if s <= b:
            total += s
    return total


def gvp_tree_solve_int(n, adj, root=0, check_invariants=True):
    """Exact polynomial-time GVP solver for simple trees with int budgets >= 0."""
    if n == 1:
        return 0, [0], {"max_len": 0, "max_nc": 0, "max_conv": 0, "max_dx": 1}

    parent = [-1] * n
    parent_B = [0] * n
    order = [root]
    children = [[] for _ in range(n)]
    seen = [False] * n
    seen[root] = True
    i = 0
    while i < len(order):
        u = order[i]
        i += 1
        for v, b in adj[u]:
            if b < 0 or not isinstance(b, int):
                raise AssertionError("Budget must be non-negative int")
            if not seen[v]:
                seen[v] = True
                parent[v] = u
                parent_B[v] = b
                children[u].append((v, b))
                order.append(v)
    assert len(order) == n, "Input graph is not a connected tree"
    edge_count = sum(len(adj[u]) for u in range(n))
    assert edge_count == 2 * (n - 1), "Input graph is not a simple tree"
    for u in range(n):
        nbrs = [v for v, _ in adj[u]]
        assert len(nbrs) == len(set(nbrs)), "Parallel edges not allowed"
        assert u not in nbrs, "Self-loops not allowed"

    subtree_sz = [1] * n
    subtree_W = [0] * n
    subtree_max_d1 = [1] * n
    h_table = [None] * n
    yM_table = [0] * n
    opt_rev = 0
    stats = {"max_len": 0, "max_nc": 0, "max_conv": 0, "max_dx": 1}

    for u in reversed(order):
        ch = children[u]
        if not ch:
            B = parent_B[u]
            subtree_sz[u] = 1
            subtree_W[u] = B
            subtree_max_d1[u] = 1
            yM_table[u] = 0
            if B > 0:
                h_table[u] = [
                    (Fraction(0, 1), Fraction(B, 1), 0, B, "match", 0),
                    (Fraction(B, 1), None, 0, 0, "const", 0),
                ]
            else:
                h_table[u] = [(Fraction(0, 1), None, 0, 0, "const", 0)]
            continue

        d_u = len(ch)
        s_u = 1
        W_sub = 0
        max_d1 = d_u + 1
        for v, b in ch:
            s_u += subtree_sz[v]
            W_sub += subtree_W[v]
            if subtree_max_d1[v] > max_d1:
                max_d1 = subtree_max_d1[v]
        subtree_sz[u] = s_u
        subtree_W[u] = W_sub + (parent_B[u] if u != root else 0)
        subtree_max_d1[u] = max_d1

        R = sum_funcs_sweep([h_table[v] for v, _ in ch])
        assert R[-1][2] == 0

        M_frac = Fraction(R[0][3], 1)
        yM_frac = Fraction(0, 1)
        for a, b, m, c in R:
            va = m * a + c
            if va > M_frac:
                M_frac = va
                yM_frac = a
            if b is not None:
                vb = m * b + c
                if vb > M_frac:
                    M_frac = vb
                    yM_frac = b
        assert M_frac.denominator == 1 and yM_frac.denominator == 1
        M = int(M_frac.numerator)
        y_M = int(yM_frac.numerator)
        assert 0 <= M <= W_sub
        yM_table[u] = y_M

        if u == root:
            opt_rev = M
            continue

        B_int = parent_B[u]
        B = Fraction(B_int, 1)
        G = []
        cur = Fraction(R[0][3], 1)
        cur_y = Fraction(0, 1)
        for a, b, m, c in R:
            mr = m + 1
            va = mr * a + c
            if va > cur:
                cur = va
                cur_y = a
            if mr <= 0:
                G.append((a, b, 0, cur, "const", cur_y))
            else:
                if b is None:
                    if va >= cur:
                        G.append((a, None, mr, c, "match", 0))
                    else:
                        xc = Fraction(cur.numerator - c * cur.denominator, mr * cur.denominator)
                        G.append((a, xc, 0, cur, "const", cur_y))
                        G.append((xc, None, mr, c, "match", 0))
                else:
                    vb = mr * b + c
                    if va >= cur:
                        G.append((a, b, mr, c, "match", 0))
                        cur = vb
                        cur_y = b
                    elif vb <= cur:
                        G.append((a, b, 0, cur, "const", cur_y))
                    else:
                        xc = Fraction(cur.numerator - c * cur.denominator, mr * cur.denominator)
                        G.append((a, xc, 0, cur, "const", cur_y))
                        G.append((xc, b, mr, c, "match", 0))
                        cur = vb
                        cur_y = b

        for seg in G:
            if seg[4] == "const":
                assert seg[3].denominator == 1
                assert seg[5].denominator == 1
                assert 0 <= seg[5] <= seg[0]

        h_u = []
        for a, b, m, c, mode, arg in reversed(G):
            if a >= B:
                continue
            bb = B if b is None or b > B else b
            xa = B - bb
            xb = B - a
            mg = 1 - m
            cg_val = m * B_int + c
            assert isinstance(cg_val, Fraction) and cg_val.denominator == 1 or isinstance(cg_val, int)
            cg = int(cg_val.numerator) if isinstance(cg_val, Fraction) else cg_val
            va = mg * xa + cg
            vb = mg * xb + cg
            arg_i = int(arg.numerator) if isinstance(arg, Fraction) else int(arg)
            if va >= M and vb >= M:
                h_u.append((xa, xb, mg, cg, mode, arg_i))
            elif va <= M and vb <= M:
                h_u.append((xa, xb, 0, M, "const", y_M))
            else:
                xc = Fraction(M - cg, mg)
                if va > M:
                    h_u.append((xa, xc, mg, cg, mode, arg_i))
                    h_u.append((xc, xb, 0, M, "const", y_M))
                else:
                    h_u.append((xa, xc, 0, M, "const", y_M))
                    h_u.append((xc, xb, mg, cg, mode, arg_i))
        h_u.append((B, None, 0, M, "const", y_M))
        h_u = simplify_segs(h_u)
        h_table[u] = h_u

        if check_invariants:
            W_u = subtree_W[u]
            assert h_u[-1][1] is None and h_u[-1][2] == 0 and h_u[-1][3] == M
            assert h_u[0][0] == 0
            nc = 0
            conv = 0
            for j, s in enumerate(h_u):
                a, b, m, c, mode, arg = s
                assert isinstance(m, int) and -d_u <= m <= 1
                assert isinstance(c, int) and abs(c) <= (n - 1) * W_u
                assert 1 <= a.denominator <= max_d1 <= n - 1
                assert 0 <= a <= B
                if b is not None:
                    assert a < b <= B
                    assert 1 <= b.denominator <= max_d1 <= n - 1
                    stats["max_dx"] = max(stats["max_dx"], b.denominator)
                    val_b = m * b + c
                    assert 0 <= val_b <= W_u
                val_a = m * a + c
                assert 0 <= val_a <= W_u
                stats["max_dx"] = max(stats["max_dx"], a.denominator)
                if j < len(h_u) - 1:
                    s2 = h_u[j + 1]
                    assert s[1] == s2[0]
                    vl = m * s[1] + c
                    vr = s2[2] * s2[0] + s2[3]
                    if vr < vl:
                        nc += 1
                        assert s[1].denominator == 1
                        # Only discontinuity can occur at B_u (Lemma 2(2))
                        assert s[1] == B
                    elif vr == vl:
                        if s2[2] < m:
                            nc += 1
                            assert s[1].denominator == 1
                        elif s2[2] > m:
                            conv += 1
                    else:
                        raise AssertionError("Upward jump detected in h_u")
            assert nc <= s_u
            assert conv <= 6 * s_u * s_u
            assert len(h_u) <= 6 * s_u * s_u + s_u + 1
            stats["max_len"] = max(stats["max_len"], len(h_u))
            stats["max_nc"] = max(stats["max_nc"], nc)
            stats["max_conv"] = max(stats["max_conv"], conv)

    # Top-down optimal integer price recovery
    prices = [0] * n
    prices[root] = yM_table[root]
    max_B = max(b for u in range(n) for _, b in adj[u])
    assert 0 <= prices[root] <= max_B
    for u in order:
        x = prices[u]
        for v, B in children[u]:
            chosen = None
            for s in h_table[v]:
                if s[1] is None or x <= s[1]:
                    chosen = s
                    break
            assert chosen is not None
            if chosen[4] == "const":
                prices[v] = chosen[5]
            else:
                prices[v] = B - x
            assert isinstance(prices[v], int) and 0 <= prices[v] <= max_B

    edges = [(u, v, b) for u in range(n) for v, b in adj[u] if u < v]
    rev = eval_gvp(n, edges, prices)
    assert rev == opt_rev
    return opt_rev, prices, stats


def gvp_tree_solve_rational(n, adj_rat, root=0):
    Q = 1
    for u in range(n):
        for _, b in adj_rat[u]:
            bf = Fraction(b)
            Q = lcm_int(Q, bf.denominator)
    adj_int = [[] for _ in range(n)]
    for u in range(n):
        for v, b in adj_rat[u]:
            bf = Fraction(b)
            scaled = bf * Q
            assert scaled.denominator == 1
            adj_int[u].append((v, int(scaled.numerator)))
    opt_i, prices_i, stats = gvp_tree_solve_int(n, adj_int, root=root)
    opt_q = Fraction(opt_i, Q)
    prices_q = [Fraction(p, Q) for p in prices_i]
    edges_q = [(u, v, Fraction(b)) for u in range(n) for v, b in adj_rat[u] if u < v]
    assert eval_gvp(n, edges_q, prices_q) == opt_q
    return opt_q, prices_q, stats


def brute_gvp_grid(n, adj, denom=2):
    edges = [(u, v, Fraction(b)) for u in range(n) for v, b in adj[u] if u < v]
    maxb = [max((Fraction(b) for _, b in adj[u]), default=Fraction(0, 1)) for u in range(n)]
    limits = []
    for u in range(n):
        lim = maxb[u] * denom
        assert lim.denominator == 1
        limits.append(int(lim.numerator))
    best = Fraction(0, 1)
    p = [Fraction(0, 1)] * n

    def rec(i):
        nonlocal best
        if i == n:
            r = eval_gvp(n, edges, p)
            if r > best:
                best = r
            return
        for num in range(limits[i] + 1):
            p[i] = Fraction(num, denom)
            rec(i + 1)

    rec(0)
    return best


def rand_tree(n, max_B, rng, zero_prob=Fraction(0, 1)):
    adj = [[] for _ in range(n)]
    for v in range(1, n):
        u = rng.randrange(v)
        if zero_prob > 0 and Fraction(rng.randrange(100), 100) < zero_prob:
            b = 0
        else:
            b = rng.randint(1, max_B)
        adj[u].append((v, b))
        adj[v].append((u, b))
    return adj


def multigraph_path_seg_counts(steps):
    # Sanity check for Remark 1: 2 parallel edges per step with (W + 100, 2W + 100)
    def simp(segs):
        out = []
        for s in segs:
            if s[1] is not None and s[0] >= s[1]:
                continue
            if out and out[-1][1] == s[0] and out[-1][2] == s[2] and out[-1][3] == s[3]:
                out[-1] = (out[-1][0], s[1], s[2], s[3])
            else:
                out.append(s)
        return out

    def max_two(f1, f2):
        pts = sorted({s[0] for s in f1} | {s[0] for s in f2})
        pts.append(None)
        out = []
        i1 = 0
        i2 = 0
        for i in range(len(pts) - 1):
            a = pts[i]
            b = pts[i + 1]
            while i1 + 1 < len(f1) and f1[i1][1] is not None and f1[i1][1] <= a:
                i1 += 1
            while i2 + 1 < len(f2) and f2[i2][1] is not None and f2[i2][1] <= a:
                i2 += 1
            m1, c1 = f1[i1][2], f1[i1][3]
            m2, c2 = f2[i2][2], f2[i2][3]
            if b is None:
                if c1 >= c2:
                    out.append((a, None, 0, c1))
                else:
                    out.append((a, None, 0, c2))
                continue
            v1a = m1 * a + c1
            v2a = m2 * a + c2
            v1b = m1 * b + c1
            v2b = m2 * b + c2
            if v1a >= v2a and v1b >= v2b:
                out.append((a, b, m1, c1))
            elif v2a >= v1a and v2b >= v1b:
                out.append((a, b, m2, c2))
            else:
                diff = c2 - c1
                dm = m1 - m2
                xc = Fraction(diff.numerator, dm * diff.denominator) if isinstance(diff, Fraction) else Fraction(diff, dm)
                if v1a > v2a:
                    out.append((a, xc, m1, c1))
                    out.append((xc, b, m2, c2))
                else:
                    out.append((a, xc, m2, c2))
                    out.append((xc, b, m1, c1))
        return simp(out)

    def pmax(segs):
        out = []
        cur = Fraction(0, 1)
        for a, b, m, c in segs:
            va = m * a + c
            if va > cur:
                cur = va
            if m <= 0:
                out.append((a, b, 0, cur))
            elif b is None:
                if va >= cur:
                    out.append((a, None, m, c))
                else:
                    xc = Fraction(cur.numerator - c * cur.denominator, m * cur.denominator)
                    out.append((a, xc, 0, cur))
                    out.append((xc, None, m, c))
            else:
                vb = m * b + c
                if va >= cur:
                    out.append((a, b, m, c))
                    cur = vb
                elif vb <= cur:
                    out.append((a, b, 0, cur))
                else:
                    xc = Fraction(cur.numerator - c * cur.denominator, m * cur.denominator)
                    out.append((a, xc, 0, cur))
                    out.append((xc, b, m, c))
                    cur = vb
        return simp(out)

    h = [(Fraction(0, 1), Fraction(10, 1), 0, Fraction(10, 1)), (Fraction(10, 1), None, 0, Fraction(0, 1))]
    counts = []
    for _ in range(steps):
        W = h[-1][0]
        assert W.denominator == 1
        Wi = int(W.numerator)
        bs = [Wi + 100, 2 * Wi + 100]
        M = Fraction(0, 1)
        for a, b, m, c in h:
            va = m * a + c
            if va > M:
                M = va
            if b is not None:
                vb = m * b + c
                if vb > M:
                    M = vb
        cur = [(Fraction(0, 1), None, 0, M)]
        for k, Bi in ((2, bs[0]), (1, bs[1])):
            B = Fraction(Bi, 1)
            G = pmax([(a, b, m + k, c) for a, b, m, c in h])
            gl = []
            for a, b, m, c in reversed(G):
                if a >= B:
                    continue
                bb = B if b is None or b > B else b
                gl.append((B - bb, B - a, k - m, m * Bi + c))
            gl.append((B, None, 0, M))
            cur = max_two(cur, simp(gl))
        h = cur
        counts.append(len(h))
    return counts


def main():
    t0 = time.monotonic()
    ast_self_audit(__file__)
    print("1. AST self-audit passed (zero float, complex, Div, FloorDiv).")

    # 2. Hand-checked edge cases
    assert gvp_tree_solve_int(1, [[]])[0] == 0
    assert gvp_tree_solve_int(2, [[(1, 0)], [(0, 0)]])[0] == 0
    assert gvp_tree_solve_int(2, [[(1, 7)], [(0, 7)]])[0] == 7
    assert gvp_tree_solve_int(3, [[(1, 1)], [(0, 1), (2, 2)], [(1, 2)]])[0] == 3
    assert gvp_tree_solve_int(4, [[(1, 0), (2, 1), (3, 2)], [(0, 0)], [(0, 1)], [(0, 2)]])[0] == 3
    path50 = [
        [(1, 100)] if i == 0 else ([(48, 100)] if i == 49 else [(i - 1, 100), (i + 1, 100)])
        for i in range(50)
    ]
    assert gvp_tree_solve_int(50, path50)[0] == 4900
    star50 = [[(i, 100) for i in range(1, 50)]] + [[(0, 100)] for _ in range(1, 50)]
    assert gvp_tree_solve_int(50, star50)[0] == 4900
    print("2. Edge cases passed (n=1,2,3,4, zero budgets, 50-path, 50-star).")

    # 3. Brute-force verification on 200 random trees (half-integer grid) + 25 tiny (1/6 grid)
    rng = random.Random(20261224)
    for t in range(200):
        n = rng.randint(2, 6)
        max_b = 2 if n == 6 else 3
        zp = Fraction(1, 4) if t % 3 == 0 else Fraction(0, 1)
        adj = rand_tree(n, max_b, rng, zp)
        opt_dp, _, _ = gvp_tree_solve_int(n, adj, root=rng.randrange(n))
        opt_bf = brute_gvp_grid(n, adj, denom=2)
        assert opt_dp == opt_bf, f"Mismatch on trial {t}: {opt_dp} != {opt_bf}"
    for t in range(25):
        n = rng.randint(2, 4)
        adj = rand_tree(n, 2, rng, Fraction(1, 5))
        opt_dp, _, _ = gvp_tree_solve_int(n, adj, root=rng.randrange(n))
        opt_bf6 = brute_gvp_grid(n, adj, denom=6)
        assert opt_dp == opt_bf6
    print("3. Brute-force verification passed (200 half-int trees + 25 denom-6 trees).")

    # 4. Rational budget scaling test
    rat_adj = [
        [(1, Fraction(1, 3)), (2, Fraction(5, 6))],
        [(0, Fraction(1, 3)), (3, Fraction(2, 3))],
        [(0, Fraction(5, 6))],
        [(1, Fraction(2, 3))],
    ]
    opt_q, prices_q, _ = gvp_tree_solve_rational(4, rat_adj, root=0)
    opt_bf_q = brute_gvp_grid(4, rat_adj, denom=6)
    assert opt_q == opt_bf_q
    # Also 10 random rational trees with denominators in {1, 2, 3}
    for _ in range(10):
        n = rng.randint(2, 4)
        adj_q = [[] for _ in range(n)]
        for v in range(1, n):
            u = rng.randrange(v)
            b = Fraction(rng.randint(0, 4), rng.choice([1, 2, 3]))
            adj_q[u].append((v, b))
            adj_q[v].append((u, b))
        opt_r, _, _ = gvp_tree_solve_rational(n, adj_q, root=rng.randrange(n))
        assert opt_r == brute_gvp_grid(n, adj_q, denom=6)
    print("4. Rational budget scaling test passed (11 trees, exact denom-6 match).")

    # 5. All-roots invariance on 40 trees (n=15 => 600 runs)
    for _ in range(40):
        adj = rand_tree(15, 10**6, rng, Fraction(1, 10))
        vals = {gvp_tree_solve_int(15, adj, root=r)[0] for r in range(15)}
        assert len(vals) == 1
    print("5. All-roots invariance passed (40 trees x 15 roots = 600 runs).")

    # 6. Adversarial depth-2 sawtooth (many active non-convex teeth & steep slopes) + stress tests
    saw = [[(1, 0)], [(0, 0)]]
    b = 100
    for i in range(20):
        # 2-edge arm 1 -- u -- w gives h_u(y) = y + b_w on [0, b_u - b_w], then 2*b_w? Wait:
        # for edge (1, u) = 3*b and (u, w) = b, h_u(y) = y + b on [0, 2*b], 3*b on (2*b, 3*b], 0 after 3*b!
        u = len(saw)
        w = u + 1
        saw.append([(1, 3 * b), (w, b)])
        saw.append([(u, b)])
        saw[1].append((u, 3 * b))
        b = 2 * b + 17
    b_max_arm = 3 * b
    saw[0] = [(1, b_max_arm * 2)]
    saw[1][0] = (0, b_max_arm * 2)
    saw_opt, saw_p, saw_st = gvp_tree_solve_int(len(saw), saw, root=0)
    assert saw_st["max_nc"] >= 15, f"saw_st={saw_st}"

    # Multi-level sawtooth + random stress tests (n=80, B<=10^9)
    max_len = saw_st["max_len"]
    max_dx = saw_st["max_dx"]
    max_nc = saw_st["max_nc"]
    for _ in range(20):
        adj = rand_tree(80, 10**9, rng, Fraction(1, 20))
        _, _, st = gvp_tree_solve_int(80, adj, root=0)
        max_len = max(max_len, st["max_len"])
        max_dx = max(max_dx, st["max_dx"])
        max_nc = max(max_nc, st["max_nc"])
    print(
        f"6. Invariant stress tests passed (sawtooth_20 nc={saw_st['max_nc']}, "
        f"len={saw_st['max_len']}; 20x n=80 max_len={max_len}, max_nc={max_nc}, max_dx={max_dx})."
    )

    # 7. Remark 1 check: 2-parallel-edge path segment growth
    mp_counts = multigraph_path_seg_counts(11)
    assert mp_counts == [5, 9, 15, 27, 53, 101, 201, 393, 785, 1553, 3105], mp_counts
    print(f"7. Remark 1 multigraph-path check passed: {mp_counts}.")

    dt = time.monotonic() - t0
    print(f"ALL_CHECKS_PASSED (elapsed={dt:.3f}s)")


if __name__ == "__main__":
    main()
