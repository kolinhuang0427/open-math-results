"""Pure-stdlib, exact-arithmetic verifier for grandi-cs0308029-alcn-comp-inv.

Checks:
1. Pure ALCN(o, -) AST construction of E_D matching PROOF.md exactly:
   - atomic forward roles only in all/some;
   - unqualified number restrictions over role chains built from atomic roles, inv, comp;
   - bounds restricted to {1, 4, 9}, max role-chain length 5, 11 roles, 18 + |D| concepts;
   - negative syntax-validator tests (rejects inv/comp in all/some, n=0).
2. Exact finite-model evaluation of every conjunct of E_D on:
   - 3x3 periodic torus for D1 = ({a}, {(a,a)}, {(a,a)}) (|Delta| = 28);
   - 6x6 periodic torus for checkerboard D2 (|Delta| = 109);
   - 3x3 periodic torus for 3-cycle D3 (|Delta| = 28);
   - harmless reuse z_{0,0} = s (still PASSES E_D);
   - harmful reuse z_{0,0} = z_{1,0} (FAILS (<= 1 R o R^- o M_kl o M_kl^-)).
3. Lemma D verification (E, W, N, S bijections, W=E^-1, S=N^-1, N(E(c))=E(N(c)),
   incidence identities (2) and (3), and compatible tiling extraction) on D1, D2, D3.
4. Non-tileable domino systems fail E_D on the 3x3 torus (exhausting all 2^9 colorings
   for D_bad2 and checking empty-H edge case D_bad1).
5. Adversarial mutation tests showing each new conjunct is necessary:
   - Drop (<= 1 R o R^- o M_kl o M_kl^-): 43-element non-grid split-y cheat satisfies
     all remaining conjuncts, and FAILS full E_D.
   - Drop (<= 1 U o R o R^- o U^-): 29-element detached-s' cheat satisfies all
     remaining conjuncts, and FAILS full E_D.
   - Drop C_mark: 7-element model of non-tileable D_bad_pair satisfies all remaining
     conjuncts, and FAILS full E_D.
6. Self-audit: zero float, zero /, //, **, % operators.
"""


TYPES = [(i, j) for i in range(3) for j in range(3)]


def add3(a, b):
    s = a + b
    while s >= 3:
        s -= 3
    while s < 0:
        s += 3
    return s


def wrap(x, length):
    r = x
    while r >= length:
        r -= length
    while r < 0:
        r += length
    return r


def n_plus(i, j):
    return [(i, j), (add3(i, 1), j), (i, add3(j, 1)), (add3(i, 1), add3(j, 1))]


def n_minus(i, j):
    return [(i, j), (add3(i, 2), j), (i, add3(j, 2)), (add3(i, 2), add3(j, 2))]


def r_chain(parts):
    """Build left-associated role composition from list of (role_name, is_inv)."""
    assert len(parts) >= 1
    name0, inv0 = parts[0]
    acc = ("inv", ("r", name0)) if inv0 else ("r", name0)
    for name, is_inv in parts[1:]:
        step = ("inv", ("r", name)) if is_inv else ("r", name)
        acc = ("comp", acc, step)
    return acc


def c_and_list(items):
    if not items:
        return ("top",)
    acc = items[0]
    for item in items[1:]:
        acc = ("and", acc, item)
    return acc


def c_or_list(items):
    if not items:
        return ("bot",)
    acc = items[0]
    for item in items[1:]:
        acc = ("or", acc, item)
    return acc


def c_imp(a, b):
    return ("or", ("not", a), b)


def cname_c(i, j):
    return "C_" + str(i) + str(j)


def cname_a(i, j):
    return "A_" + str(i) + str(j)


def rname_m(i, j):
    return "M_" + str(i) + str(j)


def cname_d(p):
    return "D_" + str(p)


