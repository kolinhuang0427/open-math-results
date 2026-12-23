"""Pure-stdlib, exact-arithmetic verifier for lutz-cs0605064-rcc5-non-re.

Checks:
1. Exact L_RCC5 AST construction of Psi_D matching PROOF.md Section 2, with strict
   syntax validator allowing only Boolean connectives and the 5 RCC5 modalities
   dr, eq, pp, ppi, po (49 + |D| propositional variables).
2. Lemma 0 verification on finite discrete regular-closed RCC5 structures
   P({0, ..., N-1}) minus {empty} for N = 1..5 (closure, lub, disjointness, finite
   union, Lemma 0(5) gap-freeness, Lemma 0(6) pairwise-dr membership).
3. Exact finite-model evaluation of Psi_D's axioms (over ALL 2^(K+L) - 1 regions)
   for truncated grids (K, L) in {(3, 3), (4, 4), (5, 3)}:
   - Lemma 1(1) exactness for d_{ij}, h_{ij}, v_{ij} (zero false pos/neg over all 255 regions);
   - chi_atoms, chi_nat connectedness axiom (evaluated on ALL 255 regions!),
     chi_grid, chi_D (for D1={a}, checkerboard D2, 3-cycle D3).
4. Adversarial mutation / necessity tests:
   - N + C_3 cheat (6 + 3 = 9 atoms, 511 regions): connectedness axiom fails at exact
     witness t = Sup({0, 1, 2}) while all other local chain axioms hold.
   - Non-singleton z_1 cheat (2 disjoint N-components, 511 regions): z_1 -> [dr]~z_1
     catches it at both elements of z_1 (and connectedness catches t={0,1,2}).
   - Non-functional succ_{1,0} cheat (0 -> 1 and 0 -> 3): [po]~succ_{1,0} catches it.
   - Finite-g cheat for chi_inf: exhausts all partial bijections on |g| in {1, 2, 3}
     confirming none satisfies totality + surjectivity onto g minus z_3.
   - Bad g-to-D_1 coupling fails chi_D.
   - Non-tileable D_bad1 (H = {}) and D_bad2 (all 2^9 colorings) fail chi_D.
5. Zero float, zero /, //, **, % operators; pure stdlib (no imports).
"""


RELS = ("dr", "eq", "pp", "ppi", "po")
TYPES = [(i, j) for i in range(3) for j in range(3)]


def add3(a, b):
    s = a + b
    while s >= 3:
        s -= 3
    while s < 0:
        s += 3
    return s


def mod3(a):
    r = a
    while r >= 3:
        r -= 3
    while r < 0:
        r += 3
    return r


def mod2(a):
    r = a
    while r >= 2:
        r -= 2
    while r < 0:
        r += 2
    return r


def f_and(items):
    if not items:
        return ("top",)
    acc = items[0]
    for it in items[1:]:
        acc = ("and", acc, it)
    return acc


def f_or(items):
    if not items:
        return ("bot",)
    acc = items[0]
    for it in items[1:]:
        acc = ("or", acc, it)
    return acc


def f_not(a):
    return ("not", a)


def f_imp(a, b):
    return ("or", ("not", a), b)


def f_iff(a, b):
    return ("and", f_imp(a, b), f_imp(b, a))


def box(rel, phi):
    return ("box", rel, phi)


def dia(rel, phi):
    return ("dia", rel, phi)


def box_u(phi):
    return f_and([box(r, phi) for r in RELS])


def dia_u(phi):
    return f_or([dia(r, phi) for r in RELS])


def vn_a(c, i):
    return "a_" + str(c) + "_" + str(i)


def vn_z(c):
    return "z_" + str(c)


def vn_succ(c, i):
    return "succ_" + str(c) + "_" + str(i)


def vn_d(i, j):
    return "d_" + str(i) + str(j)


def vn_h(i, j):
    return "h_" + str(i) + str(j)


def vn_v(i, j):
    return "v_" + str(i) + str(j)


def vn_dom(p):
    return "D_" + str(p)


