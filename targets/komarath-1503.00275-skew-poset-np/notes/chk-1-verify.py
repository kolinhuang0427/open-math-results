"""Independent exact-arithmetic verifier for targets/komarath-1503.00275-skew-poset-np.

Written solely from TARGET.md, PROOF.md, and arXiv:1503.00275v2 (verify.py strictly unread).
Zero float, zero ast.Div.
"""

import ast
from collections import deque
from itertools import product


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


def build_Pstar():
    core = ["BOT", "TOP", "F0", "T1"]
    copy_blk = [
        "c_x", "c_y", "c_z", "c_w", "c_p",
        "c_0p", "c_1p", "c_0pp", "c_1pp", "c_0po", "c_1po",
        "c_0poo", "c_1poo", "c_0o", "c_1o",
    ]
    and_blk = [
        "a_q", "a_r", "a_v", "a_0q", "a_1q", "a_0r", "a_1r",
        "a_0+", "a_1+", "a_00", "a_01", "a_10", "a_11",
        "a_s", "a_0s", "a_1s", "a_t", "a_0t", "a_1t", "a_u",
    ]
    nd_blk = [
        "n_Var", "n_n", "n_0", "n_1",
        "n_l", "n_lp", "n_lpp", "n_0p", "n_1p", "n_0pp", "n_1pp",
        "n_r", "n_rp", "n_rpp",
        "n_c0p", "n_c1p", "n_cc0p", "n_cc1p", "n_ccc0p", "n_ccc1p",
        "n_bl", "n_blp", "n_blpp", "n_b0", "n_b1", "n_b0p", "n_b1p",
    ]
    ext_blk = ["z_top", "mid_top", "z_bot", "mid_bot"]

    elems = core + copy_blk + and_blk + nd_blk + ext_blk
    assert len(core) == 4 and len(copy_blk) == 15 and len(and_blk) == 20
    assert len(nd_blk) == 27 and len(ext_blk) == 4
    assert len(elems) == 70 and len(set(elems)) == 70

    edges = []
    # Bounds
    for e in elems:
        if e != "BOT":
            edges.append(("BOT", e))
        if e != "TOP":
            edges.append((e, "TOP"))
    # Boolean core
    edges.append(("F0", "T1"))
    # Copy block (PROOF.md L36-42)
    edges.extend([
        ("c_0pp", "F0"), ("c_0pp", "c_x"), ("c_0pp", "c_1pp"), ("c_1pp", "T1"), ("c_1pp", "c_x"),
        ("F0", "c_0p"), ("c_x", "c_0p"), ("c_0p", "c_1p"), ("T1", "c_1p"), ("c_x", "c_1p"),
        ("c_0po", "c_0p"), ("c_0po", "c_y"), ("c_0po", "c_1po"), ("c_1po", "c_1p"), ("c_1po", "c_y"),
        ("c_0po", "c_0poo"), ("c_z", "c_0poo"), ("c_0poo", "c_1poo"), ("c_1po", "c_1poo"), ("c_z", "c_1poo"),
        ("F0", "c_0poo"), ("F0", "c_w"), ("T1", "c_1poo"), ("T1", "c_w"),
        ("c_0pp", "c_0o"), ("c_p", "c_0o"), ("c_0o", "c_1o"), ("c_1pp", "c_1o"), ("c_p", "c_1o"),
        ("F0", "c_0o"), ("T1", "c_1o"),
    ])
    # SkewAND block (PROOF.md L44-52)
    edges.extend([
        ("a_0q", "F0"), ("a_0q", "a_q"), ("a_0q", "a_1q"), ("a_1q", "T1"), ("a_1q", "a_q"),
        ("a_0q", "a_0r"), ("a_r", "a_0r"), ("a_0r", "a_1r"), ("a_1q", "a_1r"), ("a_r", "a_1r"),
        ("a_0+", "a_0r"), ("a_0+", "a_v"), ("a_0+", "a_1+"), ("a_1+", "a_1r"), ("a_1+", "a_v"),
        ("a_0+", "a_00"), ("F0", "a_00"), ("a_0+", "a_01"), ("T1", "a_01"),
        ("a_1+", "a_10"), ("F0", "a_10"), ("a_1+", "a_11"), ("T1", "a_11"),
        ("a_00", "a_01"), ("a_00", "a_10"), ("a_01", "a_11"), ("a_10", "a_11"),
        ("a_0s", "a_00"), ("a_0s", "a_s"), ("a_0s", "a_1s"), ("a_1s", "a_11"), ("a_1s", "a_s"),
        ("a_0s", "a_0t"), ("a_t", "a_0t"), ("a_0t", "a_1t"), ("a_1s", "a_1t"), ("a_t", "a_1t"),
        ("F0", "a_0t"), ("F0", "a_u"), ("T1", "a_1t"), ("T1", "a_u"),
    ])
    # Nondet block (PROOF.md L54-64)
    edges.extend([
        ("n_Var", "n_0"), ("n_Var", "n_1"), ("n_n", "n_0"), ("n_n", "n_1"),
        ("n_l", "n_0p"), ("n_0", "n_0p"), ("n_l", "n_1p"), ("n_1", "n_1p"),
        ("n_0pp", "n_lp"), ("n_0pp", "n_0p"), ("n_1pp", "n_lp"), ("n_1pp", "n_1p"),
        ("n_lpp", "F0"), ("n_0pp", "F0"), ("n_lpp", "T1"), ("n_1pp", "T1"),
        ("n_c0p", "n_l"), ("n_c0p", "n_0"), ("n_c1p", "n_l"), ("n_c1p", "n_1"),
        ("n_rp", "n_cc0p"), ("n_c0p", "n_cc0p"), ("n_rp", "n_cc1p"), ("n_c1p", "n_cc1p"),
        ("n_ccc0p", "n_rpp"), ("n_ccc0p", "n_cc0p"), ("n_ccc1p", "n_rpp"), ("n_ccc1p", "n_cc1p"),
        ("n_r", "n_0"), ("n_ccc0p", "n_0"), ("n_r", "n_1"), ("n_ccc1p", "n_1"),
        ("n_bl", "n_b0"), ("n_0", "n_b0"), ("n_bl", "n_b1"), ("n_1", "n_b1"),
        ("n_b0p", "n_blp"), ("n_b0p", "n_b0"), ("n_b1p", "n_blp"), ("n_b1p", "n_b1"),
        ("T1", "n_blpp"), ("T1", "n_b0p"), ("F0", "n_blpp"), ("F0", "n_b1p"),
    ])
    # Extremal-acceptance bridges (PROOF.md L66-67)
    edges.extend([
        ("F0", "mid_top"), ("z_top", "mid_top"),
        ("mid_bot", "T1"), ("mid_bot", "z_bot"),
    ])

    idx = {e: i for i, e in enumerate(elems)}
    n = len(elems)
    le = [[i == j for j in range(n)] for i in range(n)]
    for u, v in edges:
        assert u in idx and v in idx
        le[idx[u]][idx[v]] = True
    for k in range(n):
        for i in range(n):
            if le[i][k]:
                for j in range(n):
                    if le[k][j]:
                        le[i][j] = True
    # Check antisymmetry, reflexivity, transitivity, least BOT, greatest TOP
    bi, ti = idx["BOT"], idx["TOP"]
    for i in range(n):
        assert le[i][i] and le[bi][i] and le[i][ti]
        for j in range(n):
            if i != j:
                assert not (le[i][j] and le[j][i]), f"Cycle {elems[i]} <-> {elems[j]}"

    def mlb(x, y):
        xi, yi = idx[x], idx[y]
        lbs = [k for k in range(n) if le[k][xi] and le[k][yi]]
        return {elems[k] for k in lbs if not any(k2 != k and le[k][k2] for k2 in lbs)}

    def mub(x, y):
        xi, yi = idx[x], idx[y]
        ubs = [k for k in range(n) if le[xi][k] and le[yi][k]]
        return {elems[k] for k in ubs if not any(k2 != k and le[k2][k] for k2 in ubs)}

    return elems, mlb, mub


