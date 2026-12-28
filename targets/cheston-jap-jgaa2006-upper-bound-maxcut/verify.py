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
    i = n - 1
    while i >= 0:
        if rem >= pows[i]:
            rem = rem - pows[i]
            bits.append(1)
        else:
            bits.append(0)
        i = i - 1
    bits.reverse()
    return bits


def pair_key(a, b):
    if a < b:
        return (a, b)
    return (b, a)


def verify_claim2():
    for t_val in range(2, 21):
        mx_other = -1
        for a in range(t_val + 1):
            for b in range(t_val + 1):
                val = a * (t_val - b) + b * (t_val - a) + a + b
                assert val == (a + b) * (t_val + 1) - 2 * a * b
                if (a == 0 and b == t_val) or (a == t_val and b == 0):
                    assert val == t_val * t_val + t_val
                else:
                    if val > mx_other:
                        mx_other = val
        assert mx_other == t_val * t_val + 1


def build_ub_graph(n, edges):
    m = len(edges)
    t_val = m + 2
    k_size = 2 * n * t_val

    def vidx(v, sign, i):
        return (2 * v + sign) * t_val + i

    q_set = set()
    for v in range(n):
        for i in range(t_val):
            for j in range(t_val):
                q_set.add(pair_key(vidx(v, 0, i), vidx(v, 1, j)))
    for u, v in edges:
        assert u != v
        q_set.add(pair_key(vidx(u, 0, 0), vidx(v, 0, 0)))
    assert len(q_set) == n * t_val * t_val + m

    p_w = []
    for a in range(k_size):
        for b in range(a + 1, k_size):
            if (a, b) not in q_set:
                p_w.append((a, b))
    s_node = k_size
    n_tot = k_size + 1 + len(p_w)
    g_edges = set()
    for a in range(k_size):
        for b in range(a + 1, k_size):
            g_edges.add((a, b))
        g_edges.add((a, s_node))
    w_start = k_size + 1
    for i, (x, y) in enumerate(p_w):
        w = w_start + i
        g_edges.add((x, w))
        g_edges.add((y, w))

    adj = [set() for _ in range(n_tot)]
    for a, b in g_edges:
        assert a < b
        adj[a].add(b)
        adj[b].add(a)

    # Split-graph check: K U {s_node} is a clique, {w_i} is an independent set
    assert adj[s_node] == set(range(k_size))
    covered = set()
    for a in range(k_size):
        for b in range(a + 1, k_size):
            assert b in adj[a]
            covered.add((a, b))
        covered.add((a, s_node))
    for i, (x, y) in enumerate(p_w):
        w = w_start + i
        assert adj[w] == {x, y}
        assert y in adj[x]
        covered.add((x, w))
        covered.add((y, w))
    assert covered == g_edges

    # Height-2 poset upper-bound relation check on all pairs for n_tot <= 100
    if n_tot <= 100:
        ub = [set() for _ in range(n_tot)]
        for z in range(k_size):
            ub[z].add(z)
            ub[z].add(s_node)
        ub[s_node].add(s_node)
        for i, (x, y) in enumerate(p_w):
            w = w_start + i
            ub[w].add(w)
            ub[x].add(w)
            ub[y].add(w)
        for a in range(n_tot):
            for b in range(a + 1, n_tot):
                has_common = len(ub[a].intersection(ub[b])) > 0
                assert has_common == ((a, b) in g_edges)

    # Disjointness of Type 1, Type 2, Type 3 edge partition
    type1 = set()
    for i, (x, y) in enumerate(p_w):
        w = w_start + i
        type1.add((x, y))
        type1.add((x, w))
        type1.add((y, w))
    type2 = set()
    for v in range(n):
        for i in range(t_val):
            a = vidx(v, 0, i)
            type2.add(pair_key(a, s_node))
            b0 = vidx(v, 1, i)
            type2.add(pair_key(b0, s_node))
            for j in range(t_val):
                b = vidx(v, 1, j)
                type2.add(pair_key(a, b))
    type3 = set()
    for u, v in edges:
        type3.add(pair_key(vidx(u, 0, 0), vidx(v, 0, 0)))
    assert len(type1.intersection(type2)) == 0
    assert len(type1.intersection(type3)) == 0
    assert len(type2.intersection(type3)) == 0
    assert type1.union(type2).union(type3) == g_edges
    assert 4 * len(p_w) + k_size * (k_size - 1) + 2 * k_size == 2 * len(g_edges)
    return t_val, k_size, q_set, p_w, s_node, n_tot, g_edges, vidx


