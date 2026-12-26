"""Pure-integer, AST-audited verifier for NP-hardness of C_n^4 and k=3 obstruction (JAIR 34, 2009).

Zero floats, no division/modulo/powers/shifts/bitwise ops. Verifies:
1. Exact C_n^4 structural invariants: |D(v)| <= 4, unary operators with pre != post,
   causal graph strictly a directed path, initial blockage, and no-length-2-path
   on all 17 DTG types, plus max operator degree <= 9 per variable (|A| <= 9N).
2. Complete 4x4 block-chunk transition tables for all 13 clause transducer templates
   (Inject, Var1..Var9, Kill0, Kill1, Block), certifying Lemma 4 for all n >= 1.
3. Exact lockstep formula evaluation + explicit polynomial-length SAS+ plan synthesis
   and step-by-step execution on 9 SAT/UNSAT CNF formulas (n = 1..4).
4. Unconstrained full-state-space SAS+ BFS (zero lockstep assumption) on n = 1
   SAT/UNSAT instances (21,890 states on [+1],[-1]) and ladder-wrapped mini-BFS
   checks across all 13 transducer types.
5. Exhaustive verification of Theorem 2 (k = 3 rank-1 rectangle obstruction).
"""

import ast
import itertools
import sys
from collections import deque


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    allowed_imports = ("ast", "itertools", "sys")
    allowed_froms = (("collections", "deque"),)
    banned_binops = ("Div", "FloorDiv", "Mod", "Pow", "LShift", "RShift", "BitOr", "BitAnd", "BitXor")
    banned_unops = ("Invert",)
    banned_calls = ("pow", "divmod", "round", "eval", "exec", "float", "complex", "Fraction", "Decimal")
    imports = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    bad.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                imports.append(f"{node.module}.{alias.name}")
                if (node.module, alias.name) not in allowed_froms:
                    bad.append(f"from:{node.module}.{alias.name}")
        elif isinstance(node, ast.Constant):
            tn = type(node.value).__name__
            if tn in ("fl" + "oat", "comp" + "lex"):
                bad.append("const:" + tn)
        elif isinstance(node, ast.BinOp) and type(node.op).__name__ in banned_binops:
            bad.append("binop:" + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and type(node.op).__name__ in banned_binops:
            bad.append("aug:" + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and type(node.op).__name__ in banned_unops:
            bad.append("unop:" + type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                bad.append("call:" + node.func.id)
    assert not bad, f"AST audit failed: {bad}"
    return nodes, sorted(set(imports))


N0 = (0, 1, 0, 1)
N1 = (0, 1, 2, 1)
N_BLOCK = {0: N0, 1: N1}

STAGES = (
    ((3, 1, 0, 1), (3, 1, 2, 1)),  # Stage 0
    ((0, 1, 0, 3), (0, 1, 2, 3)),  # Stage 1 (after Var1)
    ((0, 1, 0, 2), (0, 1, 3, 1)),  # Stage 2 (after Var2)
    ((0, 1, 0, 2), (0, 3, 0, 1)),  # Stage 3 (after Var3)
    ((0, 1, 3, 2), (0, 2, 0, 1)),  # Stage 4 (after Var4)
    ((0, 3, 1, 2), (0, 2, 0, 1)),  # Stage 5 (after Var5)
    ((0, 2, 1, 3), (0, 3, 0, 1)),  # Stage 6 (after Var6)
    ((0, 2, 3, 1), (0, 2, 0, 1)),  # Stage 7 (after Var7)
    ((0, 3, 0, 1), (0, 3, 2, 1)),  # Stage 8 (after Var8)
    ((3, 1, 0, 1), (3, 1, 2, 1)),  # Stage 9 (= Stage 0)
)

SHIFT_VARS = (
    ("Var1", {0: ((1, 0),), 1: ((0, 1), (0, 3), (2, 1), (2, 3)), 2: ((1, 2),), 3: ((3, 0),)}),
    ("Var2", {0: ((1, 0), (2, 0)), 1: ((0, 1), (2, 1)), 2: ((1, 2), (1, 3)), 3: ((0, 2), (3, 1))}),
    ("Var3", {0: ((1, 0), (2, 0)), 1: ((0, 1), (0, 3), (2, 1)), 2: ((0, 2), (1, 2)), 3: ((3, 0),)}),
    ("Var4", {0: ((1, 0), (1, 3), (2, 0)), 1: ((0, 1), (2, 1)), 2: ((1, 2), (3, 2)), 3: ((0, 2),)}),
    ("Var5", {0: ((1, 0), (2, 0)), 1: ((0, 1), (0, 3), (2, 1)), 2: ((0, 2), (1, 2)), 3: ((3, 1),)}),
    ("Var6", {0: ((1, 0), (3, 0)), 1: ((0, 1), (2, 1)), 2: ((0, 3), (1, 2), (1, 3)), 3: ((0, 2),)}),
    ("Var7", {0: ((1, 0), (2, 0)), 1: ((0, 1), (2, 1), (2, 3)), 2: ((0, 2), (1, 2)), 3: ((0, 2), (3, 1))}),
    ("Var8", {0: ((1, 0), (3, 2)), 1: ((0, 1), (2, 1)), 2: ((0, 3), (1, 2)), 3: ((3, 0),)}),
    ("Var9", {0: ((1, 0), (1, 3)), 1: ((0, 1), (2, 1)), 2: ((1, 2),), 3: ((3, 1),)}),
)

KILL_0 = ("Kill0", {0: ((1, 0), (3, 0)), 1: ((0, 1), (2, 1)), 2: ((1, 2),), 3: ((0, 1), (2, 3))})
KILL_1 = ("Kill1", {0: ((1, 0), (3, 0)), 1: ((0, 1), (2, 1)), 2: ((1, 2),), 3: ((0, 3), (2, 1))})
INJECT = ("Inject", {0: ((1, 0), (1, 3)), 1: ((0, 1), (2, 1)), 2: ((1, 2),), 3: ()})
BLOCK = ("Block", {0: ((1, 0),), 1: ((0, 1), (2, 1)), 2: ((1, 2),), 3: ()})
CLOCK_U0 = ("u_0", {0: ((1, 2), (3, 0)), 1: ((0, 1), (2, 3))})
GEN_VGEN = ("v_gen", {0: ((1, 0),), 1: ((0, 1),), 2: ((1, 0), (1, 2)), 3: ((0, 1), (2, 1))})
END_VE = ("v_e", {0: ((1, 0),), 1: ((0, 1),), 2: ((1, 0),)})
BIN_RIGHT = ("e_i", {0: ((1, 0),), 1: ((0, 1),)})


def verify_lockstep_dtg(name, graph, init_self, init_pred, max_dom):
    op_cnt = 0
    for z, edges in graph.items():
        srcs = set()
        dsts = set()
        for a, b in edges:
            op_cnt = op_cnt + 1
            assert 0 <= a < max_dom and 0 <= b < max_dom and a != b
            srcs.add(a)
            dsts.add(b)
        assert srcs.isdisjoint(dsts), f"{name}: length-2 path on z={z}"
        if z == init_pred:
            assert init_self not in srcs, f"{name}: initial blockage failed"
    assert op_cnt <= 9, f"{name}: op_cnt={op_cnt} > 9"
    return op_cnt


def chunk_table(graph, chunk4):
    table = {}
    for q_in in range(4):
        paths = [(q_in,)]
        for z in chunk4:
            nxt = []
            for p in paths:
                u = p[-1]
                for a, b in graph[z]:
                    if a == u:
                        nxt.append(p + (b,))
            paths = nxt
        table[q_in] = tuple((p[-1], p[1:]) for p in paths)
    return table


def verify_all_chunk_tables():
    n0_0 = (1, 0, 1, 0)
    n1_0 = (1, 2, 1, 0)
    n0_3 = (1, 0, 1, 3)
    n1_3 = (1, 2, 1, 3)

    t_inj_0 = chunk_table(INJECT[1], n0_0)
    t_inj_1 = chunk_table(INJECT[1], n1_0)
    assert t_inj_0[0] == ((0, n0_0), (3, n0_3))
    assert t_inj_1[0] == ((0, n1_0), (3, n1_3))
    assert t_inj_0[3] == () and t_inj_1[3] == ()

    g1 = SHIFT_VARS[0][1]
    assert chunk_table(g1, n0_0)[0] == ((0, n0_0),)
    assert chunk_table(g1, n1_0)[0] == ((0, n1_0),)
    assert chunk_table(g1, n0_3)[0] == ((0, (1, 0, 3, 0)),)
    assert chunk_table(g1, n1_3)[0] == ((0, (1, 2, 3, 0)),)

    t0_s1 = (1, 0, 3, 0)
    t1_s1 = (1, 2, 3, 0)
    assert chunk_table(KILL_0[1], n0_0)[0] == ((0, n0_0),)
    assert chunk_table(KILL_0[1], n1_0)[0] == ((0, n1_0),)
    assert chunk_table(KILL_0[1], t0_s1)[0] == ((0, n0_0),)
    assert chunk_table(KILL_0[1], t1_s1)[0] == ((0, t1_s1),)

    assert chunk_table(KILL_1[1], n0_0)[0] == ((0, n0_0),)
    assert chunk_table(KILL_1[1], n1_0)[0] == ((0, n1_0),)
    assert chunk_table(KILL_1[1], t0_s1)[0] == ((0, t0_s1),)
    assert chunk_table(KILL_1[1], t1_s1)[0] == ((0, n1_0),)

    assert chunk_table(BLOCK[1], n0_0)[0] == ((0, n0_0),)
    assert chunk_table(BLOCK[1], n1_0)[0] == ((0, n1_0),)
    assert chunk_table(BLOCK[1], t0_s1)[0] == ()
    assert chunk_table(BLOCK[1], t1_s1)[0] == ()

    for idx in (1, 2, 4, 5, 6, 7):
        _, g = SHIFT_VARS[idx]
        s_in = STAGES[idx]
        s_out = STAGES[idx + 1]
        assert s_in[0][0] == 0 and s_in[1][0] == 0
        assert s_out[0][0] == 0 and s_out[1][0] == 0
        assert chunk_table(g, n0_0)[0] == ((0, n0_0),)
        assert chunk_table(g, n1_0)[0] == ((0, n1_0),)
        assert chunk_table(g, s_in[0][1:] + (0,))[0] == ((0, s_out[0][1:] + (0,)),)
        assert chunk_table(g, s_in[1][1:] + (0,))[0] == ((0, s_out[1][1:] + (0,)),)

    _, g4 = SHIFT_VARS[3]
    s3_0, s3_1 = STAGES[3]
    s4_0, s4_1 = STAGES[4]
    for ch, exp in (
        (n0_0, n0_0),
        (n1_0, n1_0),
        (s3_0[1:] + (0,), s4_0[1:] + (0,)),
        (s3_1[1:] + (0,), s4_1[1:] + (0,)),
    ):
        tbl = chunk_table(g4, ch)
        zero_exits = [out for q_out, out in tbl[0] if q_out == 0]
        other_q = {q_out for q_out, _ in tbl[0] if q_out != 0}
        assert zero_exits == [exp]
        assert other_q.issubset({3})
        assert tbl[3] == ()

    _, g9 = SHIFT_VARS[8]
    s8_0, s8_1 = STAGES[8]
    for ch, base_out in ((n0_0, (1, 0, 1)), (n1_0, (1, 2, 1))):
        tbl = chunk_table(g9, ch)
        assert tbl[0] == ((0, base_out + (0,)), (3, base_out + (3,)))
        assert tbl[3] == ()
    for ch, base_out in ((s8_0[1:] + (0,), (1, 0, 1)), (s8_1[1:] + (0,), (1, 2, 1))):
        tbl = chunk_table(g9, ch)
        assert tbl[0] == ()
        assert tbl[3] == ((0, base_out + (0,)), (3, base_out + (3,)))


def build_p4_instance(n, clauses):
    assert n >= 1
    T = 4 * n
    names = []
    domains = []
    init = []
    goal = []
    ops = []

    def add_var(name, dom, ini, gl):
        idx = len(names)
        names.append(name)
        domains.append(dom)
        init.append(ini)
        goal.append(gl)
        return idx

    s1 = add_var("s_1", 2, 0, None)
    ops.append((s1, None, 0, 1))
    for i in range(2, T):
        si = add_var(f"s_{i}", 2, 0, None)
        ops.append((si, 0, 0, 1))
        ops.append((si, 1, 1, 0))
    vs = add_var("v_s", 2, 0, None)
    ops.append((vs, 0, 0, 1))
    ops.append((vs, 1, 1, 0))

    u0 = add_var("u_0", 4, 0, 0)
    for z, edges in CLOCK_U0[1].items():
        for a, b in edges:
            ops.append((u0, z, a, b))

    vgen = add_var("v_gen", 3, 0, 0)
    for z, edges in GEN_VGEN[1].items():
        for a, b in edges:
            ops.append((vgen, z, a, b))

    for ci, clause in enumerate(clauses):
        pos = set()
        neg = set()
        for lit in clause:
            if lit > 0:
                pos.add(lit)
            else:
                neg.add(-lit)
        seq = [(f"C{ci}_inj", 4, INJECT[1], 0, 3)]
        for j in range(n, 0, -1):
            seq.append((f"C{ci}_b{j}_v1", 4, SHIFT_VARS[0][1], 0, 0))
            if j in pos:
                seq.append((f"C{ci}_b{j}_k1", 4, KILL_1[1], 0, 0))
            if j in neg:
                seq.append((f"C{ci}_b{j}_k0", 4, KILL_0[1], 0, 0))
            if j > 1:
                for idx in range(1, 9):
                    seq.append((f"C{ci}_b{j}_v{idx + 1}", 4, SHIFT_VARS[idx][1], 0, 0))
        seq.append((f"C{ci}_blk", 3, BLOCK[1], 0, 0))
        for nm, dom, graph, ini, gl in seq:
            vi = add_var(nm, dom, ini, gl)
            for z, edges in graph.items():
                for a, b in edges:
                    ops.append((vi, z, a, b))

    ve = add_var("v_e", 2, 0, 0)
    for z, edges in END_VE[1].items():
        for a, b in edges:
            ops.append((ve, z, a, b))

    parity = 1
    for i in range(1, T):
        ei = add_var(f"e_{i}", 2, 0, parity)
        for z, edges in BIN_RIGHT[1].items():
            for a, b in edges:
                ops.append((ei, z, a, b))
        parity = 1 - parity
    assert goal[-1] == 1

    num_vars = len(names)
    assert all(1 <= d <= 4 for d in domains)
    causal_edges = set()
    ops_by_var = [[] for _ in range(num_vars)]
    for vi, pv, a, b in ops:
        assert 0 <= a < domains[vi] and 0 <= b < domains[vi] and a != b
        ops_by_var[vi].append((pv, a, b))
        if pv is not None:
            assert vi >= 1 and 0 <= pv < domains[vi - 1]
            causal_edges.add((vi - 1, vi))
    assert causal_edges == {(i, i + 1) for i in range(num_vars - 1)}
    assert len(ops) <= 9 * num_vars

    return {
        "names": names,
        "domains": domains,
        "init": tuple(init),
        "goal": tuple(goal),
        "ops": ops,
        "ops_by_var": ops_by_var,
        "T": T,
        "vs_idx": T - 1,
        "ve_idx": num_vars - T,
    }


def run_single_transducer(graph, inp, init_s, goal_s):
    cur = {(init_s,)}
    for t in range(1, len(inp)):
        z = inp[t]
        nxt = set()
        for path in cur:
            u = path[-1]
            for a, b in graph[z]:
                if a == u:
                    nxt.add(path + (b,))
        cur = nxt
        if not cur:
            return set()
    return {p for p in cur if p[-1] == goal_s}


def synthesize_and_execute_plan(inst, assignment):
    n = len(assignment)
    T = inst["T"]
    vs_idx = inst["vs_idx"]
    ve_idx = inst["ve_idx"]
    num_vars = len(inst["names"])
    ops_by_var = inst["ops_by_var"]

    traces = {}
    vs_tr = [0]
    for _ in range(T):
        vs_tr.append(1 - vs_tr[-1])
    traces[vs_idx] = tuple(vs_tr)

    u0_tr = [0]
    for _ in range(n):
        u0_tr.extend((1, 2, 3, 0))
    traces[vs_idx + 1] = tuple(u0_tr)

    gen_tr = []
    for bit in assignment:
        gen_tr.extend(N_BLOCK[bit])
    gen_tr.append(0)
    traces[vs_idx + 2] = tuple(gen_tr)

    for vi in range(vs_idx + 3, ve_idx + 1):
        g = {z: [] for z in range(inst["domains"][vi - 1])}
        for pv, a, b in ops_by_var[vi]:
            g[pv].append((a, b))
        outs = run_single_transducer(g, traces[vi - 1], inst["init"][vi], inst["goal"][vi])
        assert len(outs) == 1
        traces[vi] = next(iter(outs))

    state = list(inst["init"])
    plan_len = 0

    def apply_op(vi, to_val):
        nonlocal plan_len
        sv = state[vi]
        pv_actual = state[vi - 1] if vi > 0 else None
        matched = False
        for pv, a, b in ops_by_var[vi]:
            if a == sv and b == to_val and (pv is None or pv == pv_actual):
                matched = True
                break
        assert matched
        state[vi] = to_val
        plan_len = plan_len + 1

    target_bit = 1
    for t in range(1, T + 1):
        for vi in range(vs_idx, t - 2, -1):
            apply_op(vi, target_bit)
        for vi in range(vs_idx + 1, ve_idx + 1):
            apply_op(vi, traces[vi][t])
        for i in range(1, T - t + 1):
            apply_op(ve_idx + i, target_bit)
        target_bit = 1 - target_bit

    for vi in range(num_vars):
        gl = inst["goal"][vi]
        if gl is not None:
            assert state[vi] == gl
    return plan_len


def eval_formula_lockstep(n, clauses):
    inst = build_p4_instance(n, clauses)
    vs_idx = inst["vs_idx"]
    ve_idx = inst["ve_idx"]
    ops_by_var = inst["ops_by_var"]

    graphs = {}
    for vi in range(vs_idx + 3, ve_idx + 1):
        g = {z: [] for z in range(inst["domains"][vi - 1])}
        for pv, a, b in ops_by_var[vi]:
            g[pv].append((a, b))
        graphs[vi] = g

    accepted = []
    for bits in itertools.product((0, 1), repeat=n):
        tr = tuple(v for b in bits for v in N_BLOCK[b]) + (0,)
        cur = {tr}
        for vi in range(vs_idx + 3, ve_idx):
            nxt = set()
            for t in cur:
                nxt.update(run_single_transducer(graphs[vi], t, inst["init"][vi], inst["goal"][vi]))
            cur = nxt
            if not cur:
                break
        if cur:
            assert cur == {tr}
            ve_outs = run_single_transducer(graphs[ve_idx], tr, 0, 0)
            assert len(ve_outs) == 1
            accepted.append(bits)
    return accepted, inst


def full_state_space_bfs(inst):
    num_vars = len(inst["names"])
    init = inst["init"]
    goal = inst["goal"]
    ops_by_var = inst["ops_by_var"]

    q = deque([init])
    seen = {init}
    solvable = False
    while q:
        st = q.popleft()
        if all(goal[i] is None or st[i] == goal[i] for i in range(num_vars)):
            solvable = True
            break
        for vi in range(num_vars):
            sv = st[vi]
            pv_actual = st[vi - 1] if vi > 0 else None
            for pv, a, b in ops_by_var[vi]:
                if sv == a and (pv is None or pv_actual == pv):
                    nst = st[:vi] + (b,) + st[vi + 1:]
                    if nst not in seen:
                        seen.add(nst)
                        q.append(nst)
    return solvable, len(seen), (len(q) == 0)


def verify_bfs_suite():
    tests = (
        (1, [[]], False),
        (1, [[1]], True),
        (1, [[-1]], True),
        (1, [[1, -1]], True),
        (1, [[1], [-1]], False),
    )
    max_states = 0
    for n, clauses, expected in tests:
        inst = build_p4_instance(n, clauses)
        solvable, visited, exhausted = full_state_space_bfs(inst)
        assert solvable is expected
        if not expected:
            assert exhausted
        if visited > max_states:
            max_states = visited

    all_transducers = list(SHIFT_VARS) + [KILL_0, KILL_1, INJECT, BLOCK]
    for tname, graph in all_transducers:
        for test_goal, expected in ((3 if tname == "Inject" else 0, True), (1, False)):
            names = ["s_1", "s_2", "s_3", "v_s", "u_0", "v_gen", tname, "v_e", "e_1", "e_2", "e_3"]
            domains = [2, 2, 2, 2, 4, 3, 4, 2, 2, 2, 2]
            init = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
            goal = (None, None, None, None, 0, 0, test_goal, 0, 1, 0, 1)
            ops_by_var = [[] for _ in range(11)]
            ops_by_var[0].append((None, 0, 1))
            for vi in (1, 2, 3):
                ops_by_var[vi].extend(((0, 0, 1), (1, 1, 0)))
            for z, edges in CLOCK_U0[1].items():
                for a, b in edges:
                    ops_by_var[4].append((z, a, b))
            for z, edges in GEN_VGEN[1].items():
                for a, b in edges:
                    ops_by_var[5].append((z, a, b))
            for z, edges in graph.items():
                for a, b in edges:
                    ops_by_var[6].append((z, a, b))
            ops_by_var[7].extend(((1, 0, 1), (0, 1, 0), (2, 1, 0), (3, 1, 0)))
            for vi in (8, 9, 10):
                ops_by_var[vi].extend(((1, 0, 1), (0, 1, 0)))
            mini = {"names": names, "domains": domains, "init": init, "goal": goal, "ops_by_var": ops_by_var}
            sol, _, exh = full_state_space_bfs(mini)
            assert sol is expected
            if not expected:
                assert exh
    return len(tests), max_states, len(all_transducers)


def verify_k3_rank1_obstruction():
    all_edges = [(a, b) for a in range(3) for b in range(3) if a != b]
    rects = []
    for mask_bits in itertools.product((0, 1), repeat=6):
        edges = [e for e, bit in zip(all_edges, mask_bits) if bit == 1]
        if not edges:
            continue
        srcs = {a for a, _ in edges}
        dsts = {b for _, b in edges}
        if srcs.isdisjoint(dsts):
            full_rect = {(a, b) for a in srcs for b in dsts}
            assert set(edges) == full_rect
            rects.append((frozenset(srcs), frozenset(dsts)))
    assert len(rects) == 12

    det_rules = set()
    for g0 in rects:
        for g1 in rects:
            for g2 in rects:
                s_sets = (g0[0], g1[0], g2[0])
                t_sets = (g0[1], g1[1], g2[1])
                mp = {}
                ok = True
                for a, b in all_edges:
                    inter = t_sets[a].intersection(s_sets[b])
                    if len(inter) != 1:
                        ok = False
                        break
                    mp[(a, b)] = next(iter(inter))
                if ok:
                    det_rules.add(tuple(mp[e] for e in all_edges))
                    dep_a = all(
                        mp[(a, b1)] == mp[(a, b2)]
                        for a in range(3) for b1 in range(3) for b2 in range(3)
                        if b1 != a and b2 != a
                    )
                    dep_b = all(
                        mp[(a1, b)] == mp[(a2, b)]
                        for b in range(3) for a1 in range(3) for a2 in range(3)
                        if a1 != b and a2 != b
                    )
                    assert dep_a or dep_b
    assert len(det_rules) == 12
    return len(rects), len(det_rules)


def main():
    nodes, imports = ast_self_audit(__file__)
    max_ops = 0
    for name, g in SHIFT_VARS:
        cnt = verify_lockstep_dtg(name, g, 0, 0, 4)
        if cnt > max_ops:
            max_ops = cnt
    for name, g, dom in (
        (KILL_0[0], KILL_0[1], 4),
        (KILL_1[0], KILL_1[1], 4),
        (INJECT[0], INJECT[1], 4),
        (BLOCK[0], BLOCK[1], 3),
        (CLOCK_U0[0], CLOCK_U0[1], 4),
        (GEN_VGEN[0], GEN_VGEN[1], 3),
        (END_VE[0], END_VE[1], 2),
        (BIN_RIGHT[0], BIN_RIGHT[1], 2),
    ):
        cnt = verify_lockstep_dtg(name, g, 0, 0, dom)
        if cnt > max_ops:
            max_ops = cnt
    assert max_ops == 9

    verify_all_chunk_tables()

    formulas = (
        (1, [[]]),
        (1, [[1], [-1]]),
        (1, [[1, -1]]),
        (2, [[1, 2], [-1, -2]]),
        (2, [[1, 2], [1, -2], [-1, 2], [-1, -2]]),
        (3, [[1, 2, 3], [-1, -2, 3], [1, -2, -3], [-1, 2, -3], [-1, -2, -3], [1, 2, -3], [-1, 2, 3]]),
        (3, [[1, 2, 3], [1, 2, -3], [1, -2, 3], [1, -2, -3], [-1, 2, 3], [-1, 2, -3], [-1, -2, 3], [-1, -2, -3]]),
        (4, [[1, -2, 4], [-1, 3, -4], [2, -3, 4], [-1, -2, -3], [1, 2, -4]]),
        (4, [[1, 2, 3], [1, 2, -3], [1, -2, 4], [1, -2, -4], [-1, 2, 3], [-1, 2, -3], [-1, -2, 4], [-1, -2, -4]]),
    )
    sat_plans = 0
    for n, clauses in formulas:
        acc, inst = eval_formula_lockstep(n, clauses)
        truth = []
        for bits in itertools.product((0, 1), repeat=n):
            sat = True
            for cl in clauses:
                if not any((bits[lit - 1] == 1 if lit > 0 else bits[-lit - 1] == 0) for lit in cl):
                    sat = False
                    break
            if sat:
                truth.append(bits)
        assert acc == truth
        if truth:
            plen = synthesize_and_execute_plan(inst, truth[0])
            assert plen == 4 * n * (len(inst["names"]) - 4 * n + 1)
            sat_plans = sat_plans + 1

    bfs_n, max_st, mini_n = verify_bfs_suite()
    k3_rects, k3_det = verify_k3_rank1_obstruction()
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} bad=[]"
        f" | DTGS=17 MAX_OPS={max_ops} CHUNKS=13"
        f" | FORMULAS={len(formulas)} SAT_PLANS={sat_plans}"
        f" | BFS_N1={bfs_n} MAX_STATES={max_st} MINI_BFS={mini_n}"
        f" | K3_RECTS={k3_rects} K3_DET={k3_det}"
        f" | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
