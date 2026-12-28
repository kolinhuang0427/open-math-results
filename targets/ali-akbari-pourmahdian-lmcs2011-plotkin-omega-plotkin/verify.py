import ast
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = []
    augops = []
    binops = set()
    unops = set()
    open_calls = 0
    bad_names = {"fl" + "oat", "com" + "plex", "ev" + "al", "ex" + "ec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(str(node.module))
        elif isinstance(node, ast.AugAssign):
            augops.append(type(node.op).__name__)
        elif isinstance(node, ast.BinOp):
            bname = type(node.op).__name__
            if bname not in ("Add", "Sub", "Mult"):
                raise AssertionError("forbidden binop: " + bname)
            binops.add(bname)
        elif isinstance(node, ast.UnaryOp):
            uname = type(node.op).__name__
            if uname != "Not":
                raise AssertionError("forbidden unop: " + uname)
            unops.add(uname)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "fl" + "oat" or tname == "com" + "plex":
                raise AssertionError("forbidden constant type: " + tname)
        elif isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden name: " + node.id)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "open"
        ):
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert augops == [], augops
    assert open_calls == 1, open_calls
    return sorted(binops), sorted(unops)


# Exact scaled integer arithmetic: unit 1 corresponds to M = 4^6 = 4096.
# Levels n in {1, 2, 3, 4, 5, 6} correspond to 4^{-n} * M:
POW4_INV = {
    1: 1024,
    2: 256,
    3: 64,
    4: 16,
    5: 4,
    6: 1,
}
SCALE = 4096
HALF = 2048
STAR = ("STAR", 0)


def dist(x, y):
    if x == y:
        return 0
    if x == STAR:
        return SCALE
    sx, nx = x
    if y == STAR:
        return POW4_INV[nx]
    sy, ny = y
    if sx.issubset(sy) and nx < ny:
        return POW4_INV[nx] - POW4_INV[ny]
    return SCALE


def ball_le(a, b):
    return dist(a[0], b[0]) <= a[1] - b[1]


def ball_lt(a, b):
    return dist(a[0], b[0]) < a[1] - b[1]


def em_le(fs, gs):
    for b in gs:
        found = False
        for a in fs:
            if ball_le(a, b):
                found = True
                break
        if not found:
            return False
    for a in fs:
        found = False
        for b in gs:
            if ball_le(a, b):
                found = True
                break
        if not found:
            return False
    return True


def em_lt(fs, gs):
    for b in gs:
        found = False
        for a in fs:
            if ball_lt(a, b):
                found = True
                break
        if not found:
            return False
    for a in fs:
        found = False
        for b in gs:
            if ball_lt(a, b):
                found = True
                break
        if not found:
            return False
    return True


def all_subsets(elems):
    out = [frozenset()]
    for e in elems:
        cur = list(out)
        for s in cur:
            out.append(s.union((e,)))
    return out


def gen_ball_set(s, n):
    return ((s, n), 2 * POW4_INV[n])


def gen_em(s, n):
    return (gen_ball_set(s, n),)


def check_2_quasi_metric():
    subs = all_subsets((0, 1, 2))
    pts = [(s, n) for s in subs for n in (1, 2, 3, 4)]
    pts.append(STAR)
    assert len(pts) == 33
    triples = 0
    for x in pts:
        for y in pts:
            dxy = dist(x, y)
            assert 0 <= dxy <= SCALE
            if x == y:
                assert dxy == 0
            else:
                assert dxy > 0
            for z in pts:
                assert dist(x, z) <= dxy + dist(y, z)
                triples = triples + 1
    assert dist((frozenset(), 1), (frozenset(), 2)) == 768
    assert dist((frozenset(), 2), (frozenset(), 1)) == SCALE
    assert dist((frozenset((0,)), 1), STAR) == 1024
    assert dist(STAR, (frozenset((0,)), 1)) == SCALE
    return len(pts), triples


def check_3_discrete_topology():
    subs = all_subsets((0, 1, 2))
    pts = [(s, n) for s in subs for n in (1, 2, 3, 4)]
    pts.append(STAR)
    for x in pts:
        if x == STAR:
            eps = HALF
        else:
            eps = POW4_INV[x[1] + 1]
        ball = [y for y in pts if dist(x, y) < eps]
        assert ball == [x], (x, eps, ball)
    return len(pts)


