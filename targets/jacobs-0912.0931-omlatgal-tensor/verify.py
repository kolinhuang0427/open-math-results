"""Zero-float exact verifier for Jacobs (arXiv:0912.0931 / LMCS 6(2:1)2010):
Non-existence of Shmuely bimorphism tensors and closed monoidal structures
on OMLatGal (and OMLatGal_c, OMLatGal_fin).

Run: .venv/bin/python -B -W error -u targets/jacobs-0912.0931-omlatgal-tensor/verify.py
"""

import ast
import os


def make_bool_power(n):
    size = 1 << n
    top = size - 1
    perp = tuple(top ^ x for x in range(size))
    le = tuple(tuple((x & y) == x for y in range(size)) for x in range(size))
    join = tuple(tuple(x | y for y in range(size)) for x in range(size))
    meet = tuple(tuple(x & y for y in range(size)) for x in range(size))
    return {"name": "2^" + str(n), "size": size, "bot": 0, "top": top,
            "perp": perp, "le": le, "join": join, "meet": meet}


def make_mo(k):
    size = 2 * k + 2
    top = size - 1
    perp_list = [0] * size
    perp_list[0] = top
    perp_list[top] = 0
    for i in range(k):
        perp_list[2 * i + 1] = 2 * i + 2
        perp_list[2 * i + 2] = 2 * i + 1
    perp = tuple(perp_list)
    le = []
    join = []
    meet = []
    for x in range(size):
        le_row = []
        j_row = []
        m_row = []
        for y in range(size):
            le_row.append(x == 0 or y == top or x == y)
            if x == 0:
                j_row.append(y)
            elif y == 0:
                j_row.append(x)
            elif x == y:
                j_row.append(x)
            else:
                j_row.append(top)
            if x == top:
                m_row.append(y)
            elif y == top:
                m_row.append(x)
            elif x == y:
                m_row.append(x)
            else:
                m_row.append(0)
        le.append(tuple(le_row))
        join.append(tuple(j_row))
        meet.append(tuple(m_row))
    return {"name": "MO_" + str(k), "size": size, "bot": 0, "top": top,
            "perp": perp, "le": tuple(le), "join": tuple(join), "meet": tuple(meet)}


def check_oml(L):
    n = L["size"]
    bot = L["bot"]
    top = L["top"]
    perp = L["perp"]
    le = L["le"]
    join = L["join"]
    meet = L["meet"]
    for x in range(n):
        assert le[x][x]
        assert le[bot][x] and le[x][top]
        assert perp[perp[x]] == x
        assert meet[x][perp[x]] == bot
        assert join[x][perp[x]] == top
        for y in range(n):
            if le[x][y] and le[y][x]:
                assert x == y
            assert le[x][y] == le[perp[y]][perp[x]]
            assert le[x][y] == (meet[x][y] == x)
            assert le[x][y] == (join[x][y] == y)
            # Orthomodular law: x <= y => y = x v (x^perp ^ y)
            if le[x][y]:
                assert join[x][meet[perp[x]][y]] == y
            # Verify lub and glb
            jxy = join[x][y]
            mxy = meet[x][y]
            assert le[x][jxy] and le[y][jxy]
            assert le[mxy][x] and le[mxy][y]
            for z in range(n):
                if le[x][y] and le[y][z]:
                    assert le[x][z]
                if le[x][z] and le[y][z]:
                    assert le[jxy][z]
                if le[z][x] and le[z][y]:
                    assert le[z][mxy]