def build_e_d(dominoes, h_rel, v_rel):
    """Construct the exact pure ALCN(o, -) concept E_D from PROOF.md Section 1."""
    m = len(dominoes)
    assert m >= 1
    c_disj = []
    for i, j in TYPES:
        negs = [("not", ("atom", cname_c(k, l))) for (k, l) in TYPES if (k, l) != (i, j)]
        c_disj.append(c_and_list([("atom", cname_c(i, j))] + negs))
    c_concept = c_or_list(c_disj)

    a_disj = []
    for i, j in TYPES:
        negs = [("not", ("atom", cname_a(k, l))) for (k, l) in TYPES if (k, l) != (i, j)]
        a_disj.append(c_and_list([("atom", cname_a(i, j))] + negs))
    a_concept = ("and", c_or_list(a_disj), ("not", c_concept))

    c_mark_items = []
    for i, j in TYPES:
        pos = ("ge", 1, r_chain([(rname_m(i, j), False)]))
        negs = [
            ("not", ("ge", 1, r_chain([(rname_m(k, l), False)])))
            for (k, l) in TYPES
            if (k, l) != (i, j)
        ]
        c_mark_items.append(c_imp(("atom", cname_c(i, j)), c_and_list([pos] + negs)))
    c_mark = c_and_list(c_mark_items)

    c_nbr_items = []
    for i, j in TYPES:
        reqs = []
        for k, l in TYPES:
            if (k, l) != (i, j):
                mk = rname_m(k, l)
                ch5 = r_chain([("R", False), ("R", True), (mk, False), (mk, True), ("U", True)])
                ch4 = r_chain([("R", False), ("R", True), (mk, False), (mk, True)])
                reqs.append(("ge", 1, ch5))
                reqs.append(("le", 1, ch4))
        c_nbr_items.append(c_imp(("atom", cname_c(i, j)), c_and_list(reqs)))
    c_nbr = c_and_list(c_nbr_items)

    a_box_items = [a_concept]
    for i, j in TYPES:
        reqs = [
            ("ge", 1, r_chain([("R", True), (rname_m(k, l), False)]))
            for (k, l) in n_minus(i, j)
        ]
        a_box_items.append(c_imp(("atom", cname_a(i, j)), c_and_list(reqs)))
    a_box = c_and_list(a_box_items)

    c_succ_items = []
    for i, j in TYPES:
        succs = [("some", "R", ("atom", cname_a(k, l))) for (k, l) in n_plus(i, j)]
        c_succ_items.append(c_imp(("atom", cname_c(i, j)), c_and_list(succs)))

    c_box = c_and_list(
        [
            c_concept,
            c_mark,
            c_nbr,
            ("le", 4, r_chain([("R", False)])),
            ("all", "R", a_box),
            ("le", 9, r_chain([("R", False), ("R", True)])),
        ]
        + c_succ_items
    )

    d_uniq_disj = []
    for p in range(m):
        negs = [("not", ("atom", cname_d(q))) for q in range(m) if q != p]
        d_uniq_disj.append(c_and_list([("atom", cname_d(p))] + negs))
    d_uniq = c_or_list(d_uniq_disj)

    match_items = []
    for i, j in TYPES:
        per_p = []
        for p in range(m):
            dp = dominoes[p]
            h_opts = [("atom", cname_d(q)) for q in range(m) if (dp, dominoes[q]) in h_rel]
            v_opts = [("atom", cname_d(q)) for q in range(m) if (dp, dominoes[q]) in v_rel]
            lhs = ("some", "R", ("and", ("atom", cname_a(i, j)), ("atom", cname_d(p))))
            rhs_h = ("some", "R", ("and", ("atom", cname_a(add3(i, 1), j)), c_or_list(h_opts)))
            rhs_v = ("some", "R", ("and", ("atom", cname_a(i, add3(j, 1))), c_or_list(v_opts)))
            per_p.append(c_imp(lhs, ("and", rhs_h, rhs_v)))
        match_items.append(c_imp(("atom", cname_c(i, j)), c_and_list(per_p)))

    c_d = c_and_list([("all", "R", d_uniq)] + match_items)

    u_r_r_u = r_chain([("U", False), ("R", False), ("R", True), ("U", True)])
    top_conjuncts = [
        ("ge_U", ("ge", 1, r_chain([("U", False)]))),
        ("le_URRU", ("le", 1, u_r_r_u)),
        ("all_U_C", ("all", "U", c_concept)),
        ("all_U_Cmark", ("all", "U", c_mark)),
        ("all_U_Cnbr_ge", ("all", "U", c_and_list([
            c_imp(
                ("atom", cname_c(i, j)),
                c_and_list([
                    ("ge", 1, r_chain([("R", False), ("R", True), (rname_m(k, l), False), (rname_m(k, l), True), ("U", True)]))
                    for (k, l) in TYPES if (k, l) != (i, j)
                ]),
            )
            for (i, j) in TYPES
        ]))),
        ("all_U_Cnbr_le", ("all", "U", c_and_list([
            c_imp(
                ("atom", cname_c(i, j)),
                c_and_list([
                    ("le", 1, r_chain([("R", False), ("R", True), (rname_m(k, l), False), (rname_m(k, l), True)]))
                    for (k, l) in TYPES if (k, l) != (i, j)
                ]),
            )
            for (i, j) in TYPES
        ]))),
        ("all_U_le4R", ("all", "U", ("le", 4, r_chain([("R", False)])))),
        ("all_U_allR_Abox", ("all", "U", ("all", "R", a_box))),
        ("all_U_le9RR", ("all", "U", ("le", 9, r_chain([("R", False), ("R", True)])))),
        ("all_U_Csucc", ("all", "U", c_and_list(c_succ_items))),
        ("all_U_CD", ("all", "U", c_d)),
    ]

    e_d = c_and_list(
        [
            ("ge", 1, r_chain([("U", False)])),
            ("le", 1, u_r_r_u),
            ("all", "U", ("and", c_box, c_d)),
        ]
    )
    return e_d, top_conjuncts


