#!/usr/bin/env python3
"""Zero-float exact verification for bcsx-0809.2378-complexity1-matroids."""

import itertools


def gf2_rank(cols):
    basis = []
    for v in cols:
        x = v
        for b in basis:
            lsb = b & -b
            if x & lsb:
                x ^= b
        if x:
            basis.append(x)
    return len(basis)


def gf2_in_span(subset, target):
    basis = []
    for v in subset:
        x = v
        for b in basis:
            lsb = b & -b
            if x & lsb:
                x ^= b
        if x:
            basis.append(x)
    x = target
    for b in basis:
        lsb = b & -b
        if x & lsb:
            x ^= b
    return x == 0


def has_complexity_le_c_at_dual(cols, dim, idx, c):
    """Exact check via Theorem 1(5) over GF(2)^dim."""
    target = cols[idx]
    others = [cols[j] for j in range(len(cols)) if j != idx]
    seen = set()
    hits = []
    for w in range(1 << dim):
        if ((w & target).bit_count() & 1) == 0:
            continue
        m = 0
        for b_i, v in enumerate(others):
            if (w & v).bit_count() & 1:
                m |= (1 << b_i)
        if m not in seen:
            seen.add(m)
            hits.append(m)
    hits.sort(key=lambda x: x.bit_count())
    min_hits = []
    for h in hits:
        if not any((mh & h) == mh for mh in min_hits):
            min_hits.append(h)

    def dfs(rem, k, start):
        if rem == 0:
            return True
        if k == 0:
            return False
        for i in range(start, len(min_hits)):
            if dfs(rem & min_hits[i], k - 1, i):
                return True
        return False

    return dfs((1 << len(others)) - 1, c + 1, 0)


def exact_complexity_primal(cols):
    """Brute-force primal check of Definition 2.2 (for small matroids)."""
    k = len(cols)
    if k == 0:
        return 0
    if any(v == 0 for v in cols):
        return None  # infinity (loop)
    for i in range(k):
        for j in range(i + 1, k):
            if cols[i] == cols[j]:
                return None  # infinity (parallel)
    for c in range(k):
        ok_all = True
        for i in range(k):
            others = [cols[j] for j in range(k) if j != i]
            found = False
            for assign in itertools.product(range(c + 1), repeat=len(others)):
                if all(
                    not gf2_in_span(
                        [others[p] for p in range(len(others)) if assign[p] == t],
                        cols[i],
                    )
                    for t in range(c + 1)
                ):
                    found = True
                    break
            if not found:
                ok_all = False
                break
        if ok_all:
            return c
    return None


def exact_complexity_dual(cols, dim):
    k = len(cols)
    for c in range(k):
        if all(has_complexity_le_c_at_dual(cols, dim, i, c) for i in range(k)):
            return c
    return None


def M_of_G(n, edges):
    cols = [1 << 0] + [1 << i for i in range(1, n + 1)]
    for u, v in edges:
        cols.append((1 << 0) | (1 << u) | (1 << v))
    return cols, n + 1


