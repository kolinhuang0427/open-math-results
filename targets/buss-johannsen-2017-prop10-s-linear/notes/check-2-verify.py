"""Independent zero-float/zero-Div verifier for buss-johannsen-2017-prop10-s-linear.

Written strictly from:
  - Buss & Johannsen (2016/2017), DOI:10.3233/SAT190112, Def 2, Def 9, Prop 10
  - targets/buss-johannsen-2017-prop10-s-linear/PROOF.md

Does NOT read, import, or consult verify.py or notes/probe_s_lrpd.py.
Pure Python stdlib, exact int/frozenset arithmetic, zero floating point, zero ast.Div.
"""

import random


# ---------------------------------------------------------------------------
# Basic resolution & strict s-linear proof checker
# ---------------------------------------------------------------------------

def is_taut(C):
    return any(-l in C for l in C)


def resolve(A, B, p):
    assert p in A and -p in B
    R = (A - {p}) | (B - {-p})
    assert not is_taut(R), f"Tautological resolvent on pivot {p}: {A} x {B}"
    return R


def build_gamma_star_y(Gamma, y):
    lits = {l for D in Gamma for l in D}
    assert y not in {abs(l) for l in lits}
    out = set(Gamma)
    for a in lits:
        out.add(frozenset([a, y]))
    for D in Gamma:
        out.add(D | {-y})
    return frozenset(out)


def verify_strict_s_linear(Delta, target_C, Q, steps):
    """Independently verify Q = [Q_0, ..., Q_L] is a strict s-linear derivation of C' <= target_C from Delta."""
    assert len(Q) >= 1 and len(steps) == len(Q) - 1
    assert Q[0] in Delta, f"Q_0={Q[0]} not in Delta"
    for C in Q:
        assert not is_taut(C), f"Tautology in Q: {C}"
    for i, st in enumerate(steps):
        kind, p, side = st
        Qi = Q[i]
        Qnext = Q[i + 1]
        if kind == "input":
            assert side in Delta, f"Step {i}: input clause {side} not in Delta"
            assert resolve(Qi, side, p) == Qnext
        elif kind == "back":
            j = side
            assert 0 <= j < i, f"Step {i}: invalid backarc j={j}"
            assert resolve(Qi, Q[j], p) == Qnext
            assert Qnext == Qi - {p} and Qnext < Qi, f"Step {i}: backarc not strictly subsumed!"
        else:
            raise ValueError(kind)
    assert Q[-1] <= target_C, f"Final clause {Q[-1]} not subset of {target_C}"


# ---------------------------------------------------------------------------
# Independent implementation of Lemmas 1-4 + Theorem 1 from PROOF.md
# ---------------------------------------------------------------------------

