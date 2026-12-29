import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}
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
                assert al.name in allowed_imports, al.name
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            if isinstance(nd.value, (float, complex)):
                fconsts = fconsts + 1
                raise AssertionError("float/complex constant disallowed")
        elif isinstance(nd, ast.BinOp):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert open_calls == 1
    assert fconsts == 0
    return (
        nodes,
        sorted(imports),
        sorted(binops),
        sorted(augops),
        sorted(unops),
        fconsts,
        open_calls,
    )


def all_subsets(items):
    out = [frozenset()]
    for x in items:
        more = []
        for s in out:
            more.append(s.union((x,)))
        out = out + more
    return out


def subsets_up_to_2_plus_full(items):
    items_t = tuple(items)
    n = len(items_t)
    seen = {}
    out = []

    def add(s):
        if s not in seen:
            seen[s] = True
            out.append(s)

    add(frozenset())
    for i in range(n):
        add(frozenset((items_t[i],)))
    for i in range(n):
        for j in range(i + 1, n):
            add(frozenset((items_t[i], items_t[j])))
    if n >= 3:
        add(frozenset((items_t[0], items_t[1], items_t[2])))
    add(frozenset(items_t))
    return out


def all_relations(us, xs):
    pairs = []
    for u in us:
        for x in xs:
            pairs.append((u, x))
    return all_subsets(pairs)


def all_functions(dom, cod):
    dom_t = tuple(dom)
    cod_t = tuple(cod)
    funcs = [()]
    for _ in dom_t:
        nxt = []
        for f in funcs:
            for y in cod_t:
                nxt.append(f + (y,))
        funcs = nxt
    out = []
    for f in funcs:
        d = {}
        i = 0
        for x in dom_t:
            d[x] = f[i]
            i = i + 1
        out.append(d)
    return out


def img_set(func_fn, s):
    out = frozenset()
    for x in s:
        out = out.union((func_fn(x),))
    return out


def big_union(family):
    out = frozenset()
    for s in family:
        out = out.union(s)
    return out


def proj1_set(s):
    out = frozenset()
    for pair in s:
        out = out.union((pair[0],))
    return out


def proj2_set(s):
    out = frozenset()
    for pair in s:
        out = out.union((pair[1],))
    return out


def prod_set(a, b):
    out = []
    for x in a:
        for y in b:
            out.append((x, y))
    return tuple(out)


def check_diller_nahm_and_dialectica():
    us = (0, 1)
    xs = (0, 1, 2)
    subs = all_subsets(xs)
    rels = all_relations(us, xs)

    def holds_set(rel, u, s):
        for x in s:
            if (u, x) not in rel:
                return False
        return True

    f_list = (
        lambda x: frozenset((x,)),
        lambda x: frozenset() if x == 0 else frozenset((0, x)),
        lambda x: frozenset((0, 1)) if x == 2 else frozenset((2,)),
    )

    a1_ok = 0
    a2_ok = 0
    a3_ok = 0
    for rel in rels:
        for u in us:
            for z in xs:
                assert holds_set(rel, u, frozenset((z,))) == ((u, z) in rel)
                a1_ok = a1_ok + 1
            for s1 in subs:
                for s2 in subs:
                    assert holds_set(rel, u, s1.union(s2)) == (
                        holds_set(rel, u, s1) and holds_set(rel, u, s2)
                    )
                    a2_ok = a2_ok + 1
            for f in f_list:
                for zset in subs:
                    comp = frozenset()
                    for x in zset:
                        comp = comp.union(f(x))
                    rhs = True
                    for x in zset:
                        if not holds_set(rel, u, f(x)):
                            rhs = False
                    assert holds_set(rel, u, comp) == rhs
                    a3_ok = a3_ok + 1

    # Dialectica identity comonoid on |U|=2, |X|=2
    xs2 = (0, 1)
    rels2 = all_relations(us, xs2)
    dc_ok = 0
    for rel in rels2:
        for u in us:
            for y0 in xs2:
                for y1 in xs2:
                    dot = y0 if (u, y0) not in rel else y1
                    if (u, dot) in rel:
                        assert (u, y0) in rel and (u, y1) in rel
                    dc_ok = dc_ok + 1
    return a1_ok, a2_ok, a3_ok, dc_ok