def verify_lemma1(mlb, mub):
    B = ("F0", "T1")
    checks = 0
    def cm(x, y, exp):
        nonlocal checks
        assert mlb(x, y) == exp and mlb(y, x) == exp, f"{x} ^ {y}: got {mlb(x, y)}, exp {exp}"
        checks += 1
    def cj(x, y, exp):
        nonlocal checks
        assert mub(x, y) == exp and mub(y, x) == exp, f"{x} v {y}: got {mub(x, y)}, exp {exp}"
        checks += 1

    # 1. Boolean core
    cj("F0", "F0", {"F0"}); cj("F0", "T1", {"T1"}); cj("T1", "T1", {"T1"})
    cm("F0", "F0", {"F0"}); cm("F0", "T1", {"F0"}); cm("T1", "T1", {"T1"})

    # 2. Copy block (2*7 = 14)
    for b in (0, 1):
        Bb = B[b]
        cm(Bb, "c_x", {f"c_{b}pp"})
        cj(Bb, "c_x", {f"c_{b}p"})
        cm(f"c_{b}p", "c_y", {f"c_{b}po"})
        cj(f"c_{b}po", "c_z", {f"c_{b}poo"})
        cm(f"c_{b}poo", "c_w", {Bb})
        cj(f"c_{b}pp", "c_p", {f"c_{b}o"})
        cm(f"c_{b}o", "c_w", {Bb})

    # 3. SkewAND block (2*3 + 4*2 + 2*2 = 18)
    for b in (0, 1):
        Bb = B[b]
        cm(Bb, "a_q", {f"a_{b}q"})
        cj(f"a_{b}q", "a_r", {f"a_{b}r"})
        cm(f"a_{b}r", "a_v", {f"a_{b}+"})
        for bp in (0, 1):
            cj(f"a_{b}+", B[bp], {f"a_{b}{bp}"})
            cm(f"a_{b}{bp}", "a_s", {f"a_{b & bp}s"})
        cj(f"a_{b}s", "a_t", {f"a_{b}t"})
        cm(f"a_{b}t", "a_u", {Bb})

    # 4. Nondet block (1 + 2*10 = 21)
    cj("n_Var", "n_n", {"n_0", "n_1"})
    for b in (0, 1):
        cj("n_l", f"n_{b}", {f"n_{b}p"})
        cm(f"n_{b}p", "n_lp", {f"n_{b}pp"})
        cj(f"n_{b}pp", "n_lpp", {B[b]})
        cm("n_l", f"n_{b}", {f"n_c{b}p"})
        cj(f"n_c{b}p", "n_rp", {f"n_cc{b}p"})
        cm(f"n_cc{b}p", "n_rpp", {f"n_ccc{b}p"})
        cj(f"n_ccc{b}p", "n_r", {f"n_{b}"})
        cj(f"n_{b}", "n_bl", {f"n_b{b}"})
        cm(f"n_b{b}", "n_blp", {f"n_b{b}p"})
        cm(f"n_b{b}p", "n_blpp", {B[1 - b]})

    # 5. Extremal bridges (4)
    cj("F0", "z_top", {"mid_top"})
    cj("T1", "z_top", {"TOP"})
    cm("F0", "z_bot", {"BOT"})
    cm("T1", "z_bot", {"mid_bot"})

    print(f"[PASS] Lemma 1 exact: {checks} meet/join identities verified (incl. commutativity)")


