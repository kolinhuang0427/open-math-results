import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    imports = []
    banned_bin = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    banned_aug = banned_bin
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise SystemExit("BANNED_IMPORT " + alias.name)
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise SystemExit("BANNED_IMPORT_FROM")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise SystemExit("BANNED_FLOAT_CONST")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_bin):
            raise SystemExit("BANNED_BINOP " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_aug):
            raise SystemExit("BANNED_AUGOP " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex", "pow", "divmod", "round", "eval", "exec"}:
                raise SystemExit("BANNED_CALL " + node.func.id)
    node_count = sum(1 for _ in ast.walk(tree))
    return sorted(set(imports)), node_count


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        half = 0
        rem = e
        while rem >= 2:
            rem = rem - 2
            half = half + 1
        if rem == 1:
            res = res * b
        e = half
        if e > 0:
            b = b * b
    return res


def half_floor(n):
    q = 0
    r = n
    while r >= 2:
        r = r - 2
        q = q + 1
    return q


def is_odd(n):
    r = n
    while r >= 2:
        r = r - 2
    return r == 1


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res = res * i
        i = i + 1
    return res


def has_claw(adj, n):
    for c in range(n):
        nbrs = [v for v in range(n) if adj[c][v]]
        ln = len(nbrs)
        for i in range(ln):
            u = nbrs[i]
            for j in range(i + 1, ln):
                v = nbrs[j]
                if adj[u][v]:
                    continue
                for w_idx in range(j + 1, ln):
                    w = nbrs[w_idx]
                    if (not adj[u][w]) and (not adj[v][w]):
                        return True
    return False


def is_connected(adj, n):
    seen = [False] * n
    seen[0] = True
    stack = [0]
    count = 1
    while stack:
        u = stack.pop()
        for v in range(n):
            if adj[u][v] and not seen[v]:
                seen[v] = True
                count = count + 1
                stack.append(v)
    return count == n


def check_cobipartite(m):
    n = m + m
    edges_ab = []
    for a in range(m):
        for b in range(m, n):
            edges_ab.append((a, b))
    num_ab = len(edges_ab)
    assert num_ab == m * m
    total = ipow(2, num_ab)
    conn_count = 0
    for mask in range(total):
        adj = [[False] * n for _ in range(n)]
        for i in range(m):
            for j in range(i + 1, m):
                adj[i][j] = True
                adj[j][i] = True
        for i in range(m, n):
            for j in range(i + 1, n):
                adj[i][j] = True
                adj[j][i] = True
        rem = mask
        for idx in range(num_ab):
            q = half_floor(rem)
            bit = rem - (q + q)
            rem = q
            if bit == 1:
                u, v = edges_ab[idx]
                adj[u][v] = True
                adj[v][u] = True
        assert not has_claw(adj, n)
        if is_connected(adj, n):
            conn_count = conn_count + 1
    assert conn_count == total - 1
    return total, conn_count


def path_unit_edges(pts):
    edges = set()
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        if y1 == y2:
            lo = x1 if x1 < x2 else x2
            hi = x2 if x1 < x2 else x1
            for x in range(lo, hi):
                edges.add((0, x, y1))
        elif x1 == x2:
            lo = y1 if y1 < y2 else y2
            hi = y2 if y1 < y2 else y1
            for y in range(lo, hi):
                edges.add((1, x1, y))
        else:
            raise SystemExit("NON_ORTHOGONAL_SEGMENT")
    return edges


def encode_and_decode_test(k, paths):
    n = len(paths)
    xs = set()
    ys = set()
    for pts in paths:
        if len(pts) >= 2:
            for x, y in pts:
                xs.add(x)
                ys.add(y)
    max_per = half_floor(k) + 2
    M = max_per * n
    assert len(xs) <= M
    assert len(ys) <= M
    xs_sorted = sorted(xs)
    ys_sorted = sorted(ys)
    phi_x = {val: idx for idx, val in enumerate(xs_sorted)}
    phi_y = {val: idx for idx, val in enumerate(ys_sorted)}

    codes = []
    for pts in paths:
        if len(pts) <= 1:
            codes.append(None)
            continue
        segs = len(pts) - 1
        assert segs <= k + 1
        x0, y0 = pts[0]
        x1, y1 = pts[1]
        if y0 == y1:
            assert x0 != x1
            bit = 0
            a = [phi_y[y0], phi_x[x0]]
            cx = phi_x[x0]
            cy = phi_y[y0]
            for t in range(1, k + 2):
                if t <= segs:
                    xt, yt = pts[t]
                    px, py = pts[t - 1]
                    if is_odd(t):
                        assert yt == py and xt != px
                        cx = phi_x[xt]
                        a.append(cx)
                    else:
                        assert xt == px and yt != py
                        cy = phi_y[yt]
                        a.append(cy)
                else:
                    a.append(cx if is_odd(t) else cy)
        else:
            assert x0 == x1 and y0 != y1
            bit = 1
            a = [phi_x[x0], phi_y[y0]]
            cx = phi_x[x0]
            cy = phi_y[y0]
            for t in range(1, k + 2):
                if t <= segs:
                    xt, yt = pts[t]
                    px, py = pts[t - 1]
                    if is_odd(t):
                        assert xt == px and yt != py
                        cy = phi_y[yt]
                        a.append(cy)
                    else:
                        assert yt == py and xt != px
                        cx = phi_x[xt]
                        a.append(cx)
                else:
                    a.append(cy if is_odd(t) else cx)
        assert len(a) == k + 3
        for coord in a:
            assert 0 <= coord < M
        codes.append((bit, a))

    orig_edges = [path_unit_edges(pts) for pts in paths]
    dec_edges = []
    for code in codes:
        if code is None:
            dec_edges.append(set())
            continue
        bit, a = code
        if bit == 0:
            cx = a[1]
            cy = a[0]
            dpts = [(cx, cy)]
            for t in range(1, k + 2):
                if is_odd(t):
                    cx = a[t + 1]
                else:
                    cy = a[t + 1]
                dpts.append((cx, cy))
        else:
            cx = a[0]
            cy = a[1]
            dpts = [(cx, cy)]
            for t in range(1, k + 2):
                if is_odd(t):
                    cy = a[t + 1]
                else:
                    cx = a[t + 1]
                dpts.append((cx, cy))
        dec_edges.append(path_unit_edges(dpts))

    checks = 0
    for i in range(n):
        for j in range(i + 1, n):
            orig_hit = len(orig_edges[i].intersection(orig_edges[j])) > 0
            dec_hit = len(dec_edges[i].intersection(dec_edges[j])) > 0
            assert orig_hit == dec_hit
            checks = checks + 1
    return checks


def main():
    imports, nodes = ast_self_audit(__file__)
    assert imports == ["ast", "sys"]

    # 1. Lemma 1 exact verification on m=2 and m=3
    t2, c2 = check_cobipartite(2)
    t3, c3 = check_cobipartite(3)
    assert t2 == 16 and c2 == 15
    assert t3 == 512 and c3 == 511

    # 2. Lemma 2 encoder/decoder + compression exact adjacency verification
    paths_k2 = [
        [(0, 0)],  # empty / isolated
        [(-100, 5), (20, 5)],  # H
        [(20, 5), (20, -40)],  # V touching H at vertex only (non-edge!)
        [(20, 5), (7777, 5), (7777, 10)],  # HV touching H at vertex only
        [(10, 5), (25, 5), (25, 10)],  # HV sharing unit edge with H and V
        [(20, -100), (20, 5), (10, 5)],  # VH backwards sharing edges
        [(-100, 100), (-50, 100), (-50, 5), (15, 5), ],  # HVH sharing edge with H, HV
        [(25, 15), (25, -40), (10, -40), (10, 5)],  # VHV
        [(7777, 10), (7777, 20), (8000, 20), (8000, 10)],  # U-shape
        [(-50, 100), (-100, 100)],  # exact reverse H
    ]
    ec_k2 = encode_and_decode_test(2, paths_k2)
    paths_k0 = [[(-5, 0), (5, 0)], [(5, 0), (10, 0)], [(0, 0), (3, 0)], [(5, -2), (5, 2)]]
    ec_k0 = encode_and_decode_test(0, paths_k0)
    paths_k1 = [[(0, 0), (10, 0), (10, 10)], [(10, 5), (10, 20), (0, 20)], [(0, 0), (0, 20)]]
    ec_k1 = encode_and_decode_test(1, paths_k1)
    paths_k3 = [
        [(0, 0), (5, 0), (5, 5), (10, 5), (10, 10)],
        [(10, 5), (10, 0), (5, 0), (5, -5), (0, -5)],
        [(2, 0), (2, 10), (10, 10)],
    ]
    ec_k3 = encode_and_decode_test(3, paths_k3)
    enc_checks = ec_k0 + ec_k1 + ec_k2 + ec_k3

    # 3. Theorem 1 exact integer counting inequalities (k=2)
    # Labeled threshold m=94 (n=188), verify m=93 fails
    u93 = ipow(1 + 2 * ipow(3 * 186, 5), 186)
    l93 = ipow(2, 93 * 93)
    assert u93 >= l93
    u94 = ipow(1 + 2 * ipow(3 * 188, 5), 188)
    l94 = ipow(2, 94 * 94)
    assert u94 < l94
    assert u94 < l94 - 1

    # Non-isomorphic connected threshold m=109 (n=218), verify m=108 fails
    u108 = fact(216) * ipow(1 + 2 * ipow(3 * 216, 5), 216)
    l108 = ipow(2, 108 * 108) - 1
    assert u108 >= l108
    u109 = fact(218) * ipow(1 + 2 * ipow(3 * 218, 5), 218)
    l109 = ipow(2, 109 * 109) - 1
    assert u109 < l109

    # Clean power-of-2 proof witness m=128 (n=256)
    assert 1 + 2 * ipow(768, 5) < ipow(2, 52)
    assert fact(256) <= ipow(256, 256)
    assert ipow(256, 256) == ipow(2, 2048)
    u128 = fact(256) * ipow(1 + 2 * ipow(768, 5), 256)
    l128 = ipow(2, 128 * 128) - 1
    assert ipow(2, 2175) * u128 < l128

    # 4. Theorem 2 exact inequalities for k=0..6 (m = 24*(k+3)^2)
    for k in range(7):
        c = k + 3
        m = 24 * c * c
        n = m + m
        M = (half_floor(k) + 2) * n
        assert M < 2 * m * c
        u_base = 1 + 2 * ipow(M, c)
        assert u_base <= ipow(2 * m * c, c + 1)
        lhs = fact(n) * ipow(u_base, n)
        rhs = ipow(2, m * m) - 1
        assert lhs < rhs

    # Induction helper checks: 2^(2c) > 4c for c=3..20, and 2^(3b) > 32b for b=3..15
    for c in range(3, 21):
        assert ipow(2, 2 * c) > 4 * c
    for b in range(3, 16):
        assert ipow(2, 3 * b) > 32 * b

    # Sharp Omega(n/log n) instances b=3, 4 (m=16*2^b*b)
    for b in (3, 4):
        c = ipow(2, b)
        k = c - 3
        m = 16 * c * b
        n = m + m
        M = (half_floor(k) + 2) * n
        u_base = 1 + 2 * ipow(M, c)
        assert 2 * m * c < ipow(2, 3 * b + 5)
        assert 2 * (c + 2) * (3 * b + 5) < m - 1
        assert fact(n) * ipow(u_base, n) < ipow(2, m * m) - 1

    print(
        f"BIEDL_DMTCS482_VERIFY PASS | imports={imports} nodes={nodes} | "
        f"cobip_m2=({t2},{c2}) cobip_m3=({t3},{c3}) enc_checks={enc_checks} | "
        f"k2_labeled_n=188 k2_unlab_conn_n=218 k2_pow2_n=256 margin_bits>=2175 | "
        f"thm2_k0_6=PASS thm2_sharp_b3_4=PASS"
    )


if __name__ == "__main__":
    main()
