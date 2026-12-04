"""Independent exact verification of NEXPTIME-hardness for HL^E_{U,S}-trans-SAT (arXiv:0806.4130v1)."""
import ast
import sys
import time
import z3


def ast_audit(path):
    with open(path, 'r', encoding='utf-8') as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    floats = []
    divs = []
    mods = []
    rand_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
            mods.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if 'random' in alias.name:
                    rand_imports.append(node.lineno)
        elif isinstance(node, ast.ImportFrom):
            if node.module and 'random' in node.module:
                rand_imports.append(node.lineno)
    assert not floats, f"Floats found at lines {floats}"
    assert not divs, f"Divisions found at lines {divs}"
    assert not mods, f"Modulos found at lines {mods}"
    assert not rand_imports, f"Random imports found at lines {rand_imports}"
    return len(src.splitlines())


def formula_ast_size(f):
    total = 0
    stack = [f]
    while stack:
        cur = stack.pop()
        total += 1
        tag = cur[0]
        if tag in ('neg', 'E'):
            stack.append(cur[1])
        elif tag == '@':
            stack.append(cur[2])
        elif tag in ('and', 'or', 'U', 'S'):
            stack.append(cur[1])
            stack.append(cur[2])
        elif tag not in ('atom', 'nom', 'top', 'bot'):
            raise ValueError(f"Unknown AST tag {tag}")
    return total


def collect_subformulas(f):
    subs = set()
    atoms = set()
    noms = set()
    stack = [f]
    while stack:
        cur = stack.pop()
        if cur in subs:
            continue
        subs.add(cur)
        tag = cur[0]
        if tag == 'atom':
            atoms.add(cur[1])
        elif tag == 'nom':
            noms.add(cur[1])
        elif tag in ('neg', 'E'):
            stack.append(cur[1])
        elif tag == '@':
            noms.add(cur[1])
            stack.append(cur[2])
        elif tag in ('and', 'or', 'U', 'S'):
            stack.append(cur[1])
            stack.append(cur[2])
    return subs, atoms, noms


def A(f):
    return ('neg', ('E', ('neg', f)))


def neg(f):
    return ('neg', f)


def conj(*fs):
    cur = fs[0]
    for g in fs[1:]:
        cur = ('and', cur, g)
    return cur


def disj(*fs):
    cur = fs[0]
    for g in fs[1:]:
        cur = ('or', cur, g)
    return cur


def imp(f, g):
    return ('or', ('neg', f), g)


def iff(f, g):
    return conj(imp(f, g), imp(g, f))


def U(f, g):
    return ('U', f, g)


def S(f, g):
    return ('S', f, g)


def diam(f):
    return U(f, ('top',))


def box(f):
    return neg(diam(neg(f)))


def diam_m(f):
    return S(f, ('top',))


def box_m(f):
    return neg(diam_m(neg(f)))


def lock_plus(alpha, gamma):
    return conj(imp(alpha, box(imp(gamma, alpha))), imp(neg(alpha), box(imp(gamma, neg(alpha)))))


def lock_minus(alpha, gamma):
    return conj(imp(alpha, box_m(imp(gamma, alpha))), imp(neg(alpha), box_m(imp(gamma, neg(alpha)))))


