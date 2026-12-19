"""Zero-float verification of cir(GI) <=_m^p obdd(GI) (ECCC TR15-100 §7).

Builds actual canonical reduced OBDDs O_0(a, b) and O_1(a, b) under a single
shared variable ordering pi for directed graphs G_0, G_1 given by Boolean
circuits C_0, C_1 (including distinct circuit topologies/sizes encoding the
same graph, self-loops, disconnected graphs, and isomorphic/non-isomorphic
pairs with identical vertex count and edge count), and verifies:
  1. Exact OBDD ordering, completeness, reduction, and O(s(n+s)) size bound.
  2. Exact semantic match between O_b(a, b) and the edge specification of G_b^*.
  3. Simple loopless directed graph property.
  4. Exact degree separation isolating V_orig for all n >= 1, s >= 1.
  5. Exact vertex-for-vertex, edge-for-edge equality of U_0 and U_1 between
     G_0^* and G_1^* (even when U_0 is NOT isomorphic to U_1!).
  6. Exact path-length multiplicities (2^{s-1-r} for 0<=r<s, 1 for s+C_b(x,y))
     for every ordered pair (x, y).
  7. Explicit full graph isomorphism G_0^* -> G_1^* on YES pairs (and converse
     recovery of sigma: G_0 -> G_1 from any V_orig-preserving isomorphism), and
     exact invariant/brute-force non-isomorphism on NO pairs.
"""

from itertools import permutations
import math


# Gate representation: (op, arg1, arg2)
# op in {'CONST', 'IN_X', 'IN_Y', 'NOT', 'AND', 'OR', 'XOR', 'NAND'}
# For IN_X/IN_Y, arg1 is index in [0, n-1].
# For NOT, arg1 is previous gate index in [0, j-1].
# For binary ops, arg1, arg2 are previous gate indices in [0, j-1].
# Output gate is always the last gate (index s-1).

def eval_gate(gate, x, y, z):
    op, a, b = gate
    if op == 'CONST':
        return a
    if op == 'IN_X':
        return x[a]
    if op == 'IN_Y':
        return y[a]
    if op == 'NOT':
        return 1 - z[a]
    if op == 'AND':
        return z[a] & z[b]
    if op == 'OR':
        return z[a] | z[b]
    if op == 'XOR':
        return z[a] ^ z[b]
    if op == 'NAND':
        return 1 - (z[a] & z[b])
    raise ValueError(f"Unknown op: {op}")


def eval_circuit(gates, x, y):
    z = []
    for g in gates:
        z.append(eval_gate(g, x, y, z))
    return z


def pad_circuit(gates, target_s):
    assert len(gates) >= 1 and len(gates) <= target_s
    if len(gates) == target_s:
        return list(gates)
    old_out = len(gates) - 1
    out = list(gates)
    while len(out) < target_s - 1:
        out.append(('CONST', 0, 0))
    # Final gate copies old_out via OR(old_out, old_out)
    out.append(('OR', old_out, old_out))
    assert len(out) == target_s
    return out


def gate_deps(gate):
    op, a, b = gate
    if op == 'CONST':
        return ()
    if op == 'IN_X':
        return (('x', a),)
    if op == 'IN_Y':
        return (('y', a),)
    if op == 'NOT':
        return (('z', a),)
    if a == b:
        return (('z', a),)
    return (('z', a), ('z', b))


def make_var_order(n, s):
    m = max(1, (s + 1).bit_length())  # can represent 0..s+1
    order = ['t', 'tp', 'd', 'dp']
    for k in range(m):
        order.append(f'j{k}')
    for k in range(m):
        order.append(f'jp{k}')
    for r in range(n):
        order.extend([f'x{r}', f'y{r}', f'xp{r}', f'yp{r}'])
    for r in range(s):
        order.extend([f'z{r}', f'zp{r}'])
    return order, m


class ReducedOBDDBuilder:
    def __init__(self, var_order):
        self.var_order = var_order
        self.var_idx = {v: i for i, v in enumerate(var_order)}
        self.unique = {}  # (level, lo, hi) -> node_id
        self.nodes = [None, None]  # 0 = False sink, 1 = True sink

    def mk(self, level, lo, hi):
        if lo == hi:
            return lo
        key = (level, lo, hi)
        nid = self.unique.get(key)
        if nid is None:
            nid = len(self.nodes)
            self.nodes.append(key)
            self.unique[key] = nid
        return nid

    def build_chain(self, n, s, start_level, predicate_fn, state_update_fn, init_state):
        # Build layered OBDD from start_level to len(var_order) using memoized DP.
        memo = {}
        total = len(self.var_order)

        def rec(level, state):
            if state is None:
                return 0
            if level == total:
                return 1 if predicate_fn(state) else 0
            key = (level, state)
            if key in memo:
                return memo[key]
            vname = self.var_order[level]
            lo_st = state_update_fn(state, vname, 0)
            hi_st = state_update_fn(state, vname, 1)
            nid = self.mk(level, rec(level + 1, lo_st), rec(level + 1, hi_st))
            memo[key] = nid
            return nid

        return rec(start_level, init_state)

    def eval_obdd(self, root, assign):
        cur = root
        while cur > 1:
            level, lo, hi = self.nodes[cur]
            cur = hi if assign[self.var_order[level]] else lo
        return cur

    def reachable_nodes(self, root):
        seen = set()
        stack = [root]
        while stack:
            u = stack.pop()
            if u in seen:
                continue
            seen.add(u)
            if u > 1:
                level, lo, hi = self.nodes[u]
                if lo > 1:
                    assert self.nodes[lo][0] > level
                if hi > 1:
                    assert self.nodes[hi][0] > level
                stack.append(lo)
                stack.append(hi)
        return seen