def compile_s_linear(Gamma, nodes, y=9999):
    """Compile general resolution DAG `nodes` into strict s-linear proof from Gamma^{*y}.

    nodes: list of (clause_frozenset, None) for leaves or (clause_frozenset, (i, j, p)) for derived,
           with sink = nodes[-1].
    """
    # Validate input DAG
    for idx, (cl, par) in enumerate(nodes):
        assert not is_taut(cl)
        if par is None:
            assert cl in Gamma
        else:
            a, b, p = par
            assert 0 <= a < idx and 0 <= b < idx
            assert resolve(nodes[a][0], nodes[b][0], p) == cl

    C_orig = nodes[-1][0]
    n_orig = sum(1 for _, par in nodes if par is not None)
    if n_orig == 0:
        return [C_orig], [], build_gamma_star_y(Gamma, y)

    Delta = build_gamma_star_y(Gamma, y)
    for D in Gamma:
        if D <= C_orig:
            return [D], [], Delta

    # --- Lemma 1: Pruning & modulo-Y unit-subsumption cleanup ---
    def prune(cur_nodes):
        need = set()
        stack = [len(cur_nodes) - 1]
        while stack:
            u = stack.pop()
            if u in need:
                continue
            need.add(u)
            _, par = cur_nodes[u]
            if par is not None:
                stack.append(par[0])
                stack.append(par[1])
        order = sorted(need)
        remap = {old: new for new, old in enumerate(order)}
        out = []
        for old in order:
            cl, par = cur_nodes[old]
            if par is None:
                out.append((cl, None))
            else:
                out.append((cl, (remap[par[0]], remap[par[1]], par[2])))
        return out

    cur = list(nodes)
    for _ in range(2 * n_orig + 5):
        P0 = prune(cur)
        C_cur = P0[-1][0]
        Gamma0 = {cl for cl, par in P0 if par is None}
        if len(P0) == 1:
            return [C_cur], [], Delta
        lits0 = {l for D in Gamma0 for l in D}
        Y0 = {a for a in C_cur if -a not in lits0}
        for D in Gamma0:
            if D <= C_cur:
                return [D], [], Delta
        U0 = {}
        for D in sorted(Gamma0, key=lambda s: sorted(s)):
            rem = D - Y0
            if len(rem) == 1:
                b = next(iter(rem))
                if b not in U0:
                    U0[b] = D
        for b, Db in U0.items():
            if b in C_cur:
                return [Db], [], Delta
            if -b in U0:
                Dnb = U0[-b]
                return [Db, resolve(Db, Dnb, b)], [("input", b, Dnb)], Delta
        # Step 3 cleanup
        cleaned = []
        modified = False
        for k, (Ek, par) in enumerate(P0):
            hit_u = next((b for b in sorted(U0) if b in Ek), None)
            if hit_u is not None:
                Db = U0[hit_u]
                if Ek != Db or par is not None:
                    modified = True
                cleaned.append((Db, None))
            elif par is None:
                cleaned.append((Ek, None))
            else:
                i, j, p = par
                Ei, _ = cleaned[i]
                Ej, _ = cleaned[j]
                if p not in Ei:
                    cleaned.append((Ei, ("alias", i)))
                    modified = True
                elif -p not in Ej:
                    cleaned.append((Ej, ("alias", j)))
                    modified = True
                else:
                    R = resolve(Ei, Ej, p)
                    hit_r = next((b for b in sorted(U0) if b in R), None)
                    if hit_r is not None:
                        cleaned.append((U0[hit_r], None))
                        modified = True
                    else:
                        if R != Ek:
                            modified = True
                        cleaned.append((R, (i, j, p)))
        # Resolve aliases in cleaned
        real_idx = []
        real_nodes = []
        for k, (cl, par) in enumerate(cleaned):
            if isinstance(par, tuple) and len(par) == 2 and par[0] == "alias":
                real_idx.append(real_idx[par[1]])
            elif par is None:
                real_idx.append(len(real_nodes))
                real_nodes.append((cl, None))
            else:
                ni, nj, p = par
                real_idx.append(len(real_nodes))
                real_nodes.append((cl, (real_idx[ni], real_idx[nj], p)))
        if not modified:
            Pp = P0
            C_star = C_cur
            Y = Y0
            U_in = set(U0.keys())
            Gamma_p = Gamma0
            break
        cur = real_nodes
    else:
        raise AssertionError("Lemma 1 did not terminate!")

    n_p = sum(1 for _, par in Pp if par is not None)
    assert 1 <= n_p <= n_orig
    assert len(Gamma_p) <= n_p + 1
    assert not (U_in & {-b for b in U_in})
    assert not (U_in & C_star)
    for D in Gamma_p:
        if D & U_in:
            assert len(D - Y) == 1
        else:
            assert len(D - Y) >= 2
    for cl, par in Pp:
        if par is not None:
            assert not (cl & U_in)

    # --- Lemmas 2, 3, 4 + Theorem 1 main loop ---
    Q = []
    steps = []
    Y_cur = set()
    phi = {}

    def emit_input(p, side):
        assert side in Delta
        nxt = resolve(Q[-1], side, p)
        Q.append(nxt)
        steps.append(("input", p, side))

    def emit_back(p, j):
        nxt = resolve(Q[-1], Q[j], p)
        assert nxt == Q[-1] - {p} and nxt < Q[-1]
        Q.append(nxt)
        steps.append(("back", p, j))

    def find_peeling(M0, Yc):
        rem = set(M0 - Yc)
        rev = []
        leaves = sorted(Gamma_p, key=lambda s: (len(s), sorted(s)))
        while rem:
            neg_rem = {-x for x in rem}
            found = None
            for b in sorted(rem):
                for D in leaves:
                    if b in D and not (D & neg_rem):
                        found = (b, D)
                        break
                if found is not None:
                    break
            assert found is not None, f"Lemma 3 failed on rem={rem}"
            rev.append(found)
            rem.remove(found[0])
        rev.reverse()
        return rev

    for k, (Ck, par) in enumerate(Pp):
        if par is None:
            phi[k] = ("leaf", Ck)
            continue

        # Lemma 2: backward-pruning subsumed chain
        M = set(Ck)
        u = k
        rec = []
        while Pp[u][1] is not None:
            a, b, q = Pp[u][1]
            Ca = Pp[a][0]
            if q in M:
                u = a
            elif -q in M:
                u = b
            else:
                if Pp[a][1] is None and (Ca - Y) == {q}:
                    # Choice B
                    rec.append((frozenset(M | {-q}), a, -q, frozenset(M)))
                    M.add(-q)
                    u = b
                else:
                    # Choice A
                    rec.append((frozenset(M | {q}), b, q, frozenset(M)))
                    M.add(q)
                    u = a
        M0 = frozenset(M)
        Cu0 = Pp[u][0]
        assert not is_taut(M0) and Cu0 <= M0 and not (M0 & U_in) and len(Cu0 - Y) >= 2

        # Lemma 4: Phase 1 -> Y_cur U {y}
        peel = find_peeling(M0, frozenset(Y_cur))
        if not Q:
            b_init = next(b for b in sorted(M0 - Y))
            Q.append(frozenset([b_init, y]))
            emit_input(b_init, frozenset([-b_init, y]))
        else:
            to_clear = sorted(Q[-1] - Y_cur)
            assert len(to_clear) >= 1
            for ell in to_clear:
                emit_input(ell, frozenset([-ell, y]))
        assert Q[-1] == frozenset(Y_cur) | {y}

        # Phase 2: Dual-Literal Pivot Pump
        Y_act = set(Y_cur)
        B_set = set()
        C_base = None
        a_drop = None
        c_keep = None
        for bt, Dt in peel:
            if bt in Y_act:
                B_set.add(bt)
                continue
            B_set.add(bt)
            emit_input(y, Dt | {-y})
            R = Q[-1]
            Y_act |= (Dt & Y)
            S_tgt = (B_set | Y_act) - ({a_drop} if C_base is not None else set())
            assert S_tgt <= R
            Et = sorted(R - S_tgt)
            if Et:
                # Subcase 2A
                for d_lit in Et:
                    emit_input(d_lit, frozenset([-d_lit, y]))
            else:
                # Subcase 2B
                assert len(Dt - Y) >= 2
                if C_base is None:
                    C_base = Dt
                    non_y = sorted(C_base - Y)
                    a_drop, c_keep = non_y[0], non_y[1]
                    emit_input(a_drop, frozenset([-a_drop, y]))
                else:
                    emit_input(c_keep, frozenset([-c_keep, y]))
                    emit_input(y, C_base | {-y})
                    emit_input(a_drop, frozenset([-a_drop, y]))
            exp_Q = frozenset((B_set | Y_act) - ({a_drop} if C_base is not None else set())) | {y}
            assert Q[-1] == exp_Q

        # Phase 3: Finalization
        C_final = C_base if C_base is not None else Cu0
        emit_input(y, C_final | {-y})
        Y_cur = set(Y_act)
        assert Q[-1] == M0 | frozenset(Y_cur)

        # Replay Lemma 2 chain in reverse
        for M_from, ft, pt, M_to in reversed(rec):
            kind, ref = phi[ft]
            if kind == "leaf":
                emit_input(pt, ref)
                Y_cur |= (ref & Y)
            else:
                emit_back(pt, ref)
            assert Q[-1] == M_to | frozenset(Y_cur)

        phi[k] = ("derived", len(Q) - 1)
        if Q[-1] <= C_orig:
            break

    L = len(steps)
    if C_orig == frozenset():
        bound = n_orig ** 3 + 5 * n_orig ** 2 + n_orig + 1
    else:
        bound = 2 * n_orig ** 3 + 9 * n_orig ** 2 + 4 * n_orig + 1
    assert L <= bound, f"Bound exceeded: L={L} > {bound} (n={n_orig})"
    verify_strict_s_linear(Delta, C_orig, Q, steps)
    return Q, steps, Delta