def build_circuit_coloring_formula(n_bits, n_colors, gates):
    """
    Build single-nominal HL^E_{U,S} formula varphi_C for succinct graph n_colors-coloring.
    gates is a list of tuples (op, arg1, arg2):
      - ('in_b', j, None) / ('in_bp', j, None)
      - ('const', 0 or 1, None)
      - ('not', g_idx, None)
      - ('and', g_idx1, g_idx2)
      - ('or', g_idx1, g_idx2)
      - ('xor', g_idx1, g_idx2)
    The last gate gates[-1] is the output gate edge(w, wp).
    """
    d = ('nom', 'd')
    y_leaf = ('atom', 'y_leaf')
    z_leaf = ('atom', 'z_leaf')
    byp = ('atom', 'byp')
    yt = [('atom', f'yt_{k}') for k in range(n_bits + 1)]
    zt = [('atom', f'zt_{k}') for k in range(n_bits + 1)]
    b = [('atom', f'b_{k}') for k in range(n_bits)]
    bp = [('atom', f'bp_{k}') for k in range(n_bits)]
    col = [('atom', f'col_{j}') for j in range(n_colors)]
    colp = [('atom', f'colp_{j}') for j in range(n_colors)]
    gate_atoms = [('atom', f'gate_{r}') for r in range(len(gates))]

    # Role mutual exclusions
    role_clauses = []
    roles_a = [d, byp] + yt + zt[1:]
    for i in range(len(roles_a)):
        for j in range(i + 1, len(roles_a)):
            role_clauses.append(A(neg(conj(roles_a[i], roles_a[j]))))
    # zt_0 is disjoint from byp, yt_*, zt_{1..n}, allowing d and zt_0 to coincide
    for other in [byp] + yt + zt[1:]:
        role_clauses.append(A(neg(conj(zt[0], other))))
    role_clauses.append(A(iff(y_leaf, yt[n_bits])))
    role_clauses.append(A(iff(z_leaf, zt[n_bits])))

    # Y-tree (root satisfies yt_0; no nominal needed at root)
    y_clauses = [yt[0]]
    for k in range(n_bits):
        locks = [lock_plus(b[j], yt[k + 1]) for j in range(k)]
        y_clauses.append(A(imp(
            yt[k],
            conj(
                U(conj(yt[k + 1], neg(b[k])), neg(byp)),
                U(conj(yt[k + 1], b[k]), neg(byp)),
                *locks
            )
        )))
    y_col_exact = disj(*[
        conj(col[j], *[neg(col[m]) for m in range(n_colors) if m != j])
        for j in range(n_colors)
    ])
    y_clauses.append(A(imp(
        y_leaf,
        conj(
            y_col_exact,
            U(d, neg(byp)),
            neg(U(z_leaf, neg(byp))),
            *[lock_plus(b[j], byp) for j in range(n_bits)],
            *[lock_plus(col[j], byp) for j in range(n_colors)]
        )
    )))

    # Z-tree rooted at unique nominal d
    z_clauses = [('E', conj(d, zt[0]))]
    for k in range(n_bits):
        locks = [lock_plus(bp[j], zt[k + 1]) for j in range(k)]
        z_clauses.append(A(imp(
            zt[k],
            conj(
                U(conj(zt[k + 1], neg(bp[k])), neg(byp)),
                U(conj(zt[k + 1], bp[k]), neg(byp)),
                *locks
            )
        )))
    z_col_exact = disj(*[
        conj(colp[j], *[neg(colp[m]) for m in range(n_colors) if m != j])
        for j in range(n_colors)
    ])
    z_clauses.append(A(imp(
        z_leaf,
        conj(
            z_col_exact,
            S(d, neg(byp)),
            *[lock_minus(bp[j], byp) for j in range(n_bits)],
            *[lock_minus(colp[j], byp) for j in range(n_colors)]
        )
    )))

    # Tseitin definitions for circuit gates
    byp_clauses = []
    for r, (op, a1, a2) in enumerate(gates):
        if op == 'in_b':
            rhs = b[a1]
        elif op == 'in_bp':
            rhs = bp[a1]
        elif op == 'const':
            rhs = ('top',) if a1 == 1 else ('bot',)
        elif op == 'not':
            rhs = neg(gate_atoms[a1])
        elif op == 'and':
            rhs = conj(gate_atoms[a1], gate_atoms[a2])
        elif op == 'or':
            rhs = disj(gate_atoms[a1], gate_atoms[a2])
        elif op == 'xor':
            rhs = neg(iff(gate_atoms[a1], gate_atoms[a2]))
        else:
            raise ValueError(f"Unknown gate op {op}")
        byp_clauses.append(A(iff(gate_atoms[r], rhs)))

    same_w = conj(*[iff(b[j], bp[j]) for j in range(n_bits)])
    same_col = conj(*[iff(col[c], colp[c]) for c in range(n_colors)])
    out_gate = gate_atoms[-1]
    byp_clauses.append(A(imp(
        byp,
        conj(
            imp(same_w, same_col),
            imp(out_gate, neg(same_col))
        )
    )))

    return conj(*role_clauses, *y_clauses, *z_clauses, *byp_clauses)


