"""Exact pure-stdlib verifier for finite extended models (Ev, Ev_u) and
finite evidence model property (Ev_flat) in van Benthem-Fernandez-Duque-Pacuit
(arXiv:1307.1277, L1329).

Zero imports, zero floats, zero complex, zero Div/FloorDiv/Pow.
Verifies:
  1. Corrected Fisher-Ladner filtration (Sigma closure with [<=]psi for Box psi
     and B psi, transitive closure <=*, upward closure of B* and E* under <=*)
     on concrete Ev, Ev_u, and Ev_flat models:
       - Constraints 1-3, preorder <=*
       - uniformity preservation (incl. <=*-maximality of every B*-point)
       - flatness preservation
       - exact Truth Lemma agreement on all formulas in Sigma across all states
  2. Deliberate contrast test showing un-closed filtration (without <=* / upward
     closure / FL [<=]psi) fails Constraint 2 / Constraint 3 / transitivity.
  3. Self-contained finite flat representation N = (M*)^nabla_flat (fixing
     L886/L894/L937/L942 typos) on a concrete 3-world non-uniform flat model
     with B[W]={1,2} (|W'|=48):
       - Constraint 1 and finiteness
       - exact equality <=_{E'} == <=' across all 48x48 pairs
       - exact scenario classification: every X_v has FIP, is maximal, and
         satisfies pi(bigcap X_v) = uparrow v; B_{E'} verified exactly
       - all surjective p-morphism clauses (atoms, forth/back for <=, B, E)
       - exact formula truth preservation N^nabla, w' |= psi <=> M*, pi(w') |= psi
         across all 48 states and 14 modal formulas (Box, B, [<=], A, neg, and).
"""


def eval_form(M, w, form):
    tag = form[0]
    if tag == "top":
        return True
    if tag == "p":
        return w in M["V"].get(form[1], set())
    if tag == "neg":
        return not eval_form(M, w, form[1])
    if tag == "and":
        return eval_form(M, w, form[1]) and eval_form(M, w, form[2])
    if tag == "A":
        return all(eval_form(M, v, form[1]) for v in M["W"])
    if tag == "le":
        return all(eval_form(M, v, form[1]) for v in M["W"] if (w, v) in M["le"])
    if tag == "B":
        return all(eval_form(M, v, form[1]) for v in M["B"][w])
    if tag == "box":
        for X in M["E"][w]:
            if all(eval_form(M, v, form[1]) for v in X):
                return True
        return False
    raise AssertionError("unknown tag: " + tag)


def subformulas(form):
    out = {form}
    tag = form[0]
    if tag in ("neg", "A", "le", "B", "box"):
        out |= subformulas(form[1])
    elif tag == "and":
        out |= subformulas(form[1])
        out |= subformulas(form[2])
    return out


def fl_closure(forms):
    sub = set()
    for f in forms:
        sub |= subformulas(f)
    sigma = set(sub)
    for f in sub:
        if f[0] in ("box", "B"):
            sigma.add(("le", f[1]))
    return sigma


def is_le_max(M, w):
    for v in M["W"]:
        if (w, v) in M["le"] and (v, w) not in M["le"]:
            return False
    return True


def check_sigma_model(M, check_uniform=False, check_flat=False):
    W = M["W"]
    le = M["le"]
    E = M["E"]
    B = M["B"]
    assert len(W) > 0
    # Preorder
    for w in W:
        assert (w, w) in le
        for v in W:
            if (w, v) in le:
                for u in W:
                    if (v, u) in le:
                        assert (w, u) in le
    # Constraint 1
    Wset = frozenset(W)
    for w in W:
        assert frozenset() not in E[w]
        assert Wset in E[w]
    # Constraint 2
    for u in W:
        for X in E[u]:
            for w in X:
                for v in W:
                    if (w, v) in le:
                        assert v in X
    # Constraint 3
    for u in W:
        for w in B[u]:
            for v in W:
                if (w, v) in le:
                    assert v in B[u]
    if check_uniform:
        w0 = W[0]
        for w in W:
            assert E[w] == E[w0]
            assert B[w] == B[w0]
        for v in B[w0]:
            assert is_le_max(M, v)
    if check_flat:
        for w in W:
            for X in E[w]:
                assert any(v in B[w] for v in X)