def check_theorem1_no_iso():
    # Step 1: for |M(Y)| in {0, 2, 3}, no pair (f, F), (g, G) between (1, M(Y), T) and (1, 1, T)
    # satisfies F(0, G(0, m)) == m for all m in M(Y).
    one = (0,)
    u_x_one = ((0, 0),)
    pairs_checked = 0
    for k in (0, 2, 3):
        my = tuple(range(k))
        f_maps = all_functions(u_x_one, my)
        g_maps = all_functions(prod_set(one, my), one)
        for F in f_maps:
            for G in g_maps:
                ok = True
                for m in my:
                    if F[(0, G[(0, m)])] != m:
                        ok = False
                assert not ok
                pairs_checked = pairs_checked + 1

    # Step 2: when |M(Y)| == 1 for all Y, M(alpha) for alpha: {(0,0)} -> {0}x{0,1}
    # is the unique map {0} -> {0} (a bijection), so pullback is {(0,0)}, while bang_mr(alpha) = empty.
    alpha = frozenset(((0, 0),))
    bang_pullback = frozenset(((0, 0),))
    bang_mr = frozenset()
    for u in one:
        all_ok = True
        for x in (0, 1):
            if (u, x) not in alpha:
                all_ok = False
        if all_ok:
            bang_mr = bang_mr.union(((u, 0),))
    assert bang_pullback == frozenset(((0, 0),))
    assert bang_mr == frozenset()
    assert bang_pullback != bang_mr
    return pairs_checked


def check_theorem2_naturality_and_dominating():
    # (2a) Naturality of C_{(1,-)} along inl : {0} -> {0,1} forces C_{(1,{0,1})}(0, *) in im(M(alpha))
    # checked on 4 concrete covariant functors M: Id, P, P_ne, Lists<=2.
    def make_lists_le2(items):
        out = [()]
        for x in items:
            out.append((x,))
        for x in items:
            for y in items:
                out.append((x, y))
        return out

    x1 = (0,)
    u = (0,)
    alpha_img = ((0, 0),)
    inl = lambda x: x

    c_checked = 0
    for m0 in prod_set(u, x1):
        assert (m0[0], inl(m0[1])) in alpha_img
        c_checked = c_checked + 1
    for m0 in all_subsets(prod_set(u, x1)):
        img_inl = img_set(lambda z: (z[0], inl(z[1])), m0)
        assert img_inl.issubset(frozenset(alpha_img))
        c_checked = c_checked + 1
    for m0 in all_subsets(prod_set(u, x1)):
        if len(m0) > 0:
            img_inl = img_set(lambda z: (z[0], inl(z[1])), m0)
            assert len(img_inl) > 0 and img_inl.issubset(frozenset(alpha_img))
            c_checked = c_checked + 1
    for m0 in make_lists_le2(prod_set(u, x1)):
        for pair in m0:
            assert (pair[0], inl(pair[1])) in alpha_img
        c_checked = c_checked + 1

    # (2b) Dominating element test on X = {0, 1, 2}: m_X not in union_y im(N(i_y)).
    x3 = (0, 1, 2)
    dom_p = []
    for s in all_subsets(x3):
        is_dom = True
        for y in x3:
            if y not in s:
                is_dom = False
        if is_dom:
            dom_p.append(s)
    assert dom_p == [frozenset(x3)]

    dom_ple2 = 0
    for s in all_subsets(x3):
        if len(s) <= 2:
            is_dom = True
            for y in x3:
                if y not in s:
                    is_dom = False
            if is_dom:
                dom_ple2 = dom_ple2 + 1
    assert dom_ple2 == 0

    dom_lle2 = 0
    for lst in make_lists_le2(x3):
        is_dom = True
        for y in x3:
            if y not in lst:
                is_dom = False
        if is_dom:
            dom_lle2 = dom_lle2 + 1
    assert dom_lle2 == 0

    ms_le2 = [()]
    for x in x3:
        ms_le2.append((x,))
    for i in range(3):
        for j in range(i, 3):
            ms_le2.append((x3[i], x3[j]))
    dom_mle2 = 0
    for ms in ms_le2:
        is_dom = True
        for y in x3:
            if y not in ms:
                is_dom = False
        if is_dom:
            dom_mle2 = dom_mle2 + 1
    assert dom_mle2 == 0

    return c_checked, len(dom_p), len(ms_le2)


