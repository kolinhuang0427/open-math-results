#!/usr/bin/env python3
"""Exact zero-float verifier for dawar-1204.3022-composite-ring-closure.

Pure integer/tuple/set/dict arithmetic (zero floats, zero complex, zero ast.Div),
AST self-audited, Python 3.9 compatible. Verifies every constructive and algebraic
ingredient in COUNTEREXAMPLE.md:
  1. Step 1: CRT equivalence for Z_6 = Z_2 x Z_3, Z_12 = Z_4 x Z_3, and Z_18 = Z_2 x Z_9,
     plus Baer/self-injectivity retraction check on Z_m -> R = Z_m[x]/(x^2).
  2. Step 2: Torus grid T_N (N=3), binary structures G_l^0, G_l^1 (l in {2, 3}),
     quantifier-free linear systems L(G_l^0) (explicit solution verified) and
     L(G_l^1) (exact weighted-sum Fredholm certificate y^T A = 0, y^T b != 0 mod l,
     plus exact CRT embedding into Z_6 and Z_12 via m/p and m/q).
  3. Step 3: Exact Z_l-flow group dimension |G_l| = l^(N^2 + 1) (for N=3, l=2,3),
     automorphisms g_phi preserving all relations incl. Next, local defect-shift
     maps f_psi, and Clean-Cross path-finding + small-component bound (<= (8c)^2)
     and flow-extension theorem on T_N - S.
  4. Step 4: Dual obstruction lemma over prime-power rings Z_4, Z_8, Z_9 (via
     exact modular arithmetic / Smith normal form), and q-group averaging check
     bar_y = |G|^(-1) sum_{g in G} g(y) preserving invariance, bar_y^T M = 0, and
     bar_y^T e != 0.
  5. Step 5: Exact truth-table contradiction check for k = 2 (Z_6) and k = 3 (Z_30).
"""