def check_role_syntax(role, atomic_roles):
    """Validate pure role expression and return (chain_length, uses_nested_inv)."""
    tag = role[0]
    if tag == "r":
        name = role[1]
        if not isinstance(name, str) or name not in atomic_roles:
            raise ValueError("Invalid atomic role: " + repr(name))
        return 1
    if tag == "inv":
        inner = role[1]
        if inner[0] != "r":
            raise ValueError("Non-flat inverse role: " + repr(role))
        return check_role_syntax(inner, atomic_roles)
    if tag == "comp":
        return check_role_syntax(role[1], atomic_roles) + check_role_syntax(role[2], atomic_roles)
    raise ValueError("Forbidden role constructor: " + repr(tag))


def check_concept_syntax(concept, atomic_concepts, atomic_roles, stats):
    """Strictly validate pure ALCN(o, -) syntax and collect metrics."""
    tag = concept[0]
    if tag == "atom":
        name = concept[1]
        if not isinstance(name, str) or name not in atomic_concepts:
            raise ValueError("Invalid atomic concept: " + repr(name))
        stats["concepts_used"].add(name)
        return
    if tag in ("top", "bot"):
        return
    if tag == "not":
        check_concept_syntax(concept[1], atomic_concepts, atomic_roles, stats)
        return
    if tag in ("and", "or"):
        check_concept_syntax(concept[1], atomic_concepts, atomic_roles, stats)
        check_concept_syntax(concept[2], atomic_concepts, atomic_roles, stats)
        return
    if tag in ("all", "some"):
        role = concept[1]
        if not isinstance(role, str) or role not in atomic_roles:
            raise ValueError("Value/existential role must be atomic forward role: " + repr(role))
        stats["vr_roles"].add(role)
        stats["roles_used"].add(role)
        check_concept_syntax(concept[2], atomic_concepts, atomic_roles, stats)
        return
    if tag in ("ge", "le"):
        n = concept[1]
        if type(n) is not int or n < 1:
            raise ValueError("Bound must be positive int (got " + repr(n) + ")")
        length = check_role_syntax(concept[2], atomic_roles)
        collect_role_names(concept[2], stats["roles_used"])
        stats["bounds"].add(n)
        if length > stats["max_len"]:
            stats["max_len"] = length
        return
    raise ValueError("Forbidden concept constructor: " + repr(tag))


def collect_role_names(role, out):
    if role[0] == "r":
        out.add(role[1])
    elif role[0] == "inv":
        collect_role_names(role[1], out)
    elif role[0] == "comp":
        collect_role_names(role[1], out)
        collect_role_names(role[2], out)


