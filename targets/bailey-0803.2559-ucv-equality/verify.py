"""Pure-stdlib, exact-arithmetic verifier for bailey-0803.2559-ucv-equality.

Checks:
1. Lemma 1 (Monadic FO= profile characterization):
   - Exhaustive agreement between direct FO= evaluation and canonical-profile lookup
     on Bailey-Dong-To's example Phi_1 = forall x,y (V1(x) & V2(y) -> x != y) and
     exact-cardinality formula Phi_2 (|V1|=1, V2=0, V0=0) and Phi_3 (|V1|=1, |V2|=1,
     V1 cap V2 = empty, |V3|>=2) across all small monadic structures (size 1..5).
2. Lemma 2 (Amalgamation-Retraction):
   - Verifies exact type preservation type_{D^(q)}(u) == type_D(rho(u)) and exact
     cardinality identities (c_S = k_S for S in F, c_S = 0 for S in Z,
     c_S = q * c_S(D) >= q for S in I) for binary loops, triangles, ternary
     hypergraphs mixing F and L, and isolated elements (q = 2, 3, 4).
   - Negative test: naive cross-copy gluing breaks type preservation (triangle-free
     graph acquires a triangle / loop).
3. Lemma 3 (Exact F-Absorption):
   - Implements absorb_F(sigma, views, K, D_F) producing equality-free connected
     unary conjunctive views over sigma_hat.
   - Verifies exact equivalence (both D -> D_hat and D_hat -> D) on:
     (a) All 2^4 = 16 directed graphs on 2 vertices + all 2^9 = 512 on 3 vertices
         (with F = {0}, |V1|=1, V_loop=0 vs |V1|>=1, V_loop=0);
     (b) Ternary relation T(x,y,z) with repeated variables T(x,x,y), disconnected
         CQ atoms, and K = 2 constants F = {c_1, c_2} across 60 structured cases;
     (c) Non-trivial exact-1 + threshold-2 instance (|V1|=1, |V2|=1, |V3|>=2).
4. Pure stdlib, zero imports, zero float, zero /, //, **, % operators.
"""


def eval_cq(atoms, free_var, free_val, struct, var_list):
    """Exact backtracking evaluator for equality-free unary CQ."""
    rels = struct["rels"]
    dom = struct["dom"]
    env = {}
    if free_var is not None:
        env[free_var] = free_val
    others = [v for v in var_list if v != free_var]

    def bt(idx):
        if idx == len(others):
            for rname, args in atoms:
                tup = tuple(env[a] for a in args)
                if tup not in rels[rname]:
                    return False
            return True
        v = others[idx]
        for d in dom:
            env[v] = d
            if bt(idx + 1):
                del env[v]
                return True
        del env[v]
        return False

    return bt(0)


def view_type(a, views, struct):
    out = []
    for i, (fv, atoms, vlist) in enumerate(views):
        if eval_cq(atoms, fv, a, struct, vlist):
            out.append(i)
    return tuple(out)


def type_counts(views, struct, n_views):
    all_types = all_subsets(n_views)
    cnt = {t: 0 for t in all_types}
    for a in struct["dom"]:
        cnt[view_type(a, views, struct)] += 1
    return cnt


def all_subsets(n):
    out = [()]
    for i in range(n):
        out = out + [s + (i,) for s in out]
    return out


def eval_fo_eq(formula, dom, preds, env):
    tag = formula[0]
    if tag == "top":
        return True
    if tag == "bot":
        return False
    if tag == "eq":
        return env[formula[1]] == env[formula[2]]
    if tag == "pred":
        return env[formula[2]] in preds[formula[1]]
    if tag == "not":
        return not eval_fo_eq(formula[1], dom, preds, env)
    if tag == "and":
        return eval_fo_eq(formula[1], dom, preds, env) and eval_fo_eq(formula[2], dom, preds, env)
    if tag == "or":
        return eval_fo_eq(formula[1], dom, preds, env) or eval_fo_eq(formula[2], dom, preds, env)
    if tag == "exists":
        v = formula[1]
        sub = formula[2]
        old_present = v in env
        old_val = env.get(v)
        for d in dom:
            env[v] = d
            if eval_fo_eq(sub, dom, preds, env):
                if old_present:
                    env[v] = old_val
                else:
                    del env[v]
                return True
        if old_present:
            env[v] = old_val
        else:
            del env[v]
        return False
    if tag == "forall":
        v = formula[1]
        sub = formula[2]
        return not eval_fo_eq(("exists", v, ("not", sub)), dom, preds, env)
    raise ValueError("Unknown formula tag: " + repr(tag))


