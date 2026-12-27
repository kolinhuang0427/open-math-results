import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                assert al.name in allowed_imports, al.name
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            assert not isinstance(nd.value, (float, complex))
        elif isinstance(nd, (ast.BinOp, ast.AugAssign)):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert open_calls == 1
    return nodes


def compute_has_run(adj):
    n = len(adj)
    reach = [[False] * n for _ in range(n)]
    for u in range(n):
        reach[u][u] = True
        st = [u]
        while st:
            w = st.pop()
            for _, y in adj[w]:
                if not reach[u][y]:
                    reach[u][y] = True
                    st.append(y)
    in_cyc = [any(tau == 1 and reach[y][u] for tau, y in adj[u]) for u in range(n)]
    return [any(reach[u][w] and in_cyc[w] for w in range(n)) for u in range(n)]


def exact_eg(adj, has_run, sat):
    n = len(adj)
    reach = [[False] * n for _ in range(n)]
    for u in range(n):
        if not (has_run[u] and sat[u]):
            continue
        reach[u][u] = True
        st = [u]
        while st:
            w = st.pop()
            for _, y in adj[w]:
                if has_run[y] and sat[y] and not reach[u][y]:
                    reach[u][y] = True
                    st.append(y)
    cyc = [
        has_run[u]
        and sat[u]
        and any(tau == 1 and has_run[y] and sat[y] and reach[y][u] for tau, y in adj[u])
        for u in range(n)
    ]
    return [has_run[u] and sat[u] and any(reach[u][w] and cyc[w] for w in range(n)) for u in range(n)]


def exact_eu_lt(adj, has_run, phi, psi, c):
    n = len(adj)
    if c <= 0:
        return [False] * n
    res = [False] * n
    for s in range(n):
        if not has_run[s]:
            continue
        seen = {(s, 0)}
        st = [(s, 0)]
        ok = False
        while st and not ok:
            u, d = st.pop()
            if psi[u]:
                ok = True
                break
            if not phi[u]:
                continue
            for tau, y in adj[u]:
                if has_run[y]:
                    nd = d + tau
                    if nd < c and (y, nd) not in seen:
                        seen.add((y, nd))
                        st.append((y, nd))
        res[s] = ok
    return res


def exact_eu_le(adj, has_run, phi, psi, c):
    return exact_eu_lt(adj, has_run, phi, psi, c + 1)


def exact_eu_ge(adj, has_run, phi, psi, c):
    n = len(adj)
    res = [False] * n
    for s in range(n):
        if not has_run[s]:
            continue
        seen = {(s, 0)}
        st = [(s, 0)]
        ok = False
        while st and not ok:
            u, d = st.pop()
            if d >= c and psi[u]:
                ok = True
                break
            if not phi[u]:
                continue
            for tau, y in adj[u]:
                if has_run[y]:
                    nd = d + tau
                    if nd > c:
                        nd = c
                    if (y, nd) not in seen:
                        seen.add((y, nd))
                        st.append((y, nd))
        res[s] = ok
    return res


def exact_ex1(adj, has_run, theta):
    n = len(adj)
    return [has_run[u] and any(tau == 1 and has_run[y] and theta[y] for tau, y in adj[u]) for u in range(n)]


def exact_au_ge(adj, has_run, phi, psi, c):
    n = len(adj)
    nodes = [(u, d, sn) for u in range(n) if has_run[u] for d in range(c + 1) for sn in (False, True)]
    nidx = {nodes[i]: i for i in range(len(nodes))}
    num = len(nodes)

    def forb(u, d, sn):
        return d == c and psi[u] and (not sn)

    padj = [[] for _ in range(num)]
    for i in range(num):
        u, d, sn = nodes[i]
        if forb(u, d, sn):
            continue
        nsn = sn or (not phi[u])
        for tau, y in adj[u]:
            if has_run[y]:
                nd = d + tau
                if nd > c:
                    nd = c
                if not forb(y, nd, nsn):
                    padj[i].append((tau, nidx[(y, nd, nsn)]))

    preach = [[False] * num for _ in range(num)]
    for u in range(num):
        if forb(nodes[u][0], nodes[u][1], nodes[u][2]):
            continue
        preach[u][u] = True
        st = [u]
        while st:
            w = st.pop()
            for _, y in padj[w]:
                if not preach[u][y]:
                    preach[u][y] = True
                    st.append(y)
    pcyc = [any(tau == 1 and preach[y][u] for tau, y in padj[u]) for u in range(num)]
    violates = [any(preach[u][w] and pcyc[w] for w in range(num)) for u in range(num)]
    res = [True] * n
    for u in range(n):
        if has_run[u]:
            res[u] = not violates[nidx[(u, 0, False)]]
    return res


