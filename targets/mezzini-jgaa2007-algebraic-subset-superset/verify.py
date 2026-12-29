import ast
import sys


def ast_self_audit(path):
    with open(path, 'r', encoding='utf-8') as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    bad_attr_names = {'system', 'popen', 'exec', 'eval', 'subprocess', 'socket',
                      'urllib', 'http', 'random', 'pow', 'sqrt'}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(str(node.module))
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                fconsts = fconsts + 1
            elif isinstance(node.value, complex):
                cconsts = cconsts + 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == 'open':
                    open_calls = open_calls + 1
                if node.func.id in ('eval', 'exec', 'compile', '__import__', 'pow'):
                    bad_names = bad_names + 1
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in bad_attr_names:
                    bad_attr = bad_attr + 1
        elif isinstance(node, ast.Name):
            if node.id in ('eval', 'exec', 'compile', '__import__'):
                bad_names = bad_names + 1
    assert imports == {'ast', 'sys'}, imports
    assert binops.issubset({'Add', 'Mult', 'Sub'}), binops
    assert len(augops) == 0, augops
    assert unops.issubset({'Not', 'USub'}), unops
    assert fconsts == 0 and cconsts == 0, (fconsts, cconsts)
    assert open_calls == 1, open_calls
    assert bad_attr == 0 and bad_names == 0, (bad_attr, bad_names)
    print('AST_SELF_AUDIT=PASS imports=' + str(sorted(imports))
          + ' binops=' + str(sorted(binops))
          + ' augops=[]'
          + ' unops=' + str(sorted(unops))
          + ' fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0')


# --- Pure-integer helpers (no div, mod, bitops, pow, floats) ---
def is_even(k):
    q = 0
    if k < 0:
        k = -k
    while q + q < k:
        q = q + 1
    return q + q == k


def neg_lit(lit):
    if is_even(lit):
        return lit + 1
    return lit - 1


def abs_int(x):
    if x < 0:
        return -x
    return x


def rem_sub(a, b):
    while a >= b:
        a = a - b
    return a


def pow2(n):
    cur = 1
    i = 0
    while i < n:
        cur = cur + cur
        i = i + 1
    return cur


def decode_bits(mask, n):
    pows = []
    cur = 1
    i = 0
    while i < n:
        pows.append(cur)
        cur = cur + cur
        i = i + 1
    rem = mask
    bits = []
    cnt = 0
    i = n - 1
    while i >= 0:
        if rem >= pows[i]:
            rem = rem - pows[i]
            bits.append(1)
            cnt = cnt + 1
        else:
            bits.append(0)
        i = i - 1
    bits.reverse()
    return bits, cnt


# --- Exact 2-SAT solver (iterative Kosaraju) ---
def solve_2sat(nvars, clauses):
    total = 2 * nvars
    g = [[] for _ in range(total)]
    gr = [[] for _ in range(total)]
    for a, b in clauses:
        na = neg_lit(a)
        nb = neg_lit(b)
        g[na].append(b)
        gr[b].append(na)
        g[nb].append(a)
        gr[a].append(nb)
    order = []
    vis = [False] * total
    for s in range(total):
        if vis[s]:
            continue
        stack = [(s, 0)]
        vis[s] = True
        while len(stack) > 0:
            u, idx = stack[-1]
            if idx < len(g[u]):
                stack[-1] = (u, idx + 1)
                v = g[u][idx]
                if not vis[v]:
                    vis[v] = True
                    stack.append((v, 0))
            else:
                order.append(u)
                stack.pop()
    comp = [-1] * total
    cid = 0
    for s in reversed(order):
        if comp[s] != -1:
            continue
        stack = [s]
        comp[s] = cid
        while len(stack) > 0:
            u = stack.pop()
            for v in gr[u]:
                if comp[v] == -1:
                    comp[v] = cid
                    stack.append(v)
        cid = cid + 1
    assign = [0] * nvars
    for i in range(nvars):
        p = 2 * i
        q = p + 1
        if comp[p] == comp[q]:
            return None
        if comp[p] > comp[q]:
            assign[i] = 1
        else:
            assign[i] = 0
    return assign