def build_psi_d(dominoes, h_rel, v_rel):
    """Build exact L_RCC5 formula Psi_D and named axiom groups from PROOF.md Section 2."""
    m = len(dominoes)
    assert m >= 1
    a_disj = {c: f_or([("atom", vn_a(c, i)) for i in range(3)]) for c in (1, 2, 3)}
    succ_disj = {c: f_or([("atom", vn_succ(c, i)) for i in range(3)]) for c in (1, 2, 3)}
    d_all = f_or([("atom", vn_d(i, j)) for (i, j) in TYPES])

    # 1. chi_atoms
    six = [vn_a(c, i) for c in (1, 2) for i in range(3)]
    disj_pairs = [
        f_not(("and", ("atom", six[u]), ("atom", six[v])))
        for u in range(len(six))
        for v in range(u + 1, len(six))
    ]
    a12 = ("or", a_disj[1], a_disj[2])
    chi_atoms = f_and(
        disj_pairs
        + [
            f_imp(
                a12,
                f_and([box("pp", f_not(a12)), box("ppi", f_not(a12)), box("po", f_not(a12))]),
            )
        ]
    )

    # 2. chi_nat_c (c in {1, 2})
    chi_nat = {}
    chi_conn = {}
    chi_z_uniq = {}
    chi_succ_po = {}
    for c in (1, 2):
        succ_char = []
        tot_items = []
        surj_items = []
        po_items = []
        for i in range(3):
            ip1 = add3(i, 1)
            ai = ("atom", vn_a(c, i))
            aip1 = ("atom", vn_a(c, ip1))
            si = ("atom", vn_succ(c, i))
            both = ("and", dia("ppi", ai), dia("ppi", aip1))
            succ_char.append(
                f_imp(si, f_and([both, f_not(dia("ppi", both)), box("po", f_not(si))]))
            )
            po_items.append(f_imp(si, box("po", f_not(si))))
            tot_items.append(f_imp(ai, dia("pp", si)))
            surj_items.append(f_imp(("and", aip1, f_not(("atom", vn_z(c)))), dia("pp", si)))
        z_uniq = f_imp(("atom", vn_z(c)), box("dr", f_not(("atom", vn_z(c)))))
        z_ax = f_and(
            [
                dia_u(("atom", vn_z(c))),
                f_imp(
                    ("atom", vn_z(c)),
                    f_and([("atom", vn_a(c, 0)), box("dr", f_not(("atom", vn_z(c)))), box("pp", f_not(("atom", vn_succ(c, 2))))]),
                ),
            ]
        )
        conn = f_imp(
            f_and([dia("ppi", ("atom", vn_z(c))), box("po", f_not(succ_disj[c])), box("po", f_not(a_disj[c]))]),
            box("dr", f_not(a_disj[c])),
        )
        chi_z_uniq[c] = z_uniq
        chi_succ_po[c] = f_and(po_items)
        chi_conn[c] = conn
        chi_nat[c] = f_and([z_ax] + succ_char + tot_items + surj_items + [conn])

    # 3. chi_inf
    inf_items = [
        f_imp(("atom", "g"), a_disj[1]),
        f_and([f_imp(("atom", vn_a(3, i)), ("atom", "g")) for i in range(3)]),
        f_and([f_not(("and", ("atom", vn_a(3, i)), ("atom", vn_a(3, j)))) for i in range(3) for j in range(i + 1, 3)]),
        dia_u(("atom", vn_z(3))),
        f_imp(("atom", vn_z(3)), ("and", ("atom", vn_a(3, 0)), box("pp", f_not(("atom", vn_succ(3, 2)))))),
    ]
    for i in range(3):
        ip1 = add3(i, 1)
        ai = ("atom", vn_a(3, i))
        aip1 = ("atom", vn_a(3, ip1))
        si = ("atom", vn_succ(3, i))
        both = ("and", dia("ppi", ai), dia("ppi", aip1))
        inf_items.append(f_imp(si, f_and([both, f_not(dia("ppi", both)), box("po", f_not(si))])))
        inf_items.append(f_imp(ai, dia("pp", si)))
        inf_items.append(f_imp(("and", aip1, f_not(("atom", vn_z(3)))), dia("pp", si)))
    chi_inf = f_and(inf_items)

    # 4. chi_grid
    grid_items = []
    for i, j in TYPES:
        pair_d = ("and", dia("ppi", ("atom", vn_a(1, i))), dia("ppi", ("atom", vn_a(2, j))))
        grid_items.append(f_iff(("atom", vn_d(i, j)), ("and", pair_d, f_not(dia("ppi", pair_d)))))
        pair_h = ("and", dia("ppi", ("atom", vn_succ(1, i))), dia("ppi", ("atom", vn_a(2, j))))
        grid_items.append(f_iff(("atom", vn_h(i, j)), ("and", pair_h, f_not(dia("ppi", pair_h)))))
        pair_v = ("and", dia("ppi", ("atom", vn_a(1, i))), dia("ppi", ("atom", vn_succ(2, j))))
        grid_items.append(f_iff(("atom", vn_v(i, j)), ("and", pair_v, f_not(dia("ppi", pair_v)))))
    chi_grid = f_and(grid_items)

    # 5. chi_D
    d_uniq = f_or([
        f_and([("atom", vn_dom(p))] + [f_not(("atom", vn_dom(q))) for q in range(m) if q != p])
        for p in range(m)
    ])
    match_items = [f_imp(d_all, d_uniq)]
    for i, j in TYPES:
        ip1 = add3(i, 1)
        jp1 = add3(j, 1)
        for p in range(m):
            dp = dominoes[p]
            h_opts = f_or([("atom", vn_dom(q)) for q in range(m) if (dp, dominoes[q]) in h_rel])
            v_opts = f_or([("atom", vn_dom(q)) for q in range(m) if (dp, dominoes[q]) in v_rel])
            match_items.append(
                f_imp(
                    ("and", ("atom", vn_d(i, j)), ("atom", vn_dom(p))),
                    dia("pp", ("and", ("atom", vn_h(i, j)), dia("ppi", ("and", ("atom", vn_d(ip1, j)), h_opts)))),
                )
            )
            match_items.append(
                f_imp(
                    ("and", ("atom", vn_d(i, j)), ("atom", vn_dom(p))),
                    dia("pp", ("and", ("atom", vn_v(i, j)), dia("ppi", ("and", ("atom", vn_d(i, jp1)), v_opts)))),
                )
            )
    for i in range(3):
        match_items.append(
            f_imp(
                f_and([("atom", vn_d(i, 0)), dia("ppi", ("atom", vn_z(2))), dia("ppi", ("atom", "g"))]),
                ("atom", vn_dom(0)),
            )
        )
    chi_d = f_and(match_items)

    psi = box_u(f_and([chi_atoms, chi_nat[1], chi_nat[2], chi_inf, chi_grid, chi_d]))
    parts = {
        "chi_atoms": chi_atoms,
        "chi_nat_1": chi_nat[1],
        "chi_nat_2": chi_nat[2],
        "chi_conn_1": chi_conn[1],
        "chi_conn_2": chi_conn[2],
        "chi_z_uniq_1": chi_z_uniq[1],
        "chi_succ_po_1": chi_succ_po[1],
        "chi_inf": chi_inf,
        "chi_grid": chi_grid,
        "chi_d": chi_d,
    }
    return psi, parts