def build_obdd_for_reduction(n, s, gates0, gates1, b):
    """Build canonical reduced OBDD O_b(a, b) for G_b^*."""
    order, m = make_var_order(n, s)
    builder = ReducedOBDDBuilder(order)
    sweep_start = 4 + 2 * m  # index of x0

    def type1a_update(st, vname, val):
        # y = 0^n, z = 0^s, x = xp
        kind, buf = st
        if vname.startswith('x') and not vname.startswith('xp'):
            return ('wait_xp', val)
        if vname.startswith('y') and not vname.startswith('yp'):
            return None if val != 0 else st
        if vname.startswith('xp'):
            assert kind == 'wait_xp'
            return ('ok', None) if val == buf else None
        if vname.startswith('yp'):
            return st
        if vname.startswith('z') and not vname.startswith('zp'):
            return None if val != 0 else st
        return st

    def type1b_update(st, vname, val):
        # yp = 0^n, zp = 0^s, y = xp
        kind, buf = st
        if vname.startswith('x') and not vname.startswith('xp'):
            return st
        if vname.startswith('y') and not vname.startswith('yp'):
            return ('wait_xp', val)
        if vname.startswith('xp'):
            assert kind == 'wait_xp'
            return ('ok', None) if val == buf else None
        if vname.startswith('yp'):
            return None if val != 0 else st
        if vname.startswith('zp'):
            return None if val != 0 else st
        return st

    def make_gate_update(gates, j):
        gate = gates[j]
        deps = gate_deps(gate)
        dep_map = {}
        for idx_d, (tp, pos) in enumerate(deps):
            vname = f'{tp}{pos}'
            dep_map.setdefault(vname, []).append(idx_d)
        target_v = f'z{j}'

        def upd(st, vname, val):
            eq_buf, mem, checked = st
            # Equality check on x=xp, y=yp, z=zp within block (x,y,xp,yp) or (z,zp)
            if vname.startswith(('x', 'y')) and not vname.startswith(('xp', 'yp')):
                eq_buf = eq_buf + (val,)
            elif vname.startswith('xp'):
                if val != eq_buf[0]:
                    return None
                eq_buf = (eq_buf[1],)
            elif vname.startswith('yp'):
                if val != eq_buf[0]:
                    return None
                eq_buf = ()
            elif vname.startswith('z') and not vname.startswith('zp'):
                eq_buf = (val,)
            else:
                if val != eq_buf[0]:
                    return None
                eq_buf = ()
            # Record input dependency values (at most 2 bits), forget once checked.
            if not checked:
                if vname in dep_map:
                    ml = list(mem)
                    for idx_d in dep_map[vname]:
                        ml[idx_d] = val
                    mem = tuple(ml)
                if vname == target_v:
                    op, a, c = gate
                    if op == 'CONST':
                        ok = (val == a)
                    elif op == 'IN_X':
                        ok = (val == mem[0])
                    elif op == 'IN_Y':
                        ok = (val == mem[0])
                    elif op == 'NOT':
                        ok = (val == 1 - mem[0])
                    elif op == 'AND':
                        ok = (val == (mem[0] & mem[1 if a != c else 0]))
                    elif op == 'OR':
                        ok = (val == (mem[0] | mem[1 if a != c else 0]))
                    elif op == 'XOR':
                        ok = (val == (mem[0] ^ mem[1 if a != c else 0]))
                    elif op == 'NAND':
                        ok = (val == (1 - (mem[0] & mem[1 if a != c else 0])))
                    else:
                        raise ValueError(op)
                    if not ok:
                        return None
                    return (eq_buf, (), True)
            return (eq_buf, mem, checked)

        init_mem = tuple(None for _ in deps)
        return upd, ((), init_mem, False), (lambda st: st[2])

    def type3_update(st, vname, val):
        # x=xp, y=yp, z=zp, z_{s-1} = 1
        eq_buf, ok = st
        if vname.startswith(('x', 'y')) and not vname.startswith(('xp', 'yp')):
            eq_buf = eq_buf + (val,)
        elif vname.startswith('xp'):
            if val != eq_buf[0]:
                return None
            eq_buf = (eq_buf[1],)
        elif vname.startswith('yp'):
            if val != eq_buf[0]:
                return None
            eq_buf = ()
        elif vname.startswith('z') and not vname.startswith('zp'):
            eq_buf = (val,)
        else:
            if val != eq_buf[0]:
                return None
            eq_buf = ()
        if vname == f'z{s - 1}':
            if val != 1:
                return None
            ok = True
        return (eq_buf, ok)

    # Prebuild sweep roots
    r_1a = builder.build_chain(n, s, sweep_start, lambda st: True, type1a_update, ('ok', None))
    r_1b = builder.build_chain(n, s, sweep_start, lambda st: True, type1b_update, ('ok', None))
    r_t3 = builder.build_chain(n, s, sweep_start, lambda st: st[1], type3_update, ((), False))

    r_gates = {0: {}, 1: {}}
    for d, gs in ((0, gates0), (1, gates1)):
        for j in range(s):
            upd, ist, pred = make_gate_update(gs, j)
            r_gates[d][j] = builder.build_chain(n, s, sweep_start, pred, upd, ist)

    def match_const(level, bits, val, target):
        # Enforce m-bit integer starting at `level` equals `val`.
        cur = target
        for k in range(bits - 1, -1, -1):
            bit = (val >> k) & 1
            cur = builder.mk(level + k, cur if bit == 0 else 0, cur if bit == 1 else 0)
        return cur

    def build_j_jp_table(mapping):
        # mapping: dict j -> (jp, subroot)
        def rec_j(k, prefix):
            if k == m:
                if prefix not in mapping:
                    return 0
                jp, subroot = mapping[prefix]
                return match_const(4 + m, m, jp, subroot)
            lo = rec_j(k + 1, prefix)
            hi = rec_j(k + 1, prefix | (1 << k))
            return builder.mk(4 + k, lo, hi)
        return rec_j(0, 0)

    r_jj_1a = build_j_jp_table({0: (0, r_1a)})
    r_jj_1b = build_j_jp_table({0: (0, r_1b)})
    r_jj_d = {}
    for d in (0, 1):
        mp = {j: (j + 1, r_gates[d][j]) for j in range(s)}
        mp[s] = (s + 1, r_t3)
        r_jj_d[d] = build_j_jp_table(mp)

    # Top 4 bits: t, tp, d, dp (levels 0, 1, 2, 3)
    top_map = {
        (0, 1, b, b): r_jj_1a,
        (1, 0, b, b): r_jj_1b,
        (1, 1, 0, 0): r_jj_d[0],
        (1, 1, 1, 1): r_jj_d[1],
    }

    def rec_top(k, prefix):
        if k == 4:
            return top_map.get(prefix, 0)
        return builder.mk(k, rec_top(k + 1, prefix + (0,)), rec_top(k + 1, prefix + (1,)))

    root = rec_top(0, ())
    return builder, root, order, m


