import ast


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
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
    bad_name_set = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "eval",
        "exec",
        "__import__",
        "round",
    }
    bad_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
    )
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if isinstance(node.op, bad_binops):
                bad_attr = bad_attr + 1
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            if isinstance(node.op, bad_binops):
                bad_attr = bad_attr + 1
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                fconsts = fconsts + 1
            elif tname == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
        elif isinstance(node, ast.Name):
            if node.id in bad_name_set:
                bad_names = bad_names + 1
    assert imports == {"ast"}, imports
    assert not augops, augops
    assert fconsts == 0 and cconsts == 0, (fconsts, cconsts)
    assert bad_attr == 0 and bad_names == 0, (bad_attr, bad_names)
    assert open_calls == 1, open_calls
    print(
        "AST_SELF_AUDIT=PASS"
        f" imports={sorted(imports)}"
        f" binops={sorted(binops)}"
        f" augops={sorted(augops)}"
        f" unops={sorted(unops)}"
        f" fconsts={fconsts}"
        f" cconsts={cconsts}"
        f" open_calls={open_calls}"
        f" bad_attr={bad_attr}"
        f" bad_names={bad_names}"
        f" nodes={nodes}"
    )


def all_nw_bots(n):
    # A proper Young diagram Y of size n in bottom-left coordinates (c, r) in [0..n-1]^2
    # satisfies (c, r) in Y iff r >= bot[c], where 0 = bot[0] <= bot[1] <= ... <= bot[n-1]
    # and bot[c] <= c (equivalently Y contains the SW-NE main diagonal {(c, c)}).
    res = []

    def gen(c, prev, acc):
        if c == n:
            res.append(tuple(acc))
            return
        for v in range(prev, c + 1):
            gen(c + 1, v, acc + [v])

    gen(0, 0, [])
    return res


def all_transversals(bot):
    n = len(bot)
    res = []
    used = [False] * n

    def gen(c, acc):
        if c == n:
            res.append(tuple(acc))
            return
        for r in range(bot[c], n):
            if not used[r]:
                used[r] = True
                gen(c + 1, acc + [r])
                used[r] = False

    gen(0, [])
    return res


def inv_count(p):
    n = len(p)
    cnt = 0
    for i in range(n):
        pi = p[i]
        for j in range(i + 1, n):
            if pi > p[j]:
                cnt = cnt + 1
    return cnt


def valid_213_move(p, bot, i, j, k):
    n = len(p)
    if not (0 <= i < j < k < n):
        return False
    return (p[j] < p[i] < p[k]) and (p[j] >= bot[k])


def valid_123_move(p, bot, i, j, k):
    n = len(p)
    if not (0 <= i < j < k < n):
        return False
    return (p[i] < p[j] < p[k]) and (p[i] >= bot[k])


def valid_312_move(p, bot, i, j, k):
    n = len(p)
    if not (0 <= i < j < k < n):
        return False
    return (p[j] < p[k] < p[i]) and (p[j] >= bot[k])


def all_213_triples(p, bot):
    n = len(p)
    res = []
    for i in range(n):
        pi = p[i]
        for j in range(i + 1, n):
            pj = p[j]
            if pj >= pi:
                continue
            for k in range(j + 1, n):
                if p[k] > pi and pj >= bot[k]:
                    res.append((i, j, k))
    return res


def all_123_triples(p, bot):
    n = len(p)
    res = []
    for i in range(n):
        pi = p[i]
        for j in range(i + 1, n):
            pj = p[j]
            if pj <= pi:
                continue
            for k in range(j + 1, n):
                if p[k] > pj and pi >= bot[k]:
                    res.append((i, j, k))
    return res


def swap_cols(p, i, j):
    lst = list(p)
    lst[i], lst[j] = lst[j], lst[i]
    return tuple(lst)


def in_y(bot, p):
    for c in range(len(p)):
        if p[c] < bot[c]:
            return False
    return True


def run_213_seq(p, bot, seq):
    cur = p
    for i, j, k in seq:
        if not valid_213_move(cur, bot, i, j, k):
            return None
        nxt = swap_cols(cur, i, j)
        if not in_y(bot, nxt):
            return None
        if not (inv_count(nxt) < inv_count(cur)):
            return None
        cur = nxt
    return cur