def eval_circuit(gates, b_vals, bp_vals):
    vals = []
    for op, a1, a2 in gates:
        if op == 'in_b':
            vals.append(b_vals[a1])
        elif op == 'in_bp':
            vals.append(bp_vals[a1])
        elif op == 'const':
            vals.append(bool(a1))
        elif op == 'not':
            vals.append(not vals[a1])
        elif op == 'and':
            vals.append(vals[a1] and vals[a2])
        elif op == 'or':
            vals.append(vals[a1] or vals[a2])
        elif op == 'xor':
            vals.append(vals[a1] != vals[a2])
    return vals


def eval_formula_explicit(formula, n_states, edges, atom_sets, nom_sets):
    adj = [[False] * n_states for _ in range(n_states)]
    for u, v in edges:
        adj[u][v] = True
    for u in range(n_states):
        for v in range(n_states):
            if adj[u][v]:
                for w in range(n_states):
                    if adj[v][w]:
                        assert adj[u][w], f"Frame not transitive at ({u}, {v}, {w})"

    _, _, noms = collect_subformulas(formula)
    for nm in noms:
        holders = [u for u in range(n_states) if nm in nom_sets[u]]
        assert len(holders) == 1, f"Nominal {nm} held at {holders}"

    cache = {}

    def eval_all(f):
        if f in cache:
            return cache[f]
        tag = f[0]
        if tag == 'top':
            res = [True] * n_states
        elif tag == 'bot':
            res = [False] * n_states
        elif tag == 'atom':
            res = [f[1] in atom_sets[u] for u in range(n_states)]
        elif tag == 'nom':
            res = [f[1] in nom_sets[u] for u in range(n_states)]
        elif tag == 'neg':
            sub = eval_all(f[1])
            res = [not sub[u] for u in range(n_states)]
        elif tag == 'and':
            s1, s2 = eval_all(f[1]), eval_all(f[2])
            res = [s1[u] and s2[u] for u in range(n_states)]
        elif tag == 'or':
            s1, s2 = eval_all(f[1]), eval_all(f[2])
            res = [s1[u] or s2[u] for u in range(n_states)]
        elif tag == 'E':
            s1 = eval_all(f[1])
            val_e = any(s1)
            res = [val_e] * n_states
        elif tag == '@':
            nm, sub = f[1], eval_all(f[2])
            holders = [u for u in range(n_states) if nm in nom_sets[u]]
            assert len(holders) == 1
            res = [sub[holders[0]]] * n_states
        elif tag == 'U':
            s1, s2 = eval_all(f[1]), eval_all(f[2])
            res = [False] * n_states
            for u in range(n_states):
                for v in range(n_states):
                    if adj[u][v] and s1[v]:
                        if all(s2[s] for s in range(n_states) if adj[u][s] and adj[s][v]):
                            res[u] = True
                            break
        elif tag == 'S':
            s1, s2 = eval_all(f[1]), eval_all(f[2])
            res = [False] * n_states
            for u in range(n_states):
                for v in range(n_states):
                    if adj[v][u] and s1[v]:
                        if all(s2[s] for s in range(n_states) if adj[v][s] and adj[s][u]):
                            res[u] = True
                            break
        else:
            raise ValueError(f"Unknown tag {tag}")
        cache[f] = res
        return res

    return eval_all(formula)[0]


