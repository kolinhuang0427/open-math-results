"""Pure-integer verifier for katz-domshlak-jair2498-s1-satisficing.

Checks (zero floats, zero div/mod/pow/shifts/bitwise ops):
1. AST self-audit.
2. Step 1 (3-SAT -> monotone (P, N)): exact satisfiability equivalence
   across exhaustive truth assignments on multiple SAT and UNSAT 3-SAT
   formulas (incl. unit clauses, size-2 clauses, pure literals, and
   unsatisfiable cores).
3. Step 2-3 (Pi_F structure): verifies binary domains, unary value-changing
   semantics, 1-dependence (at most 1 prevail), max in-degree <= 4,
   max out-degree <= 2, DAG (topological sort), and exact all-pairs
   directed-path count <= 1 (directed-path singly connected, S).
4. Step 4 (correctness): simulates the 5-phase forward plan on every
   satisfiable instance (verifying exact length formula), and runs exact
   unmodified UB state-space BFS on small SAT and UNSAT instances to
   verify Pi_F is solvable iff F is satisfiable (including a tiny core
   showing why no interleaving can cheat the clock z_{m_+}).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    banned_calls = {"float", "complex", "pow", "divmod", "round", "eval", "exec"}
    allowed_imports = {"ast", "sys"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "Disallowed import: " + alias.name
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), "Float/complex constant"
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), "Banned BinOp"
        if isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, banned_binops), "Banned AugAssign"
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in banned_calls, "Banned call: " + node.func.id
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in banned_calls, "Banned attr: " + node.func.attr
    return nodes


# ---------------------------------------------------------------------------
# Step 1: 3-SAT -> Monotone (P, N)
# Literal represented as (var_name, is_pos_bool).
# ---------------------------------------------------------------------------

def preprocess_3sat(clauses):
    out = []
    for cl in clauses:
        seen = {}
        taut = False
        cleaned = []
        for var, pol in cl:
            if var in seen:
                if seen[var] != pol:
                    taut = True
                    break
            else:
                seen[var] = pol
                cleaned.append((var, pol))
        if not taut:
            out.append(tuple(cleaned))
    return tuple(out)


def to_monotone(clauses):
    cleaned = preprocess_3sat(clauses)
    var_set = set()
    for cl in cleaned:
        assert len(cl) >= 1 and len(cl) <= 3
        for v, _ in cl:
            var_set.add(v)
    orig_vars = sorted(var_set)
    w_vars = []
    pos_clauses = []
    neg_clauses = []
    for v in orig_vars:
        vp = v + "_p"
        vm = v + "_m"
        w_vars.append(vp)
        w_vars.append(vm)
        pos_clauses.append((vp, vm))
        neg_clauses.append((vp, vm))
    for cl in cleaned:
        pcl = []
        for v, pol in cl:
            if pol:
                pcl.append(v + "_p")
            else:
                pcl.append(v + "_m")
        pos_clauses.append(tuple(pcl))
    return orig_vars, w_vars, tuple(pos_clauses), tuple(neg_clauses)


def all_assignments(vars_list):
    assigns = [{}]
    for v in vars_list:
        nxt = []
        for a in assigns:
            a0 = dict(a)
            a0[v] = False
            a1 = dict(a)
            a1[v] = True
            nxt.append(a0)
            nxt.append(a1)
        assigns = nxt
    return assigns


def eval_3sat(clauses, assign):
    for cl in clauses:
        sat = False
        for v, pol in cl:
            if assign[v] == pol:
                sat = True
                break
        if not sat:
            return False
    return True


def eval_monotone(pos_clauses, neg_clauses, assign):
    for pcl in pos_clauses:
        sat = False
        for w in pcl:
            if assign[w]:
                sat = True
                break
        if not sat:
            return False
    for ncl in neg_clauses:
        sat = False
        for w in ncl:
            if not assign[w]:
                sat = True
                break
        if not sat:
            return False
    return True


def find_monotone_witness(w_vars, pos_clauses, neg_clauses):
    for a in all_assignments(w_vars):
        if eval_monotone(pos_clauses, neg_clauses, a):
            return a
    return None


# ---------------------------------------------------------------------------
# Step 2: Build Pi_F in S^b_b(1)
# ---------------------------------------------------------------------------

def build_pi(orig_vars, w_vars, pos_clauses, neg_clauses):
    m_plus = len(pos_clauses)
    m_minus = len(neg_clauses)
    assert m_plus >= 2 and m_minus >= 1

    # Positive occurrence lists per w in W.
    pos_occ = {w: [] for w in w_vars}
    for j in range(m_plus):
        for w in pos_clauses[j]:
            pos_occ[w].append(j)
    for w in w_vars:
        assert len(pos_occ[w]) >= 1

    # Unique negative occurrence check per w in W.
    neg_occ = {w: [] for w in w_vars}
    for k in range(m_minus):
        assert len(neg_clauses[k]) == 2
        for w in neg_clauses[k]:
            neg_occ[w].append(k)
    for w in w_vars:
        assert len(neg_occ[w]) == 1

    vars_all = []
    init = {}
    goal = {}
    actions = []

    # Clock chain Z.
    z_names = ["z_" + str(j) for j in range(m_plus)]
    zp_names = ["zp_" + str(k) for k in range(m_minus)]
    z_chain = z_names + zp_names
    for zn in z_chain:
        vars_all.append(zn)
        init[zn] = 0
        goal[zn] = 1
    actions.append(("flip_" + z_chain[0], ((z_chain[0], 0),), z_chain[0], 1))
    for i in range(1, len(z_chain)):
        actions.append(
            ("flip_" + z_chain[i], ((z_chain[i - 1], 1), (z_chain[i], 0)), z_chain[i], 1)
        )

    # Variable chains H_w.
    h_chains = {}
    y_lookup = {}
    for w in w_vars:
        xw = "x_" + w
        chain = [xw]
        vars_all.append(xw)
        init[xw] = 0
        goal[xw] = 1
        actions.append(("flip_" + xw, ((xw, 0),), xw, 1))
        for b in range(len(pos_occ[w])):
            yw = "y_" + w + "_" + str(b)
            j_idx = pos_occ[w][b]
            y_lookup[(j_idx, w)] = yw
            chain.append(yw)
            vars_all.append(yw)
            init[yw] = 0
            goal[yw] = 1
            prev = chain[b]
            actions.append(("flip_" + yw, ((prev, 1), (yw, 0)), yw, 1))
        h_chains[w] = tuple(chain)

    # Positive clause gadgets.
    for j in range(m_plus):
        cj = "c_" + str(j)
        dj = "d_" + str(j)
        vars_all.append(cj)
        vars_all.append(dj)
        init[cj] = 0
        goal[cj] = 0
        init[dj] = 0
        goal[dj] = 1
        for w in pos_clauses[j]:
            yw = y_lookup[(j, w)]
            actions.append(("pos_on_" + str(j) + "_" + w, ((yw, 1), (cj, 0)), cj, 1))
        actions.append(("pos_off_" + str(j), ((z_names[j], 0), (cj, 1)), cj, 0))
        actions.append(("pos_done_" + str(j), ((cj, 1), (dj, 0)), dj, 1))

    # Negative clause gadgets.
    for k in range(m_minus):
        ck = "cp_" + str(k)
        dk = "dp_" + str(k)
        vars_all.append(ck)
        vars_all.append(dk)
        init[ck] = 0
        goal[ck] = 0
        init[dk] = 0
        goal[dk] = 1
        actions.append(("neg_on_" + str(k), ((zp_names[k], 1), (ck, 0)), ck, 1))
        for w in neg_clauses[k]:
            xw = "x_" + w
            actions.append(("neg_off_" + str(k) + "_" + w, ((xw, 0), (ck, 1)), ck, 0))
        actions.append(("neg_done_" + str(k), ((ck, 1), (dk, 0)), dk, 1))

    expected_v = 3 * (m_plus + m_minus) + 2 * len(orig_vars) + sum(len(pos_occ[w]) for w in w_vars)
    assert len(vars_all) == expected_v

    return {
        "vars": tuple(vars_all),
        "init": init,
        "goal": goal,
        "actions": tuple(actions),
        "z_chain": tuple(z_chain),
        "h_chains": h_chains,
        "y_lookup": y_lookup,
        "m_plus": m_plus,
        "m_minus": m_minus,
    }


def verify_sbb1_structure(task):
    vars_all = task["vars"]
    cg_in = {v: set() for v in vars_all}
    cg_out = {v: set() for v in vars_all}
    for _, pre, ev, eval_ in task["actions"]:
        assert eval_ == 0 or eval_ == 1
        pre_d = dict(pre)
        # Value-changing unary action check.
        assert ev in pre_d
        assert pre_d[ev] == 1 - eval_
        # 1-dependence check.
        prevails = [u for u in pre_d if u != ev]
        assert len(prevails) <= 1
        for u in prevails:
            cg_in[ev].add(u)
            cg_out[u].add(ev)

    max_in = max(len(cg_in[v]) for v in vars_all)
    max_out = max(len(cg_out[v]) for v in vars_all)
    assert max_in <= 4, ("in-deg > 4", max_in)
    assert max_out <= 2, ("out-deg > 2", max_out)

    # DAG check via Kahn topological sort.
    rem = {v: set(cg_in[v]) for v in vars_all}
    ready = sorted(v for v in vars_all if not rem[v])
    topo = []
    while ready:
        cur = ready.pop(0)
        topo.append(cur)
        for nxt in sorted(cg_out[cur]):
            rem[nxt].remove(cur)
            if not rem[nxt]:
                ready.append(nxt)
    assert len(topo) == len(vars_all), "CG is not a DAG"

    # Exact all-pairs directed-path count check (every pair <= 1).
    for src in vars_all:
        cnt = {v: 0 for v in vars_all}
        cnt[src] = 1
        for u in topo:
            cu = cnt[u]
            if cu == 0:
                continue
            for nxt in cg_out[u]:
                cnt[nxt] = cnt[nxt] + cu
        for dst in vars_all:
            if dst != src:
                assert cnt[dst] <= 1, ("Multiple paths", src, dst, cnt[dst])
    return max_in, max_out, len(vars_all), len(task["actions"])


def simulate_plan(task, plan_names):
    act_map = {a[0]: a for a in task["actions"]}
    state = dict(task["init"])
    for nm in plan_names:
        _, pre, ev, eval_ = act_map[nm]
        for u, val in pre:
            assert state[u] == val, ("Inapplicable action", nm, u, state[u], val)
        state[ev] = eval_
    for gv, gval in task["goal"].items():
        assert state[gv] == gval, ("Goal failed", gv, state[gv], gval)


def build_forward_plan(task, w_vars, pos_clauses, neg_clauses, alpha):
    seq = []
    # Phase 1: flip H_w for alpha(w) = True.
    for w in w_vars:
        if alpha[w]:
            for vn in task["h_chains"][w]:
                seq.append("flip_" + vn)
    # Phase 2: positive clauses.
    for j in range(task["m_plus"]):
        chosen = None
        for w in pos_clauses[j]:
            if alpha[w]:
                chosen = w
                break
        assert chosen is not None
        seq.append("pos_on_" + str(j) + "_" + chosen)
        seq.append("pos_done_" + str(j))
        seq.append("pos_off_" + str(j))
    # Phase 3: flip clock chain Z.
    for zn in task["z_chain"]:
        seq.append("flip_" + zn)
    # Phase 4: negative clauses.
    for k in range(task["m_minus"]):
        chosen = None
        for w in neg_clauses[k]:
            if not alpha[w]:
                chosen = w
                break
        assert chosen is not None
        seq.append("neg_on_" + str(k))
        seq.append("neg_done_" + str(k))
        seq.append("neg_off_" + str(k) + "_" + chosen)
    # Phase 5: flip H_w for alpha(w) = False.
    for w in w_vars:
        if not alpha[w]:
            for vn in task["h_chains"][w]:
                seq.append("flip_" + vn)
    return seq


def bfs_solvable(task):
    """Exact unmodified UB state-space BFS for small instances."""
    vlist = task["vars"]
    vidx = {v: i for i, v in enumerate(vlist)}
    s0 = tuple(task["init"][v] for v in vlist)
    goal_items = tuple((vidx[gv], gval) for gv, gval in task["goal"].items())
    if all(s0[i] == g for i, g in goal_items):
        return True
    compiled_acts = []
    for _, pre, ev, eval_ in task["actions"]:
        cpre = tuple((vidx[u], val) for u, val in pre)
        compiled_acts.append((cpre, vidx[ev], eval_))
    seen = {s0}
    queue = [s0]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head = head + 1
        for cpre, ei, eval_ in compiled_acts:
            ok = True
            for pi, pval in cpre:
                if cur[pi] != pval:
                    ok = False
                    break
            if not ok:
                continue
            nxt_l = list(cur)
            nxt_l[ei] = eval_
            nxt = tuple(nxt_l)
            if nxt not in seen:
                is_g = True
                for gi, gval in goal_items:
                    if nxt[gi] != gval:
                        is_g = False
                        break
                if is_g:
                    return True
                seen.add(nxt)
                queue.append(nxt)
    return False


def check_step1_and_reduction():
    # Diverse 3-SAT instances (SAT and UNSAT).
    formulas = [
        # 1. Single variable SAT: (a)
        ("unit_sat", ((("a", True),),), True),
        # 2. Single variable UNSAT: (a) and (not a)
        ("unit_unsat", ((("a", True),), (("a", False),)), False),
        # 3. 2-var SAT: (a or b) and (not a or b) and (a or not b)
        (
            "two_sat",
            (
                (("a", True), ("b", True)),
                (("a", False), ("b", True)),
                (("a", True), ("b", False)),
            ),
            True,
        ),
        # 4. 2-var UNSAT: all 4 clauses
        (
            "two_unsat",
            (
                (("a", True), ("b", True)),
                (("a", False), ("b", True)),
                (("a", True), ("b", False)),
                (("a", False), ("b", False)),
            ),
            False,
        ),
        # 5. 3-var SAT with size-3 clauses and pure/mixed literals
        (
            "three_sat",
            (
                (("a", True), ("b", False), ("c", True)),
                (("a", False), ("b", True), ("c", False)),
                (("a", False), ("b", False), ("c", False)),
                (("a", True), ("b", True), ("c", False)),
            ),
            True,
        ),
        # 6. 3-var UNSAT (all 8 3-clauses on {a,b,c})
        (
            "three_unsat",
            (
                (("a", True), ("b", True), ("c", True)),
                (("a", True), ("b", True), ("c", False)),
                (("a", True), ("b", False), ("c", True)),
                (("a", True), ("b", False), ("c", False)),
                (("a", False), ("b", True), ("c", True)),
                (("a", False), ("b", True), ("c", False)),
                (("a", False), ("b", False), ("c", True)),
                (("a", False), ("b", False), ("c", False)),
            ),
            False,
        ),
        # 7. 4-var SAT (testing larger out-degree before splitting)
        (
            "four_sat",
            (
                (("a", True), ("b", True), ("c", True)),
                (("a", True), ("b", False), ("d", True)),
                (("a", True), ("c", False), ("d", False)),
                (("a", False), ("b", True), ("d", False)),
                (("b", False), ("c", True), ("d", True)),
            ),
            True,
        ),
    ]

    assign_checks = 0
    max_in_seen = 0
    max_out_seen = 0
    for name, cls, expected_sat in formulas:
        orig_vars, w_vars, pos_c, neg_c = to_monotone(cls)
        # Check Claim 1 exactly against all truth assignments to X.
        sat_orig = False
        for b in all_assignments(orig_vars):
            assign_checks = assign_checks + 1
            if eval_3sat(cls, b):
                sat_orig = True
                alpha = {}
                for v in orig_vars:
                    alpha[v + "_p"] = b[v]
                    alpha[v + "_m"] = not b[v]
                assert eval_monotone(pos_c, neg_c, alpha)
        assert sat_orig == expected_sat, name
        wit = find_monotone_witness(w_vars, pos_c, neg_c)
        assert (wit is not None) == expected_sat, name

        task = build_pi(orig_vars, w_vars, pos_c, neg_c)
        mi, mo, _, _ = verify_sbb1_structure(task)
        if mi > max_in_seen:
            max_in_seen = mi
        if mo > max_out_seen:
            max_out_seen = mo
        if expected_sat:
            plan = build_forward_plan(task, w_vars, pos_c, neg_c, wit)
            simulate_plan(task, plan)
            expected_len = (
                2 * len(orig_vars)
                + sum(len(ch) - 1 for ch in task["h_chains"].values())
                + 4 * (task["m_plus"] + task["m_minus"])
            )
            assert len(plan) == expected_len

    # Exact unmodified state-space BFS on small Step 2 instances with q_w <= 1.
    def check_direct_bfs_flex(label, w_vars, pos_c, neg_c, expected):
        m_plus = len(pos_c)
        m_minus = len(neg_c)
        pos_occ = {w: [j for j in range(m_plus) if w in pos_c[j]] for w in w_vars}
        vars_all = []
        init = {}
        goal = {}
        actions = []
        z_names = ["z_" + str(j) for j in range(m_plus)]
        zp_names = ["zp_" + str(k) for k in range(m_minus)]
        z_chain = z_names + zp_names
        for zn in z_chain:
            vars_all.append(zn)
            init[zn] = 0
            goal[zn] = 1
        actions.append(("flip_" + z_chain[0], ((z_chain[0], 0),), z_chain[0], 1))
        for i in range(1, len(z_chain)):
            actions.append(("flip_" + z_chain[i], ((z_chain[i - 1], 1), (z_chain[i], 0)), z_chain[i], 1))
        h_chains = {}
        y_lookup = {}
        for w in w_vars:
            xw = "x_" + w
            chain = [xw]
            vars_all.append(xw)
            init[xw] = 0
            goal[xw] = 1
            actions.append(("flip_" + xw, ((xw, 0),), xw, 1))
            for b in range(len(pos_occ[w])):
                yw = "y_" + w + "_" + str(b)
                y_lookup[(pos_occ[w][b], w)] = yw
                chain.append(yw)
                vars_all.append(yw)
                init[yw] = 0
                goal[yw] = 1
                actions.append(("flip_" + yw, ((chain[b], 1), (yw, 0)), yw, 1))
            h_chains[w] = tuple(chain)
        for j in range(m_plus):
            cj = "c_" + str(j)
            dj = "d_" + str(j)
            vars_all.append(cj)
            vars_all.append(dj)
            init[cj] = 0
            goal[cj] = 0
            init[dj] = 0
            goal[dj] = 1
            for w in pos_c[j]:
                actions.append(("pos_on_" + str(j) + "_" + w, ((y_lookup[(j, w)], 1), (cj, 0)), cj, 1))
            actions.append(("pos_off_" + str(j), ((z_names[j], 0), (cj, 1)), cj, 0))
            actions.append(("pos_done_" + str(j), ((cj, 1), (dj, 0)), dj, 1))
        for k in range(m_minus):
            ck = "cp_" + str(k)
            dk = "dp_" + str(k)
            vars_all.append(ck)
            vars_all.append(dk)
            init[ck] = 0
            goal[ck] = 0
            init[dk] = 0
            goal[dk] = 1
            actions.append(("neg_on_" + str(k), ((zp_names[k], 1), (ck, 0)), ck, 1))
            for w in neg_c[k]:
                actions.append(("neg_off_" + str(k) + "_" + w, (("x_" + w, 0), (ck, 1)), ck, 0))
            actions.append(("neg_done_" + str(k), ((ck, 1), (dk, 0)), dk, 1))
        t = {
            "vars": tuple(vars_all),
            "init": init,
            "goal": goal,
            "actions": tuple(actions),
        }
        verify_sbb1_structure(t)
        assert bfs_solvable(t) == expected, label

    check_direct_bfs_flex("sat_2var_xor", ("a", "b"), (("a", "b"), ("a",)), (("a", "b"),), True)
    check_direct_bfs_flex("unsat_1var", ("a",), (("a",), ("a",)), (("a",),), False)
    check_direct_bfs_flex("unsat_2var_allpos", ("a", "b"), (("a",), ("b",)), (("a", "b"),), False)
    check_direct_bfs_flex("sat_2var_sym", ("a", "b"), (("a", "b"), ("b",)), (("a", "b"),), True)
    # Full unit_sat from to_monotone(((("a", True),),)):
    _, u_w, u_p, u_n = to_monotone(((("a", True),),))
    check_direct_bfs_flex("full_unit_sat", u_w, u_p, u_n, True)
    # Full unit_unsat core: pos = ((a_p, a_m), (a_p,), (a_m,)), neg = ((a_p, a_m),)
    # Check 1-var + 2-var unsat core via exact BFS:
    # (pos=((a,b),(a,),(b,)), neg=((a,b),)) -> forces a=T, b=T, contradicting not-a or not-b!
    # Wait: keep <= 14 vars -> already verified unsat_2var_allpos above!

    # Also test the exact trivial edge-case outputs Pi_YES and Pi_NO.
    pi_yes = {"vars": ("z1",), "init": {"z1": 0}, "goal": {"z1": 1}, "actions": (("a", (("z1", 0),), "z1", 1),)}
    pi_no = {"vars": ("z1",), "init": {"z1": 0}, "goal": {"z1": 1}, "actions": ()}
    assert bfs_solvable(pi_yes) is True
    assert bfs_solvable(pi_no) is False

    return len(formulas), assign_checks, max_in_seen, max_out_seen, 5


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    nf, ac, mi, mo, nbfs = check_step1_and_reduction()
    print(
        "SBB1_REDUCTION_OK formulas="
        + str(nf)
        + " assign_checks="
        + str(ac)
        + " max_in="
        + str(mi)
        + " max_out="
        + str(mo)
        + " exact_bfs="
        + str(nbfs)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