# --- OP1: 3|V|-variable 2-SAT for connected graph with >= 1 loop ---
def op1_2sat(n, links, loops, f_links, f_loops, mode):
    def pos(v, k):
        return 2 * (3 * v + k)

    def neg(v, k):
        return 2 * (3 * v + k) + 1

    base = []
    for v in range(n):
        base.append((neg(v, 2), pos(v, 1)))
        base.append((neg(v, 1), pos(v, 0)))

    def add_eq1_loop(cs, v):
        cs.append((pos(v, 1), pos(v, 1)))
        cs.append((neg(v, 2), neg(v, 2)))

    def add_eq0_loop(cs, v):
        cs.append((pos(v, 0), pos(v, 0)))
        cs.append((neg(v, 1), neg(v, 1)))

    def add_01_loop(cs, v):
        cs.append((pos(v, 0), pos(v, 0)))
        cs.append((neg(v, 2), neg(v, 2)))

    def add_le1_link(cs, u, v):
        cs.append((neg(u, 2), neg(v, 0)))
        cs.append((neg(u, 1), neg(v, 1)))
        cs.append((neg(u, 0), neg(v, 2)))

    def add_ge1_link(cs, u, v):
        cs.append((pos(u, 2), pos(v, 0)))
        cs.append((pos(u, 1), pos(v, 1)))
        cs.append((pos(u, 0), pos(v, 2)))

    def add_ge0_link(cs, u, v):
        cs.append((pos(u, 0), pos(v, 1)))
        cs.append((pos(u, 1), pos(v, 0)))

    def add_eq1_link(cs, u, v):
        add_le1_link(cs, u, v)
        add_ge1_link(cs, u, v)

    def add_01_link(cs, u, v):
        add_le1_link(cs, u, v)
        add_ge0_link(cs, u, v)

    for v in loops:
        if v in f_loops:
            add_eq1_loop(base, v)
        else:
            add_01_loop(base, v)
    for u, v in links:
        if (u, v) in f_links:
            add_eq1_link(base, u, v)
        else:
            add_01_link(base, u, v)

    def decode(a):
        return [-1 + a[3 * v] + a[3 * v + 1] + a[3 * v + 2] for v in range(n)]

    def valid_c(c):
        for v in loops:
            if v in f_loops:
                if c[v] != 1:
                    return False
            else:
                if c[v] != 0 and c[v] != 1:
                    return False
        for u, v in links:
            s = c[u] + c[v]
            if (u, v) in f_links:
                if s != 1:
                    return False
            else:
                if s != 0 and s != 1:
                    return False
        return True

    def restrict_01(cs):
        for w in range(n):
            cs.append((pos(w, 0), pos(w, 0)))
            cs.append((neg(w, 2), neg(w, 2)))

    ef_loops = [v for v in loops if v not in f_loops]
    ef_links = [e for e in links if e not in f_links]

    if mode == 'nonstrict':
        cs = list(base)
        restrict_01(cs)
        a = solve_2sat(3 * n, cs)
        if a is None:
            return None
        c = decode(a)
        assert valid_c(c)
        return c

    zopts = []
    for v in ef_loops:
        zopts.append(('loop0', v, -1))
    for u, v in ef_links:
        zopts.append(('link00', u, v))
        zopts.append(('link1m1', u, v))
        zopts.append(('link1m1', v, u))

    def apply_z(cs, opt):
        kind, u, v = opt
        if kind == 'loop0':
            add_eq0_loop(cs, u)
            restrict_01(cs)
        elif kind == 'link00':
            add_eq0_loop(cs, u)
            add_eq0_loop(cs, v)
            restrict_01(cs)
        elif kind == 'link1m1':
            add_eq1_loop(cs, u)
            cs.append((neg(v, 0), neg(v, 0)))

    def z_edge_id(opt):
        kind, u, v = opt
        if kind == 'loop0':
            return ('loop', u, -1)
        if u < v:
            return ('link', u, v)
        return ('link', v, u)

    def check_z(c, opt):
        kind, u, v = opt
        if kind == 'loop0':
            return c[u] == 0
        return c[u] + c[v] == 0

    if mode == 'proper':
        for z in zopts:
            cs = list(base)
            apply_z(cs, z)
            a = solve_2sat(3 * n, cs)
            if a is not None:
                c = decode(a)
                assert valid_c(c)
                assert check_z(c, z)
                return c
        return None

    oopts = [('loop1', v, -1) for v in ef_loops] + [('link1', u, v) for u, v in ef_links]

    def o_edge_id(opt):
        kind, u, v = opt
        if kind == 'loop1':
            return ('loop', u, -1)
        if u < v:
            return ('link', u, v)
        return ('link', v, u)

    if mode == 'strict_nonproper':
        for o in oopts:
            cs = list(base)
            restrict_01(cs)
            if o[0] == 'loop1':
                add_eq1_loop(cs, o[1])
            else:
                add_eq1_link(cs, o[1], o[2])
            a = solve_2sat(3 * n, cs)
            if a is not None:
                c = decode(a)
                assert valid_c(c)
                if o[0] == 'loop1':
                    assert c[o[1]] == 1
                else:
                    assert c[o[1]] + c[o[2]] == 1
                return c
        return None

    if mode == 'strict':
        for z in zopts:
            zid = z_edge_id(z)
            for o in oopts:
                if zid == o_edge_id(o):
                    continue
                cs = list(base)
                apply_z(cs, z)
                if o[0] == 'loop1':
                    add_eq1_loop(cs, o[1])
                else:
                    add_eq1_link(cs, o[1], o[2])
                a = solve_2sat(3 * n, cs)
                if a is not None:
                    c = decode(a)
                    assert valid_c(c)
                    assert check_z(c, z)
                    if o[0] == 'loop1':
                        assert c[o[1]] == 1
                    else:
                        assert c[o[1]] + c[o[2]] == 1
                    return c
        return None
    raise ValueError('bad mode')