def eval_role(role, model):
    tag = role[0]
    if tag == "r":
        return model["roles"].get(role[1], set())
    if tag == "inv":
        sub = eval_role(role[1], model)
        return {(y, x) for (x, y) in sub}
    if tag == "comp":
        left = eval_role(role[1], model)
        right = eval_role(role[2], model)
        by_first = {}
        for k, y in right:
            by_first.setdefault(k, []).append(y)
        out = set()
        for x, k in left:
            if k in by_first:
                for y in by_first[k]:
                    out.add((x, y))
        return out
    raise ValueError("Unknown role tag: " + repr(tag))


def succ_map(rel):
    mp = {}
    for x, y in rel:
        mp.setdefault(x, set()).add(y)
    return mp


def eval_concept(concept, model, role_cache=None):
    if role_cache is None:
        role_cache = {}
    dom = model["dom"]
    tag = concept[0]
    if tag == "atom":
        return model["concepts"].get(concept[1], set()) & dom
    if tag == "top":
        return set(dom)
    if tag == "bot":
        return set()
    if tag == "not":
        return dom - eval_concept(concept[1], model, role_cache)
    if tag == "and":
        return eval_concept(concept[1], model, role_cache) & eval_concept(concept[2], model, role_cache)
    if tag == "or":
        return eval_concept(concept[1], model, role_cache) | eval_concept(concept[2], model, role_cache)
    if tag == "all":
        p = concept[1]
        sub = eval_concept(concept[2], model, role_cache)
        sm = succ_map(model["roles"].get(p, set()))
        return {x for x in dom if sm.get(x, set()) <= sub}
    if tag == "some":
        p = concept[1]
        sub = eval_concept(concept[2], model, role_cache)
        sm = succ_map(model["roles"].get(p, set()))
        return {x for x in dom if sm.get(x, set()) & sub}
    if tag in ("ge", "le"):
        n = concept[1]
        r = concept[2]
        if r not in role_cache:
            role_cache[r] = succ_map(eval_role(r, model))
        sm = role_cache[r]
        if tag == "ge":
            return {x for x in dom if len(sm.get(x, set())) >= n}
        return {x for x in dom if len(sm.get(x, set())) <= n}
    raise ValueError("Unknown concept tag: " + repr(tag))


def make_torus_model(length, dominoes, tiling_fn, marker_override=None):
    """Build the finite periodic L x L torus model (3 | L) mirroring PROOF.md Section 2."""
    assert length >= 3 and wrap(length, 3) == 0
    s = ("s",)
    dom = {s}
    concepts = {}
    roles = {"U": set(), "R": set()}
    for i, j in TYPES:
        concepts[cname_c(i, j)] = set()
        concepts[cname_a(i, j)] = set()
        roles[rname_m(i, j)] = set()
    for p in range(len(dominoes)):
        concepts[cname_d(p)] = set()

    for u in range(length):
        for v in range(length):
            c = ("c", u, v)
            a = ("a", u, v)
            z = ("z", u, v)
            if marker_override is not None and (u, v) in marker_override:
                z = marker_override[(u, v)]
            dom.add(c)
            dom.add(a)
            dom.add(z)
            i = wrap(u, 3)
            j = wrap(v, 3)
            concepts[cname_c(i, j)].add(c)
            concepts[cname_a(i, j)].add(a)
            tile_idx = dominoes.index(tiling_fn(u, v))
            concepts[cname_d(tile_idx)].add(a)
            roles["U"].add((s, c))
            roles[rname_m(i, j)].add((c, z))
            for dx in (0, 1):
                for dy in (0, 1):
                    roles["R"].add((c, ("a", wrap(u + dx, length), wrap(v + dy, length))))
    return {"dom": dom, "concepts": concepts, "roles": roles, "s": s}