def check_4_ideals_and_embedding():
    # Transitivity and mixed transitivity of ball relations on a slice.
    slice_pts = [
        (frozenset(), 1),
        (frozenset((0,)), 2),
        (frozenset((0, 1)), 3),
        (frozenset((1,)), 2),
        STAR,
    ]
    radii = (0, 16, 64, 128, 256, 512, 1024, 2048)
    balls = [(p, r) for p in slice_pts for r in radii]
    for a in balls:
        assert not ball_lt(a, a)
        assert ball_le(a, a)
        for b in balls:
            if ball_lt(a, b):
                assert ball_le(a, b)
            for c in balls:
                if ball_lt(a, b) and ball_lt(b, c):
                    assert ball_lt(a, c)
                if ball_le(a, b) and ball_lt(b, c):
                    assert ball_lt(a, c)
                if ball_lt(a, b) and ball_le(b, c):
                    assert ball_lt(a, c)

    # Exact characterization (dagger) on {0,1,2,3} x {1..5}: 80 x 80 = 6400 pairs.
    elems = (0, 1, 2, 3)
    subs = all_subsets(elems)
    gens = [(s, n) for s in subs for n in (1, 2, 3, 4, 5)]
    assert len(gens) == 80
    dag_pairs = 0
    for s, n in gens:
        gsn = gen_em(s, n)
        assert em_lt(gsn, ((STAR, 0),))
        for t, m in gens:
            lhs = em_lt(gsn, gen_em(t, m))
            rhs = s.issubset(t) and n < m
            assert lhs == rhs, ((s, n), (t, m), lhs, rhs)
            dag_pairs = dag_pairs + 1

    # Directedness & roundness for all pairs of generators in I_Z with n1,n2 <= 4.
    dir_checks = 0
    for z in subs:
        z_subs = [s for s in subs if s.issubset(z)]
        z_gens = [(s, n) for s in z_subs for n in (1, 2, 3, 4)]
        for s1, n1 in z_gens:
            for s2, n2 in z_gens:
                s3 = s1.union(s2)
                if n1 >= n2:
                    n3 = n1 + 1
                else:
                    n3 = n2 + 1
                assert s3.issubset(z) and n3 <= 5
                assert em_lt(gen_em(s1, n1), gen_em(s3, n3))
                assert em_lt(gen_em(s2, n2), gen_em(s3, n3))
                if n3 < 5:
                    assert em_lt(gen_em(s3, n3), gen_em(s3, n3 + 1))
                dir_checks = dir_checks + 1
        # Verify level-5 witness also has level-6 successor inside SCALE=4096.
        for s in z_subs:
            assert em_lt(gen_em(s, 5), gen_em(s, 6))

    # Exact lower-set closure under <=_EM followed by <_EM on 2-element sets.
    f_prime = (((frozenset(), 1), 2048), ((frozenset((0,)), 1), 2048))
    f_mid = (((frozenset(), 1), 2048), ((frozenset((0,)), 2), 512))
    g_top = gen_em(frozenset((0, 1)), 3)
    assert em_le(f_prime, f_mid)
    assert em_lt(f_mid, g_top)
    assert em_lt(f_prime, g_top)

    # Order-embedding P({0,1,2,3}) -> {I_Z}: membership of g({a}, 1) and full sets.
    gen_memberships = {}
    for z in subs:
        z_subs = [s for s in subs if s.issubset(z)]
        mem = set()
        for s, n in gens:
            for t in z_subs:
                found = False
                for m in (1, 2, 3, 4, 5):
                    if em_lt(gen_em(s, n), gen_em(t, m)):
                        mem.add((s, n))
                        found = True
                        break
                if found:
                    break
        gen_memberships[z] = frozenset(mem)
    assert len(set(gen_memberships.values())) == 16

    embed_pairs = 0
    for z1 in subs:
        for z2 in subs:
            assert gen_memberships[z1].issubset(gen_memberships[z2]) == z1.issubset(z2)
            for a in elems:
                ga = (frozenset((a,)), 1)
                assert (ga in gen_memberships[z1]) == (a in z1)
            embed_pairs = embed_pairs + 1

    return dag_pairs, dir_checks, embed_pairs


