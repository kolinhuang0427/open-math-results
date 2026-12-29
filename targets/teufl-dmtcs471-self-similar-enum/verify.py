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
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_bin):
            raise SystemExit("BANNED_AUGOP " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex", "pow", "divmod", "round", "eval", "exec"}:
                raise SystemExit("BANNED_CALL " + node.func.id)
    node_count = sum(1 for _ in ast.walk(tree))
    return sorted(set(imports)), node_count


def ipow(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i = i + 1
    return res


def half_floor(n):
    q = 0
    r = n
    while r >= 2:
        r = r - 2
        q = q + 1
    return q


def poly_trim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_add(p, q):
    n = len(p) if len(p) > len(q) else len(q)
    out = [0] * n
    for i in range(n):
        a = p[i] if i < len(p) else 0
        b = q[i] if i < len(q) else 0
        out[i] = a + b
    return poly_trim(out)


def poly_sub(p, q):
    n = len(p) if len(p) > len(q) else len(q)
    out = [0] * n
    for i in range(n):
        a = p[i] if i < len(p) else 0
        b = q[i] if i < len(q) else 0
        out[i] = a - b
    return poly_trim(out)


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i in range(len(p)):
        for j in range(len(q)):
            out[i + j] = out[i + j] + p[i] * q[j]
    return poly_trim(out)


def poly_scale(p, c):
    return poly_trim([c * x for x in p])


def poly_pow(p, e):
    res = [1]
    i = 0
    while i < e:
        res = poly_mul(res, p)
        i = i + 1
    return res


def poly_deriv(p):
    if len(p) <= 1:
        return [0]
    return poly_trim([i * p[i] for i in range(1, len(p))])


def poly_eval(p, x):
    acc = 0
    i = len(p) - 1
    while i >= 0:
        acc = acc * x + p[i]
        i = i - 1
    return acc


def build_ha(a):
    # v=0, u_1..u_a = 1..a, z = a+1, w = a+2
    n = a + 3
    z = a + 1
    w = a + 2
    edges = []
    for i in range(1, a + 1):
        edges.append((0, i))
        edges.append((i, z))
    edges.append((z, w))
    return n, edges, 0, w


def build_ga(a):
    # v=0, w=1, z1=2, z2=3, u_1..u_a = 4..a+3, u'_1..u'_a = a+4..2a+3
    z1 = 2
    z2 = 3
    edges = []
    for i in range(a):
        ui = 4 + i
        edges.append((0, ui))
        edges.append((ui, z1))
    edges.append((z1, 1))
    edges.append((0, z2))
    for i in range(a):
        upi = 4 + a + i
        edges.append((z2, upi))
        edges.append((upi, 1))
    n = 4 + a + a
    return n, edges, 0, 1, z1, z2


def brute_sf_polys(n, edges, v, w):
    m = len(edges)
    total = ipow(2, m)
    p = [0] * n
    r = [0] * n
    for mask in range(total):
        par = list(range(n))
        rem = mask
        cnt = 0
        acyclic = True
        for i in range(m):
            q = half_floor(rem)
            bit = rem - (q + q)
            rem = q
            if bit == 1:
                cnt = cnt + 1
                x, y = edges[i]
                rx = x
                while par[rx] != rx:
                    rx = par[rx]
                ry = y
                while par[ry] != ry:
                    ry = par[ry]
                if rx == ry:
                    acyclic = False
                    break
                par[rx] = ry
        if not acyclic:
            continue
        rv = v
        while par[rv] != rv:
            rv = par[rv]
        rw = w
        while par[rw] != rw:
            rw = par[rw]
        if rv == rw:
            p[cnt] = p[cnt] + 1
        else:
            r[cnt] = r[cnt] + 1
    return poly_trim(p), poly_trim(r)


def is_connected_excluding(n, edges, excluded):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u == excluded or v == excluded:
            continue
        adj[u].append(v)
        adj[v].append(u)
    start = 0 if excluded != 0 else 1
    seen = [False] * n
    seen[start] = True
    stack = [start]
    cnt = 1
    while stack:
        u = stack.pop()
        for nxt in adj[u]:
            if not seen[nxt]:
                seen[nxt] = True
                cnt = cnt + 1
                stack.append(nxt)
    target = n if excluded < 0 else n - 1
    return cnt == target


def bfs_dist(n, edges, src, dst):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    dist = [-1] * n
    dist[src] = 0
    queue = [src]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        for nxt in adj[u]:
            if dist[nxt] == -1:
                dist[nxt] = dist[u] + 1
                queue.append(nxt)
    return dist[dst]


def check_ga_structure(a):
    n, edges, v, w, z1, z2 = build_ga(a)
    assert n == 2 * a + 4
    assert len(edges) == 4 * a + 2
    # Simple
    eset = set()
    for x, y in edges:
        assert x != y
        e = (x, y) if x < y else (y, x)
        assert e not in eset
        eset.add(e)
    # Connected and 2-connected
    assert is_connected_excluding(n, edges, -1)
    for x in range(n):
        assert is_connected_excluding(n, edges, x)
    # Bipartite
    color = {}
    color[v] = 0
    color[z1] = 0
    color[w] = 1
    color[z2] = 1
    for i in range(a):
        color[4 + i] = 1
        color[4 + a + i] = 0
    for x, y in edges:
        assert color[x] != color[y]
    # Explicit v <-> w involution
    perm = [0] * n
    perm[0] = 1
    perm[1] = 0
    perm[2] = 3
    perm[3] = 2
    for i in range(a):
        perm[4 + i] = 4 + a + i
        perm[4 + a + i] = 4 + i
    for x in range(n):
        assert perm[perm[x]] == x
    for x, y in eset:
        px = perm[x]
        py = perm[y]
        pe = (px, py) if px < py else (py, px)
        assert pe in eset
    # Distance d(v, w) = 3
    assert bfs_dist(n, edges, v, w) == 3
    return n, len(edges)


def main():
    imports, nodes = ast_self_audit(__file__)
    assert imports == ["ast", "sys"]

    # 1. Brute-force spanning-forest checks for H_1, H_2, H_3 and G_1, G_2
    for a in (1, 2, 3):
        n, edges, v, w = build_ha(a)
        p_bf, r_bf = brute_sf_polys(n, edges, v, w)
        pow12 = poly_pow([1, 2], a - 1)
        p_th = poly_mul([0, 0, 0, a], pow12)
        r_th = poly_mul([1, 3, a + 2], pow12)
        assert p_bf == p_th
        assert r_bf == r_th

    for a in (1, 2):
        n, edges, v, w, _, _ = build_ga(a)
        p_bf, r_bf = brute_sf_polys(n, edges, v, w)
        pow12 = poly_pow([1, 2], a - 1)
        ph = poly_mul([0, 0, 0, a], pow12)
        rh = poly_mul([1, 3, a + 2], pow12)
        p_th = poly_scale(poly_mul(ph, rh), 2)
        r_th = poly_mul(rh, rh)
        assert p_bf == p_th
        assert r_bf == r_th

    # 2. Structural checks for G_8 and G_10
    n8, m8 = check_ga_structure(8)
    n10, m10 = check_ga_structure(10)
    assert n8 == 20 and m8 == 34
    assert n10 == 24 and m10 == 42

    # 3. Exact derivative numerators N1, N2 (reduced and full unreduced for H_8, G_8)
    for a in range(8, 14):
        p = [0, 0, 0, 2 * a]
        r = [1, 3, a + 2]
        n1 = poly_sub(poly_mul(poly_deriv(p), r), poly_mul(p, poly_deriv(r)))
        n2 = poly_sub(poly_mul(poly_deriv(n1), r), poly_mul(poly_scale(poly_deriv(r), 2), n1))
        n2_closed = [0, 12 * a, 36 * a, -4 * a * (a - 7)]
        assert n2 == n2_closed
        # Check rho(G_a) = (a+2)/(2a) < 1
        assert a + 2 < 2 * a

    # Full unreduced H_8 (deg 10 / 9) and G_8 (deg 19 / 18)
    pow8 = poly_pow([1, 2], 7)
    p_h8 = poly_mul([0, 0, 0, 8], pow8)
    r_h8 = poly_mul([1, 3, 10], pow8)
    assert len(p_h8) - 1 == 10 and len(r_h8) - 1 == 9
    n1_h8 = poly_sub(poly_mul(poly_deriv(p_h8), r_h8), poly_mul(p_h8, poly_deriv(r_h8)))
    n2_h8 = poly_sub(poly_mul(poly_deriv(n1_h8), r_h8), poly_mul(poly_scale(poly_deriv(r_h8), 2), n1_h8))
    assert poly_eval(n2_h8, 10) < 0

    p_g8 = poly_scale(poly_mul(p_h8, r_h8), 2)
    r_g8 = poly_mul(r_h8, r_h8)
    assert len(p_g8) - 1 == 19 and len(r_g8) - 1 == 18
    # Exact resistance rho = lead(r_g8)/lead(p_g8) = 5/8
    assert 8 * r_g8[-1] == 5 * p_g8[-1]
    n1_g8 = poly_sub(poly_mul(poly_deriv(p_g8), r_g8), poly_mul(p_g8, poly_deriv(r_g8)))
    n2_g8 = poly_sub(poly_mul(poly_deriv(n1_g8), r_g8), poly_mul(poly_scale(poly_deriv(r_g8), 2), n1_g8))
    assert poly_eval(n2_g8, 10) < 0

    # Exact reduced second-derivative values
    for a, x, exp_n2, exp_q in ((8, 10, -2240, 1031), (10, 4, -1440, 205), (13, 2, -312, 67)):
        p = [0, 0, 0, 2 * a]
        r = [1, 3, a + 2]
        n1 = poly_sub(poly_mul(poly_deriv(p), r), poly_mul(p, poly_deriv(r)))
        n2 = poly_sub(poly_mul(poly_deriv(n1), r), poly_mul(poly_scale(poly_deriv(r), 2), n1))
        assert poly_eval(n2, x) == exp_n2
        assert poly_eval(r, x) == exp_q
        assert exp_n2 < 0
    assert 1031 * 1031 * 1031 == 1095912791

    # 4. Direct 3-point chord concavity checks (zero calculus): f(x-h) + f(x+h) < 2*f(x)
    def assert_strict_chord_concave(p, r, x, h):
        xl = x - h
        xr = x + h
        pl, rl = poly_eval(p, xl), poly_eval(r, xl)
        pm, rm = poly_eval(p, x), poly_eval(r, x)
        pr, rr = poly_eval(p, xr), poly_eval(r, xr)
        assert rl > 0 and rm > 0 and rr > 0
        lhs = (pl * rr + pr * rl) * rm
        rhs = 2 * pm * rl * rr
        assert lhs < rhs

    assert_strict_chord_concave(p_h8, r_h8, 10, 2)
    assert_strict_chord_concave(p_g8, r_g8, 10, 2)
    assert_strict_chord_concave([0, 0, 0, 20], [1, 3, 12], 4, 1)
    assert_strict_chord_concave([0, 0, 0, 26], [1, 3, 15], 3, 1)

    # 5. Proposition 4 expansion check for G_8: 125*x*p_red(x) - (200*x^2 - 60*x - 2)*q_8(x) = 66*x + 2
    prop4_lhs = poly_sub(
        poly_mul([0, 125], [0, 0, 0, 16]),
        poly_mul([-2, -60, 200], [1, 3, 10]),
    )
    assert prop4_lhs == [2, 66]

    print(
        f"TEUFL_DMTCS471_VERIFY PASS | imports={imports} nodes={nodes} | "
        f"bf_H1_3=PASS bf_G1_2=PASS | G8_struct=(n={n8},m={m8},2conn=True,bip=True,sym=True,d=3,rho=5/8) "
        f"G10_struct=(n={n10},m={m10},rho=3/5) | full_H8_N2_10<0 full_G8_N2_10<0 "
        f"G8_f2_10=-2240/1095912791 G10_f2_4=-1440/8615125 G13_f2_2=-312/300763 | "
        f"chord_concave=4 prop4_ok=True"
    )


if __name__ == "__main__":
    main()