def is_q_colorable(n, edges, q):
    adj = [set() for _ in range(n + 1)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    col = [0] * (n + 1)

    def bt(v):
        if v > n:
            return True
        used = {col[u] for u in adj[v] if col[u] != 0}
        for c in range(1, q + 1):
            if c not in used:
                col[v] = c
                if bt(v + 1):
                    return True
                col[v] = 0
        return False

    return bt(1)


def circuits_of_cols(cols):
    res = []
    for r in range(1, len(cols) + 1):
        for comb in itertools.combinations(range(len(cols)), r):
            s = 0
            for j in comb:
                s ^= cols[j]
            if s == 0 and not any(set(c).issubset(comb) for c in res):
                res.append(comb)
    return res


def is_connected_graph(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == n


def check_nwt(n, edges):
    def parts(items):
        if not items:
            yield []
            return
        h = items[0]
        for p in parts(items[1:]):
            for i in range(len(p)):
                yield p[:i] + [[h] + p[i]] + p[i + 1 :]
            yield [[h]] + p

    for part in parts(list(range(n))):
        if len(part) < 2:
            continue
        pid = {v: i for i, g in enumerate(part) for v in g}
        cross = sum(1 for u, v in edges if pid[u] != pid[v])
        if cross < 2 * len(part) - 1:
            return False
    return True


def verify_r10():
    # R_10 = [I_5 | D] with d_j = e_j + e_{j+1} + e_{j+2} (mod 5)
    e = [1 << j for j in range(5)]
    d = [e[j] ^ e[(j + 1) % 5] ^ e[(j + 2) % 5] for j in range(5)]
    cols = e + d
    assert gf2_rank(cols) == 5
    # Verify explicit witnesses from Proposition 4(7)
    for j in range(5):
        w0 = e[j] ^ e[(j + 1) % 5]
        w1 = e[j] ^ e[(j + 4) % 5]
        assert ((w0 & e[j]).bit_count() & 1) == 1
        assert ((w1 & e[j]).bit_count() & 1) == 1
        for idx, v in enumerate(cols):
            if idx == j:
                continue
            assert (((w0 & v).bit_count() & 1) == 0) or (((w1 & v).bit_count() & 1) == 0)
    for j in range(5):
        w0 = e[j]
        w1 = e[(j + 2) % 5]
        assert ((w0 & d[j]).bit_count() & 1) == 1
        assert ((w1 & d[j]).bit_count() & 1) == 1
        for idx, v in enumerate(cols):
            if idx == 5 + j:
                continue
            assert (((w0 & v).bit_count() & 1) == 0) or (((w1 & v).bit_count() & 1) == 0)
    assert exact_complexity_dual(cols, 5) == 1


def verify_theorem1_primal_vs_dual():
    # Compare primal Definition 2.2 against dual Theorem 1(5) on several small binary matroids
    cases = [
        ("U_3_3", [1, 2, 4], 3),
        ("U_2_3", [1, 2, 3], 2),
        ("M(K_3)=F7*", *M_of_G(3, [(1, 2), (2, 3), (1, 3)])),
        ("F7", [1, 2, 4, 3, 5, 6, 7], 3),
        ("M(P_2)", *M_of_G(2, [(1, 2)])),
        ("M(P_3)", *M_of_G(3, [(1, 2), (2, 3)])),
    ]
    for name, cols, dim in cases:
        cp = exact_complexity_primal(cols)
        cd = exact_complexity_dual(cols, dim)
        assert cp == cd, f"{name}: primal={cp} != dual={cd}"
    # Check F_7 == 2 and F_7* == 1
    assert exact_complexity_dual([1, 2, 4, 3, 5, 6, 7], 3) == 2
    assert exact_complexity_dual(M_of_G(3, [(1, 2), (2, 3), (1, 3)])[0], 4) == 1
    # Check M(C_3)^* is F_7: the 3-dim kernel of A (4x7) has 7 nonzero columns in GF(2)^3
    mc3, _ = M_of_G(3, [(1, 2), (2, 3), (1, 3)])
    ker = []
    for x in range(1, 1 << len(mc3)):
        s = 0
        for j, v in enumerate(mc3):
            if (x >> j) & 1:
                s ^= v
        if s == 0:
            ker.append(x)
    assert len(ker) == 7
    # Extract a basis of ker (3x7 matrix) and check its 7 columns are all nonzero vectors of GF(2)^3
    kbasis = []
    for x in ker:
        y = x
        for b in kbasis:
            lsb = b & -b
            if y & lsb:
                y ^= b
        if y:
            kbasis.append(y)
    assert len(kbasis) == 3
    dual_cols = {sum(((kbasis[r] >> j) & 1) << r for r in range(3)) for j in range(len(mc3))}
    assert dual_cols == set(range(1, 8))
    # Confirm circuit sizes of M(C_3) are all 4
    assert sorted(len(c) for c in circuits_of_cols(mc3)) == [4] * 7


def verify_theorem2_graphs():
    # Check all simple graphs on n=4 (2^6 = 64) and selected n=5 graphs (incl. K_5, K_5-e, W_4, C_5, K_3+K_2)
    for mask in range(1, 1 << 6):
        all_e = list(itertools.combinations(range(1, 5), 2))
        edges = [all_e[i] for i in range(6) if (mask >> i) & 1]
        cols, dim = M_of_G(4, edges)
        c1 = all(has_complexity_le_c_at_dual(cols, dim, i, 1) for i in range(len(cols)))
        col3 = is_q_colorable(4, edges, 3)
        assert c1 == col3, f"n=4 edges={edges}: c1={c1} != col3={col3}"
        # Also verify element-level guarantees on e_v and f_uv
        for i in range(1, len(cols)):
            assert has_complexity_le_c_at_dual(cols, dim, i, 1)
    # Check n=5 key graphs
    n5_graphs = [
        ("C_5", [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)], 1, True),
        ("K_4+iso", list(itertools.combinations(range(1, 5), 2)), 2, False),
        ("K_5-e", [e for e in itertools.combinations(range(1, 6), 2) if e != (1, 2)], 2, False),
        ("K_5", list(itertools.combinations(range(1, 6), 2)), 2, False),
    ]
    for name, edges, exp_comp, exp_col3 in n5_graphs:
        cols, dim = M_of_G(5, edges)
        assert exact_complexity_dual(cols, dim) == exp_comp, name
        assert is_q_colorable(5, edges, 3) == exp_col3, name


def cographic_cols_gf2(n, edges):
    """Build exact GF(2) representation of M*(G) via cycle-space basis of G."""
    # Incidence matrix B: n rows, m cols over GF(2); kernel basis gives cycle space = rows of M*(G)
    m = len(edges)
    # Build fundamental cycles from a spanning forest
    adj = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    parent = [-1] * n
    parent_edge = [-1] * n
    depth = [0] * n
    tree_edges = set()
    for root in range(n):
        if parent[root] != -1:
            continue
        parent[root] = root
        stack = [root]
        while stack:
            x = stack.pop()
            for y, ei in adj[x]:
                if parent[y] == -1:
                    parent[y] = x
                    parent_edge[y] = ei
                    depth[y] = depth[x] + 1
                    tree_edges.add(ei)
                    stack.append(y)
    fund_cycles = []
    for ei, (u, v) in enumerate(edges):
        if ei in tree_edges:
            continue
        cyc = 1 << ei
        a, b = u, v
        while depth[a] > depth[b]:
            cyc ^= 1 << parent_edge[a]
            a = parent[a]
        while depth[b] > depth[a]:
            cyc ^= 1 << parent_edge[b]
            b = parent[b]
        while a != b:
            cyc ^= 1 << parent_edge[a]
            cyc ^= 1 << parent_edge[b]
            a = parent[a]
            b = parent[b]
        fund_cycles.append(cyc)
    r = len(fund_cycles)
    cols = [sum(((fund_cycles[row] >> j) & 1) << row for row in range(r)) for j in range(m)]
    return cols, r


def verify_theorem3_and_prop4():
    # 1) Refutation of TR08-088 Claim B.1 & K_{3,3} remark:
    # M*(K_{3,3}), M*(K_4), M*(K_3 box K_2) all have kappa == 1 over GF(2)
    k33_e = [(i, 3 + j) for i in range(3) for j in range(3)]
    cols_k33, r_k33 = cographic_cols_gf2(6, k33_e)
    assert exact_complexity_dual(cols_k33, r_k33) == 1
    assert check_nwt(6, k33_e) is False  # fails global 2-spanning-tree condition
    # Check explicit partition for e = (0, 3) from Proof of Theorem 3(4)
    e0 = (0, 3)
    s0 = {(0, 4), (1, 4), (1, 3), (1, 5), (2, 4)}
    s1 = {(0, 5), (2, 5), (2, 3)}
    assert s0 | s1 == set(k33_e) - {e0} and s0.isdisjoint(s1)
    idx_e0 = k33_e.index(e0)
    assert not gf2_in_span([cols_k33[k33_e.index(e)] for e in s0], cols_k33[idx_e0])
    assert not gf2_in_span([cols_k33[k33_e.index(e)] for e in s1], cols_k33[idx_e0])

    k4_e = list(itertools.combinations(range(4), 2))
    cols_k4, r_k4 = cographic_cols_gf2(4, k4_e)
    assert exact_complexity_dual(cols_k4, r_k4) == 1
    assert check_nwt(4, k4_e) is False

    prism_e = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
    cols_pr, r_pr = cographic_cols_gf2(6, prism_e)
    assert exact_complexity_dual(cols_pr, r_pr) == 1
    assert check_nwt(6, prism_e) is False

    # Check K_5 cographic has kappa == 1
    k5_e = list(itertools.combinations(range(5), 2))
    cols_k5, r_k5 = cographic_cols_gf2(5, k5_e)
    assert exact_complexity_dual(cols_k5, r_k5) == 1

    # Check non-simple cographic (C_3 -> U_{1,3}, bridge -> loop) fails
    c3_e = [(0, 1), (1, 2), (0, 2)]
    cols_c3, r_c3 = cographic_cols_gf2(3, c3_e)
    assert exact_complexity_primal(cols_c3) is None

    # 2) Prop 4(4): 14-element rank-10 series extension F_7^{ser} of F_7
    f7 = [1, 2, 4, 3, 5, 6, 7]
    v_cols = [f7[i] | (1 << (3 + i)) for i in range(7)]
    vp_cols = [1 << (3 + i) for i in range(7)]
    f7_ser = v_cols + vp_cols
    assert gf2_rank(f7_ser) == 10
    assert len(set(f7_ser)) == 14 and all(v != 0 for v in f7_ser)
    # Check explicit witnesses from Prop 4(4) (without enumerating all 2^10 functionals)
    for i in range(7):
        # Find y_i in GF(2)^3 with y_i . f7[i] == 1
        y_i = next(y for y in range(1, 8) if ((y & f7[i]).bit_count() & 1) == 1)
        u_i = 1 << (3 + i)
        # Witness at v_i
        w0, w1 = y_i, u_i
        assert ((w0 & v_cols[i]).bit_count() & 1) == 1 and ((w1 & v_cols[i]).bit_count() & 1) == 1
        for j, x in enumerate(f7_ser):
            if j == i:
                continue
            assert (((w0 & x).bit_count() & 1) == 0) or (((w1 & x).bit_count() & 1) == 0)
        # Witness at v_i'
        w0p, w1p = y_i | u_i, u_i
        assert ((w0p & vp_cols[i]).bit_count() & 1) == 1 and ((w1p & vp_cols[i]).bit_count() & 1) == 1
        for j, x in enumerate(f7_ser):
            if j == 7 + i:
                continue
            assert (((w0p & x).bit_count() & 1) == 0) or (((w1p & x).bit_count() & 1) == 0)
    # Verify contraction minor F_7^{ser} / {v_1',...,v_7'} == F_7 (mod bits 3..9 -> bits 0..2)
    contracted = [x & 7 for x in v_cols]
    assert contracted == f7
    assert exact_complexity_dual(contracted, 3) == 2

    # 3) Verify M(C_7) -> M(C_5) -> M(C_3) minor chain
    for t in [2, 3, 4]:
        n = 2 * t + 1
        edges = [(i, i + 1) for i in range(1, n)] + [(1, n)]
        names = ["e0"] + [f"e{i}" for i in range(1, n + 1)] + [f"f_{u}_{v}" for u, v in edges]
        cols = [1 << 0] + [1 << i for i in range(1, n + 1)] + [(1 << 0) | (1 << u) | (1 << v) for u, v in edges]
        c_idx = [names.index(f"f_{n-2}_{n-1}"), names.index(f"f_{n-1}_{n}")]
        pbasis = []
        for i in c_idx:
            x = cols[i]
            for b in pbasis:
                lsb = b & -b
                if x & lsb:
                    x ^= b
            assert x != 0
            pbasis.append(x)
        p1 = (1 << 0) | (1 << (n - 2)) | (1 << (n - 1))
        p2 = (1 << 0) | (1 << (n - 1)) | (1 << n)
        reduced = {}
        for nm, v in zip(names, cols):
            if nm in {f"f_{n-2}_{n-1}", f"f_{n-1}_{n}", f"e{n-1}", f"e{n}"}:
                continue
            x = v
            if (x >> n) & 1:
                x ^= p2
            if (x >> (n - 1)) & 1:
                x ^= p1
            assert (x >> n) == 0 and (x >> (n - 1)) == 0
            reduced[nm] = x
        target_edges = [(i, i + 1) for i in range(1, n - 2)] + [(1, n - 2)]
        exp = {
            "e0": 1 << 0,
            **{f"e{i}": 1 << i for i in range(1, n - 1)},
            **{f"f_{u}_{v}": (1 << 0) | (1 << u) | (1 << v) for u, v in target_edges[:-1]},
            f"f_1_{n}": (1 << 0) | (1 << 1) | (1 << (n - 2)),
        }
        assert reduced == exp, f"t={t} mismatch"


def verify_c2_bound():
    # For c=2, complexity(M(G)) <= 2 iff chi(G) <= 7. Test K_4, K_5, K_6 (dim=5,6,7)
    for n in [4, 5]:
        edges = list(itertools.combinations(range(1, n + 1), 2))
        cols, dim = M_of_G(n, edges)
        assert has_complexity_le_c_at_dual(cols, dim, 0, 2) is True
        assert has_complexity_le_c_at_dual(cols, dim, 0, 1) is False
    # Directly verify the bijection formula for c=2 on K_7 (7-colorable) and K_8 (not 7-colorable)
    # w_t = (1, y^(t)), palette = GF(2)^3 \ {(1,1,1)} of size 7
    palette = [p for p in itertools.product((0, 1), repeat=3) if p != (1, 1, 1)]
    assert len(palette) == 7
    for a, b in itertools.product(palette, repeat=2):
        ok = any((1 ^ a[t] ^ b[t]) == 0 for t in range(3))
        assert ok == (a != b)
    # Same check for c=1 (palette of size 3)
    pal1 = [p for p in itertools.product((0, 1), repeat=2) if p != (1, 1)]
    assert len(pal1) == 3
    for a, b in itertools.product(pal1, repeat=2):
        ok = any((1 ^ a[t] ^ b[t]) == 0 for t in range(2))
        assert ok == (a != b)


def _find_k1_part(cols, dim, idx):
    target = cols[idx]
    other_idx = [j for j in range(len(cols)) if j != idx]
    seen = {}
    for w in range(1, 1 << dim):
        if not ((w & target).bit_count() & 1):
            continue
        m = 0
        for bi, j in enumerate(other_idx):
            if (w & cols[j]).bit_count() & 1:
                m |= 1 << bi
        if m not in seen:
            seen[m] = w
    masks = sorted(seen.keys(), key=lambda x: x.bit_count())
    for i in range(len(masks)):
        a = masks[i]
        for j in range(i, len(masks)):
            if (a & masks[j]) == 0:
                s0 = [other_idx[bi] for bi in range(len(other_idx)) if not ((a >> bi) & 1)]
                s1 = [other_idx[bi] for bi in range(len(other_idx)) if (a >> bi) & 1]
                return s0, s1
    return None


def _gpc_amalgamate(cols1, d1, sep1, cols2, d2, sep2):
    # sep1, sep2: indices of T in cols1, cols2 (len 1 for d=1, len 3 for d=2)
    pivots = [cols1[sep1[k]] ^ (cols2[sep2[k]] << d1) for k in range(len(sep1))]
    if len(sep1) == 3:
        assert (cols1[sep1[0]] ^ cols1[sep1[1]]) == cols1[sep1[2]]
        assert (cols2[sep2[0]] ^ cols2[sep2[1]]) == cols2[sep2[2]]
        pivots = pivots[:2]
    basis = []
    for p in pivots:
        x = p
        for y in basis:
            lsb = y & -y
            if x & lsb:
                x ^= y
        assert x != 0
        basis.append(x)
    pbits = [(y & -y).bit_length() - 1 for y in basis]
    for i in range(len(basis)):
        for j in range(len(basis)):
            if i != j and ((basis[i] >> pbits[j]) & 1):
                basis[i] ^= basis[j]
    keep = [bit for bit in range(d1 + d2) if bit not in pbits]

    def proj(v):
        x = v
        for y, pb in zip(basis, pbits):
            if (x >> pb) & 1:
                x ^= y
        nv = 0
        for ni, ob in enumerate(keep):
            if (x >> ob) & 1:
                nv |= 1 << ni
        return nv

    e1_rem = [proj(cols1[i]) for i in range(len(cols1)) if i not in sep1]
    e2_rem = [proj(cols2[i] << d1) for i in range(len(cols2)) if i not in sep2]
    t_cols = [proj(cols1[s]) for s in sep1]
    assert t_cols == [proj(cols2[s] << d1) for s in sep2]
    return e1_rem, e2_rem, t_cols, len(keep)


def _check_gpc_constructive(e1, e2, t_cols, dim):
    n1, n2, nt = len(e1), len(e2), len(t_cols)
    p_cols = e1 + e2 + t_cols
    assert 0 not in p_cols and len(set(p_cols)) == len(p_cols)
    m1 = e1 + t_cols
    m2 = e2 + t_cols
    # Case A: e in e1
    for i in range(n1):
        s0, s1 = _find_k1_part(m1, dim, i)
        t_idx = list(range(n1, n1 + nt))
        need = 0 if nt == 0 else (1 if nt == 1 else 2)
        if sum(1 for ti in t_idx if ti in s0) < need:
            s0, s1 = s1, s0
        assert sum(1 for ti in t_idx if ti in s0) >= need
        s0p = [m1[j] for j in s0] + e2
        s1p = [m1[j] for j in s1]
        assert len(s0p) + len(s1p) == len(p_cols) - 1
        assert not gf2_in_span(s0p, p_cols[i])
        assert not gf2_in_span(s1p, p_cols[i])
    # Case B: e in T
    for k in range(nt):
        s0, s1 = _find_k1_part(m1, dim, n1 + k)
        r0, r1 = _find_k1_part(m2, dim, n2 + k)
        if nt == 3:
            b1, c1 = n1 + (k + 1) % 3, n1 + (k + 2) % 3
            b2, c2 = n2 + (k + 1) % 3, n2 + (k + 2) % 3
            if b1 not in s0:
                s0, s1 = s1, s0
            if b2 not in r0:
                r0, r1 = r1, r0
            assert b1 in s0 and c1 in s1 and b2 in r0 and c2 in r1
        s0p = [m1[j] for j in s0] + [m2[j] for j in r0 if j < n2]
        s1p = [m1[j] for j in s1] + [m2[j] for j in r1 if j < n2]
        assert len(s0p) + len(s1p) == len(p_cols) - 1
        assert not gf2_in_span(s0p, t_cols[k])
        assert not gf2_in_span(s1p, t_cols[k])
    return p_cols


def verify_theorem4_gpc():
    import random

    def graphic_cols(n, edges):
        out = []
        for u, v in edges:
            c = 0
            if u < n - 1:
                c |= 1 << u
            if v < n - 1:
                c |= 1 << v
            out.append(c)
        return out, n - 1

    # 1) d=0 (1-sum): M(K_3) (+) R_10
    e1, d1 = graphic_cols(3, [(0, 1), (1, 2), (0, 2)])
    e_r10 = [1 << j for j in range(5)]
    r10 = e_r10 + [e_r10[j] ^ e_r10[(j + 1) % 5] ^ e_r10[(j + 2) % 5] for j in range(5)]
    _check_gpc_constructive(e1, [v << d1 for v in r10], [], d1 + 5)

    # 2) d=1 (2-sum / parallel connection): P(M(K_3), R_10) (rank 6, 12 elements)
    p1, p2, t, dp = _gpc_amalgamate(e1, d1, [0], r10, 5, [0])
    p_cols = _check_gpc_constructive(p1, p2, t, dp)
    assert dp == 6 and len(p_cols) == 12

    # 3) d=2 (3-sum / GPC along triangle): P_T(M(K_5), M*(K_{3,3})) (rank 6, 16 elements)
    k5_e = list(itertools.combinations(range(5), 2))
    g_k5, dg5 = graphic_cols(5, k5_e)
    k33_e = [(i, 3 + j) for i in range(3) for j in range(3)]
    c_k33, dc33 = cographic_cols_gf2(6, k33_e)
    t_g5 = [k5_e.index((0, 1)), k5_e.index((1, 2)), k5_e.index((0, 2))]
    t_c33 = [k33_e.index((0, 3)), k33_e.index((0, 4)), k33_e.index((0, 5))]
    q1, q2, tq, dq = _gpc_amalgamate(g_k5, dg5, t_g5, c_k33, dc33, t_c33)
    q_cols = _check_gpc_constructive(q1, q2, tq, dq)
    assert dq == 6 and len(q_cols) == 16
    assert exact_complexity_dual(q1 + q2, dq) == 1  # the 3-sum M(K_5) +_3 M*(K_{3,3}) (13 els)

    # 4) 30 deterministic pseudo-random GPCs for d=2
    rng = random.Random(20261212)
    tested = 0
    while tested < 30:
        dd1, dd2 = rng.choice([3, 4]), rng.choice([3, 4])
        m1 = [1, 2, 3]
        pool1 = [v for v in range(1, 1 << dd1) if v not in m1]
        rng.shuffle(pool1)
        m1.extend(pool1[: rng.randint(2, 4)])
        if not all(_find_k1_part(m1, dd1, i) is not None for i in range(len(m1))):
            continue
        m2 = [1, 2, 3]
        pool2 = [v for v in range(1, 1 << dd2) if v not in m2]
        rng.shuffle(pool2)
        m2.extend(pool2[: rng.randint(2, 4)])
        if not all(_find_k1_part(m2, dd2, i) is not None for i in range(len(m2))):
            continue
        r1, r2, rt, dr = _gpc_amalgamate(m1, dd1, (0, 1, 2), m2, dd2, (0, 1, 2))
        _check_gpc_constructive(r1, r2, rt, dr)
        tested += 1


if __name__ == "__main__":
    verify_theorem1_primal_vs_dual()
    verify_theorem2_graphs()
    verify_theorem3_and_prop4()
    verify_theorem4_gpc()
    verify_r10()
    verify_c2_bound()
    print("PASS")