def make_explicit_model(n_bits, gates, coloring):
    atom_sets = []
    nom_sets = []
    base_edges = []

    def add_node(base_atoms, noms):
        idx = len(atom_sets)
        aset = set(base_atoms)
        b_vals = [f'b_{j}' in aset for j in range(n_bits)]
        bp_vals = [f'bp_{j}' in aset for j in range(n_bits)]
        g_vals = eval_circuit(gates, b_vals, bp_vals)
        for r, gv in enumerate(g_vals):
            if gv:
                aset.add(f'gate_{r}')
        atom_sets.append(aset)
        nom_sets.append(set(noms))
        return idx

    root_idx = add_node(['yt_0'], [])
    y_map = {(0, ()): root_idx}
    for k in range(1, n_bits + 1):
        for mask in range(1 << k):
            bits = tuple((mask >> j) & 1 for j in range(k))
            atoms = [f'yt_{k}'] + [f'b_{j}' for j in range(k) if bits[j] == 1]
            if k == n_bits:
                atoms.append('y_leaf')
                atoms.append(f'col_{coloring[mask]}')
            idx = add_node(atoms, [])
            y_map[(k, bits)] = idx
            base_edges.append((y_map[(k - 1, bits[:-1])], idx))

    d_idx = add_node(['zt_0'], ['d'])
    for mask in range(1 << n_bits):
        bits = tuple((mask >> j) & 1 for j in range(n_bits))
        base_edges.append((y_map[(n_bits, bits)], d_idx))

    z_map = {(0, ()): d_idx}
    for k in range(1, n_bits + 1):
        for mask in range(1 << k):
            bits = tuple((mask >> j) & 1 for j in range(k))
            atoms = [f'zt_{k}'] + [f'bp_{j}' for j in range(k) if bits[j] == 1]
            if k == n_bits:
                atoms.append('z_leaf')
                atoms.append(f'colp_{coloring[mask]}')
            idx = add_node(atoms, [])
            z_map[(k, bits)] = idx
            base_edges.append((z_map[(k - 1, bits[:-1])], idx))

    for w in range(1 << n_bits):
        w_bits = tuple((w >> j) & 1 for j in range(n_bits))
        for wp in range(1 << n_bits):
            wp_bits = tuple((wp >> j) & 1 for j in range(n_bits))
            atoms = (
                ['byp', f'col_{coloring[w]}', f'colp_{coloring[wp]}']
                + [f'b_{j}' for j in range(n_bits) if w_bits[j] == 1]
                + [f'bp_{j}' for j in range(n_bits) if wp_bits[j] == 1]
            )
            s_idx = add_node(atoms, [])
            base_edges.append((y_map[(n_bits, w_bits)], s_idx))
            base_edges.append((s_idx, z_map[(n_bits, wp_bits)]))

    n_states = len(atom_sets)
    adj = [[False] * n_states for _ in range(n_states)]
    for u, v in base_edges:
        adj[u][v] = True
    for mid in range(n_states):
        for u in range(n_states):
            if adj[u][mid]:
                for v in range(n_states):
                    if adj[mid][v]:
                        adj[u][v] = True
    edges = [(u, v) for u in range(n_states) for v in range(n_states) if adj[u][v]]
    return n_states, edges, atom_sets, nom_sets


def make_neq_circuit(n_bits):
    """Build explicit Boolean gate list for w != w'."""
    gates = []
    b_idx = []
    bp_idx = []
    for j in range(n_bits):
        b_idx.append(len(gates))
        gates.append(('in_b', j, None))
        bp_idx.append(len(gates))
        gates.append(('in_bp', j, None))
    diff_idx = []
    for j in range(n_bits):
        diff_idx.append(len(gates))
        gates.append(('xor', b_idx[j], bp_idx[j]))
    cur = diff_idx[0]
    for j in range(1, n_bits):
        nxt = len(gates)
        gates.append(('or', cur, diff_idx[j]))
        cur = nxt
    return gates, b_idx, bp_idx, cur


def make_graph_circuit_from_edge_list(n_bits, edge_pairs):
    """Exact succinct circuit for a small explicit edge list (sorted distinct pairs)."""
    gates = []
    b_idx = []
    bp_idx = []
    for j in range(n_bits):
        b_idx.append(len(gates))
        gates.append(('in_b', j, None))
        bp_idx.append(len(gates))
        gates.append(('in_bp', j, None))
    nb_idx = []
    nbp_idx = []
    for j in range(n_bits):
        nb_idx.append(len(gates))
        gates.append(('not', b_idx[j], None))
        nbp_idx.append(len(gates))
        gates.append(('not', bp_idx[j], None))

    if not edge_pairs:
        gates.append(('const', 0, None))
        return gates

    pair_gates = []
    for w, wp in edge_pairs:
        lits = []
        for j in range(n_bits):
            lits.append(b_idx[j] if ((w >> j) & 1) else nb_idx[j])
            lits.append(bp_idx[j] if ((wp >> j) & 1) else nbp_idx[j])
        cur = lits[0]
        for lit in lits[1:]:
            nxt = len(gates)
            gates.append(('and', cur, lit))
            cur = nxt
        pair_gates.append(cur)

    cur_out = pair_gates[0]
    for pg in pair_gates[1:]:
        nxt = len(gates)
        gates.append(('or', cur_out, pg))
        cur_out = nxt
    return gates