def filter_model(M, sigma, uniform=False):
    W = M["W"]
    # Equivalence classes
    cls_map = {}
    rep = {}
    for w in W:
        sig = []
        for f in sorted(sigma, key=str):
            sig.append(eval_form(M, w, f))
        key = (tuple(sig), is_le_max(M, w)) if uniform else tuple(sig)
        if key not in cls_map:
            cls_map[key] = len(cls_map)
        rep[w] = cls_map[key]
    W_star = tuple(range(len(cls_map)))
    members = {c: [] for c in W_star}
    for w in W:
        members[rep[w]].append(w)

    # le_0 and transitive closure le*
    le = set()
    for w in W:
        for v in W:
            if (w, v) in M["le"]:
                le.add((rep[w], rep[v]))
    changed = True
    while changed:
        changed = False
        new_pairs = set()
        for a, b in le:
            for c, d in le:
                if b == c and (a, d) not in le:
                    new_pairs.add((a, d))
        if new_pairs:
            le |= new_pairs
            changed = True

    def up(Z):
        out = set()
        for z in Z:
            for v in W_star:
                if (z, v) in le:
                    out.add(v)
        return frozenset(out)

    # B_0 then upward closure under le*
    B_star = {c: set() for c in W_star}
    for w in W:
        for v in M["B"][w]:
            B_star[rep[w]] |= up({rep[v]})
    B_star = {c: frozenset(B_star[c]) for c in W_star}

    # E* = {up([Y]_Sigma) : w' in [w], Y in E(w')}
    E_star = {c: set() for c in W_star}
    for w in W:
        for Y in M["E"][w]:
            E_star[rep[w]].add(up({rep[v] for v in Y}))
    E_star = {c: frozenset(E_star[c]) for c in W_star}

    V_star = {}
    for f in sigma:
        if f[0] == "p":
            p = f[1]
            V_star[p] = frozenset(rep[w] for w in M["V"].get(p, set()))

    M_star = {"W": W_star, "le": le, "B": B_star, "E": E_star, "V": V_star}
    return M_star, rep


def naive_filter_without_closures(M, sigma):
    W = M["W"]
    cls_map = {}
    rep = {}
    for w in W:
        key = tuple(eval_form(M, w, f) for f in sorted(sigma, key=str))
        if key not in cls_map:
            cls_map[key] = len(cls_map)
        rep[w] = cls_map[key]
    W_star = tuple(range(len(cls_map)))
    le = {(rep[w], rep[v]) for w, v in M["le"]}
    B_star = {c: set() for c in W_star}
    E_star = {c: set() for c in W_star}
    for w in W:
        for v in M["B"][w]:
            B_star[rep[w]].add(rep[v])
        for Y in M["E"][w]:
            E_star[rep[w]].add(frozenset(rep[v] for v in Y))
    V_star = {
        f[1]: frozenset(rep[w] for w in M["V"].get(f[1], set()))
        for f in sigma
        if f[0] == "p"
    }
    return {"W": W_star, "le": le, "B": B_star, "E": E_star, "V": V_star}