def check_lemma_d(model, dominoes, h_rel, v_rel):
    """Verify Lemmas A-D directly on a satisfying model."""
    s = model["s"]
    u_sm = succ_map(model["roles"]["U"])
    r_sm = succ_map(model["roles"]["R"])
    ri_sm = succ_map({(y, x) for (x, y) in model["roles"]["R"]})
    rr_sm = succ_map(eval_role(r_chain([("R", False), ("R", True)]), model))
    cal_c = u_sm[s]
    assert len(cal_c) >= 1

    def tau_c(c):
        hits = [ij for ij in TYPES if c in model["concepts"][cname_c(ij[0], ij[1])]]
        assert len(hits) == 1
        return hits[0]

    def tau_a(a):
        hits = [ij for ij in TYPES if a in model["concepts"][cname_a(ij[0], ij[1])]]
        assert len(hits) == 1
        return hits[0]

    def tile_of(a):
        hits = [p for p in range(len(dominoes)) if a in model["concepts"][cname_d(p)]]
        assert len(hits) == 1
        return dominoes[hits[0]]

    # Lemma B
    for c in cal_c:
        rr = rr_sm[c]
        assert rr <= cal_c and len(rr) == 9
        seen = {tau_c(y) for y in rr}
        assert len(seen) == 9

    def corner(c, dx, dy):
        i, j = tau_c(c)
        target = (add3(i, dx), add3(j, dy))
        hits = [a for a in r_sm[c] if tau_a(a) == target]
        assert len(hits) == 1
        return hits[0]

    def pred_center(a, dx, dy):
        p, q = tau_a(a)
        target = (add3(p, dx), add3(q, dy))
        hits = [c for c in ri_sm[a] if tau_c(c) == target]
        assert len(hits) == 1
        return hits[0]

    # Lemma C + incidence identities (2) and (3)
    cal_a = set()
    for c in cal_c:
        assert len(r_sm[c]) == 4
        cal_a |= r_sm[c]
    for a in cal_a:
        assert ri_sm[a] <= cal_c and len(ri_sm[a]) == 4
        assert corner(pred_center(a, 0, 0), 0, 0) == a
        assert corner(pred_center(a, 2, 0), 1, 0) == a
        assert corner(pred_center(a, 0, 2), 0, 1) == a
        assert corner(pred_center(a, 2, 2), 1, 1) == a
    for c in cal_c:
        assert pred_center(corner(c, 0, 0), 0, 0) == c
        assert pred_center(corner(c, 1, 0), 2, 0) == c
        assert pred_center(corner(c, 0, 1), 0, 2) == c
        assert pred_center(corner(c, 1, 1), 2, 2) == c

    # Lemma D bijections & commutativity + domino matching
    def e_fn(c):
        return pred_center(corner(c, 1, 0), 0, 0)

    def w_fn(c):
        return pred_center(corner(c, 0, 0), 2, 0)

    def n_fn(c):
        return pred_center(corner(c, 0, 1), 0, 0)

    def s_fn(c):
        return pred_center(corner(c, 0, 0), 0, 2)

    for c in cal_c:
        assert w_fn(e_fn(c)) == c and e_fn(w_fn(c)) == c
        assert s_fn(n_fn(c)) == c and n_fn(s_fn(c)) == c
        d = pred_center(corner(c, 1, 1), 0, 0)
        assert n_fn(e_fn(c)) == d and e_fn(n_fn(c)) == d
        t0 = tile_of(corner(c, 0, 0))
        t_e = tile_of(corner(e_fn(c), 0, 0))
        t_n = tile_of(corner(n_fn(c), 0, 0))
        assert (t0, t_e) in h_rel
        assert (t0, t_n) in v_rel


def eval_named_conjuncts(top_conjuncts, model):
    cache = {}
    s = model["s"]
    status = {}
    for name, formula in top_conjuncts:
        status[name] = s in eval_concept(formula, model, cache)
    return status


def add_torus_copy(dom, concepts, roles, tag, length, dominoes, tiling_fn):
    """Add an independent valid L x L torus copy with start s_tag and return (s_tag, centers_by_ij)."""
    s2 = ("s", tag)
    dom.add(s2)
    centers = {}
    for u in range(length):
        for v in range(length):
            c = ("c", tag, u, v)
            a = ("a", tag, u, v)
            z = ("z", tag, u, v)
            dom.add(c)
            dom.add(a)
            dom.add(z)
            i = wrap(u, 3)
            j = wrap(v, 3)
            concepts[cname_c(i, j)].add(c)
            concepts[cname_a(i, j)].add(a)
            concepts[cname_d(dominoes.index(tiling_fn(u, v)))].add(a)
            roles["U"].add((s2, c))
            roles[rname_m(i, j)].add((c, z))
            centers[(i, j)] = c
            for dx in (0, 1):
                for dy in (0, 1):
                    roles["R"].add((c, ("a", tag, wrap(u + dx, length), wrap(v + dy, length))))
    return s2, centers