def verify_unique_oml_size_6():
    # Elements 0 (bot), 5 (top), and 1,2,3,4 with fixed-point-free involution perp:
    # WLOG perp = (5, 2, 1, 4, 3, 0). Check all partial orders on {1,2,3,4}
    # respecting x <= y <=> perp(y) <= perp(x), x ^ perp(x) = 0, x v perp(x) = 5,
    # and orthomodularity.
    perp = (5, 2, 1, 4, 3, 0)
    # Candidate strict comparability pairs (u, v) in {1,2,3,4}^2 with u != v
    # Any such pair forces (perp[v], perp[u]).
    # If u < v and v = perp[u], then v = perp[u] and u <= v gives u = u ^ v = 0, impossible.
    # For the remaining pairs, check directly by enumerating all subsets of directed orbits.
    orbits = []
    seen = set()
    for u in (1, 2, 3, 4):
        for v in (1, 2, 3, 4):
            if u == v or (u, v) in seen:
                continue
            pv, pu = perp[v], perp[u]
            orb = ((u, v),) if (pv, pu) == (u, v) else ((u, v), (pv, pu))
            for pair in orb:
                seen.add(pair)
            orbits.append(orb)
    valid_count = 0
    for mask in range(1 << len(orbits)):
        le = [[x == 0 or y == 5 or x == y for y in range(6)] for x in range(6)]
        for i, orb in enumerate(orbits):
            if (mask >> i) & 1:
                for u, v in orb:
                    le[u][v] = True
        # Antisymmetry and transitivity
        ok = True
        for x in range(6):
            for y in range(6):
                if x != y and le[x][y] and le[y][x]:
                    ok = False
                    break
                if le[x][y] != le[perp[y]][perp[x]]:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        for x in range(6):
            for y in range(6):
                if le[x][y]:
                    for z in range(6):
                        if le[y][z] and not le[x][z]:
                            ok = False
                            break
                    if not ok:
                        break
            if not ok:
                break
        if not ok:
            continue
        # Lattice meets/joins exist, x ^ perp(x) = 0, x v perp(x) = 5, orthomodular
        meet = [[0] * 6 for _ in range(6)]
        join = [[0] * 6 for _ in range(6)]
        for x in range(6):
            for y in range(6):
                lbs = [z for z in range(6) if le[z][x] and le[z][y]]
                max_lbs = [z for z in lbs if all(le[w][z] for w in lbs)]
                ubs = [z for z in range(6) if le[x][z] and le[y][z]]
                min_ubs = [z for z in ubs if all(le[z][w] for w in ubs)]
                if len(max_lbs) != 1 or len(min_ubs) != 1:
                    ok = False
                    break
                meet[x][y] = max_lbs[0]
                join[x][y] = min_ubs[0]
            if not ok:
                break
        if not ok:
            continue
        for x in range(6):
            if meet[x][perp[x]] != 0 or join[x][perp[x]] != 5:
                ok = False
                break
            for y in range(6):
                if le[x][y] and join[x][meet[perp[x]][y]] != y:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            # Must be the antichain on {1,2,3,4}, i.e. mask == 0
            assert mask == 0
            valid_count += 1
    assert valid_count == 1
    # Also confirm there is NO OML of size 3 (every OML with |L| > 2 has |L| >= 4):
    # if a not in {0, 1}, then a^perp not in {0, 1, a} since a = a^perp => a = a ^ a^perp = 0.
    return valid_count


def enum_join_maps(X, Y):
    nx, jy = X["size"], Y["join"]
    jx = X["join"]
    ny = Y["size"]
    res = []
    f = [0] * nx

    def ok(idx):
        for i in range(idx):
            ji = jx[i][idx]
            if ji <= idx and jy[f[i]][f[idx]] != f[ji]:
                return False
        return True

    def bt(idx):
        if idx == nx:
            for i in range(nx):
                for j in range(nx):
                    if jy[f[i]][f[j]] != f[jx[i][j]]:
                        return
            res.append(tuple(f))
            return
        for v in range(ny):
            f[idx] = v
            if ok(idx):
                bt(idx + 1)

    bt(1)
    return res


def enum_galois_connections(X, Y):
    # Directly enumerate antitone f_* : X^op -> Y (so antitone X -> Y, sending
    # joins in X to meets in Y) that have a left adjoint f^* : Y -> X^op
    # (so x <= f^*(y) <=> y <= f_*(x) for all x in X, y in Y).
    nx, ny = X["size"], Y["size"]
    lex, ley = X["le"], Y["le"]
    jx, my = X["join"], Y["meet"]
    res = []
    fs = [Y["top"]] * nx

    def ok(idx):
        for i in range(idx):
            ji = jx[i][idx]
            if ji <= idx and my[fs[i]][fs[idx]] != fs[ji]:
                return False
        return True

    def bt(idx):
        if idx == nx:
            # Verify full antitone join->meet property and construct explicit f^*
            for i in range(nx):
                for j in range(nx):
                    if my[fs[i]][fs[j]] != fs[jx[i][j]]:
                        return
            fstar = []
            for y in range(ny):
                cands = [x for x in range(nx) if ley[y][fs[x]]]
                # Need unique maximum in X
                maxs = [x for x in cands if all(lex[w][x] for w in cands)]
                assert len(maxs) == 1
                fstar.append(maxs[0])
            fstar = tuple(fstar)
            ftuple = tuple(fs)
            # Directly verify Jacobs's Galois connection axiom: x <= f^*(y) <=> y <= f_*(x)
            for x in range(nx):
                for y in range(ny):
                    assert lex[x][fstar[y]] == ley[y][ftuple[x]]
            # Verify f^* is antitone Y -> X (i.e. monotone Y -> X^op)
            for y1 in range(ny):
                for y2 in range(ny):
                    if ley[y1][y2]:
                        assert lex[fstar[y2]][fstar[y1]]
            res.append((ftuple, fstar))
            return
        for v in range(ny):
            fs[idx] = v
            if ok(idx):
                bt(idx + 1)

    bt(1)
    return res


