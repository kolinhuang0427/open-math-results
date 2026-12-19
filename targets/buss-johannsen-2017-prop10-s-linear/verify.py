"""Standalone zero-float verification of Theorem 1 & Corollaries 1-2 (Buss-Johannsen Prop. 10 for s-linear)."""

import random


def build_gamma_star_y(Gamma, y_var):
    """Definition 9 of Buss-Johannsen (2016/2017): Gamma^{*y}."""
    lits = {l for cl in Gamma for l in cl}
    assert y_var not in lits and -y_var not in lits
    G_star = set(Gamma)
    for a in lits:
        G_star.add(frozenset([a, y_var]))
    for cl in Gamma:
        G_star.add(cl | frozenset([-y_var]))
    return G_star


def verify_general_derivation(Gamma_set, P_clauses, P_parents, target_C):
    """Verify P is a valid general resolution derivation of target_C from Gamma."""
    assert len(P_clauses) == len(P_parents) >= 1
    assert P_clauses[-1] == target_C
    for k, (C, par) in enumerate(zip(P_clauses, P_parents)):
        assert not any(-x in C for x in C), f"Tautology in P at {k}: {C}"
        if par is None:
            assert C in Gamma_set, f"Leaf {C} not in Gamma"
        else:
            i, j, p = par
            assert 0 <= i < k and 0 <= j < k
            Ci, Cj = P_clauses[i], P_clauses[j]
            assert p in Ci and -p in Cj
            assert ((Ci - {p}) | (Cj - {-p})) == C
    return True


def verify_s_linear(G_star_set, proof, target_C, exact=False):
    """Strict independent verifier of Buss-Johannsen Definition 2 (s-linear resolution)."""
    assert len(proof) >= 1
    assert proof[0] in G_star_set, f"Start clause {proof[0]} not in Gamma^*y"
    if exact:
        assert proof[-1] == target_C, f"End clause {proof[-1]} != {target_C}"
    else:
        assert proof[-1].issubset(target_C), f"End clause {proof[-1]} not subset of {target_C}"
    seen = {proof[0]}
    n_input_steps = 0
    n_backarcs = 0
    for idx in range(len(proof) - 1):
        C = proof[idx]
        nxt = proof[idx + 1]
        assert not any(-x in nxt for x in nxt), f"Tautology at step {idx + 1}: {nxt}"
        # 1. Try input step: nxt = res_p(C, D) for D in G_star_set
        is_input = False
        for p in C:
            if not (C - {p}).issubset(nxt):
                continue
            for D in G_star_set:
                if -p in D and ((C - {p}) | (D - {-p})) == nxt:
                    is_input = True
                    break
            if is_input:
                break
        if is_input:
            n_input_steps += 1
            seen.add(nxt)
            continue
        # 2. Try strict s-linear backarc: nxt = C - {p} = res_p(C, D) for D in seen (subsumed!)
        is_backarc = False
        if nxt.issubset(C) and len(C - nxt) == 1:
            p = next(iter(C - nxt))
            tset = nxt | {-p}
            for D in seen:
                if -p in D and D.issubset(tset):
                    is_backarc = True
                    break
        assert is_backarc, f"INVALID s-linear step {idx} -> {idx + 1}: {sorted(C)} -> {sorted(nxt)}"
        n_backarcs += 1
        seen.add(nxt)
    return len(proof) - 1, n_input_steps, n_backarcs


def prune_dag(clauses, parents):
    """Prune DAG to nodes reachable backward from the last clause."""
    m = len(clauses)
    reach = [False] * m
    st = [m - 1]
    reach[m - 1] = True
    while st:
        u = st.pop()
        if parents[u] is not None:
            for v in (parents[u][0], parents[u][1]):
                if not reach[v]:
                    reach[v] = True
                    st.append(v)
    o2n = {}
    new_cl, new_par = [], []
    for u in range(m):
        if reach[u]:
            o2n[u] = len(new_cl)
            new_cl.append(clauses[u])
            par = parents[u]
            new_par.append(None if par is None else (o2n[par[0]], o2n[par[1]], par[2]))
    return new_cl, new_par