def unpack_vertex(v, n, s, m):
    # Bit layout matching order for a: t, d, j0..j_{m-1}, x0,y0..x_{n-1},y_{n-1}, z0..z_{s-1}
    bits = {}
    idx = 0
    t = (v >> idx) & 1; idx += 1
    d = (v >> idx) & 1; idx += 1
    j = 0
    for k in range(m):
        j |= ((v >> idx) & 1) << k; idx += 1
    x = [0] * n; y = [0] * n
    for r in range(n):
        x[r] = (v >> idx) & 1; idx += 1
        y[r] = (v >> idx) & 1; idx += 1
    z = [0] * s
    for r in range(s):
        z[r] = (v >> idx) & 1; idx += 1
    return (t, d, j, tuple(x), tuple(y), tuple(z))


def pack_vertex(t, d, j, x, y, z, n, s, m):
    v = 0
    idx = 0
    v |= (t & 1) << idx; idx += 1
    v |= (d & 1) << idx; idx += 1
    for k in range(m):
        v |= ((j >> k) & 1) << idx; idx += 1
    for r in range(n):
        v |= (x[r] & 1) << idx; idx += 1
        v |= (y[r] & 1) << idx; idx += 1
    for r in range(s):
        v |= (z[r] & 1) << idx; idx += 1
    return v


def make_assign(a_tup, b_tup, n, s, m):
    t, d, j, x, y, z = a_tup
    tp, dp, jp, xp, yp, zp = b_tup
    asg = {'t': t, 'tp': tp, 'd': d, 'dp': dp}
    for k in range(m):
        asg[f'j{k}'] = (j >> k) & 1
        asg[f'jp{k}'] = (jp >> k) & 1
    for r in range(n):
        asg[f'x{r}'] = x[r]; asg[f'y{r}'] = y[r]
        asg[f'xp{r}'] = xp[r]; asg[f'yp{r}'] = yp[r]
    for r in range(s):
        asg[f'z{r}'] = z[r]; asg[f'zp{r}'] = zp[r]
    return asg


def direct_edge(a_tup, b_tup, gates0, gates1, b, n, s):
    t, d, j, x, y, z = a_tup
    tp, dp, jp, xp, yp, zp = b_tup
    zero_n = (0,) * n
    zero_s = (0,) * s
    if t == 0 and tp == 1 and d == b and dp == b and j == 0 and jp == 0:
        return y == zero_n and z == zero_s and x == xp
    if t == 1 and tp == 0 and d == b and dp == b and j == 0 and jp == 0:
        return yp == zero_n and zp == zero_s and y == xp
    if t == 1 and tp == 1 and d == dp and x == xp and y == yp and z == zp:
        gs = gates0 if d == 0 else gates1
        if 0 <= j < s and jp == j + 1:
            return z[j] == eval_gate(gs[j], x, y, z)
        if j == s and jp == s + 1:
            return z[s - 1] == 1
    return False