def enum_bimorphisms_to_2(X, Y):
    # Join-preserving bimorphisms b : X x Y -> {0, 1}
    nx, ny = X["size"], Y["size"]
    jx, jy = X["join"], Y["join"]
    # For fixed x, y -> b(x, y) is a join-preserving map Y -> 2,
    # determined by u(x) = max { y : b(x, y) = 0 }.
    # And x -> b(x, y) preserves joins iff u(x1 v x2) = u(x1) ^ u(x2) and u(0) = top_Y.
    my = Y["meet"]
    res = []
    u = [Y["top"]] * nx

    def ok(idx):
        for i in range(idx):
            ji = jx[i][idx]
            if ji <= idx and my[u[i]][u[idx]] != u[ji]:
                return False
        return True

    def bt(idx):
        if idx == nx:
            for i in range(nx):
                for j in range(nx):
                    if my[u[i]][u[j]] != u[jx[i][j]]:
                        return
            # Build explicit table b[x][y] and verify bimorphism axioms
            b = tuple(tuple(0 if Y["le"][y][u[x]] else 1 for y in range(ny)) for x in range(nx))
            for y in range(ny):
                assert b[0][y] == 0
                for x1 in range(nx):
                    for x2 in range(nx):
                        assert b[jx[x1][x2]][y] == (b[x1][y] | b[x2][y])
            for x in range(nx):
                assert b[x][0] == 0
                for y1 in range(ny):
                    for y2 in range(ny):
                        assert b[x][jy[y1][y2]] == (b[x][y1] | b[x][y2])
            res.append(b)
            return
        for v in range(ny):
            u[idx] = v
            if ok(idx):
                bt(idx + 1)

    bt(1)
    return res


def comp_gal(g, f, Y):
    # (g o f)_*(x) = g_*(f_*(x)^perp), (g o f)^*(z) = f^*(g^*(z)^perp)
    py = Y["perp"]
    gs, gstar = g
    fs, fstar = f
    cs = tuple(gs[py[fs[x]]] for x in range(len(fs)))
    cstar = tuple(fstar[py[gstar[z]]] for z in range(len(gstar)))
    return (cs, cstar)


def point_map(a, X):
    # Lemma PointLem: a_bar : 2 -> X
    px = X["perp"]
    lex = X["le"]
    fs = (X["top"], px[a])
    fstar = tuple(1 if lex[x][px[a]] else 0 for x in range(X["size"]))
    return (fs, fstar)


def dag_gal(f):
    return (f[1], f[0])


def tilde(f, Y):
    py = Y["perp"]
    return tuple(py[v] for v in f[0])


