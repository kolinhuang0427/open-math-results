import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float constant disallowed")
        elif isinstance(node, ast.BinOp) and not isinstance(node.op, allowed_binops):
            raise AssertionError("disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and not isinstance(node.op, allowed_binops):
            raise AssertionError("disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            raise AssertionError("bitwise Invert disallowed")
    assert imports == {"ast", "sys"}, "bad imports: " + str(imports)
    print("AST_AUDIT_OK nodes=" + str(node_count))


def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res * 2
        i += 1
    return res


def sub_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    if a == 0:
        return b
    if b == 0:
        return a
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a


def exact_div_assert(num, den):
    # Returns integer q such that q * den == num, using binary doubling without / or %.
    assert den > 0
    neg = False
    if num < 0:
        neg = True
        num = -num
    if num == 0:
        return 0
    step = den
    mult = 1
    while step + step <= num:
        step = step + step
        mult = mult + mult
    q = 0
    rem = num
    while mult > 0:
        if rem >= step:
            rem = rem - step
            q = q + mult
        if mult == 1:
            break
        # halve step and mult via bit-length subtraction table (pure Add/Sub)
        half_m = 1
        half_s = den
        while half_m + half_m < mult:
            half_m = half_m + half_m
            half_s = half_s + half_s
        mult = half_m
        step = half_s
    assert rem == 0, "inexact division"
    if neg:
        q = -q
    return q


def reduce_frac(num, den):
    assert den > 0
    if num == 0:
        return (0, 1)
    g = sub_gcd(num, den)
    return (exact_div_assert(num, g), exact_div_assert(den, g))


def all_subsets(elems):
    res = [frozenset()]
    for e in elems:
        extra = []
        for s in res:
            extra.append(s.union(frozenset([e])))
        res.extend(extra)
    return res


def is_valid_mwc_game(players, wm):
    pset = frozenset(players)
    if len(pset) < 1 or len(wm) == 0:
        return False
    for i in range(len(wm)):
        si = wm[i]
        if len(si) == 0 or not si.issubset(pset):
            return False
        for j in range(len(wm)):
            if i != j and si.issubset(wm[j]):
                return False
    return True


def is_winning(coalition, wm):
    for m in wm:
        if m.issubset(coalition):
            return True
    return False


def eval_game(players, wm):
    assert is_valid_mwc_game(players, wm)
    subs = all_subsets(players)
    w_count = 0
    eta = {}
    for p in players:
        eta[p] = 0
    for s in subs:
        if is_winning(s, wm):
            w_count += 1
            for p in s:
                if not is_winning(s.difference(frozenset([p])), wm):
                    eta[p] = eta[p] + 1
    d_val = 0
    for p in players:
        d_val = d_val + eta[p]
    assert d_val >= 1
    return (w_count, eta, d_val)


def build_vk(players, wm, k):
    p_player = "P_VETO"
    xs = []
    t = 1
    while t <= k:
        xs.append("X_" + str(t))
        t += 1
    n_k = list(players) + [p_player] + xs
    p_fs = frozenset([p_player])
    wm_k = []
    for s in wm:
        wm_k.append(s.union(p_fs))
    for x in xs:
        wm_k.append(frozenset([p_player, x]))
    assert is_valid_mwc_game(n_k, wm_k)
    assert len(n_k) == len(players) + 1 + k
    assert len(wm_k) == len(wm) + k
    return (n_k, wm_k, p_player, xs)


def check_game(name, players, wm):
    n = len(players)
    a, eta, b = eval_game(players, wm)
    assert a >= 1 and a <= pow2(n) - 1
    assert b >= 1

    # Verify Lemma 3 for k = 0, 1, 2 (plus k = 3 when n <= 3)
    ks = [0, 1, 2]
    if n <= 3:
        ks = [0, 1, 2, 3]
    p_num = {}
    q_den = {}
    d_map = {}
    eta_p_map = {}
    eta_x1 = None

    for k in ks:
        n_k, wm_k, pp, xs = build_vk(players, wm, k)
        w_k, eta_k, d_k = eval_game(n_k, wm_k)
        # Check exact characteristic function count: |W(v_k)| = (2^k - 1)*2^n + a
        assert w_k == (pow2(k) - 1) * pow2(n) + a
        # Check Lemma 3(2)
        exp_ep = (pow2(k) - 1) * pow2(n) + a
        assert eta_k[pp] == exp_ep
        for x in xs:
            assert eta_k[x] == pow2(n) - a
        for i in players:
            assert eta_k[i] == eta[i]
        # Check Lemma 3(3)
        exp_d = (pow2(k) + k - 1) * pow2(n) - (k - 1) * a + b
        assert d_k == exp_d and d_k > 0

        rk = reduce_frac(eta_k[pp], d_k)
        p_num[k] = rk[0]
        q_den[k] = rk[1]
        d_map[k] = d_k
        eta_p_map[k] = eta_k[pp]
        if k == 1:
            eta_x1 = eta_k[xs[0]]

    # Verify Theorem 1 (single query v_1, reduced rationals beta_p and beta_x1)
    up, wp = reduce_frac(eta_p_map[1], d_map[1])
    ux, wx = reduce_frac(eta_x1, d_map[1])
    num1 = pow2(n) * (up * wx - ux * wp)
    den1 = up * wx + ux * wp
    assert den1 > 0
    assert num1 == a * den1
    assert pow2(n) * (eta_p_map[1] - eta_x1) == a * (eta_p_map[1] + eta_x1)
    # Also unnormalized Penrose-Banzhaf index: eta_p(v_1) / 2^{n+1}
    assert eta_p_map[1] - pow2(n) == a

    # Verify Theorem 2 (single-player beta_p on v_0, v_1, v_2)
    p0, q0 = p_num[0], q_den[0]
    p1, q1 = p_num[1], q_den[1]
    p2, q2 = p_num[2], q_den[2]
    d0, d1, d2 = d_map[0], d_map[1], d_map[2]

    # Equations (0), (1), (2)
    assert (p0 - q0) * a + p0 * b == 0
    assert -q1 * a + p1 * b == pow2(n) * (q1 - 2 * p1)
    assert -(q2 + p2) * a + p2 * b == pow2(n) * (3 * q2 - 5 * p2)

    # Determinants and identities
    delta01 = (p0 - q0) * p1 + p0 * q1
    delta02 = (p0 - q0) * p2 + p0 * (q2 + p2)
    assert d0 * d1 * delta01 == q0 * q1 * pow2(n) * (2 * a - b)
    assert d0 * d2 * delta02 == q0 * q2 * pow2(n) * (8 * a - 3 * b)
    assert delta01 != 0 or delta02 != 0

    hit_degen = False
    if delta01 != 0:
        assert a * delta01 == -p0 * pow2(n) * (q1 - 2 * p1)
    else:
        hit_degen = True
        assert b == 2 * a
        assert delta02 > 0
    assert delta02 == 0 or (a * delta02 == -p0 * pow2(n) * (3 * q2 - 5 * p2))
    if hit_degen:
        assert a * delta02 == -p0 * pow2(n) * (3 * q2 - 5 * p2)
    return hit_degen


def enumerate_all_simple_games(n):
    players = []
    i = 1
    while i <= n:
        players.append(i)
        i += 1
    nonempty = []
    for s in all_subsets(players):
        if len(s) > 0:
            nonempty.append(s)
    # Build all antichains of nonempty subsets of players (excluding empty antichain)
    games = []

    def backtrack(idx, chosen):
        if idx == len(nonempty):
            if len(chosen) > 0:
                games.append(tuple(chosen))
            return
        backtrack(idx + 1, chosen)
        cand = nonempty[idx]
        ok = True
        for c in chosen:
            if c.issubset(cand) or cand.issubset(c):
                ok = False
                break
        if ok:
            chosen.append(cand)
            backtrack(idx + 1, chosen)
            chosen.pop()

    backtrack(0, [])
    return (players, games)


def count_vertex_covers_direct(verts, edges):
    count = 0
    for vc in all_subsets(verts):
        covers_all = True
        for e in edges:
            if len(e.intersection(vc)) == 0:
                covers_all = False
                break
        if covers_all:
            count += 1
    return count


def main():
    ast_audit(sys.argv[0])

    # 1. Exhaustive check over ALL valid simple games on n = 1, 2, 3
    counts = {}
    degen_hits = 0
    for n in [1, 2, 3]:
        players, games = enumerate_all_simple_games(n)
        counts[n] = len(games)
        for idx in range(len(games)):
            if check_game("all_n" + str(n) + "_" + str(idx), players, games[idx]):
                degen_hits += 1
    # Dedekind numbers M(1)-2=1, M(2)-2=4, M(3)-2=18
    assert counts[1] == 1 and counts[2] == 4 and counts[3] == 18
    assert degen_hits >= 1
    print("EXHAUSTIVE_N123_OK n1=1 n2=4 n3=18 degen_delta01_zero=" + str(degen_hits))

    # Explicitly confirm unanimity game on n=2 hits Delta_{0,1} = 0 and resolves via Delta_{0,2} > 0
    assert check_game("unanimity_n2", [1, 2], (frozenset([1, 2]),)) is True

    # 2. Structured n = 4, 5 games (incl. unanimity, dictator, majority, dummy, vetoer, passer, non-linear)
    structured = [
        ("unanimity_n4", [1, 2, 3, 4], [frozenset([1, 2, 3, 4])]),
        ("dictator_n4", [1, 2, 3, 4], [frozenset([1])]),
        ("passer_pair_n4", [1, 2, 3, 4], [frozenset([1]), frozenset([2, 3])]),
        ("dummy_n4", [1, 2, 3, 4], [frozenset([1, 2]), frozenset([2, 3])]),
        ("vetoer_n4", [1, 2, 3, 4], [frozenset([1, 2, 3]), frozenset([1, 2, 4])]),
        (
            "maj_3of4",
            [1, 2, 3, 4],
            [
                frozenset([1, 2, 3]),
                frozenset([1, 2, 4]),
                frozenset([1, 3, 4]),
                frozenset([2, 3, 4]),
            ],
        ),
        ("nonlinear_n4", [1, 2, 3, 4], [frozenset([1, 2]), frozenset([3, 4])]),
        (
            "maj_3of5",
            [1, 2, 3, 4, 5],
            [
                frozenset([1, 2, 3]),
                frozenset([1, 2, 4]),
                frozenset([1, 2, 5]),
                frozenset([1, 3, 4]),
                frozenset([1, 3, 5]),
                frozenset([1, 4, 5]),
                frozenset([2, 3, 4]),
                frozenset([2, 3, 5]),
                frozenset([2, 4, 5]),
                frozenset([3, 4, 5]),
            ],
        ),
    ]
    for name, pl, wm in structured:
        check_game(name, pl, wm)

    # 3. Graph-derived #VC games (Lemma 2: W^m = E(G), |VC(G)| = 2^|V| - |W(v)|)
    graphs = [
        ("P3", [1, 2, 3], [frozenset([1, 2]), frozenset([2, 3])]),
        (
            "C4",
            [1, 2, 3, 4],
            [frozenset([1, 2]), frozenset([2, 3]), frozenset([3, 4]), frozenset([4, 1])],
        ),
        (
            "K4",
            [1, 2, 3, 4],
            [
                frozenset([1, 2]),
                frozenset([1, 3]),
                frozenset([1, 4]),
                frozenset([2, 3]),
                frozenset([2, 4]),
                frozenset([3, 4]),
            ],
        ),
        (
            "C5",
            [1, 2, 3, 4, 5],
            [
                frozenset([1, 2]),
                frozenset([2, 3]),
                frozenset([3, 4]),
                frozenset([4, 5]),
                frozenset([5, 1]),
            ],
        ),
        (
            "K23",
            [1, 2, 3, 4, 5],
            [
                frozenset([1, 3]),
                frozenset([1, 4]),
                frozenset([1, 5]),
                frozenset([2, 3]),
                frozenset([2, 4]),
                frozenset([2, 5]),
            ],
        ),
        (
            "K5",
            [1, 2, 3, 4, 5],
            [
                frozenset([1, 2]),
                frozenset([1, 3]),
                frozenset([1, 4]),
                frozenset([1, 5]),
                frozenset([2, 3]),
                frozenset([2, 4]),
                frozenset([2, 5]),
                frozenset([3, 4]),
                frozenset([3, 5]),
                frozenset([4, 5]),
            ],
        ),
    ]
    for name, verts, edges in graphs:
        check_game("graph_" + name, verts, edges)
        w_count, _, _ = eval_game(verts, edges)
        vc_count = count_vertex_covers_direct(verts, edges)
        assert vc_count == pow2(len(verts)) - w_count

    print("STRUCTURED_AND_GRAPH_OK structured=" + str(len(structured)) + " graphs=" + str(len(graphs)))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