def brute_op1(n, links, loops, f_links, f_loops, lo, hi, mode):
    ef_loops = [v for v in loops if v not in f_loops]
    ef_links = [e for e in links if e not in f_links]
    adj = [[] for _ in range(n)]
    for u, v in f_links:
        adj[u].append(v)
        adj[v].append(u)
    comp = [-1] * n
    par = [0] * n
    comps = []
    fixed = {}
    for s in range(n):
        if comp[s] != -1:
            continue
        cid = len(comps)
        nodes = [s]
        comp[s] = cid
        par[s] = 0
        q = [s]
        while len(q) > 0:
            u = q.pop()
            for v in adj[u]:
                if comp[v] == -1:
                    comp[v] = cid
                    par[v] = 1 - par[u]
                    nodes.append(v)
                    q.append(v)
                elif par[v] == par[u]:
                    return None
        comps.append(nodes)
    for v in f_loops:
        cid = comp[v]
        if par[v] == 0:
            val = 1
        else:
            val = 0
        if cid in fixed and fixed[cid] != val:
            return None
        fixed[cid] = val
    dom = []
    for i in range(len(comps)):
        if i in fixed:
            dom.append([fixed[i]])
        else:
            dom.append(list(range(lo, hi + 1)))
    for v in ef_loops:
        dom[comp[v]] = [t for t in dom[comp[v]] if t == 0 or t == 1]
    nbr = [[] for _ in range(len(comps))]
    for u, v in ef_links:
        c1 = comp[u]
        p1 = par[u]
        c2 = comp[v]
        p2 = par[v]
        if c1 == c2:
            if p1 == p2:
                if p1 == 0:
                    req = 0
                else:
                    req = 1
                dom[c1] = [t for t in dom[c1] if t == req]
        else:
            nbr[c1].append((c2, p1, p2))
            nbr[c2].append((c1, p2, p1))
    if any(len(d) == 0 for d in dom):
        return None

    def vval(t, p):
        if p == 0:
            return t
        return 1 - t

    def bt(i, assigned):
        if i == len(comps):
            c = [vval(assigned[comp[v]], par[v]) for v in range(n)]
            if any(c[v] < lo or c[v] > hi for v in range(n)):
                return None
            has0 = (any(c[v] == 0 for v in ef_loops)
                    or any(c[u] + c[v] == 0 for u, v in ef_links))
            has1 = (any(c[v] == 1 for v in ef_loops)
                    or any(c[u] + c[v] == 1 for u, v in ef_links))
            if mode == 'nonstrict':
                return c
            if mode == 'proper' and has0:
                return c
            if mode == 'strict_nonproper' and has1:
                return c
            if mode == 'strict' and has0 and has1:
                return c
            return None
        for t in dom[i]:
            ok = True
            for c2, p1, p2 in nbr[i]:
                if c2 < i:
                    s = vval(t, p1) + vval(assigned[c2], p2)
                    if s != 0 and s != 1:
                        ok = False
                        break
            if ok:
                assigned[i] = t
                res = bt(i + 1, assigned)
                if res is not None:
                    return res
        return None

    return bt(0, [0] * len(comps))