def verify_mo2_hom_poset(MO2, B1):
    gals = enum_galois_connections(MO2, MO2)
    jmaps = enum_join_maps(MO2, MO2)
    bims = enum_bimorphisms_to_2(MO2, MO2)
    assert len(gals) == 234
    assert len(jmaps) == 234
    assert len(bims) == 234

    # Verify exact bijection and order isomorphism across all three representations
    gal_by_tilde = {tilde(f, MO2): f for f in gals}
    assert set(gal_by_tilde.keys()) == set(jmaps)

    p2 = MO2["perp"]
    le2 = MO2["le"]
    j2 = MO2["join"]

    def psi(f):
        tf = tilde(f, MO2)
        return tuple(tuple(0 if le2[tf[x]][p2[y]] else 1 for y in range(6)) for x in range(6))

    psi_map = {f: psi(f) for f in gals}
    assert set(psi_map.values()) == set(bims)

    # Order checks: pointwise on tilde == reverse on f_* == reverse on f^* == pointwise on psi
    gal_set = set(gals)
    for f in gals:
        df = dag_gal(f)
        assert df in gal_set
        assert dag_gal(df) == f
        tf = tilde(f, MO2)
        pf = psi_map[f]
        for g in gals:
            tg = tilde(g, MO2)
            pg = psi_map[g]
            c_t = all(le2[tf[x]][tg[x]] for x in range(6))
            c_s = all(le2[g[0][x]][f[0][x]] for x in range(6))
            c_star = all(le2[g[1][y]][f[1][y]] for y in range(6))
            c_p = all(pf[x][y] <= pg[x][y] for x in range(6) for y in range(6))
            assert c_t == c_s == c_star == c_p

    # Verify dagger is an order automorphism (covariant)
    for f in gals:
        tf = tilde(f, MO2)
        tdf = tilde(dag_gal(f), MO2)
        for g in gals:
            tg = tilde(g, MO2)
            tdg = tilde(dag_gal(g), MO2)
            assert all(le2[tf[x]][tg[x]] for x in range(6)) == all(le2[tdf[x]][tdg[x]] for x in range(6))

    # Poset invariants of (jmaps, pointwise <=)
    bot = (0, 0, 0, 0, 0, 0)
    top = (0, 5, 5, 5, 5, 5)
    assert bot in gal_by_tilde and top in gal_by_tilde

    def jle(u, v):
        return all(le2[u[x]][v[x]] for x in range(6))

    def jjoin(u, v):
        return tuple(j2[u[x]][v[x]] for x in range(6))

    jmap_set = set(jmaps)
    for u in jmaps:
        assert jle(bot, u) and jle(u, top)
        for v in jmaps:
            assert jjoin(u, v) in jmap_set

    # Compute meets in jmaps and check lattice axioms
    def jmeet(u, v):
        res = bot
        for w in jmaps:
            if jle(w, u) and jle(w, v):
                res = jjoin(res, w)
        return res

    # Atoms, coatoms, join-irreducibles, meet-irreducibles
    atoms = [u for u in jmaps if u != bot and all(v == bot or v == u for v in jmaps if jle(v, u))]
    coatoms = [u for u in jmaps if u != top and all(v == top or v == u for v in jmaps if jle(u, v))]
    j_irr = []
    m_irr = []
    for u in jmaps:
        if u != bot:
            acc = bot
            for v in jmaps:
                if v != u and jle(v, u):
                    acc = jjoin(acc, v)
            if acc != u:
                j_irr.append(u)
        if u != top:
            acc = top
            for v in jmaps:
                if v != u and jle(u, v):
                    acc = jmeet(acc, v)
            if acc != u:
                m_irr.append(u)

    assert len(atoms) == 40
    assert len(coatoms) == 16
    assert len(j_irr) == 136
    assert len(m_irr) == 16
    assert len(atoms) != len(coatoms)

    # Verify Step 4 surjectivity lemma for pi_tilde in OMLatGal(MO_2, MO_2):
    # if y -> {b : pi_tilde(b) <= y^perp} is injective on MO_2, then pi_tilde is bijective on MO_2.
    surj_count = 0
    for pi_t in jmaps:
        sig = [frozenset(b for b in range(6) if le2[pi_t[b]][p2[y]]) for y in range(6)]
        if len(set(sig)) == 6:
            assert set(pi_t) == set(range(6))
            surj_count += 1
    assert surj_count == 24  # all 4! permutations of the 4 atoms

    # Verify OMLatGal(MO_2, 2) = { bar(w^perp)^dag : w in MO_2 } and f o bar(c) = 0 <=> f_tilde(c) = 0
    homs_to_2 = enum_galois_connections(MO2, B1)
    assert len(homs_to_2) == 6
    duals = [dag_gal(point_map(p2[w], MO2)) for w in range(6)]
    assert set(duals) == set(homs_to_2)
    zero_2_2 = ((1, 1), (1, 1))
    for w in range(6):
        hw = duals[w]
        thw = tilde(hw, B1)
        for c in range(6):
            assert (thw[c] == 0) == le2[c][w]
            comp = comp_gal(hw, point_map(c, MO2), MO2)
            assert (comp == zero_2_2) == (thw[c] == 0)

    return {
        "gal_count": len(gals),
        "atoms": len(atoms),
        "coatoms": len(coatoms),
        "j_irr": len(j_irr),
        "m_irr": len(m_irr),
        "separating_pi": surj_count,
    }