def exact_au_gt(adj, has_run, phi, psi, c):
    return exact_au_ge(adj, has_run, phi, psi, c + 1)


def red_au_ge(adj, has_run, phi, psi, c):
    n = len(adj)
    nphi = [not x for x in phi]
    npsi = [not x for x in psi]
    np_nph = [nphi[i] and npsi[i] for i in range(n)]
    eg = exact_eg(adj, has_run, npsi)
    eu = exact_eu_ge(adj, has_run, npsi, np_nph, 0)
    chi = [eg[i] or eu[i] for i in range(n)]
    if c == 0:
        return [not chi[i] for i in range(n)]
    d1 = exact_eu_lt(adj, has_run, [True] * n, nphi, c)
    ex1 = exact_ex1(adj, has_run, chi)
    d2 = exact_eu_lt(adj, has_run, [True] * n, ex1, c)
    return [not (d1[i] or d2[i]) for i in range(n)]


def red_au_gt(adj, has_run, phi, psi, c):
    return red_au_ge(adj, has_run, phi, psi, c + 1)


def build_cfg_graph(states, edges, inv_fn, v, x_cap):
    cfgs = [(q, x) for q in states for x in range(x_cap + 1) if inv_fn(q, x, v)]
    cidx = {cfgs[i]: i for i in range(len(cfgs))}
    adj = [[] for _ in range(len(cfgs))]
    for i in range(len(cfgs)):
        q, x = cfgs[i]
        for q1, tau, g, rst, q2 in edges:
            if q1 != q:
                continue
            nx = x + tau
            if g(nx, v):
                rx = 0 if rst else (nx if nx <= x_cap else x_cap)
                if (q2, rx) in cidx:
                    adj[i].append((tau, cidx[(q2, rx)]))
    return cfgs, adj, compute_has_run(adj)


def all_subsets(n):
    res = [()]
    for i in range(n):
        nxt = []
        for s in res:
            nxt.append(s)
            nxt.append(s + (i,))
        res = nxt
    return res


def lcg_step(state):
    M = 65521
    val = state * 25173 + 13849
    while val >= M * 1024:
        val = val - M * 1024
    while val >= M * 64:
        val = val - M * 64
    while val >= M:
        val = val - M
    return val


def rnd(state_box, bound):
    s = lcg_step(state_box[0])
    state_box[0] = s
    r = s
    while r >= bound * 256:
        r = r - bound * 256
    while r >= bound * 16:
        r = r - bound * 16
    while r >= bound:
        r = r - bound
    return r


def is_mult(diff, a):
    d = diff if diff >= 0 else -diff
    while d >= a:
        d = d - a
    return d == 0


def cong_ge(z, a, b):
    return z >= b and is_mult(z - b, a)


def cong_le(z, a, b):
    return z <= b and is_mult(b - z, a)


def check_deadlock_and_zeno_nonroot():
    # States: 0=root, 1=good(tau=1 self-loop), 2=deadlock(no out), 3=zeno(tau=0 self-loop),
    # 4=dead_root(no out), 5=zeno_root(tau=0 self-loop).
    adj = [
        [(1, 1), (1, 2), (0, 3)],
        [(1, 1)],
        [],
        [(0, 3)],
        [],
        [(0, 5)],
    ]
    hr = compute_has_run(adj)
    assert hr == [True, True, False, False, False, False]
    # phi fails ONLY at deadlocked (2) and zeno (3) non-root states; psi holds at good (1).
    phi = [True, True, False, False, False, False]
    psi = [False, True, False, False, False, False]
    checks = 0
    for c in (0, 1, 2, 3):
        ex = exact_au_ge(adj, hr, phi, psi, c)
        rd = red_au_ge(adj, hr, phi, psi, c)
        assert ex == rd
        # Root 0 has only non-Zeno path 0->1->1->..., so AU_{>=c} holds for every c.
        assert ex[0] is True
        # Dead/Zeno roots 4, 5 have 0 runs, so AU_{>=c} is vacuously True and !RHS is True.
        assert ex[4] is True and ex[5] is True
        assert exact_au_gt(adj, hr, phi, psi, c) == red_au_gt(adj, hr, phi, psi, c)
        checks = checks + 2
    return checks