def verify_case(name, n, edges, brute_k, brute_all):
    t_val, k_size, q_set, p_w, s_node, n_tot, g_edges, vidx = build_ub_graph(n, edges)
    mc_g = 0
    total_g = pow2(n)
    for mask in range(total_g):
        bits = decode_bits(mask, n)
        cg = 0
        for u, v in edges:
            if bits[u] != bits[v]:
                cg = cg + 1
        if cg > mc_g:
            mc_g = cg
        assign = [0] * n_tot
        for v in range(n):
            cv = bits[v]
            for i in range(t_val):
                assign[vidx(v, 0, i)] = cv
                assign[vidx(v, 1, i)] = 1 - cv
        assign[s_node] = 0
        w_start = k_size + 1
        for i, (x, y) in enumerate(p_w):
            if assign[x] == assign[y]:
                assign[w_start + i] = 1 - assign[x]
            else:
                assign[w_start + i] = 0
        cut_sz = 0
        for a, b in g_edges:
            if assign[a] != assign[b]:
                cut_sz = cut_sz + 1
        expected = 2 * len(p_w) + n * (t_val * t_val + t_val) + cg
        assert cut_sz == expected, (name, cut_sz, expected)

    target_mc = 2 * len(p_w) + n * (t_val * t_val + t_val) + mc_g
    if brute_k:
        best_k = 0
        total_k = pow2(k_size)
        for mask in range(total_k):
            kb = decode_bits(mask, k_size)
            c1 = 2 * len(p_w)
            c2 = 0
            for v in range(n):
                av = 0
                bv = 0
                for i in range(t_val):
                    av = av + kb[vidx(v, 0, i)]
                    bv = bv + kb[vidx(v, 1, i)]
                c2 = c2 + av * (t_val - bv) + bv * (t_val - av) + av + bv
            c3 = 0
            for u, v in edges:
                if kb[vidx(u, 0, 0)] != kb[vidx(v, 0, 0)]:
                    c3 = c3 + 1
            tot = c1 + c2 + c3
            if tot > best_k:
                best_k = tot
        assert best_k == target_mc, (name, best_k, target_mc)
    if brute_all:
        best_all = 0
        total_all = pow2(n_tot)
        for mask in range(total_all):
            ab = decode_bits(mask, n_tot)
            tot = 0
            for a, b in g_edges:
                if ab[a] != ab[b]:
                    tot = tot + 1
            if tot > best_all:
                best_all = tot
        assert best_all == target_mc, (name, best_all, target_mc)
    return name + '=' + str(mc_g) + '->' + str(target_mc)


def main():
    ast_self_audit(__file__)
    verify_claim2()
    res = []
    cases = [
        ('K1', 1, [], True, True),
        ('K2', 2, [(0, 1)], True, False),
        ('P3', 3, [(0, 1), (1, 2)], False, False),
        ('C3', 3, [(0, 1), (1, 2), (0, 2)], False, False),
        ('P4', 4, [(0, 1), (1, 2), (2, 3)], False, False),
        ('C4', 4, [(0, 1), (1, 2), (2, 3), (0, 3)], False, False),
        ('K13', 4, [(0, 1), (0, 2), (0, 3)], False, False),
        ('K4', 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], False, False),
        ('K2+K1', 3, [(0, 1)], False, False),
    ]
    for name, n, edges, bk, ba in cases:
        res.append(verify_case(name, n, edges, bk, ba))
    print('CHESTON06_VERIFY_OK claim2_T=2..20 ' + ' '.join(res) + ' ALL_CHECKS_PASSED')


if __name__ == '__main__':
    main()