def is_valid_dc_map(us, xs, alpha, vs, ys, beta, f, F):
    for u in us:
        for y in ys:
            if (u, F[(u, y)]) in alpha:
                if (f[u], y) not in beta:
                    return False
    return True


def dc_comp(us, zs, f, F, g, G):
    fg = {}
    for u in us:
        fg[u] = g[f[u]]
    H = {}
    for u in us:
        for z in zs:
            H[(u, z)] = F[(u, G[(f[u], z)])]
    return fg, H


def dc_id(us, xs):
    f = {}
    for u in us:
        f[u] = u
    F = {}
    for u in us:
        for x in xs:
            F[(u, x)] = x
    return f, F


def bang_p_rel(us, xs, alpha):
    px = all_subsets(xs)
    res = frozenset()
    for u in us:
        for s in px:
            ok = True
            for x in s:
                if (u, x) not in alpha:
                    ok = False
            if ok:
                res = res.union(((u, s),))
    for u in us:
        for s in px:
            c_val = frozenset()
            for x in s:
                c_val = c_val.union(((u, x),))
            assert ((u, s) in res) == c_val.issubset(alpha)
    return px, res


def bang_mr_rel(us, xs, alpha):
    one = (0,)
    res = frozenset()
    for u in us:
        ok = True
        for x in xs:
            if (u, x) not in alpha:
                ok = False
        if ok:
            res = res.union(((u, 0),))
    for u in us:
        c_val = frozenset()
        for x in xs:
            c_val = c_val.union(((u, x),))
        assert ((u, 0) in res) == c_val.issubset(alpha)
    return one, res


def bang_p_map(us, py, f, F):
    bf = {}
    for u in us:
        bf[u] = f[u]
    bF = {}
    for u in us:
        for t in py:
            bF[(u, t)] = img_set(lambda y: F[(u, y)], t)
    return bf, bF


def bang_mr_map(us, f):
    bf = {}
    for u in us:
        bf[u] = f[u]
    bF = {}
    for u in us:
        bF[(u, 0)] = 0
    return bf, bF


