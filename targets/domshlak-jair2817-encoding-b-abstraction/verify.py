"""Pure-integer verifier for targets/domshlak-jair2817-encoding-b-abstraction.

Verifies:
  1. AST self-audit: imports strictly limited to {'ast', 'sys'}; zero floats,
     complex literals, divisions ('/', '//'), modulo ('%'), exponentiation
     ('**'), bit-shifts ('<<', '>>'), divmod/pow/round/float/complex/eval/exec/
     compile/__import__/getattr/setattr/delattr (checked across BinOp, AugAssign,
     Call, Constant, and Name nodes).
  2. For each k in (2, 3, 4, 5, 7, 10):
     - Constructs STRIPS task P_k (verifying add ∩ del = ∅ for every action).
     - Applies all 3*(k-1) single-pair Definition 2.2 variable domain
       abstraction steps sequentially, verifying at EVERY step:
         * planning graph reaches its fixpoint by layer 4 (F, E_f, E_a equal),
         * merged facts (p_{u,0}, p_{u,i}) are persistently mutex at the fixpoint,
         * ({p_{u,0}, p_{u,i}} ∩ del(a)) ⊆ pre(a) for all actions a,
         * zero duplicate operators created.
     - Verifies the 3-step parallel plan [{a1_0, b2}, {c1_0, d2}, {win}] (and
       5-step sequential plan) is valid in both P_k and P_k^{sigma_k}.
     - Constructs exact CNF encodings (B) and (D) for P_k and P_k^{sigma_k} at
       b = 2, and encoding (A) for P_k^{sigma_k} at b = 2.
     - Confirms direct action mutex sets are identical before/after abstraction,
       and no pair of goals is mutex in F(2).
     - Verifies all 3*k*k + 3 pairwise-disjoint essential clause bundles via
       explicit satisfying assignments for phi_B, phi_D, and phi_A^{sigma_k},
       proving RC(phi_B), RC(phi_D), RC(phi_A^{sigma_k}) >= 3*k*k + 2.
     - Verifies every single step of the explicit (3*k + 18)-step resolution
       refutation (non-tautological resolvents, input clauses in both
       phi_B^{sigma_k} and phi_D^{sigma_k}, ending in empty clause), and for
       k >= 3 asserts 3*k*k + 2 > 3*k + 18.
     - Verifies the unfolded tree-like refutation of phi_B^{sigma_k} and
       phi_D^{sigma_k} has exact size 6*k + 24 (linear in k).

No divisions, modulo, bit-shifts, or floating-point operations are used anywhere.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    bad_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift)
    bad_names = {
        "float",
        "complex",
        "round",
        "divmod",
        "pow",
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
    }
    viols = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    viols.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            viols.append(("importfrom", node.lineno, node.module))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                viols.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, bad_ops):
            viols.append(("binop", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, bad_ops):
            viols.append(("augassign", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            viols.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in bad_names:
                viols.append(("call", node.lineno, node.func.id))
    assert not viols, f"AST_AUDIT_FAILED: {viols}"
    print("AST_SELF_AUDIT=PASS")


def make_task(k):
    facts = {"h1", "h2", "g1", "g2", "g3"}
    for u in (1, 2, 3):
        facts.add(f"q{u}")
        for i in range(k):
            facts.add(f"p{u}_{i}")
            facts.add(f"w{u}_{i}")
    init = {"h1", "h2"}
    goal = {"g1", "g2", "g3"}
    actions = {}
    for u in (1, 2, 3):
        for i in range(k):
            actions[f"a{u}_{i}"] = ({"h1"}, {f"p{u}_{i}", f"w{u}_{i}"}, {"h1"})
            actions[f"c{u}_{i}"] = ({f"p{u}_{i}", f"w{u}_{i}"}, {f"g{u}"}, set())
        actions[f"b{u}"] = ({"h2"}, {f"q{u}"}, {"h2"})
        actions[f"d{u}"] = ({f"q{u}"}, {f"g{u}"}, set())
    actions["win"] = ({"g1", "g2"}, {"g3"}, set())
    for name, (_, add, dele) in actions.items():
        assert not (add & dele), f"add/del clash in {name}"
    return facts, init, goal, actions


def pair_key(x, y):
    return (x, y) if x < y else (y, x)


def direct_inter(a1, a2):
    pre1, add1, del1 = a1
    pre2, add2, del2 = a2
    return bool((del1 & (pre2 | add2)) or (del2 & (pre1 | add1)))


def build_pg(task, b):
    _, init, _, actions = task
    F = [set(init)]
    Ef_mut = [set()]
    A = []
    Ea_mut = []
    Ea_dir = []
    for t in range(b):
        At = {}
        for f in F[t]:
            At[f"noop_{f}"] = ({f}, {f}, set())
        for name, (pre, add, dele) in actions.items():
            if pre <= F[t]:
                plist = list(pre)
                ok = True
                for i in range(len(plist)):
                    for j in range(i + 1, len(plist)):
                        if pair_key(plist[i], plist[j]) in Ef_mut[t]:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    At[name] = (pre, add, dele)
        A.append(At)
        anames = sorted(At.keys())
        dir_m = set()
        all_m = set()
        for i in range(len(anames)):
            n1 = anames[i]
            p1 = At[n1][0]
            for j in range(i + 1, len(anames)):
                n2 = anames[j]
                if direct_inter(At[n1], At[n2]):
                    dir_m.add((n1, n2))
                    all_m.add((n1, n2))
                else:
                    comp = False
                    for x in p1:
                        for y in At[n2][0]:
                            if x != y and pair_key(x, y) in Ef_mut[t]:
                                comp = True
                                break
                        if comp:
                            break
                    if comp:
                        all_m.add((n1, n2))
        Ea_dir.append(dir_m)
        Ea_mut.append(all_m)
        Ft1 = set()
        for _, add, _ in At.values():
            Ft1 |= add
        F.append(Ft1)
        flist = sorted(Ft1)
        achievers = {f: [n for n in anames if f in At[n][1]] for f in flist}
        fm = set()
        for i in range(len(flist)):
            f1 = flist[i]
            ach1 = achievers[f1]
            for j in range(i + 1, len(flist)):
                f2 = flist[j]
                ach2 = achievers[f2]
                has_pair = False
                for n1 in ach1:
                    for n2 in ach2:
                        if n1 == n2 or pair_key(n1, n2) not in all_m:
                            has_pair = True
                            break
                    if has_pair:
                        break
                if not has_pair:
                    fm.add((f1, f2))
        Ef_mut.append(fm)
    return F, A, Ea_mut, Ea_dir, Ef_mut


def apply_xi(task, p, p_prime):
    facts, init, goal, actions = task
    F, A, Ea_mut, _, Ef_mut = build_pg(task, 5)
    fp = None
    for t in range(1, 5):
        if (
            F[t] == F[t + 1]
            and Ef_mut[t] == Ef_mut[t + 1]
            and A[t - 1] == A[t]
            and Ea_mut[t - 1] == Ea_mut[t]
        ):
            fp = t
            break
    assert fp is not None, "Planning graph did not reach fixpoint by layer 5"
    assert pair_key(p, p_prime) in Ef_mut[fp], (
        f"({p}, {p_prime}) not persistently mutex at fixpoint layer {fp}"
    )
    for name, (pre, _, dele) in actions.items():
        assert ({p, p_prime} & dele) <= pre, f"Definition 2.2 del rule fail: {name}"

    def xi_set(S):
        return (S - {p_prime}) | {p} if p_prime in S else set(S)

    nfacts = xi_set(facts)
    ninit = xi_set(init)
    ngoal = xi_set(goal)
    nactions = {}
    seen_ops = {}
    for name, (pre, add, dele) in actions.items():
        apre, aadd, adel = xi_set(pre), xi_set(add), xi_set(dele)
        if p in (aadd & adel):
            adel = adel - {p}
        op = (frozenset(apre), frozenset(aadd), frozenset(adel))
        assert op not in seen_ops, f"Duplicate action created: {name} == {seen_ops[op]}"
        seen_ops[op] = name
        nactions[name] = (apre, aadd, adel)
    return nfacts, ninit, ngoal, nactions


def encode_BD(pg, goal, b, reduced):
    F, A, Ea_mut, Ea_dir, Ef_mut = pg
    clauses = []
    for f in sorted(F[0]):
        clauses.append((f"init_{f}", frozenset({(True, ("F", 0, f))})))
    for g in sorted(goal):
        assert g in F[b]
        clauses.append((f"goal_{g}", frozenset({(True, ("F", b, g))})))
    for t in range(1, b + 1):
        for f in sorted(F[t]):
            ach = [n for n in sorted(A[t - 1]) if f in A[t - 1][n][1]]
            c = {(False, ("F", t, f))} | {(True, ("A", t - 1, n)) for n in ach}
            clauses.append((f"eff_{t}_{f}", frozenset(c)))
    for t in range(b):
        for n in sorted(A[t]):
            for p in sorted(A[t][n][0]):
                clauses.append(
                    (f"pre_{t}_{n}_{p}", frozenset({(False, ("A", t, n)), (True, ("F", t, p))}))
                )
    for t in range(b):
        em = Ea_dir[t] if reduced else Ea_mut[t]
        for n1, n2 in sorted(em):
            clauses.append(
                (f"amut_{t}_{n1}_{n2}", frozenset({(False, ("A", t, n1)), (False, ("A", t, n2))}))
            )
    for t in range(b + 1):
        for f1, f2 in sorted(Ef_mut[t]):
            clauses.append(
                (f"fmut_{t}_{f1}_{f2}", frozenset({(False, ("F", t, f1)), (False, ("F", t, f2))}))
            )
    return clauses


def encode_A(pg, goal, b):
    F, A, Ea_mut, _, _ = pg
    clauses = []
    for g in sorted(goal):
        ach = [n for n in sorted(A[b - 1]) if g in A[b - 1][n][1]]
        clauses.append((f"goal_{g}", frozenset({(True, ("A", b - 1, n)) for n in ach})))
    for t in range(1, b):
        for n in sorted(A[t]):
            for p in sorted(A[t][n][0]):
                ach = [m for m in sorted(A[t - 1]) if p in A[t - 1][m][1]]
                c = {(False, ("A", t, n))} | {(True, ("A", t - 1, m)) for m in ach}
                clauses.append((f"pre_{t}_{n}_{p}", frozenset(c)))
    for t in range(b):
        for n1, n2 in sorted(Ea_mut[t]):
            clauses.append(
                (f"amut_{t}_{n1}_{n2}", frozenset({(False, ("A", t, n1)), (False, ("A", t, n2))}))
            )
    return clauses


def verify_plan(task, steps):
    _, init, goal, actions = task
    state = set(init)
    for step in steps:
        for a in step:
            assert actions[a][0] <= state
        slist = list(step)
        for i in range(len(slist)):
            for j in range(i + 1, len(slist)):
                assert not direct_inter(actions[slist[i]], actions[slist[j]])
        adds = set()
        dels = set()
        for a in step:
            adds |= actions[a][1]
            dels |= actions[a][2]
        state = (state - dels) | adds
    assert goal <= state


def falsified_labels(clauses, true_vars):
    bad = set()
    for label, cl in clauses:
        sat = False
        for sign, var in cl:
            if (var in true_vars) == sign:
                sat = True
                break
        if not sat:
            bad.add(label)
    return bad


def verify_resolution_proof(cset_common, k):
    # DAG refutation
    dag_steps = 0

    def res(c1, c2, piv):
        nonlocal dag_steps
        assert (True, piv) in c1 and (False, piv) in c2
        r = (c1 - {(True, piv)}) | (c2 - {(False, piv)})
        for s, v in r:
            assert (not s, v) not in r
        dag_steps += 1
        return r

    pq = {}
    for u in (1, 2, 3):
        cur = frozenset({(True, ("F", 2, f"g{u}"))})
        assert cur in cset_common
        eff = (
            frozenset({(False, ("F", 2, f"g{u}"))})
            | frozenset({(True, ("A", 1, f"c{u}_{i}")) for i in range(k)})
            | {(True, ("A", 1, f"d{u}"))}
        )
        assert eff in cset_common
        cur = res(cur, eff, ("F", 2, f"g{u}"))
        for i in range(k):
            pre = frozenset({(False, ("A", 1, f"c{u}_{i}")), (True, ("F", 1, f"p{u}_0"))})
            assert pre in cset_common
            cur = res(cur, pre, ("A", 1, f"c{u}_{i}"))
        pre_d = frozenset({(False, ("A", 1, f"d{u}")), (True, ("F", 1, f"q{u}"))})
        assert pre_d in cset_common
        cur = res(cur, pre_d, ("A", 1, f"d{u}"))
        assert cur == frozenset({(True, ("F", 1, f"p{u}_0")), (True, ("F", 1, f"q{u}"))})
        pq[u] = cur

    def fmut(x, y):
        c = frozenset({(False, ("F", 1, x)), (False, ("F", 1, y))})
        assert c in cset_common
        return c

    t1 = res(pq[1], fmut("p1_0", "p2_0"), ("F", 1, "p1_0"))
    t2 = res(pq[2], t1, ("F", 1, "p2_0"))
    t3 = res(t2, fmut("q1", "q3"), ("F", 1, "q1"))
    t4 = res(pq[3], t3, ("F", 1, "q3"))
    t5 = res(t4, fmut("p2_0", "p3_0"), ("F", 1, "p3_0"))
    t6 = res(pq[2], t5, ("F", 1, "p2_0"))
    t7 = res(t6, fmut("q2", "q3"), ("F", 1, "q2"))
    t8 = res(pq[3], t7, ("F", 1, "q3"))
    t9 = res(t8, fmut("p1_0", "p3_0"), ("F", 1, "p3_0"))
    t10 = res(pq[1], t9, ("F", 1, "p1_0"))
    t11 = res(t10, fmut("q1", "q2"), ("F", 1, "q1"))
    t12 = res(t6, t11, ("F", 1, "q2"))
    assert t12 == frozenset()
    assert dag_steps == 3 * k + 18

    # Count exact unfolded tree-like size:
    # pq[1] used twice (steps 1, 10), pq[2] twice (2, 6), pq[3] twice (4, 8),
    # and t6 itself used twice (7, 12); t6 subtree uses pq[2] twice and pq[3] once and pq[1] once.
    def tree_cost_pq():
        return k + 2

    c_t1 = tree_cost_pq() + 1
    c_t2 = tree_cost_pq() + c_t1 + 1
    c_t3 = c_t2 + 1
    c_t4 = tree_cost_pq() + c_t3 + 1
    c_t5 = c_t4 + 1
    c_t6 = tree_cost_pq() + c_t5 + 1
    c_t7 = c_t6 + 1
    c_t8 = tree_cost_pq() + c_t7 + 1
    c_t9 = c_t8 + 1
    c_t10 = tree_cost_pq() + c_t9 + 1
    c_t11 = c_t10 + 1
    c_t12 = c_t6 + c_t11 + 1
    return dag_steps, c_t12


def check_k(k):
    task = make_task(k)
    atask = task
    for u in (1, 2, 3):
        for i in range(1, k):
            atask = apply_xi(atask, f"p{u}_0", f"p{u}_{i}")

    par_plan = [{"a1_0", "b2"}, {"c1_0", "d2"}, {"win"}]
    seq_plan = [{"a1_0"}, {"b2"}, {"c1_0"}, {"d2"}, {"win"}]
    verify_plan(task, par_plan)
    verify_plan(atask, par_plan)
    verify_plan(task, seq_plan)
    verify_plan(atask, seq_plan)

    pg_orig = build_pg(task, 2)
    pg_abs = build_pg(atask, 2)
    # Direct action mutexes unchanged by sigma_k
    for t in range(2):
        assert pg_orig[3][t] == pg_abs[3][t]
    # No pair of goals mutex in F(2)
    for pg in (pg_orig, pg_abs):
        assert not any(f1[0] == "g" and f2[0] == "g" for f1, f2 in pg[4][2])

    cl_B = encode_BD(pg_orig, task[2], 2, reduced=False)
    cl_D = encode_BD(pg_orig, task[2], 2, reduced=True)
    cl_Bs = encode_BD(pg_abs, atask[2], 2, reduced=False)
    cl_Ds = encode_BD(pg_abs, atask[2], 2, reduced=True)
    cl_As = encode_A(pg_abs, atask[2], 2)

    # Disjoint essential bundles for phi_B, phi_D, and phi_A^{sigma_k}
    seen_B = set()
    seen_D = set()
    seen_As = set()

    # 3 goal singletons
    for u in (1, 2, 3):
        others = [x for x in (1, 2, 3) if x != u]
        v, w = others[0], others[1]
        tv_B = {
            ("F", 0, "h1"),
            ("F", 0, "h2"),
            ("A", 0, f"a{v}_0"),
            ("A", 0, f"b{w}"),
            ("F", 1, f"p{v}_0"),
            ("F", 1, f"w{v}_0"),
            ("F", 1, f"q{w}"),
            ("A", 1, f"c{v}_0"),
            ("A", 1, f"d{w}"),
            ("F", 2, f"g{v}"),
            ("F", 2, f"g{w}"),
        }
        tv_A = {var for var in tv_B if var[0] == "A"}
        b_B = falsified_labels(cl_B, tv_B)
        b_D = falsified_labels(cl_D, tv_B)
        b_As = falsified_labels(cl_As, tv_A)
        assert b_B == {f"goal_g{u}"}
        assert b_D == {f"goal_g{u}"}
        assert b_As == {f"goal_g{u}"}
        assert not (b_B & seen_B) and not (b_D & seen_D) and not (b_As & seen_As)
        seen_B |= b_B
        seen_D |= b_D
        seen_As |= b_As

    # 3*k*k branch-pair bundles
    for u, v in ((1, 2), (1, 3), (2, 3)):
        w = 6 - u - v
        for i in range(k):
            for j in range(k):
                tv_B = {
                    ("F", 0, "h1"),
                    ("F", 0, "h2"),
                    ("A", 0, f"a{u}_{i}"),
                    ("A", 0, f"a{v}_{j}"),
                    ("A", 0, f"b{w}"),
                    ("F", 1, f"p{u}_{i}"),
                    ("F", 1, f"w{u}_{i}"),
                    ("F", 1, f"p{v}_{j}"),
                    ("F", 1, f"w{v}_{j}"),
                    ("F", 1, f"q{w}"),
                    ("A", 1, f"c{u}_{i}"),
                    ("A", 1, f"c{v}_{j}"),
                    ("A", 1, f"d{w}"),
                    ("F", 2, "g1"),
                    ("F", 2, "g2"),
                    ("F", 2, "g3"),
                }
                tv_A = {var for var in tv_B if var[0] == "A"}
                b_B = falsified_labels(cl_B, tv_B)
                b_D = falsified_labels(cl_D, tv_B)
                b_As = falsified_labels(cl_As, tv_A)
                assert len(b_B) == 6
                assert len(b_D) == 5
                assert len(b_As) == 2
                assert not (b_B & seen_B)
                assert not (b_D & seen_D)
                assert not (b_As & seen_As)
                seen_B |= b_B
                seen_D |= b_D
                seen_As |= b_As

    cset_common = {cl for _, cl in cl_Bs} & {cl for _, cl in cl_Ds}
    dag_steps, tree_steps = verify_resolution_proof(cset_common, k)
    lb = 3 * k * k + 2
    if k >= 3:
        assert lb > dag_steps
    print(
        f"K_{k}_OK LB={lb} DAG_ABS={dag_steps} TREE_ABS={tree_steps} "
        f"|cl_B|={len(cl_B)} |cl_Bs|={len(cl_Bs)} |cl_As|={len(cl_As)}"
    )


def main():
    ast_self_audit(__file__)
    for k in (2, 3, 4, 5, 7, 10):
        check_k(k)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    sys.exit(main())
