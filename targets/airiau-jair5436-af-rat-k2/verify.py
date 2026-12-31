import ast
import sys


def self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub)
    allowed_unaryops = (ast.USub, ast.Not)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("disallowed import-from")
        elif isinstance(node, ast.BinOp) and not isinstance(node.op, allowed_binops):
            raise AssertionError("disallowed binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("disallowed augop: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and not isinstance(node.op, allowed_unaryops):
            raise AssertionError("disallowed unaryop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("disallowed numeric constant")
    return nodes


def build_reduction(num_vars, clauses, include_observers=True):
    v_pos = {}
    v_neg = {}
    next_id = 0
    for p in range(1, num_vars + 1):
        v_pos[p] = next_id
        next_id = next_id + 1
        v_neg[p] = next_id
        next_id = next_id + 1

    def lit_arg(lit):
        if lit > 0:
            return v_pos[lit]
        return v_neg[-lit]

    def lit_bar_arg(lit):
        if lit > 0:
            return v_neg[lit]
        return v_pos[-lit]

    master = set()
    agents = []
    defeated_edges = []

    for p in range(1, num_vars + 1):
        a = v_pos[p]
        b = v_neg[p]
        master.add((a, b))
        defeated_edges.append((a, b))
        agents.append(("A_" + str(p), (a, b), frozenset()))

    for j, (l1, l2, l3) in enumerate(clauses):
        w1 = next_id
        w1b = next_id + 1
        w2 = next_id + 2
        w3b = next_id + 3
        c1 = next_id + 4
        c2 = next_id + 5
        c3 = next_id + 6
        next_id = next_id + 7

        master.add((w1, w1b))
        master.add((w2, w3b))
        defeated_edges.append((w1, w1b))
        agents.append(("B_" + str(j), (w1, w1b, w2, w3b), frozenset([(w2, w3b)])))

        a1 = lit_arg(l1)
        a2 = lit_arg(l2)
        a3b = lit_bar_arg(l3)
        for s_idx, (va, wb, cd) in enumerate(((a1, w1, c1), (a2, w2, c2), (a3b, w3b, c3))):
            master.add((va, cd))
            master.add((wb, cd))
            defeated_edges.append((va, cd))
            defeated_edges.append((wb, cd))
            agents.append(("E_" + str(j) + "_" + str(s_idx), (va, wb, cd), frozenset()))

    if include_observers:
        for idx, (x, y) in enumerate(defeated_edges):
            agents.append(("O_" + str(idx), (x, y), frozenset([(x, y)])))

    for x, y in master:
        if x == y:
            raise AssertionError("self-loop in master")
        if (y, x) in master:
            raise AssertionError("2-cycle in master")

    # Verify max directed path length <= 2 (DAG check).
    outs = {}
    for x, y in master:
        if x not in outs:
            outs[x] = []
        outs[x].append(y)
    for x in outs:
        for y in outs[x]:
            if y in outs:
                for z in outs[y]:
                    if z in outs:
                        raise AssertionError("directed path of length >= 3")

    union_defeats = set()
    for _, arg_i, def_i in agents:
        arg_set = set(arg_i)
        induced = set()
        for x, y in master:
            if x in arg_set and y in arg_set:
                induced.add((x, y))
        if not def_i.issubset(induced):
            raise AssertionError("agent defeat not subset of master")
        union_defeats = union_defeats.union(def_i)

    if include_observers and union_defeats != master:
        raise AssertionError("union_defeats != master")

    return next_id, master, agents, v_pos, v_neg


def agent_ok(arg_i, def_i, master, val, strict_only=False):
    arg_set = set(arg_i)
    induced = []
    for x, y in master:
        if x in arg_set and y in arg_set:
            induced.append((x, y))
    modes = (1, 2) if strict_only else (0, 1, 2)
    for mode in modes:
        ok = True
        for x, y in induced:
            vx = val[x]
            vy = val[y]
            y_gt_x = False
            if mode == 1 and vy == 1 and vx == 0:
                y_gt_x = True
            elif mode == 2 and vy == 0 and vx == 1:
                y_gt_x = True
            defeated = not y_gt_x
            want = (x, y) in def_i
            if defeated != want:
                ok = False
                break
        if ok:
            return True
    return False


def solve_k2_via_propagation(n_args, master, agents, strict_only=False):
    val = [-1 for _ in range(n_args)]
    agent_info = []
    for _, arg_i, def_i in agents:
        arg_set = set(arg_i)
        rem = []
        keep = []
        for x, y in master:
            if x in arg_set and y in arg_set:
                if (x, y) in def_i:
                    keep.append((x, y))
                else:
                    rem.append((x, y))
        agent_info.append((arg_i, def_i, rem, keep))

    def propagate(cur):
        changed = True
        while changed:
            changed = False
            for _, _, rem, keep in agent_info:
                if len(rem) == 0:
                    continue
                b = -1
                for x, y in rem:
                    if cur[x] != -1:
                        if b != -1 and b != cur[x]:
                            return False
                        b = cur[x]
                    if cur[y] != -1:
                        by = 1 - cur[y]
                        if b != -1 and b != by:
                            return False
                        b = by
                if b != -1:
                    for x, y in rem:
                        if cur[x] == -1:
                            cur[x] = b
                            changed = True
                        elif cur[x] != b:
                            return False
                        if cur[y] == -1:
                            cur[y] = 1 - b
                            changed = True
                        elif cur[y] != 1 - b:
                            return False
                    for x, y in keep:
                        if cur[x] == b and cur[y] == 1 - b:
                            return False
        for arg_i, def_i, _, _ in agent_info:
            done = True
            for v in arg_i:
                if cur[v] == -1:
                    done = False
                    break
            if done and not agent_ok(arg_i, def_i, master, cur, strict_only=strict_only):
                return False
        return True

    sols = []

    def dfs(cur):
        snap = list(cur)
        if not propagate(snap):
            return
        pick = -1
        for i in range(n_args):
            if snap[i] == -1:
                pick = i
                break
        if pick == -1:
            sols.append(snap)
            return
        for bit in (0, 1):
            nxt = list(snap)
            nxt[pick] = bit
            dfs(nxt)

    dfs(val)
    return sols


def nae_solutions(num_vars, clauses):
    tuples = [()]
    for _ in range(num_vars):
        nxt = []
        for t in tuples:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        tuples = nxt
    good = set()
    for t in tuples:
        ok = True
        for l1, l2, l3 in clauses:
            v1 = t[l1 - 1] if l1 > 0 else 1 - t[-l1 - 1]
            v2 = t[l2 - 1] if l2 > 0 else 1 - t[-l2 - 1]
            v3 = t[l3 - 1] if l3 > 0 else 1 - t[-l3 - 1]
            if v1 == v2 and v2 == v3:
                ok = False
                break
        if ok:
            good.add(t)
    return good


def check_instance(label, num_vars, clauses):
    want = nae_solutions(num_vars, clauses)
    for strict_only in (False, True):
        n_args, master, agents, v_pos, _ = build_reduction(
            num_vars, clauses, include_observers=True
        )
        sols = solve_k2_via_propagation(n_args, master, agents, strict_only=strict_only)
        got = set()
        for s in sols:
            got.add(tuple(s[v_pos[p]] for p in range(1, num_vars + 1)))
        if got != want:
            raise AssertionError(label + " mismatch strict=" + str(strict_only))
    return len(want), n_args, len(master), len(agents)


def main():
    nodes = self_audit(sys.argv[0])
    c_sat = [(1, 2, 3), (-1, 2, -3)]
    w1, a1, m1, g1 = check_instance("sat_mixed", 3, c_sat)
    if w1 != 4:
        raise AssertionError("expected 4 NAE solutions")
    c_unsat = [(1, 1, 2), (2, 2, 3), (3, 3, 1)]
    w2, _, _, _ = check_instance("unsat_rep", 3, c_unsat)
    if w2 != 0:
        raise AssertionError("expected 0 NAE solutions")
    c_mono_sat = [(1, 2, 3), (1, 2, 4), (2, 3, 4), (1, 3, 4)]
    w3, _, _, _ = check_instance("mono_sat", 4, c_mono_sat)
    if w3 != 6:
        raise AssertionError("expected 6 NAE solutions")
    c_mono_unsat = [
        (1, 2, 3), (1, 2, 4), (1, 2, 5),
        (1, 3, 4), (1, 3, 5), (1, 4, 5),
        (2, 3, 4), (2, 3, 5), (2, 4, 5),
        (3, 4, 5),
    ]
    w4, _, _, _ = check_instance("mono_unsat_k5", 5, c_mono_unsat)
    if w4 != 0:
        raise AssertionError("expected 0 NAE solutions for K5^3")
    print(
        "CLEAN_AIRIAU17_AF_RAT_K2_OK nodes=" + str(nodes)
        + " imports=['ast', 'sys']"
        + " | SAT_MIXED sols=" + str(w1) + " args=" + str(a1) + " edges=" + str(m1) + " agents=" + str(g1)
        + " | UNSAT_REP sols=" + str(w2)
        + " | MONO_SAT sols=" + str(w3)
        + " | MONO_UNSAT_5 sols=" + str(w4)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