def check_nested_au_formulas():
    # 5-state graph with tau in {0, 1}, checking nested AU_{>= alpha} inside AU_{>= beta} and EU_{< gamma}.
    adj = [
        [(1, 1), (0, 2)],
        [(0, 3), (1, 1)],
        [(1, 4), (0, 3)],
        [(1, 3)],
        [(1, 4), (0, 1)],
    ]
    hr = compute_has_run(adj)
    p = [True, True, False, True, True]
    q = [False, True, True, False, True]
    r = [True, False, True, True, True]
    checks = 0
    for a in (0, 1, 2):
        inner_ex = exact_au_ge(adj, hr, p, q, a)
        inner_rd = red_au_ge(adj, hr, p, q, a)
        assert inner_ex == inner_rd
        for b in (0, 1, 2):
            outer_ex = exact_au_ge(adj, hr, r, inner_ex, b)
            outer_rd = red_au_ge(adj, hr, r, inner_rd, b)
            assert outer_ex == outer_rd
            eu_ex = exact_eu_lt(adj, hr, r, inner_ex, b + 1)
            eu_rd = exact_eu_lt(adj, hr, r, inner_rd, b + 1)
            assert eu_ex == eu_rd
            checks = checks + 2
    return checks


def check_naive_ef_le_and_missing_guard():
    # 1. Negative witness against naive !EF_{<= alpha} chi:
    #    (0) -1-> (1) -0-> (2, !phi & !psi) -1-> (2)
    #    phi holds on {0, 1}, psi holds on {1}.
    adj = [
        [(1, 1)],
        [(0, 2)],
        [(1, 2)],
    ]
    hr = compute_has_run(adj)
    phi = [True, True, False]
    psi = [False, True, False]
    nphi = [not x for x in phi]
    npsi = [not x for x in psi]
    np_nph = [nphi[i] and npsi[i] for i in range(3)]
    chi = [exact_eg(adj, hr, npsi)[i] or exact_eu_ge(adj, hr, npsi, np_nph, 0)[i] for i in range(3)]
    ex = exact_au_ge(adj, hr, phi, psi, 1)
    rd = red_au_ge(adj, hr, phi, psi, 1)
    naive = [not exact_eu_le(adj, hr, [True, True, True], chi, 1)[i] for i in range(3)]
    assert ex[0] is True
    assert rd[0] is True
    assert naive[0] is False  # naive fails at 0-time chain!

    # 2. Negative witness against omitting g(x+1, Theta) in EX:
    #    Edge (q0, tau=1, g: x >= 2, reset={}, q1), I(q0)=True, I(q1)=True, q1 has tau=1 self-loop.
    #    At x0 = 0, x0 + 1 = 1 fails g(x+1).
    x0 = 0
    tau = 1
    inv_q0 = True
    inv_q1 = True
    guard_ok = (x0 + tau) >= 2
    run_q1 = inv_q1
    exact_ex = inv_q0 and guard_ok and run_q1
    omitted_guard_ex = inv_q0 and run_q1
    assert exact_ex is False
    assert omitted_guard_ex is True
    return True


def check_signed_cong_and_duration_guards():
    # Signed congruence: (alpha equiv_{a,>=} b) or (alpha equiv_{a,<=} b) vs true mod a.
    checked = 0
    for a in (2, 3, 4, 5):
        for b in range(a):
            for alpha in range(-10, 11):
                fixed = cong_ge(alpha, a, b) or cong_le(alpha, a, b)
                truth = is_mult(alpha - b, a)
                assert fixed == truth
                checked = checked + 1
    # Verify original alpha equiv_{a,>=} b fails for negative alpha = -1, a = 3, b = 2.
    assert is_mult(-1 - 2, 3) is True
    assert cong_ge(-1, 3, 2) is False
    assert (cong_ge(-1, 3, 2) or cong_le(-1, 3, 2)) is True
    # Verify alpha >= 0 guard rejects negative t = alpha (e.g. alpha = -2, beta - x = 5).
    alpha = -2
    beta_minus_x = 5
    assert (alpha <= beta_minus_x) is True
    assert ((alpha >= 0) and (alpha <= beta_minus_x)) is False
    # Verify negative alpha in t equiv_{a,>=} alpha: least nonnegative t equiv -1 mod 3 is r = 2.
    r = 2
    assert is_mult(-1 - r, 3) is True and 0 <= r < 3
    return checked