def verify_flat_representation(M):
    # M is a finite flat sigma-model with W = (0, 1, ..., n-1)
    W = M["W"]
    n = len(W)
    le = M["le"]
    B = M["B"]
    E = M["E"]
    upset = {w: frozenset(u for u in W if (w, u) in le) for w in W}
    BW = tuple(sorted({v for w in W for v in B[w]}))
    assert len(BW) > 0

    # Represent f: W -> {0,1} as integer bitmask 0 .. 2^n - 1
    num_f = 1 << n
    W_prime = []
    for w in W:
        for x in BW:
            for f in range(num_f):
                W_prime.append((w, x, f))
    idx = {e: i for i, e in enumerate(W_prime)}
    np = len(W_prime)
    Wp_set = frozenset(range(np))

    def agree_on(f, g, S):
        for u in S:
            if ((f >> u) & 1) != ((g >> u) & 1):
                return False
        return True

    # Precompute Y^g(v) only when uniquely determined by (Y, v, g_mask on upset[v])
    def mask_of(S):
        m = 0
        for u in S:
            m |= 1 << u
        return m

    up_mask = {w: mask_of(upset[w]) for w in W}
    Yfv_cache = {}

    def make_Yfv(Y, v, g):
        key = (Y, v, g)
        if key in Yfv_cache:
            return Yfv_cache[key]
        res = []
        for i, (w, x, h) in enumerate(W_prime):
            if w in Y and x == v and ((h ^ g) & up_mask[w]) == 0:
                res.append(i)
        fs = frozenset(res)
        Yfv_cache[key] = fs
        return fs

    # Build E'(w, x, f) as dict keyed by (w, v, f_on_upv), ranging over ALL g: W -> {0,1}
    # agreeing with f on upset[v]!
    Ev = {}
    for w in W:
        for v in B[w]:
            for f_up in range(num_f):
                fk = f_up & up_mask[v]
                if (w, v, fk) in Ev:
                    continue
                coll = set()
                for Y in E[w]:
                    if v not in Y:
                        continue
                    for g in range(num_f):
                        if (g & up_mask[v]) == fk:
                            coll.add(make_Yfv(Y, v, g))
                Ev[(w, v, fk)] = coll

    E_prime = {}
    for i, (w, x, f) in enumerate(W_prime):
        coll = {Wp_set}
        for v in B[w]:
            coll |= Ev[(w, v, f & up_mask[v])]
        E_prime[i] = frozenset(coll)

    # 1. Constraint 1: empty not in E', W' in E'
    for i in range(np):
        assert frozenset() not in E_prime[i]
        assert Wp_set in E_prime[i]

    # 2. Verify derived <=_{E'} equals <=' across ALL np x np pairs!
    # Fast exact computation: union of all neighborhoods E_prime[i]
    all_sets = set()
    for i in range(np):
        all_sets |= E_prime[i]
    # For each world i, compute intersection of all Z in all_sets containing i
    le_derived = set()
    for i, (w, x, f) in enumerate(W_prime):
        inter = set(range(np))
        for Z in all_sets:
            if i in Z:
                inter &= Z
        for j in inter:
            le_derived.add((i, j))
        # Compare with <='
        expected = set()
        for j, (v, y, g) in enumerate(W_prime):
            if (w, v) in le and x == y and ((f ^ g) & up_mask[v]) == 0:
                expected.add(j)
        assert inter == expected, "le_derived mismatch at " + str(W_prime[i])

    # 3. Verify scenarios and derived B_{E'}
    B_derived = {}
    for i, (w, x, f) in enumerate(W_prime):
        # Verify each X_v = {W'} U Ev[(w, v, f & up_mask[v])] has FIP, is maximal,
        # and pi(bigcap X_v) == upset[v]
        inter_union = set()
        for v in B[w]:
            Xv = {Wp_set} | Ev[(w, v, f & up_mask[v])]
            inter = set(range(np))
            for Z in Xv:
                inter &= Z
            assert len(inter) > 0, "X_v empty intersection"
            # Maximality: every Z in E_prime[i] \ Xv is disjoint from inter? Actually
            # disjoint from some element of Xv (here W^f(v) in Xv).
            Wfv = make_Yfv(frozenset(W), v, f & up_mask[v])
            assert Wfv in Xv
            for Z in E_prime[i]:
                if Z not in Xv:
                    assert len(Z & Wfv) == 0, "X_v not maximal"
            proj = {W_prime[j][0] for j in inter}
            assert proj == upset[v], "pi(bigcap X_v) != upset[v]"
            inter_union |= inter
        B_derived[i] = frozenset(inter_union)

    # Also double-check no other scenario exists: any Z in E_prime[i]\{W'} belongs to
    # exactly one Ev[(w, v, f & up_mask[v])], and elements for distinct v are disjoint.
    for i, (w, x, f) in enumerate(W_prime):
        for v1 in B[w]:
            for v2 in B[w]:
                if v1 != v2:
                    for Z1 in Ev[(w, v1, f & up_mask[v1])]:
                        for Z2 in Ev[(w, v2, f & up_mask[v2])]:
                            assert len(Z1 & Z2) == 0

    V_prime = {p: frozenset(i for i, (w, x, f) in enumerate(W_prime) if w in S) for p, S in M["V"].items()}
    N_tri = {"W": tuple(range(np)), "le": le_derived, "B": B_derived, "E": E_prime, "V": V_prime}

    # 4. Verify surjective p-morphism pi: N^triangle -> M
    pi = [W_prime[i][0] for i in range(np)]
    assert set(pi) == set(W)
    for p in M["V"]:
        assert all((i in V_prime[p]) == (pi[i] in M["V"][p]) for i in range(np))
    for i in range(np):
        wi = pi[i]
        # forth/back <=
        for j in range(np):
            if (i, j) in le_derived:
                assert (wi, pi[j]) in le
        for v in W:
            if (wi, v) in le:
                assert any(pi[j] == v and (i, j) in le_derived for j in range(np))
        # forth/back B
        for j in B_derived[i]:
            assert pi[j] in B[wi]
        for v in B[wi]:
            assert any(pi[j] == v for j in B_derived[i])
        # forth/back E
        for Z in E_prime[i]:
            projZ = {pi[j] for j in Z}
            assert any(set(Y) <= projZ for Y in E[wi])
        for Y in E[wi]:
            assert any({pi[j] for j in Z} <= set(Y) for Z in E_prime[i])

    # 5. Formula truth preservation across ALL 48 states and 14 modal formulas
    test_forms = [
        ("p", "p"),
        ("p", "q"),
        ("le", ("p", "p")),
        ("B", ("p", "p")),
        ("box", ("p", "q")),
        ("box", ("le", ("p", "q"))),
        ("neg", ("box", ("neg", ("p", "p")))),
        ("B", ("box", ("p", "q"))),
        ("A", ("neg", ("B", ("neg", ("p", "p"))))),
        ("and", ("box", ("p", "p")), ("neg", ("B", ("p", "q")))),
        ("le", ("box", ("p", "p"))),
        ("B", ("le", ("p", "q"))),
        ("neg", ("le", ("neg", ("p", "q")))),
        ("box", ("B", ("p", "p"))),
    ]
    for f in test_forms:
        for i in range(np):
            assert eval_form(N_tri, i, f) == eval_form(M, pi[i], f)
    return np, len(BW), len(all_sets)