def compile_to_s_linear(Gamma, P_clauses, P_parents, y_var=10**6):
    """
    Exact polynomial-time compiler from Theorem 1 (Lemmas 1-4 of PROOF.md).
    Returns (Q, G_star, n_orig).
    """
    target_C = P_clauses[-1]
    G_star = build_gamma_star_y(Gamma, y_var)

    # Lemma 1: Prune P to reachable DAG
    clauses, parents = prune_dag(P_clauses, P_parents)
    n_orig = sum(1 for par in parents if par is not None)
    if n_orig == 0:
        return [clauses[0]], G_star, 0

    # Check if any clause in Gamma already subsumes target_C (0 inferences)
    for D in Gamma:
        if D.issubset(target_C):
            return [D], G_star, n_orig

    # Iterated pruning + modulo-Y unit-subsumption cleanup (Lemma 1)
    while True:
        clauses, parents = prune_dag(clauses, parents)
        C_sink = clauses[-1]
        assert C_sink.issubset(target_C)
        if parents[-1] is None:
            return [C_sink], G_star, n_orig

        Gamma_cur = [clauses[u] for u in range(len(clauses)) if parents[u] is None]
        lits_cur = {l for cl in Gamma_cur for l in cl}
        Y_pure = {a for a in C_sink if -a not in lits_cur}

        for D in Gamma_cur:
            if D.issubset(C_sink):
                return [D], G_star, n_orig

        unit_witness = {}
        for D in Gamma_cur:
            rem = D - Y_pure
            if len(rem) == 1:
                b = next(iter(rem))
                if b not in unit_witness:
                    unit_witness[b] = D

        for b, Db in unit_witness.items():
            if -b in unit_witness:
                Dnb = unit_witness[-b]
                R = (Db - {b}) | (Dnb - {-b})
                assert R.issubset(target_C)
                return [Db, R], G_star, n_orig
            if b in C_sink:
                assert Db.issubset(target_C)
                return [Db], G_star, n_orig

        # Cleanup pass: replace any clause containing b in unit_witness by unit_witness[b]
        changed = False
        new_cl, new_par = [], []
        idx_map = []  # old index -> new index in (new_cl, new_par)
        for k in range(len(clauses)):
            C = clauses[k]
            par = parents[k]
            hit = next((b for b in C if b in unit_witness), None)
            if hit is not None:
                Db = unit_witness[hit]
                if par is not None or C != Db:
                    changed = True
                idx_map.append(len(new_cl))
                new_cl.append(Db)
                new_par.append(None)
            elif par is None:
                idx_map.append(len(new_cl))
                new_cl.append(C)
                new_par.append(None)
            else:
                i, j, piv = par
                ni, nj = idx_map[i], idx_map[j]
                Ci, Cj = new_cl[ni], new_cl[nj]
                if piv not in Ci:
                    changed = True
                    idx_map.append(ni)
                elif -piv not in Cj:
                    changed = True
                    idx_map.append(nj)
                else:
                    R = (Ci - {piv}) | (Cj - {-piv})
                    assert not any(-x in R for x in R)
                    hit2 = next((b for b in R if b in unit_witness), None)
                    if hit2 is not None:
                        changed = True
                        idx_map.append(len(new_cl))
                        new_cl.append(unit_witness[hit2])
                        new_par.append(None)
                    else:
                        if R != C:
                            changed = True
                        idx_map.append(len(new_cl))
                        new_cl.append(R)
                        new_par.append((ni, nj, piv))
        # Ensure sink is last
        sink_new = idx_map[-1]
        if sink_new != len(new_cl) - 1:
            new_cl.append(new_cl[sink_new])
            new_par.append(new_par[sink_new])
        clauses, parents = new_cl, new_par
        if not changed:
            break

    P_cl, P_par = prune_dag(clauses, parents)
    n_prime = sum(1 for par in P_par if par is not None)
    assert 1 <= n_prime <= n_orig
    Gamma_P = [P_cl[u] for u in range(len(P_cl)) if P_par[u] is None]
    lits_P = {l for cl in Gamma_P for l in cl}
    C_star = P_cl[-1]
    Y_pure = {a for a in C_star if -a not in lits_P}
    U_in = {next(iter(D - Y_pure)) for D in Gamma_P if len(D - Y_pure) == 1}
    # Verify Lemma 1 invariants explicitly
    assert all(-l in lits_P for l in lits_P if l not in Y_pure)
    assert not (U_in & {-b for b in U_in})
    assert all(not (P_cl[u] & U_in) for u in range(len(P_cl)) if P_par[u] is not None)
    assert all(len(D - Y_pure) >= 2 for D in Gamma_P if not (D & U_in))

    Q = []
    derived_map = {}
    Y_cur = set()

    def emit(cl):
        if not Q or Q[-1] != cl:
            Q.append(cl)

    def clear_to_y():
        cur = Q[-1]
        non_y = sorted(l for l in cur if l != y_var and l not in Y_pure)
        assert non_y, "Invariant broken: Q[-1] subseteq Y_pure should have halted!"
        for l in non_y:
            cur = (cur - {l}) | {y_var}
            emit(cur)
        assert Q[-1] == frozenset(Y_cur | {y_var})

    def derive_M0(M0, C_u0):
        nonlocal Y_cur
        # Lemma 3: Self-Blocking-Free peeling of M0 \ Y_cur
        T = set(M0) - Y_cur
        assert T, "M0 subseteq Y_cur should have halted earlier!"
        peel_order = []
        while T:
            neg_T = {-x for x in T}
            found = None
            for b in sorted(T):
                for D in Gamma_P:
                    if b in D and not (D & neg_T):
                        found = (b, D)
                        break
                if found is not None:
                    break
            assert found is not None, "Lemma 3 violated!"
            peel_order.append(found)
            T.remove(found[0])
        peel_order.reverse()

        # Lemma 4 Phase 1
        if not Q:
            b_init = next(b for b, _ in peel_order if b not in Y_pure)
            emit(frozenset([b_init, y_var]))
            emit(frozenset([y_var]))
        else:
            clear_to_y()

        # Lemma 4 Phase 2: Dual-Literal Pivot Pump
        C_base = None
        a_drop = None
        c_keep = None
        built = set()

        for b_t, D_t in peel_order:
            if b_t in Y_cur:
                built.add(b_t)
                continue
            cur_no_y = (built | Y_cur) - ({a_drop} if a_drop is not None else set())
            assert Q[-1] == frozenset(cur_no_y | {y_var})
            R = cur_no_y | D_t
            emit(frozenset(R))
            Y_cur = Y_cur | (D_t & Y_pure)
            new_built = built | {b_t}
            target_no_y = (new_built | Y_cur) - ({a_drop} if a_drop is not None else set())
            extras = sorted(R - target_no_y)
            if extras:
                # Subcase 2A
                cur = set(R)
                for d in extras:
                    assert d not in Y_pure
                    cur = (cur - {d}) | {y_var}
                    emit(frozenset(cur))
            else:
                # Subcase 2B
                assert R == target_no_y
                if C_base is None:
                    non_y_D = sorted(D_t - Y_pure)
                    assert len(non_y_D) >= 2
                    C_base = D_t
                    a_drop, c_keep = non_y_D[0], non_y_D[1]
                    emit(frozenset(((new_built | Y_cur) - {a_drop}) | {y_var}))
                else:
                    assert a_drop not in R and c_keep in R
                    emit(frozenset((R - {c_keep}) | {y_var}))
                    emit(frozenset(R | C_base))
                    emit(frozenset(((new_built | Y_cur) - {a_drop}) | {y_var}))
            built = new_built

        # Lemma 4 Phase 3
        C_final = C_base if C_base is not None else C_u0
        Y_cur = Y_cur | (C_final & Y_pure)
        assert C_final.issubset(M0 | Y_cur)
        emit(frozenset(M0 | Y_cur))

    # Main topological loop
    for k in range(len(P_cl)):
        if P_par[k] is None:
            derived_map[k] = P_cl[k]
            continue
        Ck = P_cl[k]
        # Lemma 2: Backward-pruning subsumed chain
        M = set(Ck)
        u = k
        chain = []
        while P_par[u] is not None:
            a, b, q = P_par[u]
            Ca, Cb = P_cl[a], P_cl[b]
            if q in M:
                u = a
            elif -q in M:
                u = b
            else:
                if P_par[a] is None and len(Ca - Y_pure) == 1:
                    M_next = M | {-q}
                    chain.append((frozenset(M_next), a, frozenset(M)))
                    M = M_next
                    u = b
                else:
                    M_next = M | {q}
                    chain.append((frozenset(M_next), b, frozenset(M)))
                    M = M_next
                    u = a
        C_u0 = P_cl[u]
        assert len(C_u0 - Y_pure) >= 2
        assert not (M & U_in)
        M0 = frozenset(M)
        derive_M0(M0, C_u0)
        for M_from, far_idx, M_to in reversed(chain):
            far_cl = derived_map[far_idx]
            assert Q[-1] == frozenset(M_from | Y_cur)
            if P_par[far_idx] is None:
                Y_cur = Y_cur | (far_cl & Y_pure)
            else:
                assert (far_cl & Y_pure).issubset(Y_cur)
            emit(frozenset(M_to | Y_cur))
        derived_map[k] = Q[-1]
        assert Q[-1] == frozenset(Ck | Y_cur)
        if Q[-1].issubset(target_C):
            return Q, G_star, n_orig

    raise AssertionError("Unreachable: sink always subsumes target_C")