def proof_join(p, bot, m1, m2):
    i1, j1, k1 = m1
    i2, j2, k2 = m2
    if i1 == i2 and j1 == j2:
        return ("same", [], [])

    pair1 = (i1, j1)
    pair2 = (i2, j2)
    disjoint = (i1 not in pair2) and (j1 not in pair2)

    if disjoint:
        swapped = False
        if k1 in pair2:
            i1, j1, k1, i2, j2, k2 = i2, j2, k2, i1, j1, k1
            swapped = True
        assert k1 not in (i2, j2)
        if k2 not in (i1, j1):
            cname = "P1_none"
            s1 = [(i2, j2, k2)]
            s2 = [(i1, j1, k1)]
        elif k2 == j1:
            cname = "P1_k2=j1"
            s1 = [(i2, j2, j1)]
            s2 = [(i1, j1, k1)]
        else:
            assert k2 == i1
            a2 = p[i2]
            b2 = p[j2]
            b1 = p[j1]
            if b1 > a2:
                cname = "P1a"
                s1 = [(i2, j2, i1)]
                s2 = [(i1, j1, k1)]
            elif b1 < b2:
                cname = "P1c"
                s1 = [(i2, j2, j1)]
                s2 = [(i1, j1, k1)]
            else:
                cname = "P1b"
                s1 = [(i2, i1, j1), (i2, j2, i1)]
                s2 = [(i1, j1, k1), (j2, i1, j1)]
        return (cname, s2, s1) if swapped else (cname, s1, s2)

    if i1 == i2:
        swapped = False
        if j1 > j2:
            i1, j1, k1, i2, j2, k2 = i2, j2, k2, i1, j1, k1
            swapped = True
        i = i1
        if p[j1] < p[j2]:
            cname = "P2a"
            s1 = [(j1, j2, k2)]
            s2 = [(i, j1, k1)]
        else:
            cname = "P2b"
            s1 = [(j1, j2, k2), (i, j1, j2)]
            s2 = []
        return (cname, s2, s1) if swapped else (cname, s1, s2)

    if j1 == j2:
        swapped = False
        if i1 > i2:
            i1, j1, k1, i2, j2, k2 = i2, j2, k2, i1, j1, k1
            swapped = True
        j = j1
        if p[i1] < p[i2]:
            cname = "P3a"
            s1 = [(i2, j, k2)]
            s2 = [(i1, i2, j)]
        else:
            cname = "P3b"
            s1 = []
            s2 = [(i1, i2, k1), (i2, j, k1)]
        return (cname, s2, s1) if swapped else (cname, s1, s2)

    swapped = False
    if j2 == i1:
        i1, j1, k1, i2, j2, k2 = i2, j2, k2, i1, j1, k1
        swapped = True
    assert j1 == i2
    x = i1
    y = j1
    z = j2
    a = p[x]
    if p[k2] > a:
        cname = "P4a"
        s1 = [(y, z, k2), (x, y, z)]
        s2 = [(x, y, k2), (y, z, k2)]
    elif k1 < z:
        cname = "P4b_in"
        s1 = [(x, z, k2)]
        s2 = [(x, y, k1)]
    else:
        cname = "P4b_out"
        s1 = [(x, z, k2), (y, z, k1)]
        s2 = [(x, z, k1), (x, y, k2)]
    return (cname, s2, s1) if swapped else (cname, s1, s2)


def normal_form_213(p, bot, memo):
    if p in memo:
        return memo[p]
    ms = all_213_triples(p, bot)
    if not ms:
        memo[p] = p
        return p
    # Pick deterministic first move; uniqueness checked separately across all moves.
    i, j, _ = ms[0]
    res = normal_form_213(swap_cols(p, i, j), bot, memo)
    memo[p] = res
    return res


def all_312_normal_forms(p, bot):
    n = len(p)
    memo = {}

    def dfs(u):
        if u in memo:
            return memo[u]
        res = set()
        moved = False
        for i in range(n):
            ui = u[i]
            for j in range(i + 1, n):
                uj = u[j]
                if uj >= ui:
                    continue
                for k in range(j + 1, n):
                    uk = u[k]
                    if uj < uk < ui and uj >= bot[k]:
                        moved = True
                        res.update(dfs(swap_cols(u, j, k)))
        if not moved:
            res.add(u)
        memo[u] = frozenset(res)
        return memo[u]

    return sorted(dfs(p))