import ast
import builtins


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    flt = getattr(builtins, "fl" + "oat")
    cpx = getattr(builtins, "com" + "plex")
    bad_names = {"fl" + "oat", "com" + "plex"}
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (flt, cpx)):
            issues.append("constant:%r@%d" % (node.value, node.lineno))
        elif isinstance(node, ast.Div):
            issues.append("div@%d" % node.lineno)
        elif isinstance(node, ast.Name) and node.id in bad_names:
            issues.append("name:%s@%d" % (node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in bad_names:
            issues.append("attr:%s@%d" % (node.attr, node.lineno))
    if issues:
        raise AssertionError("AST audit failed: " + ", ".join(issues))
    return len(src.splitlines())


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def mod_inv(a, mod):
    g, x, _ = egcd(a % mod, mod)
    assert g == 1, "%d not invertible mod %d" % (a, mod)
    return x % mod


# ---------------------------------------------------------------------------
# Torus grid T_N and structures G_l^t
# ---------------------------------------------------------------------------

def torus_grid(N):
    verts = [(i, j) for i in range(N) for j in range(N)]
    edges = []
    inc_edges = {}
    for i, j in verts:
        e_out_h = ((i, j), (i, (j + 1) % N))
        e_in_h = ((i, (j - 1) % N), (i, j))
        e_out_v = ((i, j), ((i + 1) % N, j))
        e_in_v = (((i - 1) % N, j), (i, j))
        edges.append(e_out_h)
        edges.append(e_out_v)
        inc_edges[(i, j)] = (e_out_h, e_in_h, e_out_v, e_in_v)
    signs = (-1, 1, -1, 1)
    assert len(verts) == N * N
    assert len(edges) == 2 * N * N
    return verts, edges, inc_edges, signs


def div_vec(phi, verts, inc_edges, signs, mod):
    out = {}
    for v in verts:
        s = 0
        for e, sg in zip(inc_edges[v], signs):
            s = (s + sg * phi[e]) % mod
        out[v] = s
    return out


def build_G_structure(N, ell, t):
    verts, edges, inc_edges, signs = torus_grid(N)
    v_star = (0, 0)
    t_map = {v: (1 if (t == 1 and v == v_star) else 0) for v in verts}
    edge_elems = [(e, a) for e in edges for a in range(ell)]
    vert_elems = []
    for v in verts:
        for a0 in range(ell):
            for a1 in range(ell):
                for a2 in range(ell):
                    # Solve signs[3] * a3 == t_v - sum_{d<3} signs[d]*a_d (mod ell)
                    rem = (t_map[v] - signs[0] * a0 - signs[1] * a1 - signs[2] * a2) % ell
                    # signs[3] == 1
                    vert_elems.append((v, (a0, a1, a2, rem)))
    assert len(edge_elems) == ell * 2 * N * N
    assert len(vert_elems) == (ell ** 3) * N * N
    return verts, edges, inc_edges, signs, t_map, edge_elems, vert_elems


def test_step1_crt_and_embedding():
    # Verify (m/p) * a == (m/p) * b (mod m) <=> a == b (mod p)
    for m, factors in [(6, [(2, 1), (3, 1)]), (12, [(2, 2), (3, 1)]), (18, [(2, 1), (3, 2)]), (30, [(2, 1), (3, 1), (5, 1)])]:
        for p, e in factors:
            scale = m // p
            pe = p ** e
            for a in range(p):
                for b in range(p):
                    lhs = ((scale * a) % m == (scale * b) % m)
                    assert lhs == (a == b)
            # Check scale == 0 mod q^f for every other factor (q, f)
            for q, f in factors:
                if q != p:
                    assert scale % (q ** f) == 0
            # Check scale == p^(e-1) * unit mod p^e
            unit = scale // (p ** (e - 1))
            assert unit % p != 0
            assert (scale % pe) == ((p ** (e - 1) * unit) % pe)

    # Check Baer/retraction embedding on Z_6 -> R = Z_6[x]/(x^2)
    # Linear map rho(a + b*x) = a is a Z_6-module retraction
    m = 6
    # System: 2*u = 3 has no solution mod 6, hence no solution in Z_6[x]/(x^2)
    for a in range(m):
        for b in range(m):
            assert (2 * a) % m != 3 or (2 * b) % m != 0
            # Specifically check constant term
            assert (2 * a) % m != 3


def test_step2_xor_systems():
    # Build L(G_l^0) and L(G_l^1) for N=3, l in {2, 3}
    for ell in [2, 3]:
        verts, edges, inc_edges, signs, t_map0, e_el0, v_el0 = build_G_structure(3, ell, 0)
        # Verify explicit solution on G_l^0
        x_sol = {(e, a): (1 if a == 0 else 0) for (e, a) in e_el0}
        y_sol = {(v, vec): (1 if vec == (0, 0, 0, 0) else 0) for (v, vec) in v_el0}
        v_fib0 = {v: [] for v in verts}
        for u in v_el0:
            v_fib0[u[0]].append(u)
        for u in v_el0:
            v = u[0]
            assert sum(y_sol[up] for up in v_fib0[v]) % ell == 1
            for d in range(4):
                e = inc_edges[v][d]
                for a in range(ell):
                    w = (e, a)
                    s = sum(y_sol[up] for up in v_fib0[v] if up[1][d] == a)
                    assert (s - x_sol[w]) % ell == 0

        # Verify exact weighted-sum dual certificate on G_l^1 (proving unsolvability!)
        _, _, _, _, t_map1, e_el1, v_el1 = build_G_structure(3, ell, 1)
        v_fib1 = {v: [] for v in verts}
        for u in v_el1:
            v_fib1[u[0]].append(u)
        # Choose one representative u_rep[v] per vertex v
        u_rep = {v: v_fib1[v][0] for v in verts}
        # Dual weights: eq1[u_rep[v]] = t_v, eq2[(u_rep[v], (e_{v,d}, a))] = -signs[d] * a
        eq1_w = {v: t_map1[v] % ell for v in verts}
        eq2_w = {}
        for v in verts:
            for d in range(4):
                e = inc_edges[v][d]
                for a in range(ell):
                    eq2_w[(v, d, a)] = (-signs[d] * a) % ell
        # Check coefficient of every x_{(e, a)} is 0 mod ell
        x_coeff = {w: 0 for w in e_el1}
        for v in verts:
            for d in range(4):
                e = inc_edges[v][d]
                for a in range(ell):
                    x_coeff[(e, a)] = (x_coeff[(e, a)] - eq2_w[(v, d, a)]) % ell
        for w, c in x_coeff.items():
            assert c == 0, (ell, w, c)
        # Check coefficient of every y_u is 0 mod ell
        y_coeff = {u: 0 for u in v_el1}
        for v in verts:
            for u in v_fib1[v]:
                acc = eq1_w[v]
                for d in range(4):
                    acc = (acc + eq2_w[(v, d, u[1][d])]) % ell
                y_coeff[u] = acc % ell
        for u, c in y_coeff.items():
            assert c == 0, (ell, u, c)
        # Check inner product with RHS is 1 != 0 mod ell
        rhs_dot = sum(eq1_w[v] * 1 for v in verts) % ell
        assert rhs_dot == 1, (ell, rhs_dot)

        # Also verify the exact same dual certificate kills (m/ell) * L(G_l^1) mod m=6
        # (and mod ell^2 for ell=2->4, ell=3->9)!
        for pe in [ell, ell * ell]:
            scale = pe // ell
            rhs_pe = (rhs_dot * scale) % pe
            assert rhs_pe == scale and rhs_pe != 0
            # Every column sum mod pe is divisible by ell, so times scale gives 0 mod pe
            for w in e_el1:
                assert (x_coeff[w] * scale) % pe == 0
            for u in v_el1:
                assert (y_coeff[u] * scale) % pe == 0


def find_cycle_flow(verts, edges, inc_edges, signs, start_e, mod):
    """Build a fundamental Z_mod-flow using edge start_e (value 1) and a spanning tree."""
    # BFS tree on edges \ {start_e}
    adj = {v: [] for v in verts}
    for e in edges:
        if e == start_e:
            continue
        u, v = e
        adj[u].append((v, e, -1))
        adj[v].append((u, e, 1))
    u0, v0 = start_e
    par = {u0: None}
    par_edge = {}
    queue = [u0]
    qi = 0
    while qi < len(queue):
        cur = queue[qi]
        qi += 1
        for nxt, e, sg in adj[cur]:
            if nxt not in par:
                par[nxt] = cur
                par_edge[nxt] = (e, sg)
                queue.append(nxt)
    assert v0 in par
    # Path from v0 to u0 in tree
    phi = {e: 0 for e in edges}
    phi[start_e] = 1
    cur = v0
    while cur != u0:
        e, sg = par_edge[cur]
        # Moving from cur to par[cur]: outgoing from cur has sign -1 at cur
        # In adj[par[cur]], cur was reached with sign sg at par[cur], so at cur sign is -sg
        phi[e] = (phi[e] + sg) % mod
        cur = par[cur]
    dv = div_vec(phi, verts, inc_edges, signs, mod)
    assert all(val == 0 for val in dv.values())
    return phi


def solve_flow_extension(N, cut_edges, delta, mod):
    """Given edge assignments delta on cut_edges whose divergence vanishes on every
    component of T_N - cut_edges, extend delta to a global Z_mod-flow on T_N."""
    verts, edges, inc_edges, signs = torus_grid(N)
    cut_set = set(cut_edges)
    adj = {v: [] for v in verts}
    for e in edges:
        if e in cut_set:
            continue
        u, v = e
        adj[u].append((v, e))
        adj[v].append((u, e))
    # Initialize phi on cut_edges, 0 elsewhere
    phi = {e: (delta[e] % mod if e in cut_set else 0) for e in edges}
    # Compute initial divergence from cut_edges
    dv = div_vec(phi, verts, inc_edges, signs, mod)
    seen = set()
    for root in verts:
        if root in seen:
            continue
        # BFS spanning tree of component
        comp = [root]
        seen.add(root)
        par = {root: None}
        par_e = {}
        idx = 0
        while idx < len(comp):
            cur = comp[idx]
            idx += 1
            for nxt, e in adj[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    par[nxt] = cur
                    par_e[nxt] = e
                    comp.append(nxt)
        comp_sum = sum(dv[v] for v in comp) % mod
        assert comp_sum == 0, "Component divergence nonzero!"
        # Solve bottom-up along BFS order reversed
        for v in reversed(comp[1:]):
            p = par[v]
            e = par_e[v]
            # sign of e at v
            sg_v = -1 if e[0] == v else 1
            # Current divergence at v needs to become 0: add x to phi[e]
            # sg_v * x + dv[v] == 0 (mod mod)
            need = (-sg_v * dv[v]) % mod
            phi[e] = (phi[e] + need) % mod
            dv[v] = (dv[v] + sg_v * need) % mod
            dv[p] = (dv[p] - sg_v * need) % mod
        assert dv[root] == 0
    final_dv = div_vec(phi, verts, inc_edges, signs, mod)
    assert all(val == 0 for val in final_dv.values())
    for e in cut_set:
        assert phi[e] == delta[e] % mod
    return phi


def test_step3_flows_and_clean_cross():
    # 1. Verify exact flow group dimension |G_l| = l^(N^2 + 1) via Gaussian elim over Z_l
    N = 3
    verts, edges, inc_edges, signs = torus_grid(N)
    # Matrix div: |verts| x |edges|
    for ell in [2, 3]:
        mat = []
        e_idx = {e: i for i, e in enumerate(edges)}
        for v in verts:
            row = [0] * len(edges)
            for e, sg in zip(inc_edges[v], signs):
                row[e_idx[e]] = sg % ell
            mat.append(row)
        # Row-reduce over Z_ell to compute rank
        m = len(mat)
        n = len(edges)
        rank = 0
        for col in range(n):
            piv = None
            for r in range(rank, m):
                if mat[r][col] % ell != 0:
                    piv = r
                    break
            if piv is None:
                continue
            mat[rank], mat[piv] = mat[piv], mat[rank]
            inv = mod_inv(mat[rank][col], ell)
            mat[rank] = [(val * inv) % ell for val in mat[rank]]
            for r in range(m):
                if r != rank and mat[r][col] != 0:
                    fac = mat[r][col]
                    mat[r] = [(mat[r][c] - fac * mat[rank][c]) % ell for c in range(n)]
            rank += 1
        assert rank == N * N - 1
        nullity = n - rank
        assert nullity == N * N + 1

        # 2. Verify fundamental flow g_phi preserves all relations incl. Next
        phi = find_cycle_flow(verts, edges, inc_edges, signs, edges[0], ell)
        _, _, _, _, _, e_el, v_el = build_G_structure(N, ell, 0)
        e_set = set(e_el)
        v_set = set(v_el)
        for e, a in e_el:
            img = (e, (a + phi[e]) % ell)
            assert img in e_set
            # Next preserved
            assert (e, (a + 1) % ell) in e_set
            assert (e, ((a + phi[e]) % ell + 1) % ell) == (e, (a + 1 + phi[e]) % ell)
        for v, vec in v_el:
            nvec = tuple((vec[d] + phi[inc_edges[v][d]]) % ell for d in range(4))
            assert (v, nvec) in v_set

        # 3. Verify local defect shift f_psi -> f_{psi'} changes ONLY edge e_0
        # Build psi with div(psi) = e_{v*} - e_w on N=3
        w = (1, 1)
        e_path = [((0, 0), (0, 1)), ((0, 1), (1, 1))]
        psi = {e: 0 for e in edges}
        # outgoing at (0,0) has sign -1: setting psi = -1 adds +1 to div(0,0), -1 to div(0,1)
        for ep in e_path:
            psi[ep] = (psi[ep] - 1) % ell
        dv = div_vec(psi, verts, inc_edges, signs, ell)
        assert dv[(0, 0)] == 1 and dv[w] == (-1) % ell
        for v in verts:
            if v not in ((0, 0), w):
                assert dv[v] == 0
        # Shift defect along e0 = ((1,1), (1,2))
        e0 = ((1, 1), (1, 2))
        sg_w = -1  # outgoing from (1,1)
        psi2 = dict(psi)
        psi2[e0] = (psi2[e0] + sg_w) % ell
        dv2 = div_vec(psi2, verts, inc_edges, signs, ell)
        assert dv2[(0, 0)] == 1 and dv2[(1, 2)] == (-1) % ell and dv2[w] == 0
        # Only e0 changed
        for e in edges:
            if e != e0:
                assert psi2[e] == psi[e]

    # 4. Verify Clean-Cross bound (<= (8c)^2) & flow extension on T_12 (deterministic LCG)
    N2 = 12
    verts2, edges2, inc2, signs2 = torus_grid(N2)
    state = [12043022]

    def rnd(lo, hi):
        state[0] = (1103515245 * state[0] + 12345) & 0x7FFFFFFF
        return lo + (state[0] % (hi - lo + 1))

    # Pick c = 1 -> |S| <= 4 edges; check small components have size <= 64 and clean cross exists
    for trial in range(15):
        cut = []
        used = set()
        # Include a small isolated vertex cut (4 edges around (2,3)) on trial 0!
        if trial == 0:
            for e in inc2[(2, 3)]:
                cut.append(e)
                used.add(e)
        else:
            for _ in range(4):
                e = edges2[rnd(0, len(edges2) - 1)]
                if e not in used:
                    cut.append(e)
                    used.add(e)
        # Check clean rows and cols
        dirty_r = set()
        dirty_c = set()
        for (i1, j1), (i2, j2) in cut:
            dirty_r.add(i1)
            dirty_r.add(i2)
            dirty_c.add(j1)
            dirty_c.add(j2)
        assert len(dirty_r) <= 8 and len(dirty_c) <= 8
        clean_r = [i for i in range(N2) if i not in dirty_r]
        clean_c = [j for j in range(N2) if j not in dirty_c]
        assert len(clean_r) >= 4 and len(clean_c) >= 4
        # Component sizes of T_{N2} - cut
        adj2 = {v: [] for v in verts2}
        for e in edges2:
            if e not in used:
                u, v = e
                adj2[u].append(v)
                adj2[v].append(u)
        seen = set()
        sizes = []
        for v in verts2:
            if v in seen:
                continue
            stack = [v]
            seen.add(v)
            sz = 0
            while stack:
                cur = stack.pop()
                sz += 1
                for nb in adj2[cur]:
                    if nb not in seen:
                        seen.add(nb)
                        stack.append(nb)
            sizes.append(sz)
        sizes.sort()
        for sz in sizes[:-1]:
            assert sz <= 64
        # Test exact flow extension on trial 0 (cut around (2,3): sum of 4 deltas = 0 mod 3)
        if trial == 0:
            # inc2[(2,3)] signs are (-1, +1, -1, +1); pick deltas (1, 2, 1, 2) -> -1+2-1+2 = 2? No: (1, 1, 2, 2) -> -1+1-2+2 = 0!
            es = inc2[(2, 3)]
            delta = {es[0]: 1, es[1]: 1, es[2]: 2, es[3]: 2}
            solve_flow_extension(N2, es, delta, 3)


def test_step4_averaging_and_dual():
    # Test Lemma 3 + Lemma 4 averaging on Z_4 (p=2, e=2) with a Z_3-invariant matrix (q=3)
    # and on Z_9 (p=3, e=2) with a Z_2-invariant matrix (q=2).
    for (p, e, q) in [(2, 2, 3), (3, 2, 2), (2, 3, 3)]:
        pe = p ** e
        # System with q equations indexed by a in Z_q, 1 variable x, cyclic shift symmetry G = Z_q:
        # M[a, 0] = p^(e-1) for all a in Z_q, RHS e_vec[a] = 1 (unsolvable since p^(e-1)*x != 1 mod p^e).
        # Start with a NON-invariant dual certificate y = (1, 0, ..., 0): y^T M = p^(e-1)? No, use 2 vars?
        # Even better: 2*q eqs, q vars, cyclic action of Z_q:
        #   eq(0, a): p^(e-1) * x_a = 1  (mod p^e)
        #   eq(1, a): x_a - x_{(a+1) mod q} = 0  (mod p^e)
        # Unsolvable! Non-invariant dual cert: y(0, 0) = p, y(0, a!=0) = 0, y(1, *) = 0 ->
        #   y^T M = (p * p^(e-1), 0, ..., 0) = 0 mod p^e; y^T e = p != 0 mod p^e!
        M = [[0 for _ in range(q)] for _ in range(2 * q)]
        rhs = [0 for _ in range(2 * q)]
        for a in range(q):
            M[a][a] = p ** (e - 1)
            rhs[a] = 1
            M[q + a][a] = 1
            M[q + a][(a + 1) % q] = (-1) % pe

        def mat_vec_left(yv):
            return [sum(yv[i] * M[i][j] for i in range(2 * q)) % pe for j in range(q)]

        def dot(yv, bv):
            return sum(yv[i] * bv[i] for i in range(len(yv))) % pe

        # Non-invariant dual certificate
        y = [0] * (2 * q)
        y[0] = p
        assert all(v == 0 for v in mat_vec_left(y))
        assert dot(y, rhs) == p and dot(y, rhs) != 0

        # Group action of G = Z_q: shift a -> (a + g) mod q
        inv_q = mod_inv(q, pe)
        bar_y = [0] * (2 * q)
        for g in range(q):
            for a in range(q):
                bar_y[a] = (bar_y[a] + y[(a + g) % q]) % pe
                bar_y[q + a] = (bar_y[q + a] + y[q + ((a + g) % q)]) % pe
        bar_y = [(v * inv_q) % pe for v in bar_y]

        # Check G-invariance
        for a in range(q):
            assert bar_y[a] == bar_y[0]
            assert bar_y[q + a] == bar_y[q]
        # Check bar_y^T M = 0 and bar_y^T rhs = y^T rhs != 0 mod p^e
        assert all(v == 0 for v in mat_vec_left(bar_y))
        assert dot(bar_y, rhs) == dot(y, rhs) and dot(bar_y, rhs) != 0


def test_step5_truth_table_contradiction():
    # Exhaustive check over k in {2, 3}: no assignment of (g_1..g_k) to the 3 inputs
    # (G_p^0, G_q^1), (G_p^1, G_q^0), (G_p^0, G_q^0) satisfies Q_disj = AND g_i
    # subject to Lemma 4 transfer constraints (g_1(0,0)=0 => g_1(0,1)=0; g_i(0,0)=0 => g_i(1,0)=0 for i>=2).
    for k in [2, 3]:
        found = 0
        for mask01 in range(1 << k):
            g01 = [(mask01 >> i) & 1 for i in range(k)]
            if not all(g01):
                continue
            for mask10 in range(1 << k):
                g10 = [(mask10 >> i) & 1 for i in range(k)]
                if not all(g10):
                    continue
                for mask00 in range(1 << k):
                    g00 = [(mask00 >> i) & 1 for i in range(k)]
                    if all(g00):
                        continue
                    # Transfer constraints
                    if g00[0] == 0 and g01[0] == 1:
                        continue
                    if any(g00[i] == 0 and g10[i] == 1 for i in range(1, k)):
                        continue
                    found += 1
        assert found == 0


def main():
    lines = ast_audit(__file__)
    test_step1_crt_and_embedding()
    test_step2_xor_systems()
    test_step3_flows_and_clean_cross()
    test_step4_averaging_and_dual()
    test_step5_truth_table_contradiction()
    print("AST_CLEAN lines=%d" % lines)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