def verify_clause_table():
    tuples = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]
    for x in (-1, 0, 1, 2):
        p1, p2, p3 = tuples[x + 1]
        assert -1 + p1 + p2 + p3 == x
        assert (not p3 or p2) and (not p2 or p1)
        assert (p2 and not p3) == (x == 1)
        assert (p1 and not p2) == (x == 0)
        assert (p1 and not p3) == (x == 0 or x == 1)
        assert (not p1) == (x == -1)
        for y in (-1, 0, 1, 2):
            q1, q2, q3 = tuples[y + 1]
            le1 = (not p3 or not q1) and (not p2 or not q2) and (not p1 or not q3)
            ge1 = (p3 or q1) and (p2 or q2) and (p1 or q3)
            ge0 = (p1 or q2) and (p2 or q1)
            assert le1 == (x + y <= 1)
            assert ge1 == (x + y >= 1)
            assert ge0 == (x + y >= 0)
            assert (le1 and ge1) == (x + y == 1)
            assert (le1 and ge0) == (x + y == 0 or x + y == 1)


def sh(x):
    if x >= 2:
        return x - 1
    if x <= -1:
        return x + 1
    return x


def sh2(x):
    if x >= 3:
        return x - 1
    if x <= -2:
        return x + 1
    return x


def verify_shrinking_maps():
    for x in range(-8, 9):
        if x == 0 or x == 1:
            assert sh(x) == x and sh2(x) == x
        if x != 0 and x != 1:
            phi_x = max(0, x - 1, -x)
            phi_sx = max(0, sh(x) - 1, -sh(x))
            assert phi_sx < phi_x
        if x < -1 or x > 2:
            psi_x = max(0, x - 2, -1 - x)
            psi_sx = max(0, sh2(x) - 2, -1 - sh2(x))
            assert psi_sx < psi_x
        for y in range(-8, 9):
            if x + y == 1:
                assert sh(x) + sh(y) == 1
                assert sh2(x) + sh2(y) == 1
            if x + y == 0:
                s1 = sh(x) + sh(y)
                s2 = sh2(x) + sh2(y)
                assert s1 == 0 or s1 == 1
                assert s2 == 0 or s2 == 1
                if x != 1 and x != -1:
                    assert s1 == 0
                if x != 2 and x != -2:
                    assert s2 == 0


def row_gcd_cancel(row):
    nz = [abs_int(x) for x in row if x != 0]
    if len(nz) == 0:
        return row
    g = nz[0]
    for x in nz[1:]:
        a = g
        b = x
        while a != b:
            if a > b:
                a = a - b
            else:
                b = b - a
        g = a
        if g == 1:
            return row
    out = []
    for x in row:
        neg_flag = False
        ax = x
        if ax < 0:
            neg_flag = True
            ax = -ax
        q = 0
        while ax >= g:
            ax = ax - g
            q = q + 1
        assert ax == 0
        if neg_flag:
            q = -q
        out.append(q)
    return out


def is_algebraic_int(n, edges, a_set):
    m = len(edges)
    rows = []
    for idx, e in enumerate(edges):
        row = [0] * (n + 1)
        for v in e:
            row[v] = 1
        if idx in a_set:
            row[n] = 1
        rows.append(row)
    r = 0
    for col in range(n):
        piv = -1
        for i in range(r, m):
            if rows[i][col] != 0:
                piv = i
                break
        if piv == -1:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][col]
        for i in range(m):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]
                new_row = [pv * rows[i][j] - f * rows[r][j] for j in range(n + 1)]
                rows[i] = row_gcd_cancel(new_row)
        r = r + 1
    for i in range(r, m):
        if rows[i][n] != 0:
            return False
    return True