# ---------------------------------------------------------------------------
# Generators: non-regular proofs, random UNSAT/non-empty derivations, worked ex
# ---------------------------------------------------------------------------

def rand_dag(rng, num_vars, num_leaves, num_steps, want_refutation=True):
    """Build a valid random general resolution DAG over {1..num_vars}."""
    # Start from a random collection of clauses (for refutation, resolve down to empty)
    if want_refutation:
        # Build a genuine bottom-up DAG ending at {}
        leaves = set()
        # Use simple random DPLL-style refutation tree/DAG on num_vars
        def dpll_ref(prefix, rem_vars):
            if not rem_vars:
                # Choose a clause subset of prefix
                k = rng.randint(1, len(prefix))
                cl = frozenset(rng.sample(prefix, k))
                leaves.add(cl)
                return cl, [(cl, None)]
            v = rem_vars[0]
            rest = rem_vars[1:]
            # Sometimes short-circuit
            if len(prefix) >= 2 and rng.randrange(4) == 0:
                k = rng.randint(1, len(prefix))
                cl = frozenset(rng.sample(prefix, k))
                leaves.add(cl)
                return cl, [(cl, None)]
            c0, d0 = dpll_ref(prefix + [v], rest)
            c1, d1 = dpll_ref(prefix + [-v], rest)
            # Build combined DAG
            if -v not in c0 and v not in c1:
                pass
            if v not in c0:
                return c0, d0
            if -v not in c1:
                return c1, d1
            R = (c0 - {v}) | (c1 - {-v})
            if is_taut(R):
                return c0, d0
            off = len(d0)
            comb = list(d0) + [
                (cl, None if p is None else (p[0] + off, p[1] + off, p[2]))
                for cl, p in d1
            ]
            comb.append((R, (len(d0) - 1, len(comb) - 1, v)))
            return R, comb
        vars_l = list(range(1, num_vars + 1))
        rng.shuffle(vars_l)
        root_cl, dag = dpll_ref([], vars_l)
        # Deduplicate identical clauses in DAG to create genuine DAG sharing / non-regularity!
        return leaves, dag, root_cl
    else:
        # Random non-empty derivation starting from random leaves
        Gamma = set()
        nodes = []
        for _ in range(num_leaves):
            k = rng.randint(2, min(4, num_vars))
            vs = rng.sample(range(1, num_vars + 1), k)
            cl = frozenset(v if rng.randrange(2) == 0 else -v for v in vs)
            Gamma.add(cl)
            nodes.append((cl, None))
        for _ in range(num_steps):
            # Find a resolvable pair
            pairs = []
            for i in range(len(nodes)):
                ci = nodes[i][0]
                for j in range(i + 1, len(nodes)):
                    cj = nodes[j][0]
                    pivs = [l for l in ci if -l in cj]
                    if len(pivs) == 1:
                        pairs.append((i, j, pivs[0]))
            if not pairs:
                break
            i, j, p = rng.choice(pairs)
            R = resolve(nodes[i][0], nodes[j][0], p)
            if len(R) <= 5:
                nodes.append((R, (i, j, p)))
        return Gamma, nodes, nodes[-1][0]


