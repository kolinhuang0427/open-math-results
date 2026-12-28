import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    banned = {
        "float",
        "complex",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "divmod",
        "__import__",
    }
    open_calls = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("bad import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            if type(node.op).__name__ not in ("Add", "Sub", "Mult"):
                raise AssertionError("bad binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.UnaryOp):
            if type(node.op).__name__ not in ("Not", "USub"):
                raise AssertionError("bad unop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("bad constant type")
        elif isinstance(node, ast.Name) and node.id in banned:
            raise AssertionError("banned name: " + node.id)
        elif isinstance(node, ast.Attribute) and node.attr in banned.union({"open"}):
            raise AssertionError("banned attr: " + node.attr)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls.append(node.lineno)
    if len(open_calls) != 1:
        raise AssertionError("expected 1 open call")
    return nodes


def all_perms(items):
    if len(items) <= 1:
        return [tuple(items)]
    res = []
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1 :]
        for tail in all_perms(rest):
            res.append((head,) + tail)
    return res


def tc_sets(n, rel):
    g = [set(rel[i]) for i in range(n)]
    for mid in range(n):
        for i in range(n):
            if mid in g[i]:
                g[i] = g[i].union(g[mid])
    return g


def double_interval(n, le, C):
    # Assert C is a genuine non-empty convex set: down(C) intersect up(C) == C
    assert len(C) >= 1
    down_C = set()
    up_C = set()
    for c in C:
        for x in range(n):
            if c in le[x]:
                down_C.add(x)
        up_C = up_C.union(le[c])
    assert down_C.intersection(up_C) == C, "C is not convex"

    idx1 = {}
    cur = n
    for x in range(n):
        if x in C:
            idx1[x] = cur
            cur = cur + 1

    def coords(x):
        if x in C:
            return [(x, 0), (idx1[x], 1)]
        return [(x, 0 if x in down_C else 1)]

    nle = [{i} for i in range(cur)]
    for x in range(n):
        for y in le[x]:
            for ix, sx in coords(x):
                for iy, sy in coords(y):
                    if sx <= sy:
                        nle[ix].add(iy)
    return cur, nle


def make_b3():
    elems = []
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                elems.append((a, b, c))
    le = [set() for _ in range(8)]
    for i in range(8):
        for j in range(8):
            if elems[i][0] <= elems[j][0] and elems[i][1] <= elems[j][1] and elems[i][2] <= elems[j][2]:
                le[i].add(j)
    return 8, le


def make_prod(n1, le1, n2, le2):
    n = n1 * n2
    le = [set() for _ in range(n)]
    for a1 in range(n1):
        for a2 in range(n2):
            u = a1 * n2 + a2
            for b1 in le1[a1]:
                for b2 in le2[a2]:
                    le[u].add(b1 * n2 + b2)
    return n, le


def make_dual(n, le):
    dle = [set() for _ in range(n)]
    for x in range(n):
        for y in le[x]:
            dle[y].add(x)
    return n, dle


def make_le_from_edges(n, edges):
    rel = [{i} for i in range(n)]
    for u, v in edges:
        rel[u].add(v)
    return tc_sets(n, rel)


def compute_covers(n, le):
    cov_up = [set() for _ in range(n)]
    cov_dn = [set() for _ in range(n)]
    for x in range(n):
        for y in le[x]:
            if y == x:
                continue
            has_mid = False
            for z in le[x]:
                if z != x and z != y and y in le[z]:
                    has_mid = True
                    break
            if not has_mid:
                cov_up[x].add(y)
                cov_dn[y].add(x)
    return cov_up, cov_dn


def check_lattice_and_sd(n, le, check_sd_triples):
    for x in range(n):
        assert x in le[x]
        for y in le[x]:
            if y != x:
                assert x not in le[y]
            for z in le[y]:
                assert z in le[x]
    join = [[0] * n for _ in range(n)]
    meet = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            ub = le[x].intersection(le[y])
            mins = [z for z in ub if all(z in le[w] for w in ub)]
            assert len(mins) == 1
            join[x][y] = mins[0]
            lb = {z for z in range(n) if x in le[z] and y in le[z]}
            maxs = [z for z in lb if all(w in le[z] for w in lb)]
            assert len(maxs) == 1
            meet[x][y] = maxs[0]
    if check_sd_triples:
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    if meet[x][y] == meet[x][z]:
                        assert meet[x][y] == meet[x][join[y][z]]
                    if join[x][y] == join[x][z]:
                        assert join[x][y] == join[x][meet[y][z]]


def analyze_arrow_table(n, le, check_all_perms):
    cov_up, cov_dn = compute_covers(n, le)
    J = [x for x in range(n) if len(cov_dn[x]) == 1]
    M = [x for x in range(n) if len(cov_up[x]) == 1]
    assert len(J) == len(M)
    j_minus = {j: list(cov_dn[j])[0] for j in J}
    m_plus = {m: list(cov_up[m])[0] for m in M}

    tbl = {}
    j2m = {}
    m2j = {}
    for j in J:
        for m in M:
            if m in le[j]:
                tbl[(j, m)] = "X"
            else:
                iu = m_plus[m] in le[j]
                idn = m in le[j_minus[j]]
                if iu and idn:
                    tbl[(j, m)] = "DB"
                    assert j not in j2m and m not in m2j
                    j2m[j] = m
                    m2j[m] = j
                elif iu:
                    tbl[(j, m)] = "UP"
                elif idn:
                    tbl[(j, m)] = "DN"
                else:
                    tbl[(j, m)] = "O"
    assert len(j2m) == len(J)

    p1_fwd = True
    p1_bwd = True
    p2_fwd = True
    p2_bwd = True
    miss_p1 = []
    miss_p2 = []
    for j in J:
        for jp in J:
            if j == jp:
                continue
            lt_j = jp in le[j]
            has_up = tbl[(jp, j2m[j])] == "UP"
            if has_up and not lt_j:
                p1_fwd = False
            if lt_j and not has_up:
                p1_bwd = False
                miss_p1.append((j, jp))
            lt_m = j2m[j] in le[j2m[jp]]
            has_dn = tbl[(j, j2m[jp])] == "DN"
            if has_dn and not lt_m:
                p2_fwd = False
            if lt_m and not has_dn:
                p2_bwd = False
                miss_p2.append((j, jp))
    assert p1_fwd and p2_fwd

    k = len(J)
    R = [set() for _ in range(k)]
    P = [set() for _ in range(k)]
    for i in range(k):
        j = J[i]
        for ip in range(k):
            if i == ip:
                continue
            jp = J[ip]
            if tbl[(jp, j2m[j])] == "UP" or tbl[(j, j2m[jp])] == "DN":
                R[i].add(ip)
            if (jp in le[j]) or (j2m[j] in le[j2m[jp]]):
                P[i].add(ip)
    Rt = tc_sets(k, R)
    Pt = tc_sets(k, P)
    is_bdd = all(i not in Rt[i] for i in range(k))
    t3_tc = (not is_bdd) or (all(i not in Pt[i] for i in range(k)) and (Rt == Pt))

    # Also verify exact cover condition Cov(P_L^*) subseteq R_L when acyclic
    if is_bdd and all(i not in Pt[i] for i in range(k)):
        cov_in_R = True
        for a in range(k):
            for b in Pt[a]:
                if not any((c in Pt[a]) and (b in Pt[c]) for c in range(k)):
                    if b not in R[a]:
                        cov_in_R = False
        assert cov_in_R == (Rt == Pt)

    ids_cnt = 0
    perm_cnt = 0
    if check_all_perms:
        perms = all_perms(J)
        perm_cnt = len(perms)
        mismatch = False
        for perm in perms:
            pM = [j2m[j] for j in perm]
            is_ids = all(
                not ((r_idx < c_idx and tbl[(perm[r_idx], pM[c_idx])] == "UP")
                     or (r_idx > c_idx and tbl[(perm[r_idx], pM[c_idx])] == "DN"))
                for r_idx in range(k)
                for c_idx in range(k)
            )
            is_rhs = all(
                (perm[r_idx] not in le[perm[c_idx]]) and (pM[c_idx] not in le[pM[r_idx]])
                for r_idx in range(k)
                for c_idx in range(r_idx + 1, k)
            )
            if is_ids != is_rhs:
                mismatch = True
            if is_ids:
                ids_cnt = ids_cnt + 1
        assert (not mismatch) == t3_tc

    return {
        "k": k,
        "bdd": is_bdd,
        "p1": p1_fwd and p1_bwd,
        "p2": p2_fwd and p2_bwd,
        "r_eq_p": R == P,
        "t3": t3_tc,
        "miss_p1": miss_p1,
        "miss_p2": miss_p2,
        "ids": ids_cnt,
        "perms": perm_cnt,
        "tbl": tbl,
        "J": J,
        "j2m": j2m,
    }


def make_s4():
    items = all_perms([1, 2, 3, 4])
    invs = []
    for p in items:
        s = set()
        for a in range(4):
            for b in range(a + 1, 4):
                if p[a] > p[b]:
                    s.add((p[a], p[b]))
        invs.append(s)
    le = [set() for _ in range(24)]
    for i in range(24):
        for j in range(24):
            if invs[i].issubset(invs[j]):
                le[i].add(j)
    return 24, le


if __name__ == "__main__":
    nodes = ast_self_audit(sys.argv[0])

    # 1. Build L_13 from B_3 via 3 genuine interval doublings: [4,5], [1,5], {10}
    n0, l0 = make_b3()
    n1, l1 = double_interval(n0, l0, {4, 5})
    n2, l2 = double_interval(n1, l1, {1, 5})
    n13, l13 = double_interval(n2, l2, {10})
    assert n13 == 13
    # Verify exact 19 cover edges match COUNTEREXAMPLE.md
    cov_up13, _ = compute_covers(n13, l13)
    covers13 = {(x, y) for x in range(n13) for y in cov_up13[x]}
    want_covers13 = {
        (0, 1), (0, 2), (0, 4),
        (1, 5), (1, 10),
        (2, 3), (2, 6),
        (4, 5), (4, 8),
        (5, 11),
        (8, 6), (8, 9),
        (10, 12),
        (11, 9),
        (12, 3), (12, 11),
        (3, 7), (6, 7), (9, 7),
    }
    assert len(want_covers13) == 19 and covers13 == want_covers13

    check_lattice_and_sd(n13, l13, True)
    r13 = analyze_arrow_table(n13, l13, True)
    assert r13["k"] == 6 and r13["bdd"] and r13["p1"] and (not r13["p2"]) and r13["t3"]
    assert r13["miss_p1"] == [] and r13["miss_p2"] == [(8, 12)]
    assert r13["tbl"][(8, 10)] == "O" and r13["tbl"][(8, 5)] == "DN" and r13["tbl"][(12, 5)] == "UP"
    assert r13["ids"] == 8 and r13["perms"] == 720

    # 2. Dual L_13^op (P1 fails, P2 holds, T3 holds on all 720 perms)
    nd, ld = make_dual(n13, l13)
    check_lattice_and_sd(nd, ld, True)
    rd = analyze_arrow_table(nd, ld, True)
    assert rd["bdd"] and (not rd["p1"]) and rd["p2"] and rd["t3"] and rd["ids"] == 8

    # 3. L_13 x B_1 (26 elems, k=7, all 5040 perms, IDS = 8 * 7!/6! = 56)
    np1, lp1 = make_prod(n13, l13, 2, [{0, 1}, {1}])
    rp1 = analyze_arrow_table(np1, lp1, True)
    assert rp1["k"] == 7 and rp1["bdd"] and rp1["p1"] and (not rp1["p2"]) and rp1["t3"]
    assert rp1["ids"] == 56 and rp1["perms"] == 5040

    # 4. Self-dual L_13 x L_13^op (169 elems, k=12, BOTH P1 and P2 fail, T3 holds)
    nsd, lsd = make_prod(n13, l13, nd, ld)
    rsd = analyze_arrow_table(nsd, lsd, False)
    assert nsd == 169 and rsd["k"] == 12 and rsd["bdd"] and (not rsd["p1"]) and (not rsd["p2"]) and rsd["t3"]

    # 5. Sanity checks (with full lattice + SD checks on B_0, N_5, S_3, C_4, S_4)
    l_b0 = [{0}]
    check_lattice_and_sd(1, l_b0, True)
    r_b0 = analyze_arrow_table(1, l_b0, True)
    assert r_b0["k"] == 0 and r_b0["bdd"] and r_b0["p1"] and r_b0["p2"] and r_b0["t3"]

    l_n5 = make_le_from_edges(5, [(0, 1), (1, 2), (2, 4), (0, 3), (3, 4)])
    check_lattice_and_sd(5, l_n5, True)
    r_n5 = analyze_arrow_table(5, l_n5, True)
    assert r_n5["p1"] and r_n5["p2"] and r_n5["t3"]

    l_s3 = make_le_from_edges(6, [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 5)])
    check_lattice_and_sd(6, l_s3, True)
    r_s3 = analyze_arrow_table(6, l_s3, True)
    assert r_s3["p1"] and r_s3["p2"] and r_s3["t3"]

    l_c4 = make_le_from_edges(4, [(0, 1), (1, 2), (2, 3)])
    check_lattice_and_sd(4, l_c4, True)
    r_c4 = analyze_arrow_table(4, l_c4, True)
    assert (not r_c4["p1"]) and (not r_c4["p2"]) and (not r_c4["t3"])

    n_s4, l_s4 = make_s4()
    check_lattice_and_sd(n_s4, l_s4, True)
    r_s4 = analyze_arrow_table(n_s4, l_s4, False)
    assert r_s4["k"] == 11 and r_s4["p1"] and r_s4["p2"] and r_s4["r_eq_p"] and r_s4["t3"]

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " | L13(cov=19,k=6,IDS="
        + str(r13["ids"])
        + "/"
        + str(r13["perms"])
        + ",P1=1,P2=0,T3=1) L13_OP(IDS="
        + str(rd["ids"])
        + "/720,P1=0,P2=1,T3=1) L13xB1(IDS="
        + str(rp1["ids"])
        + "/"
        + str(rp1["perms"])
        + ",T3=1) SD169(k=12,P1=0,P2=0,T3=1) SANITY=B0,N5,S3,C4,S4 | ALL_CHECKS_PASSED"
    )