def verify_op2_case(name, n0, e0, do_full_brute):
    deg0 = [0] * n0
    for u, v in e0:
        deg0[u] = deg0[u] + 1
        deg0[v] = deg0[v] + 1
    alpha = 0
    total_masks = pow2(n0)
    for mask in range(total_masks):
        bits, cnt = decode_bits(mask, n0)
        ok = True
        for u, v in e0:
            if bits[u] == 1 and bits[v] == 1:
                ok = False
                break
        if ok and cnt > alpha:
            alpha = cnt
    delta = 0
    if len(deg0) > 0:
        delta = max(deg0)
    l_val = delta + 1
    x = n0
    y = n0 + 1
    z = n0 + 2
    nxt = n0 + 3
    ef_edges = [(x, y), (y, z), (x, z)]
    f_edges = list(e0)
    first_pendant = []
    for v in range(n0):
        kv = l_val - deg0[v]
        assert kv >= 1
        first_pendant.append(len(f_edges))
        for _ in range(kv):
            u = nxt
            nxt = nxt + 1
            ef_edges.append((x, u))
            f_edges.append((v, u))
    n_tot = nxt
    edges = ef_edges + f_edges
    seen = set()
    for a, b in edges:
        assert a != b
        if a < b:
            key = (a, b)
        else:
            key = (b, a)
        assert key not in seen
        seen.add(key)
    assert n_tot <= n0 * n0 + n0 + 3
    assert len(edges) <= 2 * n0 * n0 + 3
    if n0 >= 3:
        assert n_tot <= 2 * n0 * n0
    if n0 >= 2:
        assert len(edges) <= 3 * n0 * n0
    # Verify M_ef^T c = 0 forces c_w = 0 for every w in [n0..n_tot-1]
    ef_rows = []
    for a, b in ef_edges:
        row = [0] * n_tot
        row[a] = 1
        row[b] = 1
        ef_rows.append(row)
    r = 0
    for col in range(n0, n_tot):
        piv = -1
        for i in range(r, len(ef_rows)):
            if ef_rows[i][col] != 0:
                piv = i
                break
        assert piv != -1
        ef_rows[r], ef_rows[piv] = ef_rows[piv], ef_rows[r]
        pv = ef_rows[r][col]
        for i in range(len(ef_rows)):
            if i != r and ef_rows[i][col] != 0:
                f = ef_rows[i][col]
                ef_rows[i] = row_gcd_cancel(
                    [pv * ef_rows[i][j] - f * ef_rows[r][j] for j in range(n_tot)]
                )
        r = r + 1
    for i in range(n_tot - n0):
        for col in range(n0):
            assert ef_rows[i][col] == 0
    # Verify every independent set yields A_I <= F with |A_I| = L*|I|,
    # NP certificate d = 2c satisfies |d_v| <= 3*|V|, and if E0 != empty
    # some w in V0 \ I gives w u_{w,1} in F \ A_I.
    offset = len(ef_edges)
    for mask in range(total_masks):
        bits, cnt = decode_bits(mask, n0)
        ok_is = True
        for u, v in e0:
            if bits[u] == 1 and bits[v] == 1:
                ok_is = False
                break
        if ok_is:
            c = list(bits) + [0] * (n_tot - n0)
            d = [2 * val for val in c]
            assert all(abs_int(val) <= 3 * n_tot for val in d)
            a_set = set()
            for idx, (a, b) in enumerate(edges):
                s = c[a] + c[b]
                if idx < offset:
                    assert s == 0
                else:
                    assert s == 0 or s == 1
                    if s == 1:
                        a_set.add(idx)
            assert len(a_set) == l_val * cnt
            if len(e0) > 0:
                w = -1
                for cand in range(n0):
                    if bits[cand] == 0:
                        w = cand
                        break
                assert w != -1
                assert (offset + first_pendant[w]) not in a_set
                assert len(a_set) < len(f_edges)
    if do_full_brute:
        best = 0
        f_masks = pow2(len(f_edges))
        for mask in range(f_masks):
            bits, cnt = decode_bits(mask, len(f_edges))
            if cnt <= best:
                continue
            a_set = {offset + i for i in range(len(f_edges)) if bits[i] == 1}
            if is_algebraic_int(n_tot, edges, a_set):
                best = cnt
        assert best == l_val * alpha, (name, best, l_val * alpha)
    return l_val * alpha