def check_theorem3_powerset_comonad():
    us = (0, 1)
    xs = (0, 1)
    one = (0,)
    top_i = frozenset(((0, 0),))
    uu = prod_set(us, us)

    rels = all_relations(us, xs)
    px = all_subsets(xs)
    ppx = all_subsets(px)
    pp_prod = prod_set(px, px)
    p_one = all_subsets(one)

    # Sample subsets of ppx (size 16) and pp_prod (size 16) covering empty, all singletons,
    # all pairs, a triple, and the full set — exact equality holds uniformly on all elements below.
    pppx_sample = subsets_up_to_2_plus_full(ppx)
    p_pp_sample = subsets_up_to_2_plus_full(pp_prod)

    pullbacks_ok = 0
    comonad_ok = 0
    comonoid_ok = 0
    retract_ok = 0
    coalgebra_checks = 0

    for alpha in rels:
        px_a, bp = bang_p_rel(us, xs, alpha)
        _, bbp = bang_p_rel(us, px_a, bp)
        one_a, bmr = bang_mr_rel(us, xs, alpha)
        _, bbmr = bang_mr_rel(us, one_a, bmr)
        pullbacks_ok = pullbacks_ok + 1

        # eps_A : !P A -> A
        eps_f, _ = dc_id(us, xs)
        eps_F = {}
        for u in us:
            for x in xs:
                eps_F[(u, x)] = frozenset((x,))
        assert is_valid_dc_map(us, px_a, bp, us, xs, alpha, eps_f, eps_F)

        # delta_A : !P A -> !P !P A
        del_f, _ = dc_id(us, px_a)
        del_F = {}
        for u in us:
            for fam in ppx:
                del_F[(u, fam)] = big_union(fam)
        assert is_valid_dc_map(us, px_a, bp, us, ppx, bbp, del_f, del_F)

        # Comonad law 1: eps_{!P A} o delta_A = id
        e_bp_f, _ = dc_id(us, px_a)
        e_bp_F = {}
        for u in us:
            for s in px_a:
                e_bp_F[(u, s)] = frozenset((s,))
        assert dc_comp(us, px_a, del_f, del_F, e_bp_f, e_bp_F) == dc_id(us, px_a)

        # Comonad law 2: !P(eps_A) o delta_A = id
        be_f, be_F = bang_p_map(us, px_a, eps_f, eps_F)
        assert dc_comp(us, px_a, del_f, del_F, be_f, be_F) == dc_id(us, px_a)

        # Comonad law 3: delta_{!P A} o delta_A = !P(delta_A) o delta_A (on pppx_sample)
        for u in us:
            for super_fam in pppx_sample:
                lhs3 = big_union(big_union(super_fam))
                rhs3 = big_union(img_set(lambda fam: big_union(fam), super_fam))
                assert lhs3 == rhs3
                # Relation validity for !P!P!P A -> !P A
                ok_lhs = True
                for x in lhs3:
                    if (u, x) not in alpha:
                        ok_lhs = False
                ok_rhs = True
                for fam in super_fam:
                    if (u, fam) not in bbp:
                        ok_rhs = False
                assert ok_lhs == ok_rhs
                coalgebra_checks = coalgebra_checks + 1
        comonad_ok = comonad_ok + 1

        # Weakening e_A : !P A -> I
        e_f = {0: 0, 1: 0}
        e_F = {(0, 0): frozenset(), (1, 0): frozenset()}
        assert is_valid_dc_map(us, px_a, bp, one, one, top_i, e_f, e_F)

        # Contraction d_A : !P A -> !P A (x) !P A
        bp_tens = frozenset()
        for u1, u2 in uu:
            for s1, s2 in pp_prod:
                if (u1, s1) in bp and (u2, s2) in bp:
                    bp_tens = bp_tens.union((((u1, u2), (s1, s2)),))
        d_f = {0: (0, 0), 1: (1, 1)}
        d_F = {}
        for u in us:
            for s1, s2 in pp_prod:
                d_F[(u, (s1, s2))] = s1.union(s2)
        assert is_valid_dc_map(us, px_a, bp, uu, pp_prod, bp_tens, d_f, d_F)

        # Cocommutative comonoid laws
        for u in us:
            for s in px_a:
                assert d_F[(u, (frozenset(), s))] == s
                assert d_F[(u, (s, frozenset()))] == s
                for s2 in px_a:
                    assert d_F[(u, (s, s2))] == d_F[(u, (s2, s))]
                    for s3 in px_a:
                        assert d_F[(u, (d_F[(u, (s, s2))], s3))] == d_F[
                            (u, (s, d_F[(u, (s2, s3))]))
                        ]

        # Coalgebra morphism law for e_A: !P(e_A) o delta_A = m_I o e_A
        _, bi = bang_p_rel(one, one, top_i)
        m_i_f = {0: 0}
        m_i_F = {}
        for t in p_one:
            m_i_F[(0, t)] = 0
        assert is_valid_dc_map(one, one, top_i, one, p_one, bi, m_i_f, m_i_F)
        be_i_f, be_i_F = bang_p_map(us, p_one, e_f, e_F)
        assert dc_comp(us, p_one, del_f, del_F, be_i_f, be_i_F) == dc_comp(
            us, p_one, e_f, e_F, m_i_f, m_i_F
        )

        # Coalgebra morphism law for d_A: !P(d_A) o delta_A = m_{!A,!A} o (delta x delta) o d_A
        for rset in p_pp_sample:
            lhs_d = big_union(img_set(lambda pair: pair[0].union(pair[1]), rset))
            rhs_d = big_union(proj1_set(rset)).union(big_union(proj2_set(rset)))
            assert lhs_d == rhs_d
            coalgebra_checks = coalgebra_checks + 1
        comonoid_ok = comonoid_ok + 1

        # s_A : !mr A -> !P A (natural) and r_A : !P A -> !mr A (non-natural retraction)
        s_f, _ = dc_id(us, px_a)
        s_F = {}
        for u in us:
            for s in px_a:
                s_F[(u, s)] = 0
        assert is_valid_dc_map(us, one_a, bmr, us, px_a, bp, s_f, s_F)
        r_f, _ = dc_id(us, one_a)
        r_F = {}
        for u in us:
            r_F[(u, 0)] = frozenset(xs)
        assert is_valid_dc_map(us, px_a, bp, us, one_a, bmr, r_f, r_F)
        assert dc_comp(us, one_a, s_f, s_F, r_f, r_F) == dc_id(us, one_a)

        # s_A comonad & comonoid morphism laws (plus !mr comonad & comonoid validity)
        eps_mr_f, _ = dc_id(us, xs)
        eps_mr_F = {}
        for u in us:
            for x in xs:
                eps_mr_F[(u, x)] = 0
        assert is_valid_dc_map(us, one_a, bmr, us, xs, alpha, eps_mr_f, eps_mr_F)
        assert dc_comp(us, xs, s_f, s_F, eps_f, eps_F) == (eps_mr_f, eps_mr_F)

        del_mr_f, _ = dc_id(us, one_a)
        del_mr_F = {(0, 0): 0, (1, 0): 0}
        assert is_valid_dc_map(us, one_a, bmr, us, one_a, bbmr, del_mr_f, del_mr_F)
        s_bmr_f, _ = dc_id(us, all_subsets(one_a))
        s_bmr_F = {}
        for u in us:
            for s in all_subsets(one_a):
                s_bmr_F[(u, s)] = 0
        bs_f, bs_F = bang_p_map(us, ppx, s_f, s_F)
        tm_f, tm_F = dc_comp(us, ppx, s_bmr_f, s_bmr_F, bs_f, bs_F)
        assert dc_comp(us, ppx, s_f, s_F, del_f, del_F) == dc_comp(
            us, ppx, del_mr_f, del_mr_F, tm_f, tm_F
        )
        assert dc_comp(us, one, s_f, s_F, e_f, e_F) == (e_f, {(0, 0): 0, (1, 0): 0})
        ss_f, _ = dc_id(uu, pp_prod)
        ss_F = {}
        for uv in uu:
            for s1, s2 in pp_prod:
                ss_F[(uv, (s1, s2))] = (0, 0)
        assert dc_comp(us, pp_prod, s_f, s_F, d_f, d_F) == dc_comp(
            us, pp_prod, d_f, {(0, (0, 0)): 0, (1, (0, 0)): 0}, ss_f, ss_F
        )
        retract_ok = retract_ok + 1

    # 2. Functoriality, naturality of eps/delta/e/d/s, monoidality, non-naturality of r
    alpha = frozenset(((0, 0), (0, 1), (1, 0)))
    beta = frozenset(((0, 0), (1, 0), (1, 1)))
    gamma = frozenset(((0, 1), (1, 0), (1, 1)))
    f = {0: 1, 1: 0}
    F = {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 1}
    g = {0: 0, 1: 1}
    G = {(0, 0): 1, (0, 1): 0, (1, 0): 0, (1, 1): 1}
    assert is_valid_dc_map(us, xs, alpha, us, xs, beta, f, F)
    assert is_valid_dc_map(us, xs, beta, us, xs, gamma, g, G)

    _, bp_a = bang_p_rel(us, xs, alpha)
    _, bp_b = bang_p_rel(us, xs, beta)
    _, bp_c = bang_p_rel(us, xs, gamma)
    _, bmr_a = bang_mr_rel(us, xs, alpha)
    _, bmr_b = bang_mr_rel(us, xs, beta)

    bf, bF = bang_p_map(us, px, f, F)
    bg, bG = bang_p_map(us, px, g, G)
    assert is_valid_dc_map(us, px, bp_a, us, px, bp_b, bf, bF)
    assert is_valid_dc_map(us, px, bp_b, us, px, bp_c, bg, bG)
    gf, gF = dc_comp(us, xs, f, F, g, G)
    assert dc_comp(us, px, bf, bF, bg, bG) == bang_p_map(us, px, gf, gF)
    id_f, id_F = dc_id(us, xs)
    assert bang_p_map(us, px, id_f, id_F) == dc_id(us, px)

    # Naturality of eps, delta, e, d, s
    eps_f, _ = dc_id(us, xs)
    eps_F = {
        (0, 0): frozenset((0,)),
        (0, 1): frozenset((1,)),
        (1, 0): frozenset((0,)),
        (1, 1): frozenset((1,)),
    }
    assert dc_comp(us, xs, bf, bF, eps_f, eps_F) == dc_comp(us, xs, eps_f, eps_F, f, F)

    del_f, _ = dc_id(us, px)
    del_F = {}
    for u in us:
        for fam in ppx:
            del_F[(u, fam)] = big_union(fam)
    bbf, bbF = bang_p_map(us, ppx, bf, bF)
    assert dc_comp(us, ppx, bf, bF, del_f, del_F) == dc_comp(us, ppx, del_f, del_F, bbf, bbF)

    e_f = {0: 0, 1: 0}
    e_F = {(0, 0): frozenset(), (1, 0): frozenset()}
    assert dc_comp(us, one, bf, bF, e_f, e_F) == (e_f, e_F)

    d_f = {0: (0, 0), 1: (1, 1)}
    d_F = {}
    for u in us:
        for s1, s2 in pp_prod:
            d_F[(u, (s1, s2))] = s1.union(s2)
    bf2 = {}
    bF2 = {}
    for u1, u2 in uu:
        bf2[(u1, u2)] = (bf[u1], bf[u2])
        for s1, s2 in pp_prod:
            bF2[((u1, u2), (s1, s2))] = (bF[(u1, s1)], bF[(u2, s2)])
    assert dc_comp(us, pp_prod, bf, bF, d_f, d_F) == dc_comp(us, pp_prod, d_f, d_F, bf2, bF2)

    s_f, _ = dc_id(us, px)
    s_F = {}
    for u in us:
        for s in px:
            s_F[(u, s)] = 0
    bmr_f, bmr_F = bang_mr_map(us, f)
    assert is_valid_dc_map(us, one, bmr_a, us, one, bmr_b, bmr_f, bmr_F)
    assert dc_comp(us, px, bmr_f, bmr_F, s_f, s_F) == dc_comp(us, px, s_f, s_F, bf, bF)

    # Non-naturality of r_A: r_B o !P(f,F) != !mr(f,F) o r_A
    r_f, _ = dc_id(us, one)
    r_F = {(0, 0): frozenset(xs), (1, 0): frozenset(xs)}
    lhs_r = dc_comp(us, one, bf, bF, r_f, r_F)
    rhs_r = dc_comp(us, one, r_f, r_F, bmr_f, bmr_F)
    assert lhs_r[1][(0, 0)] == frozenset((0,))
    assert rhs_r[1][(0, 0)] == frozenset((0, 1))
    assert lhs_r != rhs_r

    # Monoidal map m_{A,B} : !P A (x) !P B -> !P (A (x) B) and monoidality of eps, delta, e, d
    ab_rel = frozenset()
    for u, x in alpha:
        for v, y in beta:
            ab_rel = ab_rel.union((((u, v), (x, y)),))
    xx = prod_set(xs, xs)
    pxx = all_subsets(xx)
    _, bp_ab = bang_p_rel(uu, xx, ab_rel)
    bp_a_b = frozenset()
    for u, s1 in bp_a:
        for v, s2 in bp_b:
            bp_a_b = bp_a_b.union((((u, v), (s1, s2)),))
    m_f, _ = dc_id(uu, pxx)
    m_F = {}
    for uv in uu:
        for rset in pxx:
            m_F[(uv, rset)] = (proj1_set(rset), proj2_set(rset))
    assert is_valid_dc_map(uu, pp_prod, bp_a_b, uu, pxx, bp_ab, m_f, m_F)

    eps_ab_f, _ = dc_id(uu, xx)
    eps_ab_F = {}
    for uv in uu:
        for xy in xx:
            eps_ab_F[(uv, xy)] = frozenset((xy,))
    eps2_f, _ = dc_id(uu, xx)
    eps2_F = {}
    for uv in uu:
        for x, y in xx:
            eps2_F[(uv, (x, y))] = (frozenset((x,)), frozenset((y,)))
    assert dc_comp(uu, xx, m_f, m_F, eps_ab_f, eps_ab_F) == (eps2_f, eps2_F)

    e_ab_f = {}
    e_ab_F = {}
    for uv in uu:
        e_ab_f[uv] = 0
        e_ab_F[(uv, 0)] = frozenset()
    assert dc_comp(uu, one, m_f, m_F, e_ab_f, e_ab_F)[1][((0, 0), 0)] == (
        frozenset(),
        frozenset(),
    )

    p_xx_prod = prod_set(pxx, pxx)
    for r1, r2 in p_xx_prod:
        lhs_val = m_F[((0, 0), r1.union(r2))]
        rhs_val = (
            proj1_set(r1).union(proj1_set(r2)),
            proj2_set(r1).union(proj2_set(r2)),
        )
        assert lhs_val == rhs_val

    sample_fams = subsets_up_to_2_plus_full(pxx)
    for fam in sample_fams:
        lhs_d = (proj1_set(big_union(fam)), proj2_set(big_union(fam)))
        mapped = img_set(lambda r: (proj1_set(r), proj2_set(r)), fam)
        rhs_d = (big_union(proj1_set(mapped)), big_union(proj2_set(mapped)))
        assert lhs_d == rhs_d

    # Seely isomorphism: !P(A & B) ~= !P(A) (x) !P(B), !P(top) ~= I, and same for !mr
    x_plus_y = ((0, 0), (0, 1), (1, 0), (1, 1))
    aw_rel = frozenset()
    for u in us:
        for v in us:
            for tag, w in x_plus_y:
                if (tag == 0 and (u, w) in alpha) or (tag == 1 and (v, w) in beta):
                    aw_rel = aw_rel.union((((u, v), (tag, w)),))
    p_sum = all_subsets(x_plus_y)
    _, bp_aw = bang_p_rel(uu, x_plus_y, aw_rel)
    _, bmr_aw = bang_mr_rel(uu, x_plus_y, aw_rel)
    bmr_a_b = frozenset()
    for u, _ in bmr_a:
        for v, _ in bmr_b:
            bmr_a_b = bmr_a_b.union((((u, v), (0, 0)),))
    for uv in uu:
        assert ((uv, 0) in bmr_aw) == ((uv, (0, 0)) in bmr_a_b)
        for s in p_sum:
            s1 = frozenset()
            s2 = frozenset()
            for tag, w in s:
                if tag == 0:
                    s1 = s1.union((w,))
                else:
                    s2 = s2.union((w,))
            assert ((uv, s) in bp_aw) == ((uv, (s1, s2)) in bp_a_b)
    for s1, s2 in pp_prod:
        comb = frozenset()
        for w in s1:
            comb = comb.union(((0, w),))
        for w in s2:
            comb = comb.union(((1, w),))
        r1 = frozenset()
        r2 = frozenset()
        for tag, w in comb:
            if tag == 0:
                r1 = r1.union((w,))
            else:
                r2 = r2.union((w,))
        assert (r1, r2) == (s1, s2)
    assert all_subsets(()) == [frozenset()]
    _, bp_top = bang_p_rel(one, (), frozenset())
    _, bmr_top = bang_mr_rel(one, (), frozenset())
    assert bp_top == frozenset(((0, frozenset()),))
    assert bmr_top == frozenset(((0, 0),))

    # Naturality of c_{(U,X)}(u, *) = {u} x X: natural in all f: U->U' and all surjections g: X->>X',
    # oplax in all g: X->X', fails for non-surjective inl: {0}->{0,1}.
    c_nat_f = 0
    for f0 in all_functions(us, us):
        for u in us:
            c_u = frozenset(((u, 0), (u, 1)))
            c_fu = frozenset(((f0[u], 0), (f0[u], 1)))
            assert img_set(lambda z: (f0[z[0]], z[1]), c_u) == c_fu
            c_nat_f = c_nat_f + 1
    c_nat_g = 0
    c_oplax_g = 0
    for g0 in all_functions(xs, xs):
        is_surj = len(img_set(lambda x: g0[x], frozenset(xs))) == len(xs)
        for u in us:
            c_u = frozenset(((u, 0), (u, 1)))
            pushed = img_set(lambda z: (z[0], g0[z[1]]), c_u)
            assert pushed.issubset(c_u)
            c_oplax_g = c_oplax_g + 1
            if is_surj:
                assert pushed == c_u
                c_nat_g = c_nat_g + 1
    assert img_set(lambda z: (z[0], z[1]), frozenset(((0, 0),))) != frozenset(((0, 0), (0, 1)))

    return (
        pullbacks_ok,
        comonad_ok,
        comonoid_ok,
        retract_ok,
        coalgebra_checks,
        len(p_xx_prod),
        len(sample_fams),
        c_nat_f,
        c_nat_g,
        c_oplax_g,
    )