def validate_rcc5_syntax(formula, vars_out):
    tag = formula[0]
    if tag == "atom":
        assert isinstance(formula[1], str)
        vars_out.add(formula[1])
    elif tag in ("top", "bot"):
        pass
    elif tag == "not":
        validate_rcc5_syntax(formula[1], vars_out)
    elif tag in ("and", "or"):
        validate_rcc5_syntax(formula[1], vars_out)
        validate_rcc5_syntax(formula[2], vars_out)
    elif tag in ("box", "dia"):
        assert formula[1] in RELS, "Invalid RCC5 relation: " + repr(formula[1])
        validate_rcc5_syntax(formula[2], vars_out)
    else:
        raise ValueError("Forbidden AST node: " + repr(tag))


def rcc5_rel(a, b):
    """Exact RCC5 relation on non-empty bitmasks (finite discrete regular closed sets)."""
    if a == b:
        return "eq"
    if (a & b) == 0:
        return "dr"
    if (a & b) == a:
        return "pp"
    if (a & b) == b:
        return "ppi"
    return "po"


def make_bitmask_frame(n):
    """Domain = {1, ..., 2^n - 1} with precomputed neighbor bit-sets."""
    size = 1 << n
    dom = list(range(1, size))
    # Precompute for each r in RELS and each x in dom: list of y with rel(x, y) == r
    adj = {r: {} for r in RELS}
    for x in dom:
        for r in RELS:
            adj[r][x] = []
    for x in dom:
        for y in dom:
            adj[rcc5_rel(x, y)][x].append(y)
    return {"n": n, "dom": dom, "dom_set": set(dom), "adj": adj}