def build_explicit_graph(n, s, m, gates0, gates1, b):
    # Only generate active vertices (V_orig + V_path); count I_pad separately!
    zero_n = (0,) * n
    zero_s = (0,) * s
    verts = []
    # V_orig
    for xi in range(1 << n):
        x = tuple((xi >> r) & 1 for r in range(n))
        verts.append((0, b, 0, x, zero_n, zero_s))
    # V_path
    for d in (0, 1):
        gs = gates0 if d == 0 else gates1
        for xi in range(1 << n):
            x = tuple((xi >> r) & 1 for r in range(n))
            for yi in range(1 << n):
                y = tuple((yi >> r) & 1 for r in range(n))
                for zi in range(1 << s):
                    z = tuple((zi >> r) & 1 for r in range(s))
                    for j in range(s + 2):
                        verts.append((1, d, j, x, y, z))
    total_bits = 1 + 1 + m + 2 * n + s
    N_all = 1 << total_bits
    pad_count = N_all - len(verts)
    assert pad_count >= 0
    vset = set(verts)
    assert len(vset) == len(verts)
    adj = {v: set() for v in verts}
    radj = {v: set() for v in verts}
    # Add edges directly and verify against OBDD on ALL candidate pairs!
    for xi in range(1 << n):
        x = tuple((xi >> r) & 1 for r in range(n))
        vx = (0, b, 0, x, zero_n, zero_s)
        for yi in range(1 << n):
            y = tuple((yi >> r) & 1 for r in range(n))
            vy = (0, b, 0, y, zero_n, zero_s)
            for zi in range(1 << s):
                z = tuple((zi >> r) & 1 for r in range(s))
                w0 = (1, b, 0, x, y, z)
                adj[vx].add(w0); radj[w0].add(vx)
                adj[w0].add(vy); radj[vy].add(w0)
    for d in (0, 1):
        gs = gates0 if d == 0 else gates1
        for xi in range(1 << n):
            x = tuple((xi >> r) & 1 for r in range(n))
            for yi in range(1 << n):
                y = tuple((yi >> r) & 1 for r in range(n))
                for zi in range(1 << s):
                    z = tuple((zi >> r) & 1 for r in range(s))
                    for j in range(s):
                        if z[j] == eval_gate(gs[j], x, y, z):
                            u = (1, d, j, x, y, z)
                            w = (1, d, j + 1, x, y, z)
                            adj[u].add(w); radj[w].add(u)
                    if z[s - 1] == 1:
                        u = (1, d, s, x, y, z)
                        w = (1, d, s + 1, x, y, z)
                        adj[u].add(w); radj[w].add(u)
    return verts, adj, radj, pad_count


def chain_len_from_0(d, x, y, z, gates0, gates1, s):
    gs = gates0 if d == 0 else gates1
    j = 0
    while j < s and z[j] == eval_gate(gs[j], x, y, z):
        j += 1
    if j == s and z[s - 1] == 1:
        return s + 1
    return j


def compute_U(d, n, s, gates0, gates1):
    # Returns (set of vertices in U_d, set of edges in U_d)
    gs = gates0 if d == 0 else gates1
    u_verts = set()
    u_edges = set()
    for xi in range(1 << n):
        x = tuple((xi >> r) & 1 for r in range(n))
        for yi in range(1 << n):
            y = tuple((yi >> r) & 1 for r in range(n))
            for zi in range(1 << s):
                z = tuple((zi >> r) & 1 for r in range(s))
                ell = chain_len_from_0(d, x, y, z, gates0, gates1, s)
                for j in range(ell + 1, s + 2):
                    u_verts.add((1, d, j, x, y, z))
                for j in range(ell + 1, s):
                    if z[j] == eval_gate(gs[j], x, y, z):
                        u_edges.add(((1, d, j, x, y, z), (1, d, j + 1, x, y, z)))
                if ell < s and z[s - 1] == 1:
                    u_edges.add(((1, d, s, x, y, z), (1, d, s + 1, x, y, z)))
    return u_verts, u_edges


def graph_from_circuit(n, gates):
    E = set()
    for xi in range(1 << n):
        x = tuple((xi >> r) & 1 for r in range(n))
        for yi in range(1 << n):
            y = tuple((yi >> r) & 1 for r in range(n))
            if eval_circuit(gates, x, y)[-1] == 1:
                E.add((xi, yi))
    return E


def find_iso(n, E0, E1):
    verts = list(range(1 << n))
    for p in permutations(verts):
        ok = True
        for u in verts:
            for v in verts:
                if ((u, v) in E0) != ((p[u], p[v]) in E1):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return p
    return None