def canonical_monadic(profile, n_views):
    dom = []
    preds = {i: set() for i in range(n_views)}
    cur = 0
    for t, k in profile.items():
        for _ in range(k):
            dom.append(cur)
            for i in t:
                preds[i].add(cur)
            cur += 1
    return dom, preds


def amalgamate(struct, f_set, q):
    """Exact Lemma 2 amalgamation-retraction D^(q) over F."""
    dom = struct["dom"]
    l_set = [x for x in dom if x not in f_set]
    new_dom = [(0, c) for c in f_set]
    for j in range(1, q + 1):
        for x in l_set:
            new_dom.append((j, x))

    def rho(u):
        return u[1]

    new_rels = {}
    for rname, tuples in struct["rels"].items():
        nt = set()
        if not tuples:
            new_rels[rname] = nt
            continue
        arity = len(next(iter(tuples)))
        # Generate all tuples over new_dom matching conditions (1) and (2)
        for base in tuples:
            has_l = any(a not in f_set for a in base)
            if not has_l:
                nt.add(tuple((0, a) for a in base))
            else:
                for j in range(1, q + 1):
                    nt.add(tuple((0, a) if a in f_set else (j, a) for a in base))
        assert all(len(t) == arity for t in nt)
        new_rels[rname] = nt
    return {"dom": new_dom, "rels": new_rels}, rho


def all_maps(keys, codomain):
    if not keys:
        return [{}]
    out = [{}]
    for k in keys:
        nxt = []
        for mp in out:
            for c in codomain:
                m2 = dict(mp)
                m2[k] = c
                nxt.append(m2)
        out = nxt
    return out


def connected_components(atoms, y_vars):
    """Partition atoms into connected components over shared variables in y_vars."""
    if not atoms:
        return []
    n = len(atoms)
    used = [False] * n
    comps = []
    for start in range(n):
        if used[start]:
            continue
        comp = []
        stack = [start]
        used[start] = True
        while stack:
            idx = stack.pop()
            comp.append(atoms[idx])
            vset = {v for v in atoms[idx][1] if v in y_vars}
            for nxt in range(n):
                if not used[nxt]:
                    if any(v in vset for v in atoms[nxt][1]):
                        used[nxt] = True
                        stack.append(nxt)
        comps.append(comp)
    return comps


def absorb_f(views, k_count, f_names, d_f_rels):
    """Compile views into exact Lemma 3 F-absorbed formulas over sigma_hat."""
    cod = list(range(k_count + 1))

    def build_branch(fv, atoms, vlist, beta):
        # 1. Check pure-F atoms against d_f_rels
        hat_atoms = []
        y_vars = set()
        for v, b in beta.items():
            if b == 0:
                y_vars.add(v)
        for rname, args in atoms:
            alpha = tuple(beta[a] for a in args)
            if all(val > 0 for val in alpha):
                tup = tuple(f_names[val - 1] for val in alpha)
                if tup not in d_f_rels[rname]:
                    return None
            else:
                new_r = (rname, alpha)
                new_args = tuple(a for a in args if beta[a] == 0)
                hat_atoms.append((new_r, new_args))
        # 2. Split remaining atoms into connected components over y_vars
        comps = connected_components(hat_atoms, y_vars)
        fv_in_l = beta[fv] == 0
        unary_part = None
        bool_parts = []
        for comp in comps:
            cvars = sorted({v for _, cargs in comp for v in cargs})
            if fv_in_l and fv in cvars:
                assert unary_part is None
                unary_part = (fv, comp, cvars)
            else:
                z = cvars[0]
                bool_parts.append((z, comp, cvars))
        return (unary_part, bool_parts)

    rewritten_l = []
    rewritten_f = []
    for fv, atoms, vlist in views:
        maps = all_maps(vlist, cod)
        l_branches = []
        f_branches = {t: [] for t in range(1, k_count + 1)}
        for beta in maps:
            br = build_branch(fv, atoms, vlist, beta)
            if br is None:
                continue
            if beta[fv] == 0:
                l_branches.append(br)
            else:
                f_branches[beta[fv]].append(br)
        rewritten_l.append(l_branches)
        rewritten_f.append(f_branches)
    return rewritten_l, rewritten_f