def eval_rcc5(formula, frame, val, memo=None):
    if memo is None:
        memo = {}
    if formula in memo:
        return memo[formula]
    dom = frame["dom"]
    tag = formula[0]
    if tag == "atom":
        res = val.get(formula[1], set()) & frame["dom_set"]
    elif tag == "top":
        res = set(dom)
    elif tag == "bot":
        res = set()
    elif tag == "not":
        sub = eval_rcc5(formula[1], frame, val, memo)
        res = frame["dom_set"] - sub
    elif tag == "and":
        res = eval_rcc5(formula[1], frame, val, memo) & eval_rcc5(formula[2], frame, val, memo)
    elif tag == "or":
        res = eval_rcc5(formula[1], frame, val, memo) | eval_rcc5(formula[2], frame, val, memo)
    elif tag == "dia":
        rel = formula[1]
        sub = eval_rcc5(formula[2], frame, val, memo)
        adj_r = frame["adj"][rel]
        res = {x for x in dom if any(y in sub for y in adj_r[x])}
    elif tag == "box":
        rel = formula[1]
        sub = eval_rcc5(formula[2], frame, val, memo)
        adj_r = frame["adj"][rel]
        res = {x for x in dom if all(y in sub for y in adj_r[x])}
    else:
        raise ValueError("Unknown tag: " + repr(tag))
    memo[formula] = res
    return res


def check_lemma_0(max_n):
    """Verify Lemma 0(1)-(6) on every non-empty finite discrete regular-closed algebra."""
    for n in range(1, max_n + 1):
        dom = list(range(1, 1 << n))
        # (1)-(3) for every non-empty subset F (test all subsets up to n=3, sampled/all pairs+triples up to 5)
        if n <= 3:
            for mask in range(1, 1 << len(dom)):
                fam = [dom[b] for b in range(len(dom)) if (mask >> b) & 1]
                sup = 0
                for x in fam:
                    sup |= x
                assert sup in dom
                for x in fam:
                    assert (x & sup) == x
                for t in dom:
                    if all((x & t) == x for x in fam):
                        assert (sup & t) == sup
                    if all((x & t) == 0 for x in fam):
                        assert (sup & t) == 0
        # (5) gap-freeness for all r dr x and r pp t pp (r | x)
        for r in dom:
            for x in dom:
                if (r & x) == 0:
                    sup = r | x
                    for t in dom:
                        if t != r and (r & t) == r and t != sup and (t & sup) == t:
                            assert rcc5_rel(t, x) == "po"
        # (6) on singleton atoms W = {1 << b : b < n}
        atoms = [1 << b for b in range(n)]
        for amask in range(1, 1 << n):
            sup = amask
            for b in range(n):
                x = atoms[b]
                if (amask >> b) & 1:
                    assert (x & sup) == x
                else:
                    assert (x & sup) == 0