# ---------------------------------------------------------------------------
# Compiler for monotone-pushed Boolean circuits -> (P*, a)-SkewCC (Step 4-5)
# ---------------------------------------------------------------------------
def compile_circuit_to_skewcc(n_x, n_y, nodes, out_ref, accept_elem):
    """nodes: list of (op, arg1, arg2, fanout) in topological order;
       op in ('CONST', 'XLIT', 'YLIT', 'OR', 'AND').
       XLIT: (i, pol), YLIT: (j, pol).
       For acceptance in (F0, BOT), caller passes negated circuit E_n = ~D_n.
    """
    init = []  # each entry: ("CONST", elem) or ("X", i, pol_f0_t1)
    gates = []

    def alloc_const(e):
        idx = len(init)
        init.append(("CONST", e))
        return idx

    def alloc_xlit(i, pol):
        idx = len(init)
        init.append(("X", i, pol))
        return idx

    def emit_nondet():
        k = [alloc_const(e) for e in (
            "n_Var", "n_n", "n_l", "n_lp", "n_lpp", "n_rp", "n_rpp", "n_r", "n_bl", "n_blp", "n_blpp"
        )]
        k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11 = k
        gates.extend([
            (k1, k2), (k3, k2), (k2, k4), (k2, k5),
            (k3, k6), (k6, k7), (k6, k8), (k8, k9), (k9, k10), (k9, k11),
        ])
        return k5, k9

    def emit_copy(u):
        k = [alloc_const(e) for e in ("c_x", "c_y", "c_z", "c_w", "c_p", "c_w")]
        k1, k2, k3, k4, k5, k6 = k
        gates.extend([(u, k1), (k1, k2), (k1, k3), (k3, k4), (u, k5), (k5, k6)])
        return k3, k5

    def emit_or(u, v):
        gates.append((u, v))
        return v

    def emit_skewand(u, v):
        k = [alloc_const(e) for e in ("a_q", "a_r", "a_v", "a_s", "a_t", "a_u")]
        k1, k2, k3, k4, k5, k6 = k
        gates.extend([
            (u, k1), (u, k2), (k2, k3), (k2, v), (v, k4), (v, k5), (k5, k6),
        ])
        return k5

    # Reserve line 0 as w_1
    if accept_elem == "T1":
        w1_const = "F0"
    elif accept_elem == "F0":
        w1_const = "T1"
    elif accept_elem == "TOP":
        w1_const = "BOT"
    else:
        assert accept_elem == "BOT"
        w1_const = "TOP"
    w1 = alloc_const(w1_const)
    assert w1 == 0

    # Witness nondet gadgets
    y_pos, y_neg = [], []
    for _ in range(n_y):
        yp, yn = emit_nondet()
        y_pos.append(yp)
        y_neg.append(yn)

    # Count uses of each witness literal
    y_queues = {}
    for j in range(n_y):
        for pol in (True, False):
            uses = [idx for idx, nd in enumerate(nodes) if nd[0] == "YLIT" and nd[1] == j and nd[2] == pol]
            if not uses:
                continue
            cur = y_pos[j] if pol else y_neg[j]
            qs = []
            for u_i in range(len(uses) - 1):
                c1, cur = emit_copy(cur)
                qs.append(c1)
            qs.append(cur)
            y_queues[(j, pol)] = deque(qs)

    node_outs = []
    for nd in nodes:
        op, a1, a2, fo = nd
        assert fo in (1, 2)
        if op == "CONST":
            w = alloc_const("T1" if a1 else "F0")
        elif op == "XLIT":
            w = alloc_xlit(a1, a2)
        elif op == "YLIT":
            w = y_queues[(a1, a2)].popleft()
        elif op == "OR":
            w = emit_or(node_outs[a1].popleft(), node_outs[a2].popleft())
        elif op == "AND":
            w = emit_skewand(node_outs[a1].popleft(), node_outs[a2].popleft())
        else:
            raise AssertionError(op)
        if fo == 2:
            o1, o2 = emit_copy(w)
            node_outs.append(deque([o1, o2]))
        else:
            node_outs.append(deque([w]))

    o = node_outs[out_ref].popleft()
    for dq in node_outs:
        assert not dq
    for dq in y_queues.values():
        assert not dq

    # Step 5 routing to w1
    if accept_elem == "T1":
        gates.append((o, w1))
    elif accept_elem == "F0":
        gates.append((w1, o))
    elif accept_elem == "TOP":
        k = alloc_const("z_top")
        gates.append((o, k))
        gates.append((k, w1))
    else:
        k = alloc_const("z_bot")
        gates.append((o, k))
        gates.append((w1, o))

    return init, gates