def bfs_refutation(Gamma):
    clauses = list(Gamma)
    parents = [None] * len(clauses)
    idx_map = {C: i for i, C in enumerate(clauses)}
    if frozenset() in idx_map:
        return [frozenset()], [None]
    for _ in range(15):
        n_cur = len(clauses)
        for i in range(n_cur):
            for j in range(i + 1, n_cur):
                Ci, Cj = clauses[i], clauses[j]
                for p in Ci:
                    if -p in Cj:
                        R = (Ci - {p}) | (Cj - {-p})
                        if not any(-x in R for x in R) and R not in idx_map:
                            idx_map[R] = len(clauses)
                            clauses.append(R)
                            parents.append((i, j, p))
                            if R == frozenset():
                                return clauses, parents
    return None, None


def build_peb_pyramid(h):
    vid = {}
    nxt = 1
    for r in range(h):
        for c in range(h - r):
            vid[(r, c, 0)] = nxt
            nxt += 1
            vid[(r, c, 1)] = nxt
            nxt += 1
    Gamma = []
    for c in range(h):
        Gamma.append(frozenset([vid[(0, c, 0)], vid[(0, c, 1)]]))
    for r in range(1, h):
        for c in range(h - r):
            for i in (0, 1):
                for j in (0, 1):
                    Gamma.append(
                        frozenset([-vid[(r - 1, c, i)], -vid[(r - 1, c + 1, j)], vid[(r, c, 0)], vid[(r, c, 1)]])
                    )
    Gamma.append(frozenset([-vid[(h - 1, 0, 0)]]))
    Gamma.append(frozenset([-vid[(h - 1, 0, 1)]]))
    P_cl = list(Gamma)
    P_par = [None] * len(P_cl)
    idx = {C: i for i, C in enumerate(P_cl)}

    def add_res(i, j, p):
        R = (P_cl[i] - {p}) | (P_cl[j] - {-p})
        if R not in idx:
            idx[R] = len(P_cl)
            P_cl.append(R)
            P_par.append((i, j, p))
        return idx[R]

    for r in range(1, h):
        for c in range(h - r):
            u0, u1 = vid[(r - 1, c, 0)], vid[(r - 1, c, 1)]
            v0, v1 = vid[(r - 1, c + 1, 0)], vid[(r - 1, c + 1, 1)]
            w0, w1 = vid[(r, c, 0)], vid[(r, c, 1)]
            cu = idx[frozenset([u0, u1])]
            cv = idx[frozenset([v0, v1])]
            t1 = add_res(cu, idx[frozenset([-u0, -v0, w0, w1])], u0)
            nv0 = add_res(t1, idx[frozenset([-u1, -v0, w0, w1])], u1)
            t2 = add_res(cu, idx[frozenset([-u0, -v1, w0, w1])], u0)
            nv1 = add_res(t2, idx[frozenset([-u1, -v1, w0, w1])], u1)
            t3 = add_res(cv, nv0, v0)
            add_res(t3, nv1, v1)
    t0, t1 = vid[(h - 1, 0, 0)], vid[(h - 1, 0, 1)]
    r1 = add_res(idx[frozenset([t0, t1])], idx[frozenset([-t0])], t0)
    add_res(r1, idx[frozenset([-t1])], t1)
    return Gamma, P_cl, P_par