def main():
    ast_self_audit(__file__)

    # 1. Verify Stankova Fig. 1a example: Y(5,5,5,4,3) -> bot = (0,0,0,1,2), T = (5,1,3,2,4)
    fig1_bot = (0, 0, 0, 1, 2)
    fig1_t = (4, 0, 2, 1, 3)  # 0-indexed version of (5,1,3,2,4)
    assert in_y(fig1_bot, fig1_t)
    assert all_213_triples(fig1_t, fig1_bot) == []
    assert valid_312_move(fig1_t, fig1_bot, 0, 1, 2)

    # 2. Verify Stankova p. 18 non-confluence contrast for (312) -> (321) on Q = (3,1,5,2,4)
    #    in Y(5,5,5,5,4) (bot = (0,0,0,0,1)); note (3,1,5,4,2) and (3,2,5,1,4) both lie in S_Y(312).
    q312 = (2, 0, 4, 1, 3)
    nfs312 = all_312_normal_forms(q312, (0, 0, 0, 0, 1))
    assert nfs312 == [(2, 0, 4, 3, 1), (2, 1, 4, 0, 3)], nfs312

    # 3. Exhaustively verify every proper NW Young diagram & transversal for n = 1..6:
    #    - move preserves S_Y and strictly decreases inv(T)
    #    - every pair of (213)->(123) moves joins via the exact constructive proof_join witness
    #    - global confluence: every 1-step neighbor shares the same unique normal form in S_Y(213)
    #    - corollary: canonical xi: S_Y(123) -> S_Y(213) is surjective (|xi(S_Y(123))| == |S_Y(213)|)
    shape_total = 0
    trans_total = 0
    moves_checked = 0
    crit_pairs = 0
    branch_counts = {}
    xi_shapes = 0
    xi_surj_total = 0

    for n in range(1, 7):
        bots = all_nw_bots(n)
        shape_total = shape_total + len(bots)
        for bot in bots:
            trans = all_transversals(bot)
            trans_total = trans_total + len(trans)
            memo = {}
            avoid_213 = set()
            avoid_123 = set()
            for p in trans:
                ms = all_213_triples(p, bot)
                if not ms:
                    avoid_213.add(p)
                if not all_123_triples(p, bot):
                    avoid_123.add(p)
                nf_p = normal_form_213(p, bot, memo)
                assert all_213_triples(nf_p, bot) == []
                inv_p = inv_count(p)
                for m in ms:
                    i, j, k = m
                    assert valid_213_move(p, bot, i, j, k)
                    nxt = swap_cols(p, i, j)
                    assert in_y(bot, nxt)
                    assert inv_count(nxt) < inv_p
                    assert normal_form_213(nxt, bot, memo) == nf_p
                    moves_checked = moves_checked + 1
                num_ms = len(ms)
                for a in range(num_ms):
                    m1 = ms[a]
                    t1 = swap_cols(p, m1[0], m1[1])
                    for b in range(a + 1, num_ms):
                        m2 = ms[b]
                        t2 = swap_cols(p, m2[0], m2[1])
                        cname, s1, s2 = proof_join(p, bot, m1, m2)
                        r1 = run_213_seq(t1, bot, s1)
                        r2 = run_213_seq(t2, bot, s2)
                        assert r1 is not None and r2 is not None and r1 == r2, (
                            n, bot, p, m1, m2, cname, s1, s2, r1, r2
                        )
                        branch_counts[cname] = branch_counts.get(cname, 0) + 1
                        crit_pairs = crit_pairs + 1
            xi_img = {normal_form_213(p, bot, memo) for p in avoid_123}
            assert xi_img == avoid_213, (n, bot, xi_img, avoid_213)
            xi_shapes = xi_shapes + 1
            xi_surj_total = xi_surj_total + len(avoid_213)

    expected_branches = {
        "same",
        "P1_none",
        "P1_k2=j1",
        "P1a",
        "P1b",
        "P1c",
        "P2a",
        "P2b",
        "P3a",
        "P3b",
        "P4a",
        "P4b_in",
        "P4b_out",
    }
    assert set(branch_counts.keys()) == expected_branches, sorted(branch_counts.keys())

    # 4. Verify non-trivial P1b and P4b_out witness examples explicitly
    p1b_bot = (0, 0, 0, 1, 1)
    p1b_p = (2, 0, 3, 1, 4)
    assert in_y(p1b_bot, p1b_p)
    c1b, s1b_1, s1b_2 = proof_join(p1b_p, p1b_bot, (0, 1, 2), (2, 3, 4))
    assert c1b == "P1b"
    assert run_213_seq(swap_cols(p1b_p, 0, 1), p1b_bot, s1b_1) == (
        run_213_seq(swap_cols(p1b_p, 2, 3), p1b_bot, s1b_2)
    ) == (0, 1, 2, 3, 4)

    p4b_bot = (0, 0, 0, 0, 1)
    p4b_p = (3, 1, 0, 2, 4)
    assert in_y(p4b_bot, p4b_p)
    c4b, s4b_1, s4b_2 = proof_join(p4b_p, p4b_bot, (0, 1, 4), (1, 2, 3))
    assert c4b == "P4b_out"
    assert run_213_seq(swap_cols(p4b_p, 0, 1), p4b_bot, s4b_1) == (
        run_213_seq(swap_cols(p4b_p, 1, 2), p4b_bot, s4b_2)
    ) == (0, 1, 3, 2, 4)

    print(
        "EJC_V14I1R56_PUSH_OK"
        f" shapes={shape_total}"
        f" trans={trans_total}"
        f" moves={moves_checked}"
        f" crit_pairs={crit_pairs}"
        f" branches={len(branch_counts)}"
        f" xi_shapes={xi_shapes}"
        f" xi_surj_total={xi_surj_total}"
        f" p312_nfs={len(nfs312)}"
        " ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