def verify_end_noncommutative(L, a):
    assert a != L["bot"] and a != L["top"]
    B1 = make_bool_power(1)
    bar_a = point_map(a, L)
    bar_1 = point_map(L["top"], L)
    s_a = comp_gal(bar_a, dag_gal(bar_1), B1)
    t_a = comp_gal(bar_1, dag_gal(bar_a), B1)
    st = comp_gal(s_a, t_a, L)
    ts = comp_gal(t_a, s_a, L)
    ap = L["perp"][a]
    assert st[0][ap] == L["top"]
    assert ts[0][ap] == L["bot"]
    assert st != ts


def verify_orthoset_product_mo2():
    # Secondary context remark (Randall-Foulis 1979): Dedekind-MacNeille closure lattice
    # of the orthoset product of atoms of MO_2 and MO_2 is NOT orthomodular.
    atoms = (0, 1, 2, 3)

    def perp_atom(x, y):
        return (x ^ y) == 1 and (x // 2) == (y // 2)

    pts = [(x, y) for x in atoms for y in atoms]

    def perp_prod(p, q):
        return perp_atom(p[0], q[0]) or perp_atom(p[1], q[1])

    def ortho(S):
        return frozenset(p for p in pts if all(perp_prod(p, q) for q in S))

    def clos(S):
        return ortho(ortho(S))

    base = [ortho(frozenset([p])) for p in pts]
    closed = set(base) | {frozenset(pts)}
    while True:
        new = {c & b for b in base for c in closed} - closed
        if not new:
            break
        closed |= new
    clist = sorted(closed, key=lambda s: (len(s), sorted(s)))
    # Explicit witness x < y with x v (x^perp ^ y) != y
    wx = frozenset(((0, 3), (2, 0)))
    wy = frozenset(((0, 3), (1, 3), (2, 0), (2, 1), (2, 2), (2, 3), (3, 3)))
    assert wx in closed and wy in closed
    assert wx < wy
    assert (ortho(wx) & wy) == frozenset()
    assert clos(wx | (ortho(wx) & wy)) == wx
    assert wx != wy
    failures = 0
    for x in clist:
        ox = ortho(x)
        for y in clist:
            if x < y and clos(x | (ox & y)) != y:
                failures += 1
    assert len(closed) == 114
    assert failures == 128
    return len(closed), failures


def audit_no_floats(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    floats = []
    float_ids = []
    divs = []
    fdivs = 0
    target_type = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == target_type:
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == target_type:
            float_ids.append(node.lineno)
        if isinstance(node, ast.Div):
            divs.append(type(node).__name__)
        if isinstance(node, ast.FloorDiv):
            fdivs += 1
    assert not floats and not float_ids and not divs, (floats, float_ids, divs)
    return {"floats": floats, "float_ids": float_ids, "divs": divs, "fdivs": fdivs}


def main():
    B0 = make_bool_power(0)
    B1 = make_bool_power(1)
    B2 = make_bool_power(2)
    B3 = make_bool_power(3)
    MO2 = make_mo(2)
    MO3 = make_mo(3)
    for L in (B0, B1, B2, B3, MO2, MO3):
        check_oml(L)

    uniq6 = verify_unique_oml_size_6()
    stats = verify_mo2_hom_poset(MO2, B1)
    for L in (B2, B3, MO2, MO3):
        verify_end_noncommutative(L, 1)
    c_size, c_fail = verify_orthoset_product_mo2()
    ast_info = audit_no_floats(os.path.abspath(__file__))

    print("OML_CHECKS: 2^0, 2^1, 2^2, 2^3, MO_2, MO_3 OK")
    print("UNIQUE_OML_SIZE_6:", uniq6)
    print("MO2_HOM_STATS:", stats)
    print("END_NONCOMMUTATIVE: 2^2, 2^3, MO_2, MO_3 OK")
    print("ORTHOSET_PRODUCT_MO2: |C|=" + str(c_size) + ", om_failures=" + str(c_fail))
    print("AST_AUDIT:", ast_info)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