def check_skewness_strict(init, gates):
    # Distinct lines per gate
    for i, j in gates:
        assert i != j
    # Wire DAG semantic reachability
    cur = [("init", idx) for idx in range(len(init))]
    adj = {w: [] for w in cur}
    gmeta = []
    for t, (i, j) in enumerate(gates):
        a, b = cur[i], cur[j]
        u, v = ("u", t), ("v", t)
        adj[u] = []
        adj[v] = []
        adj[a].extend([u, v])
        adj[b].extend([u, v])
        gmeta.append((t, i, j, a, b, u))
        cur[i], cur[j] = u, v
    w1_fin = cur[0]
    rev = {w: [] for w in adj}
    for w, nbs in adj.items():
        for nb in nbs:
            rev[nb].append(w)
    sem_reach = {w1_fin}
    q = deque([w1_fin])
    while q:
        x = q.popleft()
        for p in rev[x]:
            if p not in sem_reach:
                sem_reach.add(p)
                q.append(p)

    # Check BOTH syntactic and semantic used AND gates have an unmodified CONSTANT line!
    for t, i, j, a, b, u in gmeta:
        syn_used = (i == 0) or any(i in g for g in gates[t + 1:])
        sem_used = (u in sem_reach)
        if sem_used:
            assert syn_used
        if syn_used:
            a_is_const = (a[0] == "init") and (init[a[1]][0] == "CONST")
            b_is_const = (b[0] == "init") and (init[b[1]][0] == "CONST")
            assert a_is_const or b_is_const, f"Gate {t}=({i},{j}) not const-skew!"