def main():
    nodes = ast_self_audit(sys.argv[0])
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    # Suite 1: Fig. 2 divisibility automaton A_{z|z'} + dead state
    Q = ["q0", "loop", "f", "sink", "dead"]
    E = [
        ("q0", 0, lambda x, v: True, True, "loop"),
        ("loop", 1, lambda x, v: x <= v["z"], False, "loop"),
        ("loop", 0, lambda x, v: x == v["z"], True, "loop"),
        ("loop", 0, lambda x, v: x == v["z"], False, "f"),
        ("f", 0, lambda x, v: True, False, "sink"),
        ("sink", 1, lambda x, v: True, False, "sink"),
    ]
    c1 = 0
    for z in range(1, 5):
        for zp in range(0, 7):
            v = {"z": z, "zp": zp}
            cap = (z if z >= zp else zp) + 1
            cfgs, adj, hr = build_cfg_graph(Q, E, lambda q, x, vv: (x <= vv["z"]) if q == "loop" else True, v, cap)
            for p_set in ({"q0", "loop"}, {"loop", "f"}, {"q0", "loop", "f"}, {"q0", "sink"}):
                for s_set in ({"f"}, {"sink"}, {"loop"}, {"f", "sink"}):
                    phi = [q in p_set for q, _ in cfgs]
                    psi = [q in s_set for q, _ in cfgs]
                    assert exact_au_ge(adj, hr, phi, psi, zp) == red_au_ge(adj, hr, phi, psi, zp)
                    assert exact_au_gt(adj, hr, phi, psi, zp) == red_au_gt(adj, hr, phi, psi, zp)
                    c1 = c1 + len(cfgs)

    # Suite 2: Zero-time chain at duration alpha with branching (all 32x32 prop pairs)
    Q2 = ["q0", "q1", "q2", "q3", "q4"]
    E2 = [
        ("q0", 1, lambda x, v: True, False, "q1"),
        ("q1", 0, lambda x, v: True, False, "q2"),
        ("q2", 0, lambda x, v: True, False, "q3"),
        ("q3", 1, lambda x, v: True, False, "q3"),
        ("q1", 1, lambda x, v: True, False, "q4"),
        ("q4", 0, lambda x, v: True, False, "q3"),
        ("q4", 1, lambda x, v: True, False, "q4"),
    ]
    cfgs2, adj2, hr2 = build_cfg_graph(Q2, E2, lambda q, x, v: True, {}, 4)
    subs = all_subsets(5)
    c2 = 0
    for ps in subs:
        pset = {Q2[i] for i in ps}
        phi = [q in pset for q, _ in cfgs2]
        for ss in subs:
            sset = {Q2[i] for i in ss}
            psi = [q in sset for q, _ in cfgs2]
            for c in range(4):
                assert exact_au_ge(adj2, hr2, phi, psi, c) == red_au_ge(adj2, hr2, phi, psi, c)
                c2 = c2 + len(cfgs2)

    # Suite 3: 5,000 random branching discrete-timed graphs (tau in {0, 1})
    sb = [4242]
    c3 = 0
    for _ in range(5000):
        n = 2 + rnd(sb, 5)
        m = n + rnd(sb, 2 * n + 1)
        adj = [[] for _ in range(n)]
        for _e in range(m):
            u = rnd(sb, n)
            tau = rnd(sb, 2)
            w = rnd(sb, n)
            adj[u].append((tau, w))
        hr = compute_has_run(adj)
        phi = [rnd(sb, 2) == 0 for _ in range(n)]
        psi = [rnd(sb, 2) == 0 for _ in range(n)]
        c = rnd(sb, 5)
        assert exact_au_ge(adj, hr, phi, psi, c) == red_au_ge(adj, hr, phi, psi, c)
        assert exact_au_gt(adj, hr, phi, psi, c) == red_au_gt(adj, hr, phi, psi, c)
        c3 = c3 + 1

    dz = check_deadlock_and_zeno_nonroot()
    nst = check_nested_au_formulas()
    neg_ok = check_naive_ef_le_and_missing_guard()
    scg = check_signed_cong_and_duration_guards()

    print(
        "CLEAN_BR07_PTCTL_NO_EQ_OK pta_div="
        + str(c1)
        + " zero_chain="
        + str(c2)
        + " rand_graphs="
        + str(c3)
        + " dead_zeno="
        + str(dz)
        + " nested="
        + str(nst)
        + " neg_witnesses="
        + str(neg_ok)
        + " signed_cong="
        + str(scg)
    )
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