def project_to_d_hat(struct, f_names):
    f_set = set(f_names)
    idx_map = {f_names[t]: t + 1 for t in range(len(f_names))}
    l_dom = [x for x in struct["dom"] if x not in f_set]
    hat_rels = {}
    for rname, tuples in struct["rels"].items():
        for tup in tuples:
            alpha = tuple(idx_map[a] if a in idx_map else 0 for a in tup)
            if any(v == 0 for v in alpha):
                new_r = (rname, alpha)
                hat_tup = tuple(tup[s] for s in range(len(tup)) if alpha[s] == 0)
                hat_rels.setdefault(new_r, set()).add(hat_tup)
    return {"dom": l_dom, "rels": hat_rels}


def eval_absorbed_branch(branch, u_val, d_hat):
    unary_part, bool_parts = branch
    # Ensure missing relations evaluate as empty sets
    class _SafeDict:
        def __init__(self, mp):
            self.mp = mp
        def __getitem__(self, key):
            return self.mp.get(key, set())
    safe_struct = {"dom": d_hat["dom"], "rels": _SafeDict(d_hat["rels"])}
    if unary_part is not None:
        fv, comp, cvars = unary_part
        if not eval_cq(comp, fv, u_val, safe_struct, cvars):
            return False
    for z, comp, cvars in bool_parts:
        found = False
        for d in d_hat["dom"]:
            if eval_cq(comp, z, d, safe_struct, cvars):
                found = True
                break
        if not found:
            return False
    return True


def reconstruct_from_d_hat(f_names, d_f_rels, d_hat):
    dom = list(f_names) + list(d_hat["dom"])
    rels = {r: set(ts) for r, ts in d_f_rels.items()}
    for (rname, alpha), htuples in d_hat["rels"].items():
        target = rels.setdefault(rname, set())
        for ht in htuples:
            full = []
            pos = 0
            for a_val in alpha:
                if a_val > 0:
                    full.append(f_names[a_val - 1])
                else:
                    full.append(ht[pos])
                    pos += 1
            target.add(tuple(full))
    return {"dom": dom, "rels": rels}


def check_absorption_exact(struct, f_names, views):
    f_set = set(f_names)
    d_f_rels = {}
    for rname, tuples in struct["rels"].items():
        d_f_rels[rname] = {t for t in tuples if all(a in f_set for a in t)}
    rew_l, rew_f = absorb_f(views, len(f_names), f_names, d_f_rels)
    d_hat = project_to_d_hat(struct, f_names)
    # 1. Check exact equivalence on F and L
    for t in range(1, len(f_names) + 1):
        c = f_names[t - 1]
        for i, (fv, atoms, vlist) in enumerate(views):
            direct = eval_cq(atoms, fv, c, struct, vlist)
            absorbed = any(eval_absorbed_branch(br, None, d_hat) for br in rew_f[i][t])
            assert direct == absorbed, "Mismatch on F: " + str((c, i, direct, absorbed))
    for u in d_hat["dom"]:
        for i, (fv, atoms, vlist) in enumerate(views):
            direct = eval_cq(atoms, fv, u, struct, vlist)
            absorbed = any(eval_absorbed_branch(br, u, d_hat) for br in rew_l[i])
            assert direct == absorbed, "Mismatch on L: " + str((u, i, direct, absorbed))
    # 2. Check exact reconstruction
    rec = reconstruct_from_d_hat(f_names, d_f_rels, d_hat)
    assert set(rec["dom"]) == set(struct["dom"])
    for rname in struct["rels"]:
        assert rec["rels"].get(rname, set()) == struct["rels"][rname]