def has_non_regular_path(P_clauses, P_parents):
    """Check whether pruned P genuinely resolves on the same variable twice along some directed path."""
    cl, par = prune_dag(P_clauses, P_parents)
    vars_below = [set() for _ in range(len(cl))]
    found_nr = False
    for k, p_info in enumerate(par):
        if p_info is not None:
            i, j, piv = p_info
            v = abs(piv)
            if v in vars_below[i] or v in vars_below[j]:
                found_nr = True
            vars_below[k] = vars_below[i] | vars_below[j] | {v}
    return found_nr


def check_equisatisfiability(rng):
    """Verify Corollary 2: Gamma is satisfiable iff Gamma^{*y} is satisfiable (50 random CNFs)."""
    y_var = 99
    sat_cnt = 0
    unsat_cnt = 0
    for _ in range(50):
        nvars = rng.randint(3, 5)
        Gamma = []
        for _ in range(rng.randint(3, 10)):
            k = rng.randint(1, 3)
            chosen = rng.sample(range(1, nvars + 1), k)
            Gamma.append(frozenset(v if rng.randint(0, 1) == 0 else -v for v in chosen))
        Gamma = list(set(Gamma))
        G_star = build_gamma_star_y(Gamma, y_var)
        sat_G = any(
            all(any(((mask >> (abs(l) - 1)) & 1) == (1 if l > 0 else 0) for l in cl) for cl in Gamma)
            for mask in range(1 << nvars)
        )
        sat_Gs = False
        for y_bit in (0, 1):
            for mask in range(1 << nvars):
                ok = True
                for cl in G_star:
                    satisfied = False
                    for l in cl:
                        if abs(l) == y_var:
                            if (y_bit == 1) == (l > 0):
                                satisfied = True
                                break
                        else:
                            if (((mask >> (abs(l) - 1)) & 1) == (1 if l > 0 else 0)):
                                satisfied = True
                                break
                    if not satisfied:
                        ok = False
                        break
                if ok:
                    sat_Gs = True
                    break
            if sat_Gs:
                break
        assert sat_G == sat_Gs
        if sat_G:
            sat_cnt += 1
        else:
            unsat_cnt += 1
    print(f"[PASS] Equisatisfiability of Gamma <-> Gamma^*y verified on 50 CNFs ({sat_cnt} SAT, {unsat_cnt} UNSAT)")