def eval_skewcc_all_paths(mlb, mub, init, gates, x_bits):
    start = tuple(
        spec[1] if spec[0] == "CONST" else ("T1" if (x_bits[spec[1]] == 1) == spec[2] else "F0")
        for spec in init
    )
    states = {start}
    nondet_events = 0
    for t, (i, j) in enumerate(gates):
        next_states = set()
        for st in states:
            vi, vj = st[i], st[j]
            ls = mlb(vi, vj)
            us = mub(vi, vj)
            if len(ls) > 1 or len(us) > 1:
                assert (vi, vj) == ("n_Var", "n_n") and ls == {"BOT"} and us == {"n_0", "n_1"}
                nondet_events += 1
            for lv in ls:
                for uv in us:
                    nst = list(st)
                    nst[i] = lv
                    nst[j] = uv
                    next_states.add(tuple(nst))
        states = next_states
    return {st[0] for st in states}


def negate_circuit(nodes):
    out = []
    for op, a1, a2, fo in nodes:
        if op == "CONST":
            out.append(("CONST", not a1, None, fo))
        elif op == "XLIT":
            out.append(("XLIT", a1, not a2, fo))
        elif op == "YLIT":
            out.append(("YLIT", a1, not a2, fo))
        elif op == "OR":
            out.append(("AND", a1, a2, fo))
        elif op == "AND":
            out.append(("OR", a1, a2, fo))
    return out