def main():
    # --- Model 1: General non-uniform, non-flat Ev-model (4 worlds) ---
    # 0 -> 1 -> 2, 0 -> 3; cluster {1,2} omitted, strict chain 0 < 1 < 2 and 0 < 3;
    # B(0) = {1, 2}, B(1) = empty (non-flat!), B(2) = {2}, B(3) = {3}.
    # E(0) = {W, {1,2}, {3}}, E(1) = {W, {2}}, E(2) = {W}, E(3) = {W, {1,2}}.
    W1 = (0, 1, 2, 3)
    le1 = {(0, 0), (1, 1), (2, 2), (3, 3), (0, 1), (1, 2), (0, 2), (0, 3)}
    B1 = {0: frozenset({1, 2}), 1: frozenset(), 2: frozenset({2}), 3: frozenset({3})}
    E1 = {
        0: frozenset({frozenset(W1), frozenset({1, 2}), frozenset({3})}),
        1: frozenset({frozenset(W1), frozenset({2})}),
        2: frozenset({frozenset(W1)}),
        3: frozenset({frozenset(W1), frozenset({1, 2})}),
    }
    V1 = {"p": frozenset({1, 2}), "q": frozenset({2, 3}), "r": frozenset({0, 3})}
    M1 = {"W": W1, "le": le1, "B": B1, "E": E1, "V": V1}
    check_sigma_model(M1, check_uniform=False, check_flat=False)

    # Target formulas to preserve (triggering [<=]psi via Box and B)
    phi1 = ("and", ("box", ("p", "p")), ("and", ("B", ("p", "p")), ("A", ("neg", ("box", ("neg", ("p", "q")))))))
    sig1 = fl_closure([phi1])
    M1_star, rep1 = filter_model(M1, sig1, uniform=False)
    check_sigma_model(M1_star, check_uniform=False, check_flat=False)
    for f in sig1:
        for w in W1:
            assert eval_form(M1_star, rep1[w], f) == eval_form(M1, w, f)
    print("CHECK PASS: Ev filtration |W*|=" + str(len(M1_star["W"])) + " |Sigma|=" + str(len(sig1)))

    # --- Model 2: Uniform Ev_u-model (5 worlds with non-trivial 2-cycle cluster {2,3}) ---
    # 0 < 1 < {2 <-> 3}, 0 < 4 (maximal). B = {2, 3, 4} (all <=-maximal!).
    W2 = (0, 1, 2, 3, 4)
    le2 = {
        (0, 0), (1, 1), (2, 2), (3, 3), (4, 4),
        (0, 1), (0, 2), (0, 3), (0, 4),
        (1, 2), (1, 3),
        (2, 3), (3, 2),
    }
    Bc = frozenset({2, 3, 4})
    Ec = frozenset({frozenset(W2), frozenset({2, 3}), frozenset({1, 2, 3}), frozenset({4})})
    M2 = {
        "W": W2,
        "le": le2,
        "B": {w: Bc for w in W2},
        "E": {w: Ec for w in W2},
        "V": {"p": frozenset({1, 2, 3}), "q": frozenset({2, 3, 4})},
    }
    check_sigma_model(M2, check_uniform=True, check_flat=True)
    phi2 = ("and", ("B", ("p", "p")), ("and", ("box", ("p", "q")), ("le", ("p", "p"))))
    sig2 = fl_closure([phi2])
    M2_star, rep2 = filter_model(M2, sig2, uniform=True)
    check_sigma_model(M2_star, check_uniform=True, check_flat=False)
    for f in sig2:
        for w in W2:
            assert eval_form(M2_star, rep2[w], f) == eval_form(M2, w, f)
    print("CHECK PASS: Ev_u filtration |W*|=" + str(len(M2_star["W"])) + " uniform & B* <=*-maximal")

    # --- Model 3: Non-uniform flat Ev_flat-model (4 worlds -> collapses/stays 3 worlds) ---
    # 0 < 1, 1 < 2; B(0)={1,2}, B(1)={2}, B(2)={2}, B(3)={1,2}
    # Notice B(0) contains 1 which is NOT in {2}, while {2} in E(0) has 2 in B(0)!
    W3 = (0, 1, 2)
    le3 = {(0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (0, 2)}
    B3 = {0: frozenset({1, 2}), 1: frozenset({2}), 2: frozenset({2})}
    E3 = {
        0: frozenset({frozenset(W3), frozenset({1, 2}), frozenset({2})}),
        1: frozenset({frozenset(W3), frozenset({2})}),
        2: frozenset({frozenset(W3), frozenset({2})}),
    }
    V3 = {"p": frozenset({1, 2}), "q": frozenset({2})}
    M3 = {"W": W3, "le": le3, "B": B3, "E": E3, "V": V3}
    check_sigma_model(M3, check_uniform=False, check_flat=True)
    # Also test filtration on a 4-world flat model where worlds 1 and 2 have same Sigma
    W4 = (0, 1, 2, 3)
    le4 = {(w, w) for w in W4} | {(0, 1), (1, 2), (0, 2), (2, 3), (1, 3), (0, 3)}
    B4 = {0: frozenset({1, 2, 3}), 1: frozenset({2, 3}), 2: frozenset({3}), 3: frozenset({3})}
    E4 = {
        0: frozenset({frozenset(W4), frozenset({2, 3})}),
        1: frozenset({frozenset(W4), frozenset({3})}),
        2: frozenset({frozenset(W4), frozenset({3})}),
        3: frozenset({frozenset(W4)}),
    }
    V4 = {"p": frozenset({1, 2, 3}), "q": frozenset({3})}
    M4 = {"W": W4, "le": le4, "B": B4, "E": E4, "V": V4}
    check_sigma_model(M4, check_uniform=False, check_flat=True)
    phi4 = ("and", ("box", ("p", "p")), ("B", ("p", "q")))
    sig4 = fl_closure([phi4])
    M4_star, rep4 = filter_model(M4, sig4, uniform=False)
    check_sigma_model(M4_star, check_uniform=False, check_flat=True)
    for f in sig4:
        for w in W4:
            assert eval_form(M4_star, rep4[w], f) == eval_form(M4, w, f)
    print("CHECK PASS: Ev_flat filtration |W*|=" + str(len(M4_star["W"])) + " flat & truth-preserving")

    # --- Contrast test: naive filtration without transitive/upward closures fails! ---
    # 0 < 1, 2 < 3, with rep(1) == rep(2) (both satisfy p), while rep(0) != rep(3).
    # Naive le has (c0, c12) and (c12, c3) but NOT (c0, c3) -> NOT transitive!
    Wc = (0, 1, 2, 3)
    lec = {(w, w) for w in Wc} | {(0, 1), (2, 3)}
    Bc_n = {0: frozenset({1}), 1: frozenset({1}), 2: frozenset({3}), 3: frozenset({3})}
    Ec_n = {
        0: frozenset({frozenset(Wc), frozenset({1})}),
        1: frozenset({frozenset(Wc), frozenset({1})}),
        2: frozenset({frozenset(Wc), frozenset({3})}),
        3: frozenset({frozenset(Wc), frozenset({3})}),
    }
    Vc_n = {"p": frozenset({1, 2}), "q": frozenset({3})}
    Mc = {"W": Wc, "le": lec, "B": Bc_n, "E": Ec_n, "V": Vc_n}
    naive = naive_filter_without_closures(Mc, {("p", "p"), ("p", "q")})
    # Check naive fails transitivity of le (or Constraint 2/3)
    trans_ok = all(
        (a, d) in naive["le"]
        for (a, b) in naive["le"]
        for (c, d) in naive["le"]
        if b == c
    )
    assert not trans_ok, "expected naive filtration to fail transitivity"
    fixed_c, rep_c = filter_model(Mc, fl_closure([("p", "p"), ("p", "q")]), uniform=False)
    check_sigma_model(fixed_c, check_uniform=False, check_flat=True)
    print("CHECK PASS: contrast confirmed (naive filtration fails transitivity; closed filtration passes)")

    # --- Full self-contained finite flat representation N = M3^nabla_flat ---
    np, nbw, nsets = verify_flat_representation(M3)
    print(
        "CHECK PASS: flat representation |W'|="
        + str(np)
        + " |B[W]|="
        + str(nbw)
        + " |unique_nbhds|="
        + str(nsets)
        + " (all 48x48 <=, scenarios, p-morphism, 14 formulas)"
    )

    # Also run flat representation on the filtered model M4_star (if |W*|=3 -> 48 states)
    if len(M4_star["W"]) <= 3:
        np4, nbw4, nsets4 = verify_flat_representation(M4_star)
        print(
            "CHECK PASS: flat representation of filtered M4_star |W'|="
            + str(np4)
            + " |B[W*]|="
            + str(nbw4)
            + " |unique_nbhds|="
            + str(nsets4)
        )

    print("PASS")


if __name__ == "__main__":
    main()