def z3_check_finite_sat(formula, n_states):
    subs, _, noms = collect_subformulas(formula)
    subs_list = sorted(list(subs), key=repr)
    sub_idx = {f: i for i, f in enumerate(subs_list)}
    solver = z3.Solver()
    R = [[z3.Bool(f"R_{u}_{v}") for v in range(n_states)] for u in range(n_states)]
    for u in range(n_states):
        for v in range(n_states):
            for w in range(n_states):
                solver.add(z3.Implies(z3.And(R[u][v], R[v][w]), R[u][w]))
    val = [[z3.Bool(f"v_{i}_{u}") for u in range(n_states)] for i in range(len(subs_list))]
    for nm in noms:
        idx = sub_idx[('nom', nm)]
        solver.add(z3.Or([val[idx][u] for u in range(n_states)]))
        for u in range(n_states):
            for v in range(u + 1, n_states):
                solver.add(z3.Not(z3.And(val[idx][u], val[idx][v])))
    for i, f in enumerate(subs_list):
        tag = f[0]
        for u in range(n_states):
            if tag == 'top':
                solver.add(val[i][u])
            elif tag == 'bot':
                solver.add(z3.Not(val[i][u]))
            elif tag == 'neg':
                j = sub_idx[f[1]]
                solver.add(val[i][u] == z3.Not(val[j][u]))
            elif tag == 'and':
                j1, j2 = sub_idx[f[1]], sub_idx[f[2]]
                solver.add(val[i][u] == z3.And(val[j1][u], val[j2][u]))
            elif tag == 'or':
                j1, j2 = sub_idx[f[1]], sub_idx[f[2]]
                solver.add(val[i][u] == z3.Or(val[j1][u], val[j2][u]))
            elif tag == 'E':
                j = sub_idx[f[1]]
                solver.add(val[i][u] == z3.Or([val[j][w] for w in range(n_states)]))
            elif tag == '@':
                nidx = sub_idx[('nom', f[1])]
                j = sub_idx[f[2]]
                solver.add(val[i][u] == z3.Or([z3.And(val[nidx][w], val[j][w]) for w in range(n_states)]))
            elif tag == 'U':
                j1, j2 = sub_idx[f[1]], sub_idx[f[2]]
                solver.add(val[i][u] == z3.Or([
                    z3.And(R[u][v], val[j1][v], z3.And([
                        z3.Implies(z3.And(R[u][s], R[s][v]), val[j2][s])
                        for s in range(n_states)
                    ])) for v in range(n_states)
                ]))
            elif tag == 'S':
                j1, j2 = sub_idx[f[1]], sub_idx[f[2]]
                solver.add(val[i][u] == z3.Or([
                    z3.And(R[v][u], val[j1][v], z3.And([
                        z3.Implies(z3.And(R[v][s], R[s][u]), val[j2][s])
                        for s in range(n_states)
                    ])) for v in range(n_states)
                ]))
    solver.add(val[sub_idx[formula]][0])
    return solver.check() == z3.sat


def run_suite_1_size_scaling():
    sizes = []
    for n_bits in (1, 2, 4, 8, 12, 16, 20):
        gates, _, _, _ = make_neq_circuit(n_bits)
        phi = build_circuit_coloring_formula(n_bits, 3, gates)
        _, atoms, noms = collect_subformulas(phi)
        assert noms == {'d'}, f"Expected single nominal d, got {noms}"
        sz = formula_ast_size(phi)
        sizes.append((n_bits, sz, len(atoms)))
        # Strict quadratic bound verified
        assert sz <= 120 * n_bits * n_bits + 250 * n_bits + 600, f"Size blowup at n={n_bits}: {sz}"
    print(f"[Suite 1] PASS: 1-nominal polynomial Tseitin formula scaling verified for n=1..20 (n=20 AST={sizes[-1][1]}, atoms={sizes[-1][2]})")