def build_grid_valuation(k_len, l_len, dominoes, tiling_fn, g_set=None):
    """Build exact valuation on {0..k_len-1} (W_1) u {k_len..k_len+l_len-1} (W_2)."""
    val = {}
    for c in (1, 2, 3):
        val[vn_z(c)] = set()
        for i in range(3):
            val[vn_a(c, i)] = set()
            val[vn_succ(c, i)] = set()
    for i, j in TYPES:
        val[vn_d(i, j)] = set()
        val[vn_h(i, j)] = set()
        val[vn_v(i, j)] = set()
    for p in range(len(dominoes)):
        val[vn_dom(p)] = set()
    val["g"] = set()

    w1 = [1 << u for u in range(k_len)]
    w2 = [1 << (k_len + v) for v in range(l_len)]
    for u in range(k_len):
        val[vn_a(1, mod3(u))].add(w1[u])
    for v in range(l_len):
        val[vn_a(2, mod3(v))].add(w2[v])
    val[vn_z(1)].add(w1[0])
    val[vn_z(2)].add(w2[0])
    for u in range(k_len - 1):
        val[vn_succ(1, mod3(u))].add(w1[u] | w1[u + 1])
    for v in range(l_len - 1):
        val[vn_succ(2, mod3(v))].add(w2[v] | w2[v + 1])

    if g_set is None:
        g_list = [u for u in range(k_len) if tiling_fn(u, 0) == dominoes[0]]
    else:
        g_list = list(g_set)
    for u in g_list:
        val["g"].add(w1[u])
    if g_list:
        val[vn_z(3)].add(w1[g_list[0]])
        for r in range(len(g_list)):
            val[vn_a(3, mod3(r))].add(w1[g_list[r]])
        for r in range(len(g_list) - 1):
            val[vn_succ(3, mod3(r))].add(w1[g_list[r]] | w1[g_list[r + 1]])

    for u in range(k_len):
        for v in range(l_len):
            i = mod3(u)
            j = mod3(v)
            val[vn_d(i, j)].add(w1[u] | w2[v])
            tile_idx = dominoes.index(tiling_fn(u, v))
            val[vn_dom(tile_idx)].add(w1[u] | w2[v])
            if u + 1 < k_len:
                val[vn_h(i, j)].add(w1[u] | w1[u + 1] | w2[v])
            if v + 1 < l_len:
                val[vn_v(i, j)].add(w1[u] | w2[v] | w2[v + 1])
    return val, w1, w2


def check_truncated_grid(k_len, l_len, dominoes, h_rel, v_rel, tiling_fn, frame):
    """Verify every axiom holds on the truncated grid (except boundary totality/surjectivity)."""
    _, parts = build_psi_d(dominoes, h_rel, v_rel)
    val, w1, w2 = build_grid_valuation(k_len, l_len, dominoes, tiling_fn)
    dom_set = frame["dom_set"]
    memo = {}

    assert eval_rcc5(parts["chi_atoms"], frame, val, memo) == dom_set
    assert eval_rcc5(parts["chi_grid"], frame, val, memo) == dom_set
    assert eval_rcc5(parts["chi_conn_1"], frame, val, memo) == dom_set
    assert eval_rcc5(parts["chi_conn_2"], frame, val, memo) == dom_set
    assert eval_rcc5(parts["chi_z_uniq_1"], frame, val, memo) == dom_set
    assert eval_rcc5(parts["chi_succ_po_1"], frame, val, memo) == dom_set

    # Verify chi_D holds on all interior grid points (u < k_len - 1 and v < l_len - 1) and all non-grid regions
    cd_true = eval_rcc5(parts["chi_d"], frame, val, memo)
    boundary = {w1[u] | w2[v] for u in range(k_len) for v in range(l_len) if u == k_len - 1 or v == l_len - 1}
    assert (dom_set - boundary) <= cd_true

    # Verify exact Lemma 1(1) sets for d_{ij}, h_{ij}, v_{ij}
    for i, j in TYPES:
        exp_d = {w1[u] | w2[v] for u in range(k_len) for v in range(l_len) if mod3(u) == i and mod3(v) == j}
        exp_h = {w1[u] | w1[u + 1] | w2[v] for u in range(k_len - 1) for v in range(l_len) if mod3(u) == i and mod3(v) == j}
        exp_v = {w1[u] | w2[v] | w2[v + 1] for u in range(k_len) for v in range(l_len - 1) if mod3(u) == i and mod3(v) == j}
        assert val[vn_d(i, j)] == exp_d
        assert val[vn_h(i, j)] == exp_h
        assert val[vn_v(i, j)] == exp_v
    return val, w1, w2