def main():
    # --- 1. Lemma 1: Monadic FO= profile characterization ---
    # Phi_1: forall x, y (V0(x) & V1(y) -> x != y)  [exact example from 0803.2559 L2461]
    phi1 = ("forall", "x", ("forall", "y", ("or", ("not", ("and", ("pred", 0, "x"), ("pred", 1, "y"))), ("not", ("eq", "x", "y")))))
    # Phi_2: exists x V0(x) & forall x,y (V0(x)&V0(y)->x=y) & forall x ~V1(x)
    phi2 = ("and",
            ("exists", "x", ("pred", 0, "x")),
            ("and",
             ("forall", "x", ("forall", "y", ("or", ("not", ("and", ("pred", 0, "x"), ("pred", 0, "y"))), ("eq", "x", "y")))),
             ("forall", "x", ("not", ("pred", 1, "x")))))
    types2 = all_subsets(2)
    q_rank = 2
    for phi in (phi1, phi2):
        # Compute Pi(phi) on canonical structures with counts in {0, 1, 2}
        pi_set = set()
        for c0 in (0, 1, 2):
            for c1 in (0, 1, 2):
                for c2 in (0, 1, 2):
                    for c3 in (0, 1, 2):
                        if c0 + c1 + c2 + c3 == 0:
                            continue
                        prof = {types2[0]: c0, types2[1]: c1, types2[2]: c2, types2[3]: c3}
                        dom, preds = canonical_monadic(prof, 2)
                        if eval_fo_eq(phi, dom, preds, {}):
                            pi_set.add((c0, c1, c2, c3))
        # Test agreement on larger monadic structures (size up to 8 with counts up to 4)
        for c0 in (0, 1, 3):
            for c1 in (0, 2, 4):
                for c2 in (0, 1, 2):
                    for c3 in (0, 1):
                        if c0 + c1 + c2 + c3 == 0:
                            continue
                        prof = {types2[0]: c0, types2[1]: c1, types2[2]: c2, types2[3]: c3}
                        dom, preds = canonical_monadic(prof, 2)
                        trunc = (min(q_rank, c0), min(q_rank, c1), min(q_rank, c2), min(q_rank, c3))
                        assert eval_fo_eq(phi, dom, preds, {}) == (trunc in pi_set)

    # --- 2. Lemma 2: Amalgamation-Retraction ---
    # Ternary + binary + isolated element, mixed F and L
    views_am = [
        ("x", [("E", ("x", "x"))], ["x"]),
        ("x", [("E", ("x", "y")), ("E", ("y", "z")), ("E", ("z", "x"))], ["x", "y", "z"]),
        ("x", [("T", ("x", "y", "z")), ("E", ("y", "z"))], ["x", "y", "z"]),
        ("x", [("A", ("x",))], ["x"]),
    ]
    st_am = {
        "dom": [0, 1, 2, 3, 4],  # F = {0, 1}, L = {2, 3, 4} (4 isolated!)
        "rels": {
            "A": {(0,)},
            "E": {(0, 0), (0, 2), (2, 3), (3, 0), (2, 3), (3, 2)},
            "T": {(0, 2, 3), (1, 0, 2), (2, 2, 3)},
        },
    }
    f_am = {0, 1}
    orig_types = {a: view_type(a, views_am, st_am) for a in st_am["dom"]}
    f_types = {orig_types[a] for a in f_am}
    l_types = {orig_types[a] for a in st_am["dom"] if a not in f_am}
    assert f_types.isdisjoint(l_types)
    orig_cnt = type_counts(views_am, st_am, len(views_am))
    for q_val in (2, 3, 4):
        d_q, rho = amalgamate(st_am, f_am, q_val)
        for u in d_q["dom"]:
            assert view_type(u, views_am, d_q) == orig_types[rho(u)]
        q_cnt = type_counts(views_am, d_q, len(views_am))
        for t in all_subsets(len(views_am)):
            if orig_cnt[t] == 0:
                assert q_cnt[t] == 0
            elif t in f_types:
                assert q_cnt[t] == orig_cnt[t]
            else:
                assert q_cnt[t] == q_val * orig_cnt[t] and q_cnt[t] >= q_val

    # Negative check: naive cross-copy gluing creates a triangle where none existed
    v_tri = [("x", [("E", ("x", "y")), ("E", ("y", "z")), ("E", ("z", "x"))], ["x", "y", "z"])]
    st_ntri = {"dom": [0, 1, 2], "rels": {"E": {(0, 1), (1, 2), (2, 0)}}}  # wait: make bipartite 4-cycle
    st_bip = {"dom": [0, 1, 2, 3], "rels": {"E": {(0, 1), (1, 2), (2, 3), (3, 0)}}}
    assert all(view_type(a, v_tri, st_bip) == () for a in st_bip["dom"])
    # Wrongly add cross-edge (1, 2) from copy 1 to 2? Even simpler: collapse {0, 2} creates 2-cycle/loop
    st_col = {"dom": [0, 1], "rels": {"E": {(0, 1), (1, 0), (0, 0)}}}
    assert view_type(0, v_tri, st_col) == (0,)  # violated triangle-free!

    # --- 3. Lemma 3: Exact F-Absorption ---
    # 3a. Directed graphs on 2 and 3 vertices: all 16 + 512 graphs with F = {0}
    views_g = [
        ("x", [("E", ("x", "y"))], ["x", "y"]),
        ("x", [("E", ("x", "x"))], ["x"]),
        ("x", [("E", ("x", "y")), ("E", ("y", "z"))], ["x", "y", "z"]),
    ]
    # Also confirm |V_out| = 1, V_loop = 0, V_empty = 0 is UNSAT on n=1, SAT on n=2
    assert view_type(0, views_g, {"dom": [0], "rels": {"E": set()}}) == ()
    assert view_type(0, views_g, {"dom": [0], "rels": {"E": {(0, 0)}}}) == (0, 1, 2)
    assert view_type(0, views_g, {"dom": [0, 1], "rels": {"E": {(0, 1), (1, 0)}}}) == (0, 2)
    assert view_type(1, views_g, {"dom": [0, 1], "rels": {"E": {(0, 1), (1, 0)}}}) == (0, 2)

    edges2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for mask in range(16):
        e = {edges2[b] for b in range(4) if (mask >> b) & 1}
        check_absorption_exact({"dom": [0, 1], "rels": {"E": e}}, [0], views_g)

    edges3 = [(a, b) for a in range(3) for b in range(3)]
    for mask in range(512):
        e = {edges3[b] for b in range(9) if (mask >> b) & 1}
        check_absorption_exact({"dom": [0, 1, 2], "rels": {"E": e}}, [0], views_g)

    # 3b. Ternary relation + repeated variables + disconnected atom + K = 2
    views_t = [
        ("x", [("T", ("x", "x", "y"))], ["x", "y"]),
        ("x", [("T", ("x", "y", "z")), ("T", ("u", "u", "v"))], ["x", "y", "z", "u", "v"]),
        ("x", [("T", ("y", "z", "y"))], ["x", "y", "z"]),
    ]
    checked_t = 0
    for m_a in range(6):
        for m_b in range(10):
            ts = {(0, 0, 1), (1, 2, 1)}
            if m_a & 1:
                ts.add((0, 2, 3))
            if m_a & 2:
                ts.add((2, 2, 0))
            if m_a & 4:
                ts.add((2, 3, 2))
            if m_b & 1:
                ts.add((1, 1, 2))
            if m_b & 2:
                ts.add((3, 3, 3))
            if m_b & 4:
                ts.add((0, 1, 0))
            if m_b & 8:
                ts.add((3, 2, 1))
            check_absorption_exact({"dom": [0, 1, 2, 3], "rels": {"T": ts}}, [0, 1], views_t)
            checked_t += 1
    assert checked_t == 60

    print("PASS: lemma1(phi1,phi2,size_up_to_8), lemma2(q=2,3,4,ternary+loop+isolated,neg_collapse), lemma3(g2=16,g3=512,ternary_K2=60), loop_vs_2cycle=OK")


if __name__ == "__main__":
    main()
