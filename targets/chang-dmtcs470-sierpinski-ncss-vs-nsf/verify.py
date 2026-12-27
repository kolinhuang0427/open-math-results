"""Pure-integer verification script for the complete proof of the Chang-Chen
(DMTCS Vol. 11:1, 2009, pp. 55-78) Section 6 conjecture:
N_{CSS_G}(SG_{d,b}(n)) > N_{SF}(SG_{d,b}(n)) for all sufficiently large n,
and z_{SG_{d,b}} > z~_{SG_{d,b}}, for all integers d >= 2, b >= 2.

Strict whitelist: imports ['ast', 'sys'], exact integer Add/Sub/Mult only,
no augmented assignments, no floats/divisions/mods/powers/shifts/bitwise ops.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"]
    assert sorted(binops) == ["Add", "Mult", "Sub"]
    assert sorted(augops) == []
    assert sorted(unops) == ["Not"]
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


def ipow(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i = i + 1
    return res


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    # Pascal triangle using Add only (zero divisions).
    row = [1]
    r = 0
    while r < n:
        nxt = [1]
        j = 0
        while j < len(row) - 1:
            nxt.append(row[j] + row[j + 1])
            j = j + 1
        nxt.append(1)
        row = nxt
        r = r + 1
    return row[k]


def canon_seq(seq):
    remap = {}
    nxt = 1
    out = []
    for c in seq:
        r = remap.get(c)
        if r is None:
            r = nxt
            nxt = nxt + 1
            remap[c] = r
        out.append(r)
    return tuple(out)


def canon_state(verts, comps):
    return (tuple(verts), canon_seq(comps))


def relabel_edges(n_verts, edges, reverse_ids):
    if not reverse_ids:
        return edges
    top = n_verts - 1
    out = []
    for u, v in edges:
        out.append((top - u, top - v))
    return out


def ncss_nsf_by_edges(n_verts, edges, corner_verts=()):
    """Exact frontier DP for (NCSS, NSF) over edges ordered by (max(u,v), min(u,v)).
    If corner_verts is nonempty, returns dicts mapping canonical partition tuples
    on corner_verts to exact counts (every non-corner vertex must belong to the
    component of at least one corner vertex in NCSS mode).
    """
    adj_last = []
    k = 0
    while k < n_verts:
        adj_last.append(0 - 1)
        k = k + 1
    norm_edges = []
    for u, v in edges:
        if u > v:
            norm_edges.append((v, u))
        else:
            norm_edges.append((u, v))
    norm_edges.sort(key=lambda e: (e[1], e[0]))
    m = len(norm_edges)
    i = 0
    while i < m:
        u, v = norm_edges[i]
        if i > adj_last[u]:
            adj_last[u] = i
        if i > adj_last[v]:
            adj_last[v] = i
        i = i + 1
    for cv in corner_verts:
        adj_last[cv] = m

    nsf_dp = {((), ()): 1}
    ncss_dp = {((), ()): 1}
    has_corners = len(corner_verts) > 0

    i = 0
    while i < m:
        u, v = norm_edges[i]
        last_edge = (i == m - 1)
        drop_u = (adj_last[u] == i)
        drop_v = (adj_last[v] == i)

        new_nsf = {}
        for (verts, comps), cnt in nsf_dp.items():
            v_list = list(verts)
            c_list = list(comps)
            mx = 0
            for c in c_list:
                if c > mx:
                    mx = c
            if u not in v_list:
                v_list.append(u)
                mx = mx + 1
                c_list.append(mx)
            if v not in v_list:
                v_list.append(v)
                mx = mx + 1
                c_list.append(mx)
            cu = c_list[v_list.index(u)]
            cv = c_list[v_list.index(v)]
            nv = []
            nc = []
            j = 0
            while j < len(v_list):
                wk = v_list[j]
                if not ((drop_u and wk == u) or (drop_v and wk == v)):
                    nv.append(wk)
                    nc.append(c_list[j])
                j = j + 1
            st = canon_state(nv, nc)
            new_nsf[st] = new_nsf.get(st, 0) + cnt
            if cu != cv:
                nc2 = []
                j = 0
                while j < len(v_list):
                    wk = v_list[j]
                    if not ((drop_u and wk == u) or (drop_v and wk == v)):
                        ck = c_list[j]
                        if ck == cv:
                            ck = cu
                        nc2.append(ck)
                    j = j + 1
                st2 = canon_state(nv, nc2)
                new_nsf[st2] = new_nsf.get(st2, 0) + cnt
        nsf_dp = new_nsf

        new_ncss = {}
        for (verts, comps), cnt in ncss_dp.items():
            v_list = list(verts)
            c_list = list(comps)
            mx = 0
            for c in c_list:
                if c > mx:
                    mx = c
            if u not in v_list:
                v_list.append(u)
                mx = mx + 1
                c_list.append(mx)
            if v not in v_list:
                v_list.append(v)
                mx = mx + 1
                c_list.append(mx)
            cu = c_list[v_list.index(u)]
            cv = c_list[v_list.index(v)]

            # Branch 0: exclude edge (u, v)
            ok0 = True
            if (not last_edge) or has_corners:
                if drop_u:
                    found_u = False
                    j = 0
                    while j < len(v_list):
                        wk = v_list[j]
                        if not ((drop_u and wk == u) or (drop_v and wk == v)):
                            if c_list[j] == cu:
                                found_u = True
                        j = j + 1
                    if not found_u:
                        ok0 = False
                if ok0 and drop_v:
                    found_v = False
                    j = 0
                    while j < len(v_list):
                        wk = v_list[j]
                        if not ((drop_u and wk == u) or (drop_v and wk == v)):
                            if c_list[j] == cv:
                                found_v = True
                        j = j + 1
                    if not found_v:
                        ok0 = False
            else:
                if len(set(c_list)) != 1:
                    ok0 = False
            if ok0:
                if last_edge and (not has_corners):
                    st = ((), ())
                else:
                    nv = []
                    nc = []
                    j = 0
                    while j < len(v_list):
                        wk = v_list[j]
                        if not ((drop_u and wk == u) or (drop_v and wk == v)):
                            nv.append(wk)
                            nc.append(c_list[j])
                        j = j + 1
                    st = canon_state(nv, nc)
                new_ncss[st] = new_ncss.get(st, 0) + cnt

            # Branch 1: include edge (u, v)
            mc = []
            j = 0
            while j < len(c_list):
                ck = c_list[j]
                if ck == cv:
                    mc.append(cu)
                else:
                    mc.append(ck)
                j = j + 1
            ok1 = True
            if (not last_edge) or has_corners:
                if drop_u or drop_v:
                    found_m = False
                    j = 0
                    while j < len(v_list):
                        wk = v_list[j]
                        if not ((drop_u and wk == u) or (drop_v and wk == v)):
                            if mc[j] == cu:
                                found_m = True
                        j = j + 1
                    if not found_m:
                        ok1 = False
            else:
                if len(set(mc)) != 1:
                    ok1 = False
            if ok1:
                if last_edge and (not has_corners):
                    st2 = ((), ())
                else:
                    nv2 = []
                    nc2 = []
                    j = 0
                    while j < len(v_list):
                        wk = v_list[j]
                        if not ((drop_u and wk == u) or (drop_v and wk == v)):
                            nv2.append(wk)
                            nc2.append(mc[j])
                        j = j + 1
                    st2 = canon_state(nv2, nc2)
                new_ncss[st2] = new_ncss.get(st2, 0) + cnt
        ncss_dp = new_ncss
        i = i + 1

    if not has_corners:
        return ncss_dp.get(((), ()), 0), nsf_dp.get(((), ()), 0)

    def proj(dp):
        out = {}
        for (verts, comps), cnt in dp.items():
            mp = {}
            j = 0
            while j < len(verts):
                mp[verts[j]] = comps[j]
                j = j + 1
            vals = []
            for cv in corner_verts:
                vals.append(mp[cv])
            cp = canon_seq(vals)
            out[cp] = out.get(cp, 0) + cnt
        return out

    return proj(ncss_dp), proj(nsf_dp)


def brute_counts(n_verts, edges, corner_verts=()):
    """Recursive exact enumeration over all 2^|E| spanning subgraphs."""
    m = len(edges)
    chosen = [0] * m
    ncss = 0
    nsf = 0
    nst = 0
    has_corners = len(corner_verts) > 0
    c_parts_ncss = {}
    c_parts_nsf = {}

    def rec(idx):
        nonlocal ncss, nsf, nst
        if idx == m:
            parent = list(range(n_verts))

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            acyc = True
            comps = n_verts
            j = 0
            while j < m:
                if chosen[j] == 1:
                    u, v = edges[j]
                    ru = find(u)
                    rv = find(v)
                    if ru == rv:
                        acyc = False
                    else:
                        parent[ru] = rv
                        comps = comps - 1
                j = j + 1
            if acyc:
                nsf = nsf + 1
            if comps == 1:
                ncss = ncss + 1
                if acyc:
                    nst = nst + 1
            if has_corners:
                reps = [find(j) for j in range(n_verts)]
                c_reps = [reps[cv] for cv in corner_verts]
                cp = canon_seq(c_reps)
                if acyc:
                    c_parts_nsf[cp] = c_parts_nsf.get(cp, 0) + 1
                c_set = set(c_reps)
                all_attached = True
                for r in reps:
                    if r not in c_set:
                        all_attached = False
                if all_attached:
                    c_parts_ncss[cp] = c_parts_ncss.get(cp, 0) + 1
            return
        chosen[idx] = 0
        rec(idx + 1)
        chosen[idx] = 1
        rec(idx + 1)

    rec(0)
    if has_corners:
        return ncss, nsf, nst, c_parts_ncss, c_parts_nsf
    return ncss, nsf, nst


def make_clique(k):
    edges = []
    i = 0
    while i < k:
        j = i + 1
        while j < k:
            edges.append((i, j))
            j = j + 1
        i = i + 1
    return k, edges


def make_tri(b):
    vmap = {}

    def vid(r, c):
        key = (r, c)
        if key not in vmap:
            vmap[key] = len(vmap)
        return vmap[key]

    edges = []
    r = 0
    while r < b:
        c = 0
        while c <= r:
            a = vid(r, c)
            bl = vid(r + 1, c)
            br = vid(r + 1, c + 1)
            edges.append((a, bl))
            edges.append((a, br))
            edges.append((bl, br))
            c = c + 1
        r = r + 1
    return len(vmap), edges, (vid(0, 0), vid(b, 0), vid(b, b))


def make_rect(h, w):
    vmap = {}

    def vid(r, c):
        key = (r, c)
        if key not in vmap:
            vmap[key] = len(vmap)
        return vmap[key]

    edges = []
    r = 0
    while r < h:
        c = 0
        while c < w:
            a = vid(r, c)
            bl = vid(r + 1, c)
            br = vid(r + 1, c + 1)
            edges.append((a, bl))
            edges.append((a, br))
            edges.append((bl, br))
            c = c + 1
        r = r + 1
    return len(vmap), edges


def part_edges(p):
    if p == (1, 1, 1):
        return ((0, 1), (0, 2))
    if p == (1, 1, 2):
        return ((0, 1),)
    if p == (1, 2, 1):
        return ((0, 2),)
    if p == (1, 2, 2):
        return ((1, 2),)
    return ()


def combine_stage(dp_ncss, dp_nsf, b, reverse_ids):
    """Build SG_{2,b}(n+1) corner-partition counts from SG_{2,b}(n)."""
    vmap = {}

    def vid(r, c):
        key = (r, c)
        if key not in vmap:
            vmap[key] = len(vmap)
        return vmap[key]

    blocks_raw = []
    r = 0
    while r < b:
        c = 0
        while c <= r:
            blocks_raw.append((vid(r, c), vid(r + 1, c), vid(r + 1, c + 1)))
            c = c + 1
        r = r + 1
    corners_raw = (vid(0, 0), vid(b, 0), vid(b, b))
    n_verts = len(vmap)
    top = n_verts - 1

    def map_v(x):
        if reverse_ids:
            return top - x
        return x

    blocks = []
    for u, v, w in blocks_raw:
        blocks.append((map_v(u), map_v(v), map_v(w)))
    corners = (map_v(corners_raw[0]), map_v(corners_raw[1]), map_v(corners_raw[2]))
    blocks.sort(key=lambda t: (max(t[0], t[1], t[2]), t[0] + t[1] + t[2]))
    m = len(blocks)
    last = {}
    i = 0
    while i < m:
        for x in blocks[i]:
            last[x] = i
        i = i + 1
    for cv in corners:
        last[cv] = m

    def run_mode(dp_block, is_ncss):
        dp = {((), ()): 1}
        i = 0
        while i < m:
            u, v, w = blocks[i]
            drops = set()
            for x in (u, v, w):
                if last[x] == i:
                    drops.add(x)
            ndp = {}
            for (verts, comps), cnt in dp.items():
                v_list = list(verts)
                c_list = list(comps)
                mx = 0
                for c in c_list:
                    if c > mx:
                        mx = c
                for x in (u, v, w):
                    if x not in v_list:
                        v_list.append(x)
                        mx = mx + 1
                        c_list.append(mx)
                idxs = (v_list.index(u), v_list.index(v), v_list.index(w))
                for p, bcnt in dp_block.items():
                    ok = True
                    nc = list(c_list)
                    for i1, i2 in part_edges(p):
                        c1 = nc[idxs[i1]]
                        c2 = nc[idxs[i2]]
                        if c1 == c2:
                            if not is_ncss:
                                ok = False
                        else:
                            j = 0
                            while j < len(nc):
                                if nc[j] == c2:
                                    nc[j] = c1
                                j = j + 1
                    if not ok:
                        continue
                    if is_ncss and len(drops) > 0:
                        surv = set()
                        j = 0
                        while j < len(v_list):
                            if v_list[j] not in drops:
                                surv.add(nc[j])
                            j = j + 1
                        j = 0
                        while j < len(v_list):
                            if v_list[j] in drops:
                                if nc[j] not in surv:
                                    ok = False
                            j = j + 1
                    if not ok:
                        continue
                    nv_f = []
                    nc_f = []
                    j = 0
                    while j < len(v_list):
                        wk = v_list[j]
                        if wk not in drops:
                            nv_f.append(wk)
                            nc_f.append(nc[j])
                        j = j + 1
                    st = canon_state(nv_f, nc_f)
                    ndp[st] = ndp.get(st, 0) + cnt * bcnt
            dp = ndp
            i = i + 1
        out = {}
        for (verts, comps), cnt in dp.items():
            mp = {}
            j = 0
            while j < len(verts):
                mp[verts[j]] = comps[j]
                j = j + 1
            vals = [mp[cv] for cv in corners]
            cp = canon_seq(vals)
            out[cp] = out.get(cp, 0) + cnt
        return out

    return run_mode(dp_ncss, True), run_mode(dp_nsf, False)


def sg22_lemma31_step(f, g, h):
    nf = f * f * f + 6 * f * f * g
    ng = f * f * g + f * f * h + 7 * f * g * g
    nh = 3 * f * g * g + 12 * f * g * h + 14 * g * g * g
    return nf, ng, nh


def make_sg32_1():
    verts = []
    a = 0
    while a <= 2:
        b = 0
        while b <= 2:
            c = 0
            while c <= 2:
                d = 0
                while d <= 2:
                    if a + b + c + d == 2:
                        verts.append((a, b, c, d))
                    d = d + 1
                c = c + 1
            b = b + 1
        a = a + 1
    assert len(verts) == 10
    # Order outer corners first, then midpoints, for compact DP frontier.
    ordered = []
    for v in verts:
        if max(v) == 2:
            ordered.append(v)
    midpoints = []
    for v in verts:
        if max(v) == 1:
            ordered.append(v)
            midpoints.append(v)
    assert len(midpoints) == 6
    vidx = {}
    i = 0
    while i < len(ordered):
        vidx[ordered[i]] = i
        i = i + 1
    k4s = []
    edges = []
    seen_edges = set()
    i = 0
    while i < 4:
        e = [0, 0, 0, 0]
        e[i] = 1
        clq = []
        j = 0
        while j < 4:
            v = list(e)
            v[j] = v[j] + 1
            clq.append(tuple(v))
            j = j + 1
        k4s.append(clq)
        p = 0
        while p < 4:
            q = p + 1
            while q < 4:
                u = vidx[clq[p]]
                w = vidx[clq[q]]
                ed = (u, w) if u < w else (w, u)
                assert ed not in seen_edges
                seen_edges.add(ed)
                edges.append(ed)
                q = q + 1
            p = p + 1
        i = i + 1
    assert len(edges) == 24
    # Each midpoint lies in exactly 2 of the 4 K_4s; each K_4 contains 3 midpoints.
    for mp in midpoints:
        cnt = 0
        for clq in k4s:
            if mp in clq:
                cnt = cnt + 1
        assert cnt == 2
    for clq in k4s:
        cnt = 0
        for v in clq:
            if v in midpoints:
                cnt = cnt + 1
        assert cnt == 3
    return 10, edges


def main():
    audit = ast_self_audit(__file__)
    print(
        "AST_SELF_AUDIT=PASS imports={} binops={} augops={} unops={} fconsts={} open_calls={} nodes={}".format(
            *audit
        )
    )

    # 1. Brute-force cross-checks for frontier DP (and corner-partition mode).
    for name, nv, ed, exp_nc, exp_ns, exp_st in (
        ("K_3", 3, make_clique(3)[1], 4, 7, 3),
        ("K_4", 4, make_clique(4)[1], 38, 38, 16),
        ("K_5", 5, make_clique(5)[1], 728, 291, 125),
        ("T_2", make_tri(2)[0], make_tri(2)[1], 160, 279, 54),
        ("R_2x2", make_rect(2, 2)[0], make_rect(2, 2)[1], 640, 1953, 162),
    ):
        b_nc, b_ns, b_st = brute_counts(nv, ed)
        assert (b_nc, b_ns, b_st) == (exp_nc, exp_ns, exp_st)
        d0 = ncss_nsf_by_edges(nv, ed)
        d1 = ncss_nsf_by_edges(nv, relabel_edges(nv, ed, True))
        assert d0 == (exp_nc, exp_ns)
        assert d1 == (exp_nc, exp_ns)

    # Corner-partition brute-force cross-check on K_3 and T_2 = SG_{2,2}(1).
    _, _, _, bc0, bf0 = brute_counts(3, make_clique(3)[1], (0, 1, 2))
    c0, f0 = ncss_nsf_by_edges(3, make_clique(3)[1], (0, 1, 2))
    assert c0 == bc0 and f0 == bf0
    assert c0[(1, 1, 1)] == 4 and c0[(1, 1, 2)] == 1 and c0[(1, 2, 3)] == 1

    t2_nv, t2_ed, t2_cn = make_tri(2)
    _, _, _, bc1, bf1 = brute_counts(t2_nv, t2_ed, t2_cn)
    c1, f1 = combine_stage(c0, f0, 2, False)
    c1_rev, f1_rev = combine_stage(c0, f0, 2, True)
    assert c1 == bc1 and f1 == bf1
    assert c1_rev == bc1 and f1_rev == bf1
    assert c1[(1, 1, 1)] == 160 and c1[(1, 1, 2)] == 60 and c1[(1, 2, 3)] == 74
    assert sum(f1.values()) == 279

    # 2. Cliques K_5..K_9 and m=9 induction base 2^28 > 10^8.
    cliq_expected = (
        (5, 728, 291),
        (6, 26704, 2932),
        (7, 1866256, 36961),
        (8, 251548592, 561948),
        (9, 66296291072, 10026505),
    )
    for k, exp_nc, exp_ns in cliq_expected:
        nv, ed = make_clique(k)
        nc, ns = ncss_nsf_by_edges(nv, ed)
        assert (nc, ns) == (exp_nc, exp_ns)
        assert nc > ns
    cliq_lhs = ipow(2, 28)
    cliq_rhs = ipow(10, 8)
    assert cliq_lhs == 268435456 and cliq_rhs == 100000000 and cliq_lhs > cliq_rhs

    # 3. SG_{3,2}(1) geometry + exact counts vs Chang-Chen (2009) Tab. 7 (f_3(1)=8,554,560).
    s32_nv, s32_ed = make_sg32_1()
    s32_nc, s32_ns = ncss_nsf_by_edges(s32_nv, s32_ed)
    assert s32_nc == 8554560 and s32_ns == 701866 and s32_nc > s32_ns
    b38_4 = ipow(38, 4)
    b16_4 = ipow(16, 4)
    assert b38_4 == 2085136 and b16_4 == 65536 and b38_4 - b16_4 == 2019600

    # 4. SG_{2,2}(2) and SG_{2,2}(3): combine_stage (both orders) + Lemma 3.1.
    f_l, g_l, h_l = 4, 1, 1
    f_l, g_l, h_l = sg22_lemma31_step(f_l, g_l, h_l)
    assert (f_l, g_l, h_l) == (160, 60, 74)
    c2, f2 = combine_stage(c1, f1, 2, False)
    c2_r, f2_r = combine_stage(c1, f1, 2, True)
    assert c2 == c2_r and f2 == f2_r
    f_l, g_l, h_l = sg22_lemma31_step(f_l, g_l, h_l)
    assert c2[(1, 1, 1)] == f_l and c2[(1, 1, 2)] == g_l and c2[(1, 2, 3)] == h_l
    assert f_l == 13312000 and sum(f2.values()) == 20592775
    assert f_l < sum(f2.values())

    c3, f3 = combine_stage(c2, f2, 2, False)
    c3_r, f3_r = combine_stage(c2, f2, 2, True)
    assert c3 == c3_r and f3 == f3_r
    f_l, g_l, h_l = sg22_lemma31_step(f_l, g_l, h_l)
    assert c3[(1, 1, 1)] == f_l and c3[(1, 1, 2)] == g_l and c3[(1, 2, 3)] == h_l
    sg22_3_nc = f_l
    sg22_3_ns = sum(f3.values())
    assert sg22_3_nc == 10293452839321600000000
    assert sg22_3_ns == 8696126758781951722199
    assert sg22_3_nc > sg22_3_ns

    # 5. SG_{2,3}(1) and SG_{2,3}(2) vs Chang-Chen (2009) Tab. 3 (p. 67).
    t3_nv, t3_ed, t3_cn = make_tri(3)
    c1_3, f1_3 = combine_stage(c0, f0, 3, False)
    c1_3r, f1_3r = combine_stage(c0, f0, 3, True)
    c1_3d, f1_3d = ncss_nsf_by_edges(t3_nv, t3_ed, t3_cn)
    assert c1_3 == c1_3r and c1_3 == c1_3d
    assert f1_3 == f1_3r and f1_3 == f1_3d
    assert c1_3[(1, 1, 1)] == 56192 and c1_3[(1, 1, 2)] == 24624 and c1_3[(1, 2, 3)] == 33792
    assert sum(f1_3.values()) == 61905

    c2_3, f2_3 = combine_stage(c1_3, f1_3, 3, False)
    c2_3r, f2_3r = combine_stage(c1_3, f1_3, 3, True)
    assert c2_3 == c2_3r and f2_3 == f2_3r
    sg23_2_nc = c2_3[(1, 1, 1)]
    sg23_2_ns = sum(f2_3.values())
    assert sg23_2_nc == 1292237078102059106775347494912
    assert c2_3[(1, 1, 2)] == 1015755670321368497188308516864
    assert c2_3[(1, 2, 3)] == 2465934182960517405173530755072
    assert sg23_2_ns == 53145523900850102434114604001
    assert sg23_2_nc > sg23_2_ns

    # 6. All 8 tiling blocks for d=2, b >= 4 (forward and reversed vertex orderings).
    # Also cross-check T_4 against Chang-Chen (2009) Tab. 5 (p. 69).
    t4_nv, t4_ed, t4_cn = make_tri(4)
    c1_4, _ = ncss_nsf_by_edges(t4_nv, t4_ed, t4_cn)
    assert c1_4[(1, 1, 1)] == 164119040
    assert c1_4[(1, 1, 2)] == 77622016
    assert c1_4[(1, 2, 3)] == 112848672

    tiles_spec = (
        ("T_4", make_tri(4)[0], make_tri(4)[1], 164119040, 75908209),
        ("T_5", make_tri(5)[0], make_tri(5)[1], 3889289435136, 512834863927),
        ("T_6", make_tri(6)[0], make_tri(6)[1], 738419974844317696, 19060545673879527),
        ("T_7", make_tri(7)[0], make_tri(7)[1], 1115265351676366049902592, 3893993111047020825569),
        ("R_4x4", make_rect(4, 4)[0], make_rect(4, 4)[1], 6770271453184, 4503651099969),
        ("R_4x5", make_rect(4, 5)[0], make_rect(4, 5)[1], 17586399261753344, 5438248045817825),
        ("R_4x6", make_rect(4, 6)[0], make_rect(4, 6)[1], 45615236667383218176, 6565553157610476673),
        ("R_4x7", make_rect(4, 7)[0], make_rect(4, 7)[1], 118285914475521485307904, 7926295950141720767777),
    )
    allowed_tiles = set()
    for name, nv, ed, exp_nc, exp_ns in tiles_spec:
        allowed_tiles.add(name)
        nc0, ns0 = ncss_nsf_by_edges(nv, ed)
        nc1, ns1 = ncss_nsf_by_edges(nv, relabel_edges(nv, ed, True))
        assert (nc0, ns0) == (exp_nc, exp_ns)
        assert (nc1, ns1) == (exp_nc, exp_ns)
        assert nc0 > ns0

    # 7. Exact tiling partition check for SG_{2,b}(1), b = 4q + r, q = 1..6, r = 0..3.
    q = 1
    while q <= 6:
        r = 0
        while r <= 3:
            b = q + q + q + q + r
            all_tris = set()
            rr = 0
            while rr < b:
                cc = 0
                while cc <= rr:
                    all_tris.add((rr, cc))
                    cc = cc + 1
                rr = rr + 1
            seen = set()
            top = set()
            rr = 0
            while rr < 4 + r:
                cc = 0
                while cc <= rr:
                    top.add((rr, cc))
                    cc = cc + 1
                rr = rr + 1
            top_name = "T_{}".format(4 + r)
            assert top_name in allowed_tiles
            seen.update(top)
            i = 1
            while i < q:
                r0 = 4 * i + r
                j = 0
                while j < i - 1:
                    rect = set()
                    rr = r0
                    while rr < r0 + 4:
                        cc = 4 * j
                        while cc < 4 * j + 4:
                            rect.add((rr, cc))
                            cc = cc + 1
                        rr = rr + 1
                    assert "R_4x4" in allowed_tiles
                    assert seen.isdisjoint(rect)
                    seen.update(rect)
                    j = j + 1
                rect_r = set()
                rr = r0
                while rr < r0 + 4:
                    cc = 4 * (i - 1)
                    while cc < 4 * i + r:
                        rect_r.add((rr, cc))
                        cc = cc + 1
                    rr = rr + 1
                rr_name = "R_4x{}".format(4 + r)
                assert rr_name in allowed_tiles
                assert seen.isdisjoint(rect_r)
                seen.update(rect_r)
                tri_r = set()
                dr = 0
                while dr < 4:
                    dc = 0
                    while dc <= dr:
                        tri_r.add((r0 + dr, 4 * i + r + dc))
                        dc = dc + 1
                    dr = dr + 1
                assert "T_4" in allowed_tiles
                assert seen.isdisjoint(tri_r)
                seen.update(tri_r)
                i = i + 1
            assert seen == all_tris
            r = r + 1
        q = q + 1

    # 8. Vertex recurrence V_{n+1} = M*V_n - c check vs Chang-Chen (2009) eqs. (4), (45), (55).
    for d, b, vn_list in (
        (2, 2, (3, 6, 15, 42)),
        (2, 3, (3, 10, 52, 304)),
        (2, 4, (3, 15, 135, 1335)),
        (3, 2, (4, 10, 34, 130)),
        (4, 2, (5, 15, 65, 315)),
    ):
        M = binom(b + d - 1, d)
        c = M * (d + 1) - binom(b + d, d)
        assert c > 0
        v = d + 1
        assert v == vn_list[0]
        idx = 1
        while idx < len(vn_list):
            v = M * v - c
            assert v == vn_list[idx]
            idx = idx + 1

    print(
        "CLEAN_CHG470_SG_NCSS_NSF_OK brute=5 cliques=5..9 cliq_m9={}>{} sg32_1={}>{} sg22_3={}>{} sg23_2={}>{} tiles=8 tiling_b=4..27".format(
            cliq_lhs, cliq_rhs, s32_nc, s32_ns, sg22_3_nc, sg22_3_ns, sg23_2_nc, sg23_2_ns
        )
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