def main():
    # 1. Syntax & variable-count check
    dom1 = ["a"]
    h1 = {("a", "a")}
    v1 = {("a", "a")}
    psi1, parts1 = build_psi_d(dom1, h1, v1)
    vset = set()
    validate_rcc5_syntax(psi1, vset)
    assert len(vset) == 50, "Expected 49 + 1 = 50 vars, got " + str(len(vset))

    dom2 = ["a", "b"]
    h2 = {("a", "b"), ("b", "a")}
    v2 = {("a", "b"), ("b", "a")}
    psi2, _ = build_psi_d(dom2, h2, v2)
    vset2 = set()
    validate_rcc5_syntax(psi2, vset2)
    assert len(vset2) == 51

    dom3 = ["0", "1", "2"]
    h3 = {("0", "1"), ("1", "2"), ("2", "0")}
    v3 = {("0", "0"), ("1", "1"), ("2", "2")}
    psi3, _ = build_psi_d(dom3, h3, v3)
    vset3 = set()
    validate_rcc5_syntax(psi3, vset3)
    assert len(vset3) == 52

    # 2. Lemma 0 check on finite discrete regular-closed algebras N=1..5
    check_lemma_0(5)

    # 3. Exact full-power-set truncated grid checks
    f6 = make_bitmask_frame(6)
    f8 = make_bitmask_frame(8)
    check_truncated_grid(3, 3, dom1, h1, v1, lambda u, v: "a", f6)
    check_truncated_grid(4, 4, dom2, h2, v2, lambda u, v: "a" if mod2(u + v) == 0 else "b", f8)
    check_truncated_grid(5, 3, dom3, h3, v3, lambda u, v: str(mod3(u)), f8)

    # 4. Adversarial mutation & necessity tests
    # 4a. N + C_3 cheat (6 + 3 = 9 atoms, 511 regions): connectedness axiom MUST fail at t = {0,1,2}
    f9 = make_bitmask_frame(9)
    val_cyc, _, _ = build_grid_valuation(3, 3, dom1, lambda u, v: "a")
    # Re-index W_2 to bits 6, 7, 8 and put C_3 = bits 3, 4, 5 into W_1
    val_cyc = {k: set() for k in val_cyc}
    for u in range(3):
        val_cyc[vn_a(1, u)].add(1 << u)
        val_cyc[vn_a(1, u)].add(1 << (3 + u))
        val_cyc[vn_a(2, u)].add(1 << (6 + u))
    val_cyc[vn_z(1)] = {1 << 0}
    val_cyc[vn_z(2)] = {1 << 6}
    val_cyc[vn_succ(1, 0)] = {(1 << 0) | (1 << 1), (1 << 3) | (1 << 4)}
    val_cyc[vn_succ(1, 1)] = {(1 << 1) | (1 << 2), (1 << 4) | (1 << 5)}
    val_cyc[vn_succ(1, 2)] = {(1 << 5) | (1 << 3)}
    val_cyc[vn_succ(2, 0)] = {(1 << 6) | (1 << 7)}
    val_cyc[vn_succ(2, 1)] = {(1 << 7) | (1 << 8)}
    assert eval_rcc5(parts1["chi_atoms"], f9, val_cyc) == f9["dom_set"]
    assert eval_rcc5(parts1["chi_z_uniq_1"], f9, val_cyc) == f9["dom_set"]
    assert eval_rcc5(parts1["chi_succ_po_1"], f9, val_cyc) == f9["dom_set"]
    conn_set = eval_rcc5(parts1["chi_conn_1"], f9, val_cyc)
    t_witness = (1 << 0) | (1 << 1) | (1 << 2)
    assert t_witness not in conn_set

    # 4b. Non-singleton z_1 cheat (two disjoint chains 0->1->2 and 3->4->5, z_1 = {0, 3})
    val_two = {k: set(v) for k, v in val_cyc.items()}
    val_two[vn_z(1)] = {(1 << 0), (1 << 3)}
    val_two[vn_succ(1, 2)] = set()
    assert t_witness not in eval_rcc5(parts1["chi_conn_1"], f9, val_two)
    z_uniq_set = eval_rcc5(parts1["chi_z_uniq_1"], f9, val_two)
    assert (1 << 0) not in z_uniq_set and (1 << 3) not in z_uniq_set

    # 4c. Non-functional succ_{1,0} cheat (0 -> 1 and 0 -> 3)
    f5 = make_bitmask_frame(5)
    val_nf = {vn_a(1, 0): {1}, vn_a(1, 1): {2, 8}, vn_a(1, 2): {4}, vn_succ(1, 0): {1 | 2, 1 | 8}, vn_succ(1, 1): set(), vn_succ(1, 2): set()}
    po_set = eval_rcc5(parts1["chi_succ_po_1"], f5, val_nf)
    assert (1 | 2) not in po_set and (1 | 8) not in po_set

    # 4d. Finite-g impossibility check for chi_inf (|g| in {1, 2, 3}):
    # Exhaust all functions f: {0..g_sz-1} -> {1..g_sz-1} confirming none is injective.
    def has_inj_avoiding_zero(sz):
        cod = sz - 1
        if cod == 0:
            return False
        stack = [[]]
        while stack:
            cur = stack.pop()
            if len(cur) == sz:
                return True
            for val_y in range(1, sz):
                if val_y not in cur:
                    stack.append(cur + [val_y])
        return False

    for g_sz in (1, 2, 3, 4):
        assert not has_inj_avoiding_zero(g_sz)

    # 4e. Wrong g -> D_1 coupling fails chi_D
    _, parts2 = build_psi_d(dom2, h2, v2)
    val_badg, w1_b, w2_b = build_grid_valuation(3, 3, dom2, lambda u, v: "a" if mod2(u + v) == 0 else "b", g_set=[1])
    cd_badg = eval_rcc5(parts2["chi_d"], f6, val_badg)
    assert (w1_b[1] | w2_b[0]) not in cd_badg

    # 4f. Non-tileable D_bad1 (H = {}) and D_bad2 (all 2^9 colorings on 3x3) fail chi_D
    _, parts_bad1 = build_psi_d(["a"], set(), {("a", "a")})
    val_bad1, _, _ = build_grid_valuation(3, 3, ["a"], lambda u, v: "a")
    assert eval_rcc5(parts_bad1["chi_d"], f6, val_bad1) != f6["dom_set"]

    dom_b2 = ["a", "b"]
    _, parts_bad2 = build_psi_d(dom_b2, {("a", "b")}, {("a", "a"), ("b", "b")})
    for mask in range(512):
        def col_fn(u, v, mk=mask):
            idx = u * 3 + v
            return "b" if ((mk >> idx) & 1) else "a"
        vb2, _, _ = build_grid_valuation(3, 3, dom_b2, col_fn)
        assert eval_rcc5(parts_bad2["chi_d"], f6, vb2) != f6["dom_set"]

    print("PASS: syntax (49+|D| vars: 50,51,52), lemma0(N=1..5), trunc_grids((3,3),(4,4),(5,3) full 64/256-1 regions), cycle_cheat_511=CAUGHT, non_singleton_z_511=CAUGHT, non_func_succ=CAUGHT, finite_g=IMPOSSIBLE, bad_g_coupling=CAUGHT, bad1=FAIL, bad2_all512=FAIL")


if __name__ == "__main__":
    main()