def eval_bool_circ(nodes, out_ref, x_bits, y_bits):
    vals = []
    for op, a1, a2, _ in nodes:
        if op == "CONST":
            vals.append(bool(a1))
        elif op == "XLIT":
            vals.append(bool(x_bits[a1]) == a2)
        elif op == "YLIT":
            vals.append(bool(y_bits[a1]) == a2)
        elif op == "OR":
            vals.append(vals[a1] or vals[a2])
        elif op == "AND":
            vals.append(vals[a1] and vals[a2])
    return vals[out_ref]


def verify_circuits_e2e(mlb, mub):
    # 7 diverse Boolean circuits covering: 0-var const, literal-only out, fanout-2 internal AND/OR,
    # fanout-2 witness literals, 3-var SAT, UNSAT
    circuits = [
        ("const_true", 0, 0, [("CONST", True, None, 1)], 0),
        ("const_false", 0, 0, [("CONST", False, None, 1)], 0),
        ("xlit_only", 1, 0, [("XLIT", 0, True, 1)], 0),
        ("ylit_only", 0, 1, [("YLIT", 0, True, 1)], 0),
        ("xor_witness", 1, 1, [
            ("XLIT", 0, True, 1),   # 0: x0
            ("YLIT", 0, False, 1),  # 1: ~y0
            ("AND", 0, 1, 1),       # 2: x0 & ~y0
            ("XLIT", 0, False, 1),  # 3: ~x0
            ("YLIT", 0, True, 1),   # 4: y0
            ("AND", 3, 4, 1),       # 5: ~x0 & y0
            ("OR", 2, 5, 1),        # 6: x0 xor y0
        ], 6),
        ("fanout2_unsat_and_sat", 1, 2, [
            ("YLIT", 0, True, 2),   # 0: y0 (fo=2)
            ("YLIT", 1, True, 1),   # 1: y1
            ("AND", 0, 1, 2),       # 2: y0 & y1 (fo=2)
            ("XLIT", 0, True, 1),   # 3: x0
            ("OR", 2, 3, 1),        # 4: (y0&y1) | x0
            ("YLIT", 0, False, 1),  # 5: ~y0
            ("AND", 2, 5, 1),       # 6: (y0&y1) & ~y0 (=0)
            ("OR", 4, 6, 1),        # 7: equals (y0&y1) | x0
            ("AND", 7, 0, 1),       # 8: ((y0&y1)|x0) & y0 (uses 2nd copy of y0!)
        ], 8),
        ("always_unsat_2var", 0, 2, [
            ("YLIT", 0, True, 1),   # 0
            ("YLIT", 0, False, 1),  # 1
            ("AND", 0, 1, 1),       # 2: 0
            ("YLIT", 1, True, 1),   # 3
            ("OR", 2, 3, 1),        # 4: y1
            ("YLIT", 1, False, 1),  # 5
            ("AND", 4, 5, 1),       # 6: 0
        ], 6),
    ]
    total_runs = 0
    for name, nx, ny, nodes, oref in circuits:
        neg_nodes = negate_circuit(nodes)
        for acc in ("T1", "F0", "TOP", "BOT"):
            en = nodes if acc in ("T1", "TOP") else neg_nodes
            init, gates = compile_circuit_to_skewcc(nx, ny, en, oref, acc)
            check_skewness_strict(init, gates)
            for xb in product((0, 1), repeat=nx):
                exp = any(eval_bool_circ(nodes, oref, xb, yb) for yb in product((0, 1), repeat=ny))
                outs = eval_skewcc_all_paths(mlb, mub, init, gates, xb)
                got = (acc in outs)
                assert got == exp, f"{name} acc={acc} x={xb}: got {got} (outs={outs}), exp {exp}"
                total_runs += 1
    print(f"[PASS] End-to-end 7 circuits x 4 targets = {total_runs} full nondet executions, strict const-skew")


def main():
    self_audit_ast(__file__)
    elems, mlb, mub = build_Pstar()
    verify_lemma1(mlb, mub)
    verify_circuits_e2e(mlb, mub)
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