def main():
    rng = random.Random(20261213)

    # 1. Trivial, adversarial unit-clause, and self-blocking-stress refutations
    named_tests = [
        ("Empty-in-Gamma", [frozenset()], [frozenset()], [None]),
        ("Comp-Units", [frozenset([1]), frozenset([-1])],
         [frozenset([1]), frozenset([-1]), frozenset()], [None, None, (0, 1, 1)]),
    ]
    for name, G, P_cl, P_par in named_tests:
        verify_general_derivation(set(G), P_cl, P_par, frozenset())
        Q, G_star, n_inf = compile_to_s_linear(G, P_cl, P_par)
        L, _, _ = verify_s_linear(G_star, Q, frozenset(), exact=True)
        bound = 0 if n_inf == 0 else (n_inf**3 + 5 * n_inf**2 + n_inf + 1)
        assert L <= bound
        print(f"[PASS] {name}: n={n_inf} -> s-linear L={L} (<= {bound})")

    adv_formulas = [
        ("Pure-Unit-3", [frozenset([1]), frozenset([2]), frozenset([3]), frozenset([-1, -2, -3])]),
        ("Adv1", [frozenset([1, 2]), frozenset([3]), frozenset([4]), frozenset([-1, -3, -4]), frozenset([-2, -3, -4])]),
        ("Adv2", [frozenset([1, 2, 3]), frozenset([4]), frozenset([5]),
                  frozenset([-1, -4, -5]), frozenset([-2, -4, -5]), frozenset([-3, -4, -5])]),
        ("Adv3", [frozenset([1, 2]), frozenset([3]), frozenset([4]), frozenset([5]),
                  frozenset([-1, -3, -4, -5]), frozenset([-2, -3, -4, -5])]),
        ("Adv4-Worked", [frozenset([1, 2]), frozenset([-1, 3]), frozenset([-1, 4]),
                         frozenset([-2, 3]), frozenset([-2, 4]), frozenset([-3, -4])]),
        ("Disjoint-3", [frozenset([1, 2]), frozenset([3, 4]), frozenset([5, 6]),
                        frozenset([-1, -3, -5]), frozenset([-1, -3, -6]), frozenset([-1, -4, -5]), frozenset([-1, -4, -6]),
                        frozenset([-2, -3, -5]), frozenset([-2, -3, -6]), frozenset([-2, -4, -5]), frozenset([-2, -4, -6])]),
    ]
    for name, G in adv_formulas:
        P_cl, P_par = bfs_refutation(G)
        assert P_cl is not None
        verify_general_derivation(set(G), P_cl, P_par, frozenset())
        Q, G_star, n_inf = compile_to_s_linear(G, P_cl, P_par)
        L, n_in, n_bk = verify_s_linear(G_star, Q, frozenset(), exact=True)
        bound = n_inf**3 + 5 * n_inf**2 + n_inf + 1
        assert L <= bound
        print(f"[PASS] {name}: n={n_inf} -> s-linear L={L} (in={n_in}, back={n_bk}, <= {bound})")

    # 2. Pebbling pyramids Peb_{Pi_h}[v_2] for h = 2..7
    for h in (2, 3, 4, 5, 6, 7):
        G, P_cl, P_par = build_peb_pyramid(h)
        verify_general_derivation(set(G), P_cl, P_par, frozenset())
        Q, G_star, n_inf = compile_to_s_linear(G, P_cl, P_par)
        L, n_in, n_bk = verify_s_linear(G_star, Q, frozenset(), exact=True)
        bound = n_inf**3 + 5 * n_inf**2 + n_inf + 1
        assert L <= bound
        print(f"[PASS] Peb(Pi_{h})^*y: n={n_inf} -> s-linear L={L} (in={n_in}, back={n_bk}, <= {bound})")

    # 3. Explicitly NON-REGULAR general resolution refutations (verified non-regular!)
    # Hand-crafted non-regular refutation where var 1 is resolved twice on the same directed path:
    G_hand_nr = [
        frozenset([1, 2]),       # 0
        frozenset([-1, 3]),      # 1
        frozenset([-3, 1, 4]),   # 2
        frozenset([-1, 4]),      # 3
        frozenset([-2, 4]),      # 4
        frozenset([-2, -4]),     # 5
        frozenset([2, -4]),      # 6
        frozenset([-1, -2]),     # 7
    ]
    P_nr_cl = list(G_hand_nr)
    P_nr_par = [None] * len(G_hand_nr)
    # 8: res_1(0, 1) = {2, 3}               (var 1 resolved)
    P_nr_cl.append(frozenset([2, 3])); P_nr_par.append((0, 1, 1))
    # 9: res_3(8, 2) = {1, 2, 4}            (var 1 reintroduced!)
    P_nr_cl.append(frozenset([1, 2, 4])); P_nr_par.append((8, 2, 3))
    # 10: res_1(9, 3) = {2, 4}              (var 1 resolved A SECOND TIME on the same path!)
    P_nr_cl.append(frozenset([2, 4])); P_nr_par.append((9, 3, 1))
    # 11: res_4(10, 5) = {2, -2}? No: res_4(4, 5) = {-2}
    P_nr_cl.append(frozenset([-2])); P_nr_par.append((4, 5, 4))
    # 12: res_4(10, 6) = {2}
    P_nr_cl.append(frozenset([2])); P_nr_par.append((10, 6, 4))
    # 13: res_2(12, 11) = empty
    P_nr_cl.append(frozenset()); P_nr_par.append((12, 11, 2))
    verify_general_derivation(set(G_hand_nr), P_nr_cl, P_nr_par, frozenset())
    assert has_non_regular_path(P_nr_cl, P_nr_par), "Hand-crafted proof must be non-regular!"
    Q_nr, Gs_nr, n_nr = compile_to_s_linear(G_hand_nr, P_nr_cl, P_nr_par)
    L_nr, _, _ = verify_s_linear(Gs_nr, Q_nr, frozenset(), exact=True)
    assert L_nr <= n_nr**3 + 5 * n_nr**2 + n_nr + 1
    print(f"[PASS] Hand-crafted NON-REGULAR refutation: n={n_nr} -> s-linear L={L_nr} (non-regular path verified!)")

    # 30 randomized non-regular refutations
    G_nr_pool = [
        frozenset([1, 2]), frozenset([-1, 2, 3]), frozenset([-2, 1, 4]),
        frozenset([-3, -4, 1]), frozenset([-1, -3, -4]), frozenset([-2, -1]),
        frozenset([-2, -3, 4]), frozenset([-2, 3, -4]), frozenset([2, -3, 4]),
        frozenset([2, 3, -4]), frozenset([-1, 3, 4]), frozenset([1, -3, 4]),
    ]
    nr_verified = 0
    nr_genuinely_nonreg = 0
    for _ in range(30):
        cl = list(G_nr_pool)
        par = [None] * len(cl)
        used_vars = [frozenset()] * len(cl)
        imap = {C: i for i, C in enumerate(cl)}
        for _ in range(300):
            cands = []
            for i in range(len(cl)):
                for j in range(i + 1, len(cl)):
                    Ci, Cj = cl[i], cl[j]
                    for p in Ci:
                        if -p in Cj:
                            R = (Ci - {p}) | (Cj - {-p})
                            if not any(-x in R for x in R) and R not in imap:
                                is_nr = abs(p) in used_vars[i] or abs(p) in used_vars[j]
                                cands.append((is_nr, i, j, p, R))
            if not cands:
                break
            nr_c = [c for c in cands if c[0]]
            pool = nr_c if (nr_c and rng.randint(0, 9) < 8) else cands
            pool.sort(key=lambda x: (len(x[4]), rng.randint(0, 10000)))
            _, i, j, p, R = pool[0]
            imap[R] = len(cl)
            cl.append(R)
            par.append((i, j, p))
            used_vars.append(used_vars[i] | used_vars[j] | {abs(p)})
            if R == frozenset():
                break
        if frozenset() in imap:
            verify_general_derivation(set(G_nr_pool), cl, par, frozenset())
            if has_non_regular_path(cl, par):
                nr_genuinely_nonreg += 1
            Q, Gs, n_inf = compile_to_s_linear(G_nr_pool, cl, par)
            L, _, _ = verify_s_linear(Gs, Q, frozenset(), exact=True)
            assert L <= n_inf**3 + 5 * n_inf**2 + n_inf + 1
            nr_verified += 1
    assert nr_verified == 30 and nr_genuinely_nonreg >= 10
    print(f"[PASS] {nr_verified}/30 randomized refutations ({nr_genuinely_nonreg} genuinely non-regular!) strictly verified")

    # 4. 100 random UNSAT CNFs (3-5 vars, clause widths 1-4)
    rand_unsat_ok = 0
    for nvars in (3, 4, 5):
        for _ in range(80):
            if rand_unsat_ok >= 100:
                break
            all_cl = []
            for _ in range(rng.randint(nvars + 2, 3 * nvars + 4)):
                k = rng.randint(1, min(4, nvars))
                chosen = rng.sample(range(1, nvars + 1), k)
                all_cl.append(frozenset(v if rng.randint(0, 1) == 0 else -v for v in chosen))
            all_cl = list(set(all_cl))
            sat = any(
                all(any(((mask >> (abs(l) - 1)) & 1) == (1 if l > 0 else 0) for l in cl) for cl in all_cl)
                for mask in range(1 << nvars)
            )
            if sat:
                continue
            P_cl, P_par = bfs_refutation(all_cl)
            if P_cl is None:
                continue
            verify_general_derivation(set(all_cl), P_cl, P_par, frozenset())
            Q, Gs, n_inf = compile_to_s_linear(all_cl, P_cl, P_par)
            L, _, _ = verify_s_linear(Gs, Q, frozenset(), exact=True)
            bound = 0 if n_inf == 0 else (n_inf**3 + 5 * n_inf**2 + n_inf + 1)
            assert L <= bound
            rand_unsat_ok += 1
    assert rand_unsat_ok == 100
    print(f"[PASS] {rand_unsat_ok}/100 random UNSAT CNFs compiled & strictly verified (<= n^3 + 5n^2 + n + 1)")

    # 5. 100 random NON-EMPTY general derivations (including pure literals Y != empty!)
    # Plus huge-pure-literal test (|Y| = 40, n = 4) verifying |C|-independent bound 2n^3 + 9n^2 + 4n + 1!
    huge_Y = list(range(101, 141))
    G_hugeY = [
        frozenset([1, 2] + huge_Y[:20]),
        frozenset([-1, 3] + huge_Y[10:30]),
        frozenset([-2, 3] + huge_Y[20:40]),
        frozenset([-3, 4] + huge_Y[:10]),
        frozenset([-3, -4] + huge_Y[30:40]),
    ]
    # 5: res_1(0, 1) = {2, 3} U Y[0..30]
    # 6: res_2(5, 2) = {3} U Y[0..40]
    # 7: res_3(6, 3) = {4} U Y[0..40]
    # 8: res_3(6, 4) = {-4} U Y[0..40]
    # 9: res_4(7, 8) = Y[0..40] (40 pure literals, n = 5 inferences!)
    P_hY_cl = list(G_hugeY)
    P_hY_par = [None] * len(G_hugeY)
    P_hY_cl.append((P_hY_cl[0] - {1}) | (P_hY_cl[1] - {-1})); P_hY_par.append((0, 1, 1))
    P_hY_cl.append((P_hY_cl[5] - {2}) | (P_hY_cl[2] - {-2})); P_hY_par.append((5, 2, 2))
    P_hY_cl.append((P_hY_cl[6] - {3}) | (P_hY_cl[3] - {-3})); P_hY_par.append((6, 3, 3))
    P_hY_cl.append((P_hY_cl[6] - {3}) | (P_hY_cl[4] - {-3})); P_hY_par.append((6, 4, 3))
    P_hY_cl.append((P_hY_cl[7] - {4}) | (P_hY_cl[8] - {-4})); P_hY_par.append((7, 8, 4))
    verify_general_derivation(set(G_hugeY), P_hY_cl, P_hY_par, frozenset(huge_Y))
    Q_hY, Gs_hY, n_hY = compile_to_s_linear(G_hugeY, P_hY_cl, P_hY_par)
    L_hY, _, _ = verify_s_linear(Gs_hY, Q_hY, frozenset(huge_Y), exact=False)
    bound_hY = 2 * n_hY**3 + 9 * n_hY**2 + 4 * n_hY + 1
    assert L_hY <= bound_hY
    print(f"[PASS] Huge pure-literal derivation (|Y|=40, n={n_hY}): s-linear L={L_hY} (<= {bound_hY}, |C|-independent!)")

    gen_ok = 0
    pure_y_cnt = 0
    for trial in range(130):
        if gen_ok >= 100:
            break
        nvars = rng.randint(4, 7)
        Gamma = []
        for _ in range(rng.randint(6, 14)):
            k = rng.randint(1, min(4, nvars))
            chosen = rng.sample(range(1, nvars + 1), k)
            cl = []
            for v in chosen:
                if v == 1 and trial % 2 == 0:
                    cl.append(1)
                else:
                    cl.append(v if rng.randint(0, 1) == 0 else -v)
            Gamma.append(frozenset(cl))
        Gamma = list(set(Gamma))
        cl = list(Gamma)
        par = [None] * len(cl)
        imap = {C: i for i, C in enumerate(cl)}
        for _ in range(25):
            cands = []
            for i in range(len(cl)):
                for j in range(i + 1, len(cl)):
                    Ci, Cj = cl[i], cl[j]
                    for p in Ci:
                        if -p in Cj:
                            R = (Ci - {p}) | (Cj - {-p})
                            if not any(-x in R for x in R) and R not in imap:
                                cands.append((i, j, p, R))
            if not cands:
                break
            i, j, p, R = rng.choice(cands)
            imap[R] = len(cl)
            cl.append(R)
            par.append((i, j, p))
            if R == frozenset():
                break
        if len(cl) == len(Gamma):
            continue
        tgt = cl[-1]
        verify_general_derivation(set(Gamma), cl, par, tgt)
        Q, Gs, n_inf = compile_to_s_linear(Gamma, cl, par)
        L, _, _ = verify_s_linear(Gs, Q, tgt, exact=(tgt == frozenset()))
        bound = 0 if n_inf == 0 else (2 * n_inf**3 + 9 * n_inf**2 + 4 * n_inf + 1)
        assert L <= bound
        if tgt != frozenset() and 1 in tgt and not any(-1 in c for c in Gamma):
            pure_y_cnt += 1
        gen_ok += 1
    assert gen_ok == 100
    print(f"[PASS] {gen_ok}/100 random general derivations ({pure_y_cnt} with pure literals Y != empty) strictly verified!")

    # 6. Equisatisfiability check (Corollary 2)
    check_equisatisfiability(rng)
    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    main()