def check_5_yoneda_and_non_smyth():
    # Cauchy sequence x_k = (S_k, 4^{-k}) for k = 1..5.
    seq = (
        (frozenset(), 1),
        (frozenset((0,)), 2),
        (frozenset((0,)), 3),
        (frozenset((0, 1)), 4),
        (frozenset((0, 1)), 5),
    )
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            assert dist(seq[i], seq[j]) == POW4_INV[seq[i][1]] - POW4_INV[seq[j][1]]
            assert dist(seq[i], seq[j]) < POW4_INV[seq[i][1]]
        # Non-Smyth-completeness witness: d(*, x_k) = 1.
        assert dist(STAR, seq[i]) == SCALE
        # Exact triangle inequality equality with z = *.
        for j in range(i + 1, len(seq)):
            assert dist(seq[i], STAR) == dist(seq[i], seq[j]) + dist(seq[j], STAR)

    # Distance to every y in X_{2,4}: for y = (T, 4^{-r}) and k > r, d(x_k, y) = 1 = d(*, y).
    subs = all_subsets((0, 1))
    ys = [(s, n) for s in subs for n in (1, 2, 3, 4)]
    for y in ys:
        r = y[1]
        for xk in seq:
            if xk[1] > r:
                assert dist(xk, y) == SCALE
                assert dist(STAR, y) == SCALE
    # Distance to * decreases strictly: 1024, 256, 64, 16, 4.
    d_star = [dist(xk, STAR) for xk in seq]
    assert d_star == [1024, 256, 64, 16, 4]
    return len(ys)


def check_6_bonus_non_compact_i_plus():
    # F_k = {((empty, 4^{-j}), 4^{-k}) : 1 <= j < k} U {((empty, 4^{-k}), 2*4^{-k})}.
    empty = frozenset()
    f_list = []
    for k in (1, 2, 3, 4, 5):
        items = []
        for j in range(1, k):
            items.append(((empty, j), POW4_INV[k]))
        items.append(((empty, k), 2 * POW4_INV[k]))
        f_list.append(tuple(items))

    # Check F_k <_EM F_{k+1} for k = 1, 2, 3, 4.
    for idx in range(4):
        assert em_lt(f_list[idx], f_list[idx + 1]), idx

    # Compute intersection of upward closures of F_1..F_5 over X_{2,4} x {0, 16, 64, 256}.
    subs = all_subsets((0, 1))
    pts = [(s, n) for s in subs for n in (1, 2, 3, 4)]
    pts.append(STAR)
    radii = (0, 16, 64, 256)
    i_plus = set()
    for p in pts:
        for r in radii:
            b = (p, r)
            in_all = True
            for fk in f_list:
                in_k = False
                for a in fk:
                    if ball_le(a, b):
                        in_k = True
                        break
                if not in_k:
                    in_all = False
                    break
            if in_all:
                i_plus.add(b)

    expected = set((((empty, m), 0) for m in (1, 2, 3, 4)))
    expected.add((STAR, 0))
    assert i_plus == expected, (i_plus, expected)

    # Check disjoint singleton intersections with U_m and U_*.
    u_star_hit = {b for b in i_plus if ball_lt((STAR, HALF), b)}
    assert u_star_hit == {(STAR, 0)}, u_star_hit
    for m in (1, 2, 3, 4):
        um_hit = {b for b in i_plus if ball_lt(((empty, m), POW4_INV[m + 1]), b)}
        assert um_hit == {((empty, m), 0)}, (m, um_hit)

    return len(i_plus)


def main():
    binops, unops = self_audit()
    print("CHECK_1_PASS ast_audit binops=" + str(binops) + " unops=" + str(unops))
    n_pts, triples = check_2_quasi_metric()
    print("CHECK_2_PASS quasi_metric pts=" + str(n_pts) + " triples=" + str(triples))
    iso_pts = check_3_discrete_topology()
    print("CHECK_3_PASS discrete_topology isolated=" + str(iso_pts))
    dag_pairs, dir_checks, embed_pairs = check_4_ideals_and_embedding()
    print(
        "CHECK_4_PASS ideals_embed dag_pairs="
        + str(dag_pairs)
        + " dir_checks="
        + str(dir_checks)
        + " embed_pairs="
        + str(embed_pairs)
    )
    y_checked = check_5_yoneda_and_non_smyth()
    print("CHECK_5_PASS yoneda_non_smyth ys=" + str(y_checked))
    i_plus_sz = check_6_bonus_non_compact_i_plus()
    print("CHECK_6_PASS bonus_i_plus size=" + str(i_plus_sz))
    print("ALL_CHECKS_PASSED")
    print("PASS")


if __name__ == "__main__":
    main()