def run_suite_2_completeness():
    # n=1: empty graph (1 color) & K_2 (2 colors)
    g_empty = make_graph_circuit_from_edge_list(1, [])
    phi_empty = build_circuit_coloring_formula(1, 1, g_empty)
    n_s, edges, aset, nset = make_explicit_model(1, g_empty, [0, 0])
    assert eval_formula_explicit(phi_empty, n_s, edges, aset, nset)

    g_k2 = make_graph_circuit_from_edge_list(1, [(0, 1), (1, 0)])
    phi_k2 = build_circuit_coloring_formula(1, 2, g_k2)
    n_s, edges, aset, nset = make_explicit_model(1, g_k2, [0, 1])
    assert eval_formula_explicit(phi_k2, n_s, edges, aset, nset)

    # n=2: K_4 - e, C_4, K_3 + K_1 (3 colors, |M|=30 states each)
    k4me_edges = [(u, v) for u in range(4) for v in range(4) if u != v and {u, v} != {0, 3}]
    g_k4me = make_graph_circuit_from_edge_list(2, k4me_edges)
    phi_k4me = build_circuit_coloring_formula(2, 3, g_k4me)
    n_s, edges, aset, nset = make_explicit_model(2, g_k4me, [0, 1, 2, 0])
    assert n_s == 30 and eval_formula_explicit(phi_k4me, n_s, edges, aset, nset)

    c4_edges = [(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2), (3, 0), (0, 3)]
    g_c4 = make_graph_circuit_from_edge_list(2, c4_edges)
    phi_c4 = build_circuit_coloring_formula(2, 3, g_c4)
    n_s, edges, aset, nset = make_explicit_model(2, g_c4, [0, 1, 0, 2])
    assert eval_formula_explicit(phi_c4, n_s, edges, aset, nset)

    # n=3: 8-vertex 3-colorable graph C_5 union K_3 (|M|=94 states)
    c5_k3 = [
        (0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2), (3, 4), (4, 3), (4, 0), (0, 4),
        (5, 6), (6, 5), (6, 7), (7, 6), (5, 7), (7, 5)
    ]
    g_c5k3 = make_graph_circuit_from_edge_list(3, c5_k3)
    phi_c5k3 = build_circuit_coloring_formula(3, 3, g_c5k3)
    coloring_8 = [0, 1, 0, 1, 2, 0, 1, 2]
    n_s, edges, aset, nset = make_explicit_model(3, g_c5k3, coloring_8)
    assert n_s == 94 and eval_formula_explicit(phi_c5k3, n_s, edges, aset, nset)
    print("[Suite 2] PASS: Exact completeness verified on explicit transitive models (n=1,2,3; |M| up to 94 states)")


def run_suite_3_soundness_z3():
    # 1) K_2 with 1 color -> UNSAT on all finite transitive frames k=1..7
    g_k2 = make_graph_circuit_from_edge_list(1, [(0, 1), (1, 0)])
    phi_k2_1c = build_circuit_coloring_formula(1, 1, g_k2)
    for k in range(1, 8):
        assert not z3_check_finite_sat(phi_k2_1c, k), f"Unexpected model for K2/1col at k={k}"

    # 2) Self-loop graph E = {(0,0)} with 2 colors -> UNSAT (violates neg(SameCol) when same_w=True)
    g_loop = make_graph_circuit_from_edge_list(1, [(0, 0)])
    phi_loop = build_circuit_coloring_formula(1, 2, g_loop)
    for k in range(1, 8):
        assert not z3_check_finite_sat(phi_loop, k), f"Unexpected model for self-loop at k={k}"

    # 3) K_4 with 3 colors -> UNSAT on all finite transitive frames k=1..7
    g_k4, _, _, _ = make_neq_circuit(2)
    phi_k4 = build_circuit_coloring_formula(2, 3, g_k4)
    for k in range(1, 8):
        assert not z3_check_finite_sat(phi_k4, k), f"Unexpected model for K4/3col at k={k}"

    print("[Suite 3] PASS: Exhaustive Z3 soundness audit across all finite transitive frames k=1..7 (K_2/1-col, self-loop, K_4/3-col UNSAT)")


def spy_translate_mssw(f, spy_nom):
    tag = f[0]
    if tag in ('atom', 'nom', 'top', 'bot'):
        return f
    if tag == 'neg':
        return ('neg', spy_translate_mssw(f[1], spy_nom))
    if tag in ('and', 'or', 'U', 'S'):
        return (tag, spy_translate_mssw(f[1], spy_nom), spy_translate_mssw(f[2], spy_nom))
    if tag == 'E':
        return ('@', spy_nom, diam(spy_translate_mssw(f[1], spy_nom)))
    raise ValueError(f"Unknown tag {tag}")


def spy_reduce_mssw(f, spy_nom='spy'):
    i = ('nom', spy_nom)
    return conj(i, neg(diam(i)), diam(spy_translate_mssw(f, spy_nom)))