def main():
    # --- 1. Syntax & metrics check ---
    dom1 = ["a"]
    h1 = {("a", "a")}
    v1 = {("a", "a")}
    e_d1, conj1 = build_e_d(dom1, h1, v1)
    atomic_roles = {"U", "R"} | {rname_m(i, j) for (i, j) in TYPES}
    atomic_concepts1 = {cname_c(i, j) for (i, j) in TYPES} | {cname_a(i, j) for (i, j) in TYPES} | {cname_d(0)}
    stats = {"concepts_used": set(), "roles_used": set(), "vr_roles": set(), "bounds": set(), "max_len": 0}
    check_concept_syntax(e_d1, atomic_concepts1, atomic_roles, stats)
    assert len(atomic_roles) == 11
    assert len(stats["roles_used"]) == 11
    assert stats["vr_roles"] == {"U", "R"}
    assert stats["bounds"] == {1, 4, 9}
    assert stats["max_len"] == 5
    assert len(stats["concepts_used"]) == 19

    # Negative syntax checks
    bad_concepts = [
        ("all", ("inv", "R"), ("atom", "C_00")),
        ("some", ("comp", "R", "U"), ("atom", "C_00")),
        ("ge", 0, r_chain([("R", False)])),
        ("le", 0, r_chain([("R", False)])),
        ("ge", 1, ("inv", ("comp", ("r", "R"), ("r", "U")))),
    ]
    for bc in bad_concepts:
        rejected = False
        try:
            check_concept_syntax(bc, atomic_concepts1, atomic_roles, {"concepts_used": set(), "roles_used": set(), "vr_roles": set(), "bounds": set(), "max_len": 0})
        except ValueError:
            rejected = True
        assert rejected, "Syntax validator failed to reject: " + repr(bc)

    # Also validate D2 and D3 concepts
    dom2 = ["a", "b"]
    h2 = {("a", "b"), ("b", "a")}
    v2 = {("a", "b"), ("b", "a")}
    e_d2, conj2 = build_e_d(dom2, h2, v2)
    ac2 = {cname_c(i, j) for (i, j) in TYPES} | {cname_a(i, j) for (i, j) in TYPES} | {cname_d(0), cname_d(1)}
    check_concept_syntax(e_d2, ac2, atomic_roles, {"concepts_used": set(), "roles_used": set(), "vr_roles": set(), "bounds": set(), "max_len": 0})

    dom3 = ["0", "1", "2"]
    h3 = {("0", "1"), ("1", "2"), ("2", "0")}
    v3 = {("0", "0"), ("1", "1"), ("2", "2")}
    e_d3, conj3 = build_e_d(dom3, h3, v3)
    ac3 = {cname_c(i, j) for (i, j) in TYPES} | {cname_a(i, j) for (i, j) in TYPES} | {cname_d(0), cname_d(1), cname_d(2)}
    check_concept_syntax(e_d3, ac3, atomic_roles, {"concepts_used": set(), "roles_used": set(), "vr_roles": set(), "bounds": set(), "max_len": 0})

    # --- 2. Soundness tests on finite periodic torus models ---
    m1 = make_torus_model(3, dom1, lambda u, v: "a")
    assert len(m1["dom"]) == 28
    assert m1["s"] in eval_concept(e_d1, m1)
    assert all(eval_named_conjuncts(conj1, m1).values())
    check_lemma_d(m1, dom1, h1, v1)

    m2 = make_torus_model(6, dom2, lambda u, v: "a" if wrap(u + v, 2) == 0 else "b")
    assert len(m2["dom"]) == 109
    assert m2["s"] in eval_concept(e_d2, m2)
    assert all(eval_named_conjuncts(conj2, m2).values())
    check_lemma_d(m2, dom2, h2, v2)

    m3 = make_torus_model(3, dom3, lambda u, v: str(wrap(u, 3)))
    assert len(m3["dom"]) == 28
    assert m3["s"] in eval_concept(e_d3, m3)
    assert all(eval_named_conjuncts(conj3, m3).values())
    check_lemma_d(m3, dom3, h3, v3)

    # Harmless marker reuse: z_{0,0} = s still satisfies E_D
    m1_reuse_s = make_torus_model(3, dom1, lambda u, v: "a", marker_override={(0, 0): ("s",)})
    assert len(m1_reuse_s["dom"]) == 27
    assert m1_reuse_s["s"] in eval_concept(e_d1, m1_reuse_s)
    check_lemma_d(m1_reuse_s, dom1, h1, v1)

    # Harmful marker collision: z_{0,0} = z_{1,0} fails (<= 1 R o R^- o M_kl o M_kl^-)
    m1_collide = make_torus_model(3, dom1, lambda u, v: "a", marker_override={(0, 0): ("z", 1, 0)})
    m1_collide["roles"][rname_m(0, 0)].add((("c", 1, 0), ("z", 1, 0)))
    st_col = eval_named_conjuncts(conj1, m1_collide)
    assert m1_collide["s"] not in eval_concept(e_d1, m1_collide)
    assert not st_col["all_U_Cnbr_le"]

    # --- 3. Non-tileable domino systems fail on 3x3 torus ---
    e_bad1, conj_bad1 = build_e_d(["a"], set(), {("a", "a")})
    m_bad1 = make_torus_model(3, ["a"], lambda u, v: "a")
    assert m_bad1["s"] not in eval_concept(e_bad1, m_bad1)
    assert not eval_named_conjuncts(conj_bad1, m_bad1)["all_U_CD"]

    dom_b2 = ["a", "b"]
    h_b2 = {("a", "b")}
    v_b2 = {("a", "a"), ("b", "b")}
    e_bad2, _ = build_e_d(dom_b2, h_b2, v_b2)
    for mask in range(512):
        def col_fn(u, v, mk=mask):
            idx = u * 3 + v
            return "b" if ((mk >> idx) & 1) else "a"
        mb = make_torus_model(3, dom_b2, col_fn)
        assert mb["s"] not in eval_concept(e_bad2, mb)

    # --- 4. Adversarial mutation tests ---
    # 4a. Drop (<= 1 R o R^- o M_kl o M_kl^-): 43-element non-grid split-y cheat
    s_cheat1 = ("s",)
    dom_c1 = {s_cheat1}
    concepts_c1 = {cname_c(i, j): set() for (i, j) in TYPES}
    concepts_c1.update({cname_a(i, j): set() for (i, j) in TYPES})
    concepts_c1[cname_d(0)] = set()
    roles_c1 = {"U": set(), "R": set()}
    roles_c1.update({rname_m(i, j): set() for (i, j) in TYPES})
    # Add valid 3x3 torus copy under s2 (28 elems: 1 s2 + 9 c + 9 a + 9 z)
    _, t_centers = add_torus_copy(dom_c1, concepts_c1, roles_c1, "T", 3, dom1, lambda u, v: "a")
    # Real center c00 under s_cheat1 with z00 + 4 corners (6 elems) + 8 fake y_kl (8 elems) = 43 total
    c00 = ("c00",)
    dom_c1.add(c00)
    concepts_c1[cname_c(0, 0)].add(c00)
    roles_c1["U"].add((s_cheat1, c00))
    z00 = ("z00",)
    dom_c1.add(z00)
    roles_c1[rname_m(0, 0)].add((c00, z00))
    a_corners = {}
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):
        ak = ("a0", dx, dy)
        dom_c1.add(ak)
        concepts_c1[cname_a(dx, dy)].add(ak)
        concepts_c1[cname_d(0)].add(ak)
        roles_c1["R"].add((c00, ak))
        a_corners[(dx, dy)] = ak
    for k, l in TYPES:
        if (k, l) != (0, 0):
            yk = ("y", k, l)
            dom_c1.add(yk)
            # Connect yk to every corner whose N^- needs (k, l), and always to a00
            attached = False
            for (dx, dy), ak in a_corners.items():
                if (k, l) in n_minus(dx, dy):
                    roles_c1["R"].add((yk, ak))
                    attached = True
            if not attached:
                roles_c1["R"].add((yk, a_corners[(0, 0)]))
            # Share z_T_{k,l} with torus center t_centers[(k, l)] so yk != y'_kl!
            roles_c1[rname_m(k, l)].add((yk, ("z", "T", k, l)))
    assert len(dom_c1) == 43
    m_cheat1 = {"dom": dom_c1, "concepts": concepts_c1, "roles": roles_c1, "s": s_cheat1}
    st1 = eval_named_conjuncts(conj1, m_cheat1)
    assert not st1["all_U_Cnbr_le"]
    assert all(val for name, val in st1.items() if name != "all_U_Cnbr_le"), st1
    assert s_cheat1 not in eval_concept(e_d1, m_cheat1)

    # 4b. Drop (<= 1 U o R o R^- o U^-): 29-element detached-s' cheat
    m_cheat2 = make_torus_model(3, dom1, lambda u, v: "a")
    s2 = ("s2",)
    m_cheat2["dom"].add(s2)
    old_u = set(m_cheat2["roles"]["U"])
    m_cheat2["roles"]["U"] = {(("s",), ("c", 0, 0))} | {(s2, y) for (_, y) in old_u if y != ("c", 0, 0)}
    m_cheat2["s"] = ("s",)
    assert len(m_cheat2["dom"]) == 29
    st2 = eval_named_conjuncts(conj1, m_cheat2)
    assert not st2["le_URRU"]
    assert all(val for name, val in st2.items() if name != "le_URRU"), st2
    assert m_cheat2["s"] not in eval_concept(e_d1, m_cheat2)

    # 4c. Drop C_mark: 7-element model of non-tileable D_pair = ({a, b}, {(a,b)}, {(a,b)})
    dom_pair = ["a", "b"]
    h_pair = {("a", "b")}
    v_pair = {("a", "b")}
    e_pair, conj_pair = build_e_d(dom_pair, h_pair, v_pair)
    s3 = ("s",)
    c3 = ("c",)
    z3 = ("z",)
    a3 = {(dx, dy): ("a", dx, dy) for dx in (0, 1) for dy in (0, 1)}
    dom_c3 = {s3, c3, z3} | set(a3.values())
    assert len(dom_c3) == 7
    concepts_c3 = {cname_c(i, j): set() for (i, j) in TYPES}
    concepts_c3.update({cname_a(i, j): set() for (i, j) in TYPES})
    concepts_c3[cname_c(0, 0)].add(c3)
    concepts_c3[cname_d(0)] = {a3[(0, 0)]}
    concepts_c3[cname_d(1)] = {a3[(1, 0)], a3[(0, 1)], a3[(1, 1)]}
    roles_c3 = {"U": {(s3, c3)}, "R": {(c3, ak) for ak in a3.values()}}
    for (dx, dy), ak in a3.items():
        concepts_c3[cname_a(dx, dy)].add(ak)
    for k, l in TYPES:
        roles_c3[rname_m(k, l)] = {(c3, z3)}
    m_cheat3 = {"dom": dom_c3, "concepts": concepts_c3, "roles": roles_c3, "s": s3}
    st3 = eval_named_conjuncts(conj_pair, m_cheat3)
    assert not st3["all_U_Cmark"]
    assert all(val for name, val in st3.items() if name != "all_U_Cmark"), st3
    assert s3 not in eval_concept(e_pair, m_cheat3)

    print("PASS: syntax (11 roles, 18+|D| concepts, max_len=5, bounds={1,4,9}), neg_syntax=5, torus=3 (D1=28, D2=109, D3=28), reuse_s=OK, collide=FAIL, bad1=FAIL, bad2_all512=FAIL, cheat_split_y_43=CAUGHT, cheat_detached_s2_29=CAUGHT, cheat_no_mark_7=CAUGHT")


if __name__ == "__main__":
    main()