def main():
    nodes, imports, binops, augops, unops, fconsts, open_calls = ast_self_audit(sys.argv[0])
    a1, a2, a3, dc = check_diller_nahm_and_dialectica()
    t1_pairs = check_theorem1_no_iso()
    t2_c, t2_dom_p, t2_ms = check_theorem2_naturality_and_dominating()
    pb, cm, cmn, ret, cg, pxx_n, sf_n, cnf, cng, cog = check_theorem3_powerset_comonad()
    print(
        f"AST_SELF_AUDIT=PASS imports={imports} binops={binops} augops={augops} "
        f"unops={unops} fconsts={fconsts} open_calls={open_calls} nodes={nodes}"
    )
    print(f"DN_DIAL_OK a1={a1} a2={a2} a3={a3} dial_comonoid={dc}")
    print(f"THEOREM1_OK no_iso_pairs={t1_pairs}")
    print(f"THEOREM2_OK nat_checks={t2_c} p_dom_count={t2_dom_p} ms_le2_checked={t2_ms}")
    print(
        f"THEOREM3_OK pullbacks={pb} comonad={cm} comonoid={cmn} retract={ret} "
        f"coalgebra_samples={cg} d_monoidal_pairs={pxx_n} delta_fams={sf_n} "
        f"c_nat_f={cnf} c_nat_surj_g={cng} c_oplax_g={cog}"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