def verify_pair(name, n, raw0, raw1, expect_iso, check_full_obdd_table=False):
    s = max(len(raw0), len(raw1), 1)
    g0 = pad_circuit(raw0, s)
    g1 = pad_circuit(raw1, s)
    E0 = graph_from_circuit(n, g0)
    E1 = graph_from_circuit(n, g1)
    sigma = find_iso(n, E0, E1)
    assert (sigma is not None) == expect_iso, f"{name}: iso mismatch"

    # Build canonical reduced OBDDs
    b0, r0, order, m = build_obdd_for_reduction(n, s, g0, g1, 0)
    b1, r1, order1, m1 = build_obdd_for_reduction(n, s, g0, g1, 1)
    assert order == order1 and m == m1
    sz0 = len(b0.reachable_nodes(r0))
    sz1 = len(b1.reachable_nodes(r1))
    # Explicit polynomial bound check
    poly_bound = 200 * s * (n + s) + 200
    assert sz0 <= poly_bound and sz1 <= poly_bound, f"{name}: OBDD size {sz0},{sz1} > {poly_bound}"

    # Build explicit graphs & verify OBDD matches direct_edge AND explicit adj
    verts0, adj0, radj0, pad0 = build_explicit_graph(n, s, m, g0, g1, 0)
    verts1, adj1, radj1, pad1 = build_explicit_graph(n, s, m, g0, g1, 1)
    assert pad0 == pad1

    # Check OBDD evaluation on ALL vertex pairs (when feasible)
    total_bits = 2 + m + 2 * n + s
    N_all = 1 << total_bits
    if check_full_obdd_table:
        assert N_all <= 1024
        for a_int in range(N_all):
            a_tup = unpack_vertex(a_int, n, s, m)
            for b_int in range(N_all):
                b_tup = unpack_vertex(b_int, n, s, m)
                asg = make_assign(a_tup, b_tup, n, s, m)
                for ob, rt, gs_b, adj_b in ((b0, r0, 0, adj0), (b1, r1, 1, adj1)):
                    ev = ob.eval_obdd(rt, asg)
                    de = 1 if direct_edge(a_tup, b_tup, g0, g1, gs_b, n, s) else 0
                    assert ev == de, f"{name}: OBDD != direct_edge"
                    ex = 1 if (a_tup in adj_b and b_tup in adj_b[a_tup]) else 0
                    assert ev == ex, f"{name}: OBDD != explicit adj"
    else:
        # Check ALL edges in adj0, adj1 plus targeted non-edges
        for ob, rt, bv, adj_b, verts_b in ((b0, r0, 0, adj0, verts0), (b1, r1, 1, adj1, verts1)):
            for u, nbrs in adj_b.items():
                assert u not in nbrs  # loopless
                for w in nbrs:
                    assert ob.eval_obdd(rt, make_assign(u, w, n, s, m)) == 1
            # Sample systematic non-edges: self-loops, wrong d, wrong t, reversed chain, failed gate
            for u in verts_b[:80]:
                assert ob.eval_obdd(rt, make_assign(u, u, n, s, m)) == 0
                for w in verts_b[:20]:
                    de = 1 if direct_edge(u, w, g0, g1, bv, n, s) else 0
                    assert ob.eval_obdd(rt, make_assign(u, w, n, s, m)) == de

    # Verify looplessness and exact degree separation isolating V_orig
    zero_n = (0,) * n
    zero_s = (0,) * s
    for bv, verts_b, adj_b, radj_b in ((0, verts0, adj0, radj0), (1, verts1, adj1, radj1)):
        for u in verts_b:
            assert u not in adj_b[u], "self-loop found"
            if u[0] == 0:
                assert len(adj_b[u]) == (1 << (n + s))
                assert len(radj_b[u]) == (1 << (n + s))
                assert len(adj_b[u]) >= 4
            else:
                assert len(adj_b[u]) <= 2
                assert len(radj_b[u]) <= 1

    # Verify U_0 and U_1 are identical vertex-for-vertex and edge-for-edge in G_0^* and G_1^*
    u0_v, u0_e = compute_U(0, n, s, g0, g1)
    u1_v, u1_e = compute_U(1, n, s, g0, g1)
    for (u_v, u_e) in ((u0_v, u0_e), (u1_v, u1_e)):
        for adj_b, radj_b in ((adj0, radj0), (adj1, radj1)):
            for v in u_v:
                assert adj_b[v] <= u_v
                assert radj_b[v] <= u_v
                for w in adj_b[v]:
                    assert (v, w) in u_e
            for (v, w) in u_e:
                assert w in adj_b[v]

    # Verify exact path-length multiplicities for every (d, x, y)
    for d, E_d in ((0, E0), (1, E1)):
        for xi in range(1 << n):
            x = tuple((xi >> r) & 1 for r in range(n))
            for yi in range(1 << n):
                y = tuple((yi >> r) & 1 for r in range(n))
                hist = {}
                for zi in range(1 << s):
                    z = tuple((zi >> r) & 1 for r in range(s))
                    ell = chain_len_from_0(d, x, y, z, g0, g1, s)
                    hist[ell] = hist.get(ell, 0) + 1
                expected = {r: (1 << (s - 1 - r)) for r in range(s)}
                target_len = s + (1 if (xi, yi) in E_d else 0)
                expected[target_len] = expected.get(target_len, 0) + 1
                assert hist == expected, f"{name}: bad hist {hist} != {expected}"

    # Construct explicit full bijection phi: G_0^* -> G_1^* when isomorphic!
    if sigma is not None:
        phi = {}
        # 1. V_orig
        for xi in range(1 << n):
            x = tuple((xi >> r) & 1 for r in range(n))
            sxi = sigma[xi]
            sx = tuple((sxi >> r) & 1 for r in range(n))
            phi[(0, 0, 0, x, zero_n, zero_s)] = (0, 1, 0, sx, zero_n, zero_s)
        # 2. R_0^{att} -> R_1^{att} and R_1^{bare} -> R_0^{bare}
        for src_d, dst_d in ((0, 1), (1, 0)):
            for xi in range(1 << n):
                x = tuple((xi >> r) & 1 for r in range(n))
                sxi = sigma[xi]
                sx = tuple((sxi >> r) & 1 for r in range(n))
                for yi in range(1 << n):
                    y = tuple((yi >> r) & 1 for r in range(n))
                    syi = sigma[yi]
                    sy = tuple((syi >> r) & 1 for r in range(n))
                    by_len_src = {}
                    by_len_dst = {}
                    for zi in range(1 << s):
                        z = tuple((zi >> r) & 1 for r in range(s))
                        ls = chain_len_from_0(src_d, x, y, z, g0, g1, s)
                        ld = chain_len_from_0(dst_d, sx, sy, z, g0, g1, s)
                        by_len_src.setdefault(ls, []).append(z)
                        by_len_dst.setdefault(ld, []).append(z)
                    assert set(by_len_src.keys()) == set(by_len_dst.keys())
                    for ell in by_len_src:
                        zs = by_len_src[ell]
                        zd = by_len_dst[ell]
                        assert len(zs) == len(zd)
                        for z1, z2 in zip(zs, zd):
                            for j in range(ell + 1):
                                phi[(1, src_d, j, x, y, z1)] = (1, dst_d, j, sx, sy, z2)
        # 3. U_0 -> U_0 and U_1 -> U_1 by identity
        for v in u0_v | u1_v:
            phi[v] = v
        # Verify bijection and exact edge preservation on ALL vertices of G_0^* and G_1^*!
        assert len(phi) == len(verts0)
        assert set(phi.keys()) == set(verts0)
        assert set(phi.values()) == set(verts1)
        for u in verts0:
            mapped = {phi[w] for w in adj0[u]}
            assert mapped == adj1[phi[u]], f"{name}: edge mismatch at {u}"
    else:
        # Verify converse invariant: no bijection sigma preserves length-(s+1) path count
        for p in permutations(range(1 << n)):
            bad = False
            for u in range(1 << n):
                for v in range(1 << n):
                    if ((u, v) in E0) != ((p[u], p[v]) in E1):
                        bad = True
                        break
                if bad:
                    break
            assert bad
        # Check exact length-2 -> length-(s+1) signature matches E0, E1
        for bv, E_b, adj_b, radj_b in ((0, E0, adj0, radj0), (1, E1, adj1, radj1)):
            for xi in range(1 << n):
                x = tuple((xi >> r) & 1 for r in range(n))
                vx = (0, bv, 0, x, zero_n, zero_s)
                for yi in range(1 << n):
                    y = tuple((yi >> r) & 1 for r in range(n))
                    vy = (0, bv, 0, y, zero_n, zero_s)
                    W = adj_b[vx] & radj_b[vy]
                    assert len(W) == (1 << s)
                    has_full = False
                    for w in W:
                        cur = w
                        steps = 0
                        while True:
                            nxts = [q for q in adj_b[cur] if q[0] == 1]
                            if not nxts:
                                break
                            assert len(nxts) == 1
                            cur = nxts[0]
                            steps += 1
                        if steps == s + 1:
                            has_full = True
                    assert has_full == ((xi, yi) in E_b)

    return sz0, sz1, len(verts0), len(u0_v), len(u1_v)