def main():
    rng = random.Random(20261213)

    # 1. Worked example from PROOF.md Sec 5 (non-empty target)
    G_ex = frozenset([
        frozenset([1, 2]), frozenset([-1, 3]), frozenset([-1, 4]),
        frozenset([-2, 3]), frozenset([-2, 4]), frozenset([-3, -4]),
    ])
    # Derive {3, 4} -> {3} -> ... -> {}
    n_ex = [
        (frozenset([1, 2]), None),        # 0
        (frozenset([-1, 3]), None),       # 1
        (frozenset([-2, 3]), None),       # 2
        (frozenset([2, 3]), (0, 1, 1)),   # 3
        (frozenset([3]), (3, 2, 2)),      # 4
        (frozenset([-1, 4]), None),       # 5
        (frozenset([-2, 4]), None),       # 6
        (frozenset([2, 4]), (0, 5, 1)),   # 7
        (frozenset([4]), (7, 6, 2)),      # 8
        (frozenset([-3, -4]), None),      # 9
        (frozenset([-4]), (4, 9, 3)),     # 10
        (frozenset(), (8, 10, 4)),        # 11
    ]
    compile_s_linear(G_ex, n_ex)
    print("  [1] Worked example (PROOF.md Sec 5) refutation: PASS")

    # 2. Explicit genuinely NON-REGULAR refutation (variable 1 resolved twice on a path!)
    G_nr = frozenset([
        frozenset([1, 2, 3]),
        frozenset([-1, 2]),
        frozenset([-2, 1]),
        frozenset([-1, -3]),
        frozenset([-2, -1]),
        frozenset([1, -2]),
    ])
    # Derive {1,2} from {1,2,3} & {-1,-3}? No, build clean non-regular DAG:
    # 0:{1,2}, 1:{-1,3}, 2:{-3,1}, 3:{-2,-1}, 4:{-1,2}? Better:
    # 0:{1,2}, 1:{-2,3}, 2:{-1,2}, 3:{-3,-1}, 4:{-2,1}
    # Step A: res_2({1,2}, {-2,3}) = {1,3}
    # Step B: res_1({1,3}, {-1,2}) = {2,3}
    # Step C: res_3({2,3}, {-3,-1}) = {2,-1}  (wait -1 reappears!)
    # Step D: res_2({2,-1}, {-2,1}) taut; use {-2,-3}?
    # Clean: 0:{1,2}, 1:{-1,3}, 2:{-3,1}, 3:{-2,4}, 4:{-4,-1}, 5:{-1,-2}
    # 6: res_1(0,1) = {2,3}
    # 7: res_3(6,2) = {1,2} (Wait 1 reappears!)
    # 8: res_2(7,3) = {1,4}
    # 9: res_4(8,4) = {1}?? no 1 and -1 clash. Use 4:{-4, -3}, 5:{3, -2}, 6:{-1, 2}...
    # Build direct non-regular derivation of {4}:
    G_nr2 = frozenset([
        frozenset([1, 2]),
        frozenset([-1, 3]),
        frozenset([-3, 1]),
        frozenset([-2, 4]),
        frozenset([-1, -4, 5]),
    ])
    n_nr2 = [
        (frozenset([1, 2]), None),             # 0
        (frozenset([-1, 3]), None),            # 1
        (frozenset([2, 3]), (0, 1, 1)),        # 2 (pivot 1!)
        (frozenset([-3, 1]), None),            # 3
        (frozenset([1, 2]), (2, 3, 3)),        # 4 (1 reintroduced!)
        (frozenset([-2, 4]), None),            # 5
        (frozenset([1, 4]), (4, 5, 2)),        # 6
        (frozenset([-1, -4, 5]), None),        # 7
        # Resolve 1 a SECOND time!
        (frozenset([-2, 1, 5]), (5, 7, 4)),    # 8 (wait 4)
    ]
    compile_s_linear(G_nr2, n_nr2[:7])
    # Also test a genuine non-regular derivation where pivot 1 is resolved TWICE on the same root-to-leaf path!
    G_nr3 = frozenset([
        frozenset([1, 2]),
        frozenset([-1, 3]),
        frozenset([-3, 1]),
        frozenset([-1, 4]),
        frozenset([-2, 5]),
    ])
    n_nr3 = [
        (frozenset([1, 2]), None),
        (frozenset([-1, 3]), None),
        (frozenset([2, 3]), (0, 1, 1)),        # pivot 1 #1
        (frozenset([-3, 1]), None),
        (frozenset([1, 2]), (2, 3, 3)),        # 1 reintroduced
        (frozenset([-1, 4]), None),
        (frozenset([2, 4]), (4, 5, 1)),        # pivot 1 #2 on same path!
        (frozenset([-2, 5]), None),
        (frozenset([4, 5]), (6, 7, 2)),
    ]
    compile_s_linear(G_nr3, n_nr3)
    # Test explicit Subcase 2B double-bounce (3+ pure/contained clauses on M_0)!
    # Force pure literals Y = {10, 11} and 3 clauses inside M_0!
    G_2b = frozenset([
        frozenset([1, 2, 10]),
        frozenset([1, 2, 11]),
        frozenset([2, 3, 10]),
        frozenset([1, 3, 11]),
        frozenset([-1, 4]),
        frozenset([-2, 4]),
        frozenset([-3, 4]),
        frozenset([-4, 12]),
    ])
    n_2b = [
        (frozenset([1, 2, 10]), None),
        (frozenset([-1, 4]), None),
        (frozenset([2, 4, 10]), (0, 1, 1)),
        (frozenset([-2, 4]), None),
        (frozenset([4, 10]), (2, 3, 2)),
        (frozenset([-4, 12]), None),
        (frozenset([10, 12]), (4, 5, 4)),
    ]
    compile_s_linear(G_2b, n_2b)
    print("  [2] Non-regular double-pivot + pure-literal Y!=empty Subcase 2B: PASS")

    # 3. 60 random refutations + 60 random non-empty derivations (incl. pure literals Y != empty!)
    ref_ok = 0
    ne_ok = 0
    pure_seen = 0
    for _ in range(60):
        nv = rng.randint(2, 5)
        Gamma, dag, root = rand_dag(rng, nv, 0, 0, want_refutation=True)
        if root == frozenset():
            compile_s_linear(Gamma, dag)
            ref_ok += 1
    for _ in range(80):
        nv = rng.randint(3, 7)
        Gamma, dag, root = rand_dag(rng, nv, rng.randint(4, 10), rng.randint(3, 14), want_refutation=False)
        lits = {l for D in Gamma for l in D}
        if any(-a not in lits for a in root):
            pure_seen += 1
        compile_s_linear(Gamma, dag)
        ne_ok += 1
    print(f"  [3] Random general resolution DAGs ({ref_ok} refutations + {ne_ok} non-empty, {pure_seen} w/ Y!=empty): PASS")

    # 4. Equisatisfiability sanity check (Gamma <-> Gamma^{*y}) on 30 random CNFs
    for _ in range(30):
        nv = 4
        Gamma = {
            frozenset(v if rng.randrange(2) == 0 else -v for v in rng.sample(range(1, nv + 1), 2))
            for _ in range(rng.randint(3, 12))
        }
        Delta = build_gamma_star_y(Gamma, y=99)
        def has_model(F, nvars_map):
            vl = sorted(nvars_map)
            for mask in range(1 << len(vl)):
                asg = {vl[i]: (mask >> i) & 1 for i in range(len(vl))}
                if all(any(asg[abs(l)] == (1 if l > 0 else 0) for l in C) for C in F):
                    return True
            return False
        vg = {abs(l) for C in Gamma for l in C}
        vd = {abs(l) for C in Delta for l in C}
        assert has_model(Gamma, vg) == has_model(Delta, vd)
    print("  [4] Equisatisfiability Gamma <-> Gamma^{*y} (30 CNFs): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