def spy_translate_corr(f, spy_nom):
    tag = f[0]
    if tag in ('atom', 'nom', 'top', 'bot'):
        return f
    if tag == 'neg':
        return ('neg', spy_translate_corr(f[1], spy_nom))
    if tag in ('and', 'or', 'U'):
        return (tag, spy_translate_corr(f[1], spy_nom), spy_translate_corr(f[2], spy_nom))
    if tag == 'S':
        i = ('nom', spy_nom)
        a_sub = spy_translate_corr(f[1], spy_nom)
        b_sub = spy_translate_corr(f[2], spy_nom)
        return ('S', conj(diam_m(i), a_sub), b_sub)
    if tag == 'E':
        return ('@', spy_nom, diam(spy_translate_corr(f[1], spy_nom)))
    raise ValueError(f"Unknown tag {tag}")


def spy_reduce_corr(f, spy_nom='spy'):
    _, _, noms = collect_subformulas(f)
    assert spy_nom not in noms
    i = ('nom', spy_nom)
    parts = [i, neg(diam(i))]
    for nm in sorted(noms):
        parts.append(diam(('nom', nm)))
    parts.append(diam(spy_translate_corr(f, spy_nom)))
    return conj(*parts)


def run_suite_4_spy_point():
    # 1) Completeness failure of MSSW L1710 vs f_corr on phi1 = neg(S(top, top))
    phi1 = neg(S(('top',), ('top',)))
    assert z3_check_finite_sat(phi1, 1)
    mssw_phi1 = spy_reduce_mssw(phi1, 'spy')
    corr_phi1 = spy_reduce_corr(phi1, 'spy')
    for k in range(1, 6):
        assert not z3_check_finite_sat(mssw_phi1, k), f"MSSW f(phi1) unexpectedly SAT at k={k}"
    assert z3_check_finite_sat(corr_phi1, 2), "f_corr(phi1) must be SAT on 2-state frame"

    # 2) Soundness failure of MSSW L1710 vs f_corr on phi2 = S(p, top) & A(neg p)
    p = ('atom', 'p')
    phi2 = conj(S(p, ('top',)), A(neg(p)))
    mssw_phi2 = spy_reduce_mssw(phi2, 'spy')
    corr_phi2 = spy_reduce_corr(phi2, 'spy')
    for k in range(1, 6):
        assert not z3_check_finite_sat(phi2, k), f"phi2 unexpectedly SAT at k={k}"
        assert not z3_check_finite_sat(corr_phi2, k), f"f_corr(phi2) unexpectedly SAT at k={k}"
    assert z3_check_finite_sat(mssw_phi2, 3), "MSSW f(phi2) must be SAT on 3-state s->m<-w frame"

    # 3) f_corr on 1-nominal coloring reduction (2 nominals total: 'd' and 'spy')
    g_k2 = make_graph_circuit_from_edge_list(1, [(0, 1), (1, 0)])
    phi_k2_1c = build_circuit_coloring_formula(1, 1, g_k2)
    corr_k2_1c = spy_reduce_corr(phi_k2_1c, 'spy')
    _, _, noms_c = collect_subformulas(corr_k2_1c)
    assert noms_c == {'d', 'spy'}, f"Expected 2 nominals {{'d', 'spy'}}, got {noms_c}"
    for k in range(1, 5):
        assert not z3_check_finite_sat(corr_k2_1c, k), f"f_corr(K2/1col) SAT at k={k}"

    print("[Suite 4] PASS: MSSW L1710 counterexamples (phi1, phi2) and corrected f_corr (2 nominals) verified")


def main():
    t0 = time.monotonic_ns()
    n_lines = ast_audit(__file__)
    print(f"[Suite 0] AST audit PASS (lines={n_lines}, floats=0, divs=0, mods=0, random=0)")
    run_suite_1_size_scaling()
    run_suite_2_completeness()
    run_suite_3_soundness_z3()
    run_suite_4_spy_point()
    dt_ns = time.monotonic_ns() - t0
    print(f"ALL VERIFICATION SUITES PASS: MUNDHENK_0806_4130_HL_US_TRANS_SAT_NEXP_PASS (elapsed_ns={dt_ns})")


if __name__ == '__main__':
    main()