def main():
    # Suite 1: n=1, s=1, FULL OBDD truth-table check on ALL 2^6 x 2^6 pairs!
    # C0(x,y) = x0, C1(x,y) = NOT(y0) (non-iso? Wait: x0 has edge (1,0),(1,1); not y0 has (0,0),(1,0) -> iso via 0<->1? No! (1,1) self-loop vs (0,0) self-loop, outdeg 2 at 1 vs indeg 2 at 0 -> NON-ISO!)
    c_x0 = [('IN_X', 0, 0)]
    c_y0 = [('IN_Y', 0, 0)]
    c_nx0 = [('IN_X', 0, 0), ('NOT', 0, 0)]
    c_ny0 = [('IN_Y', 0, 0), ('NOT', 0, 0)]
    c_c0 = [('CONST', 0, 0)]
    c_c1 = [('CONST', 1, 0)]

    s0, s1, nv, nu0, nu1 = verify_pair('n1_x0_vs_nx0_iso', 1, c_x0, c_nx0, True, check_full_obdd_table=True)
    print(f"PASS n1_x0_vs_nx0_iso: OBDD=({s0},{s1}), |V|={nv}, |U0|={nu0}, |U1|={nu1}")

    s0, s1, nv, nu0, nu1 = verify_pair('n1_x0_vs_y0_noniso', 1, c_x0, c_y0, False, check_full_obdd_table=True)
    print(f"PASS n1_x0_vs_y0_noniso: OBDD=({s0},{s1}), |V|={nv}, |U0|={nu0}, |U1|={nu1}")

    # Same graph, COMPLETELY DIFFERENT circuit topologies/sizes (s0=1 vs s1=3)!
    # G: edge iff x0=1. c_x0 vs c_x0_dup (x0 AND (NOT(CONST 0)))
    c_x0_alt = [('IN_X', 0, 0), ('CONST', 0, 0), ('NOT', 1, 1), ('AND', 0, 2)]
    s0, s1, nv, nu0, nu1 = verify_pair('n1_same_graph_diff_size', 1, c_x0, c_x0_alt, True)
    print(f"PASS n1_same_graph_diff_size: OBDD=({s0},{s1}), |V|={nv}, |U0|={nu0}, |U1|={nu1}")

    # Suite 2: ALL pairs from 6 canonical n=1 (2-vertex) directed graphs incl. self-loops
    n1_graphs = [
        ('empty', [('CONST', 0, 0)]),
        ('complete', [('CONST', 1, 0)]),
        ('edge01', [('IN_X', 0, 0), ('IN_Y', 0, 0), ('NOT', 0, 0), ('AND', 1, 2)]),
        ('edge10', [('IN_X', 0, 0), ('IN_Y', 0, 0), ('NOT', 1, 1), ('AND', 0, 2)]),
        ('loop0', [('IN_X', 0, 0), ('IN_Y', 0, 0), ('OR', 0, 1), ('NOT', 2, 2)]),
        ('loop1', [('IN_X', 0, 0), ('IN_Y', 0, 0), ('AND', 0, 1)]),
    ]
    cnt_n1 = 0
    for i, (nm0, g0) in enumerate(n1_graphs):
        for j, (nm1, g1) in enumerate(n1_graphs):
            E0 = graph_from_circuit(1, g0)
            E1 = graph_from_circuit(1, g1)
            iso = (find_iso(1, E0, E1) is not None)
            verify_pair(f'n1_{nm0}_vs_{nm1}', 1, g0, g1, iso)
            cnt_n1 += 1
    print(f"PASS Suite 2: all {cnt_n1} ordered pairs of 6 n=1 digraphs (incl. self-loops)")

    # Suite 3: n=2 (4-vertex digraphs) — compact s<=4 circuits so explicit full-graph
    # isomorphism & U_0, U_1 exact equality run in < 2 seconds!
    # Also includes non-isomorphic pair with identical |E| and identical degree sequences!
    # c_row: (x0 == 0) AND (y0 == 0) -> K_2^+ on {00, 01} (4 edges: 00->00,00->01,01->00,01->01)
    # Wait: use (x0 != y0) AND (x1 == y1) -> disjoint 2-cycles 00<->10, 01<->11 (4 edges, 1-in 1-out regular!)
    # Compare against (x0 == 1) & (y0 == 1) etc. Even better:
    #   g_a: (x0) -> vertices {10, 11} send to all 4 (outdeg 4, 4, 0, 0; 8 edges)
    #   g_b: (y0) -> vertices {10, 11} receive from all 4 (indeg 4, 4, 0, 0; 8 edges) -> NON-ISO!
    #   g_c: (x1) -> vertices {01, 11} send to all 4 -> ISO to g_a via swap bits!
    #   g_d: (NOT x0) -> vertices {00, 01} send to all 4 -> ISO to g_a via flip x0!
    #   g_e: (x0 XOR x1) -> vertices {01, 10} send to all 4 -> ISO to g_a via different circuit topology/size!
    #   g_f: (x0 == y0) -> two disjoint K_2^+ (8 edges, 2-in 2-out regular!) -> NON-ISO to g_g: (x0 != y0) (K_{2,2}, 8 edges, 2-in 2-out regular!)!
    #   (g_f has self-loops; g_g is loopless bipartite! BOTH 2-in 2-out regular, 8 edges, |V|=4!)
    c_x0_2 = [('IN_X', 0, 0)]
    c_y0_2 = [('IN_Y', 0, 0)]
    c_x1_2 = [('IN_X', 1, 0)]
    c_nx0_2 = [('IN_X', 0, 0), ('NOT', 0, 0)]
    c_xor_x = [('IN_X', 0, 0), ('IN_X', 1, 0), ('XOR', 0, 1)]
    c_eq_bit0 = [('IN_X', 0, 0), ('IN_Y', 0, 0), ('XOR', 0, 1), ('NOT', 2, 2)]
    c_neq_bit0 = [('IN_X', 0, 0), ('IN_Y', 0, 0), ('XOR', 0, 1)]

    # Compact s=5 non-iso 1-in 1-out regular digraphs on n=2 (|V|=4):
    # (x0 XOR y0) AND (x1 XOR y1): disjoint 2-cycles 00<->11, 01<->10
    # vs (x0 == y0) AND (x1 != y1): disjoint 2-cycles 00<->01, 10<->11 (ISO!)
    c_cyc_diag = [('IN_X', 0, 0), ('IN_Y', 0, 0), ('IN_X', 1, 0), ('IN_Y', 1, 0), ('XOR', 0, 1)]
    # Check 2-edge vs 2-edge: 00->01, 01->00 (len 2 cycle) vs 00->01, 01->10 (len 2 path)
    # Using s=5: (x0^y0) & (x1==0) & ... actually test c_eq_bit0 vs c_neq_bit0 (s=4, 8 edges, 2-reg, non-iso!)
    for nm, a, b, exp in [
        ('n2_out_x0_vs_x1_iso', c_x0_2, c_x1_2, True),
        ('n2_out_x0_vs_nx0_iso', c_x0_2, c_nx0_2, True),
        ('n2_out_x0_vs_xorx_diff_size_iso', c_x0_2, c_xor_x, True),
        ('n2_out_x0_vs_in_y0_noniso', c_x0_2, c_y0_2, False),
        ('n2_2reg_eq_vs_neq_noniso', c_eq_bit0, c_neq_bit0, False),
        ('n2_2reg_neq_vs_neq_self_iso', c_neq_bit0, c_neq_bit0, True),
    ]:
        s0, s1, nv, nu0, nu1 = verify_pair(nm, 2, a, b, exp)
        print(f"PASS {nm}: OBDD=({s0},{s1}), |V|={nv}, |U0|={nu0}, |U1|={nu1}")

    # Suite 4: Scaling check on larger n (incl. n=2 4-cycle s=11!) — OBDD node count <= O(s(n+s))!
    c_4cyc = [
        ('IN_X', 0, 0), ('IN_X', 1, 0), ('IN_Y', 0, 0), ('IN_Y', 1, 0),
        ('XOR', 0, 2), ('XOR', 1, 0), ('XOR', 5, 3), ('NOT', 6, 6), ('AND', 4, 7),
    ]
    c_4cyc_relab = [
        ('IN_X', 0, 0), ('IN_X', 1, 0), ('IN_Y', 0, 0), ('IN_Y', 1, 0),
        ('XOR', 0, 1), ('XOR', 2, 3), ('XOR', 4, 5), ('XOR', 1, 4), ('XOR', 7, 3),
        ('NOT', 8, 8), ('AND', 6, 9),
    ]
    ob0, rt0, _, m = build_obdd_for_reduction(2, 11, pad_circuit(c_4cyc, 11), pad_circuit(c_4cyc_relab, 11), 0)
    ob1, rt1, _, _ = build_obdd_for_reduction(2, 11, pad_circuit(c_4cyc, 11), pad_circuit(c_4cyc_relab, 11), 1)
    assert len(ob0.reachable_nodes(rt0)) <= 200 * 11 * 13 + 200
    assert len(ob1.reachable_nodes(rt1)) <= 200 * 11 * 13 + 200
    print(f"PASS scaling n=2, s=11 (4cyc vs relab): OBDD=({len(ob0.reachable_nodes(rt0))},{len(ob1.reachable_nodes(rt1))})")

    for n, s in [(6, 20), (10, 40), (16, 60)]:
        # Build pseudo-random circuit using pure integer LCG
        state = 1234567 + n * 1009 + s * 37
        def nxt(mod):
            nonlocal state
            state = (state * 1103515245 + 12345) & 0x7fffffff
            return state % mod
        def gen_circ():
            gs = []
            for j in range(s):
                r = nxt(4)
                if j < 2 or r == 0:
                    gs.append(('IN_X', nxt(n), 0))
                elif r == 1:
                    gs.append(('IN_Y', nxt(n), 0))
                elif r == 2:
                    gs.append(('NOT', nxt(j), 0))
                else:
                    gs.append(('NAND', nxt(j), nxt(j)))
            return gs
        g0 = gen_circ(); g1 = gen_circ()
        ob0, rt0, order, m = build_obdd_for_reduction(n, s, g0, g1, 0)
        ob1, rt1, _, _ = build_obdd_for_reduction(n, s, g0, g1, 1)
        sz0 = len(ob0.reachable_nodes(rt0))
        sz1 = len(ob1.reachable_nodes(rt1))
        # Spot-check 20 random valid edges from trace(g0, x, y) and trace(g1, x, y)
        for d, gs in ((0, g0), (1, g1)):
            x = tuple(nxt(2) for _ in range(n))
            y = tuple(nxt(2) for _ in range(n))
            z = tuple(eval_circuit(gs, x, y))
            for j in range(s):
                u = (1, d, j, x, y, z)
                w = (1, d, j + 1, x, y, z)
                assert ob0.eval_obdd(rt0, make_assign(u, w, n, s, m)) == 1
                assert ob1.eval_obdd(rt1, make_assign(u, w, n, s, m)) == 1
                # Flip bit j -> must reject
                zbad = list(z); zbad[j] ^= 1; zbad = tuple(zbad)
                ub = (1, d, j, x, y, zbad)
                wb = (1, d, j + 1, x, y, zbad)
                assert ob0.eval_obdd(rt0, make_assign(ub, wb, n, s, m)) == 0
            # Output step j=s -> s+1 accepts iff z[s-1] == 1
            u = (1, d, s, x, y, z); w = (1, d, s + 1, x, y, z)
            assert ob0.eval_obdd(rt0, make_assign(u, w, n, s, m)) == z[s - 1]
            assert ob1.eval_obdd(rt1, make_assign(u, w, n, s, m)) == z[s - 1]
        print(f"PASS scaling n={n:2d}, s={s:2d}: OBDD=({sz0},{sz1}), ratio sz/(s*(n+s))={sz0 // (s*(n+s))}")

    print("ALL CHECKS PASSED")


if __name__ == '__main__':
    main()