def verify_op2_cubic_looped(n0, e0):
    deg0 = [0] * n0
    for u, v in e0:
        deg0[u] = deg0[u] + 1
        deg0[v] = deg0[v] + 1
    assert all(d == 3 for d in deg0)
    alpha = 0
    best_alg = 0
    total_masks = pow2(n0)
    for mask in range(total_masks):
        bits, cnt = decode_bits(mask, n0)
        ok = True
        link_ones = 0
        for u, v in e0:
            s = bits[u] + bits[v]
            if s > 1:
                ok = False
                break
            if s == 1:
                link_ones = link_ones + 1
        if ok:
            if cnt > alpha:
                alpha = cnt
            total_ones = cnt + link_ones
            assert total_ones == 4 * cnt
            w = -1
            for cand in range(n0):
                if bits[cand] == 0:
                    w = cand
                    break
            assert w != -1
            assert total_ones < n0 + len(e0)
            if total_ones > best_alg:
                best_alg = total_ones
    assert best_alg == 4 * alpha
    return best_alg


def main():
    ast_self_audit(__file__)
    verify_clause_table()
    verify_shrinking_maps()

    # 1. OP1 witness forcing {-1, 0, 1, 2} (UNSAT on {-1, 0, 1} and {0, 1})
    c_h12 = op1_2sat(5, [(0, 2), (0, 3), (0, 4), (1, 3)], [3],
                     {(0, 2), (0, 4), (1, 3)}, {3}, 'proper')
    assert c_h12 == [-1, 0, 2, 1, 2], c_h12
    assert brute_op1(5, [(0, 2), (0, 3), (0, 4), (1, 3)], [3],
                     {(0, 2), (0, 4), (1, 3)}, {3}, -1, 1, 'proper') is None
    assert brute_op1(5, [(0, 2), (0, 3), (0, 4), (1, 3)], [3],
                     {(0, 2), (0, 4), (1, 3)}, {3}, 0, 1, 'proper') is None

    # OP1 edge cases: empty F, full F, forced-1 loop in E\F, odd cycle in F
    assert op1_2sat(2, [(0, 1)], [0], set(), set(), 'proper') is not None
    assert op1_2sat(2, [(0, 1)], [0], {(0, 1)}, {0}, 'proper') is None
    assert op1_2sat(2, [(0, 1)], [0], {(0, 1)}, {0}, 'nonstrict') == [1, 0]
    assert op1_2sat(2, [(0, 1)], [0, 1], {(0, 1)}, {0, 1}, 'nonstrict') is None
    # Loop {1} in E\F forced to 1 via F={(0,1), {0}}? Wait: {0} forces c_0=1, (0,1) forces c_1=0, so loop {1} IS 0!
    assert op1_2sat(2, [(0, 1)], [0, 1], {(0, 1)}, {0}, 'proper') == [1, 0]
    # Loop {2} in E\F forced to 1 via F={(0,1),(1,2),{0}} -> c_0=1, c_1=0, c_2=1 -> proper is None!
    assert op1_2sat(3, [(0, 1), (1, 2)], [0, 2], {(0, 1), (1, 2)}, {0}, 'proper') is None
    assert op1_2sat(3, [(0, 1), (1, 2)], [0, 2], {(0, 1), (1, 2)}, {0}, 'nonstrict') == [1, 0, 1]
    # Odd cycle in F inside looped component -> UNSAT
    assert op1_2sat(3, [(0, 1), (1, 2), (0, 2)], [0], {(0, 1), (1, 2), (0, 2)}, set(), 'nonstrict') is None

    # Cross-component (1d) strict-proper witness:
    # C1 (looped): F1 = empty, E1 = {(0,1), {0}} -> strict_nonproper YES (e.g. c=(1,0)), proper YES (c=(0,0))
    # C2 (looped): F2 = {(0,1), {0}}, E2 = {(0,1), {0}, {1}} -> nonstrict YES, proper YES (c=(1,0)), strict_nonproper NO
    c1_snp = op1_2sat(2, [(0, 1)], [0], set(), set(), 'strict_nonproper')
    c2_prop = op1_2sat(2, [(0, 1)], [0, 1], {(0, 1)}, {0}, 'proper')
    c2_snp = op1_2sat(2, [(0, 1)], [0, 1], {(0, 1)}, {0}, 'strict_nonproper')
    assert c1_snp is not None and c2_prop is not None and c2_snp is None

    # 2. Deterministic test bank of 300 connected looped graphs (n = 1..6) vs brute [-3..4]
    seed = 13579

    def next_rand(bound):
        nonlocal seed
        seed = rem_sub(seed * 251 + 173, 65521)
        return rem_sub(seed, bound)

    modes = ('nonstrict', 'proper', 'strict_nonproper', 'strict')
    sat_counts = {'nonstrict': 0, 'proper': 0, 'strict_nonproper': 0, 'strict': 0}
    for _ in range(300):
        n = 1 + next_rand(6)
        eset = set()
        for i in range(1, n):
            u = next_rand(i)
            eset.add((u, i))
        extra = next_rand(n + 1)
        for _ in range(extra):
            u = next_rand(n)
            v = next_rand(n)
            if u != v:
                if u < v:
                    eset.add((u, v))
                else:
                    eset.add((v, u))
        links = sorted(eset)
        first_loop = next_rand(n)
        loops = [first_loop]
        for v in range(n):
            if v != first_loop and next_rand(4) == 0:
                loops.append(v)
        pf = 1 + next_rand(9)
        f_links = {e for e in links if next_rand(10) < pf}
        f_loops = {v for v in loops if next_rand(10) < pf}
        for mode in modes:
            r_sat = op1_2sat(n, links, loops, f_links, f_loops, mode)
            r_br = brute_op1(n, links, loops, f_links, f_loops, -3, 4, mode)
            assert (r_sat is not None) == (r_br is not None), (
                mode, n, links, loops, f_links, f_loops, r_sat, r_br
            )
            if r_sat is not None:
                sat_counts[mode] = sat_counts[mode] + 1

    # 3. OP2 verification via integer-only Gaussian elimination over Q
    op2_res = []
    op2_cases = [
        ('K1', 1, [], True),
        ('K2', 2, [(0, 1)], True),
        ('P3', 3, [(0, 1), (1, 2)], True),
        ('C3', 3, [(0, 1), (1, 2), (0, 2)], True),
        ('P4', 4, [(0, 1), (1, 2), (2, 3)], True),
        ('C4', 4, [(0, 1), (1, 2), (2, 3), (0, 3)], True),
        ('C5', 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], True),
        ('K4', 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], True),
        ('diamond', 4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)], True),
        ('K13', 4, [(0, 1), (0, 2), (0, 3)], False),
        ('disconnected', 5, [(0, 1), (1, 2), (0, 2)], False),
    ]
    for name, n0, e0, full_br in op2_cases:
        val = verify_op2_case(name, n0, e0, full_br)
        op2_res.append(name + '=' + str(val))

    # 4. Corollary 2.2 on K4 (cubic, 4 verts) and K_{3,3} (cubic, 6 verts)
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    k33_edges = [(i, j) for i in range(3) for j in range(3, 6)]
    c_k4 = verify_op2_cubic_looped(4, k4_edges)
    c_k33 = verify_op2_cubic_looped(6, k33_edges)
    assert c_k4 == 4 and c_k33 == 12

    print('MEZZINI07_VERIFY_OK op1_hit12=' + str(c_h12)
          + ' op1_300x4_sat=' + str(sat_counts)
          + ' op2_exact=' + ','.join(op2_res)
          + ' cubic_k4=' + str(c_k4) + ' cubic_k33=' + str(c_k33)
          + ' ALL_CHECKS_PASSED')


if __name__ == '__main__':
    main()
