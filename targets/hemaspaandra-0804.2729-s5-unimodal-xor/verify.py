"""Self-contained exact verifier for targets/hemaspaandra-0804.2729-s5-unimodal-xor/.

AST-pure (zero float, zero '/', zero '//', zero random).
Verifies:
  Suite 0: AST self-audit
  Suite 1: Affine-Hull Invariance Lemma (arbitrary subsets S vs u_0 + W_S^perp)
  Suite 2: Theorem 1 (FSAT(S5, M, 1, B) in P across arbitrary finite B <= L and M <= {Box, Dia})
  Suite 3: Theorem 2 (CSAT(S5, M, 1, B) NP-complete for M in {{Dia}, {Box}} and B in {L, L_0})
  Suite 4: Formula-vs-circuit separation consistency & minimal clause witness checks
"""
import ast
import itertools


# ============================================================================
# Suite 0: AST Self-Audit
# ============================================================================

def suite_0_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats, divs, fdivs, rand_hits = [], [], [], []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.FloorDiv):
            fdivs.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == "random":
            rand_hits.append(node.lineno)
        elif isinstance(node, ast.Import):
            for al in node.names:
                if "random" in al.name:
                    rand_hits.append(node.lineno)
    assert not floats, f"Float constants found: {floats}"
    assert not divs, f"TrueDiv '/' found: {divs}"
    assert not fdivs, f"FloorDiv '//' found: {fdivs}"
    assert not rand_hits, f"random references found: {rand_hits}"
    print("[Suite 0] AST self-audit PASS (zero float, zero '/', zero '//', zero random)")


# ============================================================================
# Exact S5_1 Semantics & Affine-Subspace Helpers
# ============================================================================

def gf2_rref_basis(vecs):
    """Canonical reduced row echelon basis (tuple of ints, descending MSB) over F_2."""
    pivots = {}
    for v in vecs:
        x = v
        while x:
            b = x.bit_length() - 1
            if b in pivots:
                x ^= pivots[b]
            else:
                for pb in list(pivots.keys()):
                    if (pivots[pb] >> b) & 1:
                        pivots[pb] ^= x
                for pb in sorted(pivots.keys(), reverse=True):
                    if pb != b and ((x >> pb) & 1):
                        x ^= pivots[pb]
                pivots[b] = x
                break
    cols = sorted(pivots.keys(), reverse=True)
    rows = [pivots[c] for c in cols]
    for i in range(len(rows)):
        ci = cols[i]
        for j in range(len(rows)):
            if i != j and ((rows[j] >> ci) & 1):
                rows[j] ^= rows[i]
    return tuple(rows)


def ortho_complement(basis, nvars):
    """Given RREF basis of W <= F_2^nvars, return basis of W^perp."""
    piv_cols = [row.bit_length() - 1 for row in basis]
    free_cols = [c for c in range(nvars) if c not in piv_cols]
    perp = []
    for fc in free_cols:
        vec = 1 << fc
        for row, pc in zip(basis, piv_cols):
            if (row >> fc) & 1:
                vec |= 1 << pc
        perp.append(vec)
    return gf2_rref_basis(perp)


def eval_formula_on_world_vecs(formula, worlds):
    """Evaluate a general B-formula on S5 complete-frame world assignments (list of ints)."""
    nw = len(worlds)
    tag = formula[0]
    if tag == "const":
        return [formula[1] & 1] * nw
    if tag == "var":
        v = formula[1]
        return [(w >> v) & 1 for w in worlds]
    if tag == "xor":
        a = eval_formula_on_world_vecs(formula[1], worlds)
        b = eval_formula_on_world_vecs(formula[2], worlds)
        return [a[i] ^ b[i] for i in range(nw)]
    if tag == "gate":
        # ("gate", c_const, child_mask, [args...]) computing c_const ^ XOR_{i in mask} args[i]
        c_val, active_indices, args = formula[1], formula[2], formula[3]
        out = [c_val & 1] * nw
        for i, arg in enumerate(args):
            sub = eval_formula_on_world_vecs(arg, worlds)
            if i in active_indices:
                for w in range(nw):
                    out[w] ^= sub[w]
        return out
    if tag == "D":
        sub = eval_formula_on_world_vecs(formula[1], worlds)
        val = 1 if any(sub) else 0
        return [val] * nw
    if tag == "B":
        sub = eval_formula_on_world_vecs(formula[1], worlds)
        val = 1 if all(sub) else 0
        return [val] * nw
    raise ValueError(tag)


def eval_circuit_on_world_vecs(gates, out_id, worlds):
    """Evaluate a modal XOR circuit DAG on S5 complete-frame world assignments."""
    nw = len(worlds)
    vals = []
    for node in gates:
        tag = node[0]
        if tag == "const":
            vals.append([node[1] & 1] * nw)
        elif tag == "var":
            v = node[1]
            vals.append([(w >> v) & 1 for w in worlds])
        elif tag == "xor":
            a, b = vals[node[1]], vals[node[2]]
            vals.append([a[i] ^ b[i] for i in range(nw)])
        elif tag == "D":
            sub = vals[node[1]]
            val = 1 if any(sub) else 0
            vals.append([val] * nw)
        elif tag == "B":
            sub = vals[node[1]]
            val = 1 if all(sub) else 0
            vals.append([val] * nw)
        else:
            raise ValueError(tag)
    return vals[out_id]


# ============================================================================
# Suite 1: Affine-Hull Invariance Lemma (Lemma 1)
# ============================================================================

def suite_1_affine_hull_lemma():
    print("=== [Suite 1] Lemma 1: Affine-Hull Invariance on Arbitrary S5 Subsets ===")
    seed = 20261202
    def nxt(m):
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        return (seed >> 16) % m

    def gen_f(d, nv):
        if d == 0 or nxt(4) == 0:
            return ("const", nxt(2)) if nxt(3) == 0 else ("var", nxt(nv))
        r = nxt(4)
        if r <= 1:
            return ("xor", gen_f(d - 1, nv), gen_f(d - 1, nv))
        return ("D" if r == 2 else "B", gen_f(d - 1, nv))

    # Non-affine subsets S <= F_2^3 (sizes 2, 3, 5, 6) + root u0 in S:
    subsets = [
        [0b000, 0b011, 0b101],                  # size 3 (non-affine! span=2D, |hull|=4)
        [0b001, 0b010, 0b100, 0b111, 0b000],    # size 5 (span=F_2^3, |hull|=8)
        [0b000, 0b001, 0b010, 0b100, 0b110, 0b101],  # size 6
        [0b101, 0b111],                         # size 2
    ]
    checked_f = 0
    checked_c = 0
    for S in subsets:
        u0 = S[0]
        diffs = [u ^ u0 for u in S]
        span_perp = gf2_rref_basis(diffs)
        W = ortho_complement(span_perp, 3)
        # Canonical (<= n+1)-world witness {u0} U {u0 ^ d for d in W^perp}:
        W_perp = ortho_complement(W, 3)
        canon_worlds = [u0] + [u0 ^ d for d in W_perp]
        # Full affine hull u0 + W^perp:
        hull = [u0]
        for d in W_perp:
            hull = hull + [x ^ d for x in hull]

        for _ in range(15):
            f = gen_f(4, 3)
            v_S = eval_formula_on_world_vecs(f, S)[0]
            v_canon = eval_formula_on_world_vecs(f, canon_worlds)[0]
            v_hull = eval_formula_on_world_vecs(f, hull)[0]
            assert v_S == v_canon == v_hull
            checked_f += 1

        # Also test random DAG circuits with fanout > 1:
        for _ in range(15):
            gates = [("var", 0), ("var", 1), ("var", 2), ("const", 1)]
            for _step in range(12):
                r = nxt(3)
                if r == 0:
                    gates.append(("xor", nxt(len(gates)), nxt(len(gates))))
                elif r == 1:
                    gates.append(("D", nxt(len(gates))))
                else:
                    gates.append(("B", nxt(len(gates))))
            out_id = len(gates) - 1
            v_S = eval_circuit_on_world_vecs(gates, out_id, S)[0]
            v_canon = eval_circuit_on_world_vecs(gates, out_id, canon_worlds)[0]
            v_hull = eval_circuit_on_world_vecs(gates, out_id, hull)[0]
            assert v_S == v_canon == v_hull
            checked_c += 1

    print(f"  Verified {checked_f} formulas + {checked_c} circuits match identically across S, <=n+1 basis, & affine hull")
    print("[Suite 1] Lemma 1 PASS")


# ============================================================================
# Suite 2: Theorem 1 — P-Time Algorithm for FSAT(S5, M, 1, B)
# ============================================================================

def solve_fsat_s5_k1_ptime(formula, nvars):
    """Exact polynomial-time decision + witness procedure for FSAT(S5, {Box,Dia}, 1, B), B <= L."""
    def merge_dicts(d1, d2):
        out = dict(d1)
        for u, (cm, dc) in d2.items():
            if u in out:
                ocm, odc = out[u]
                ncm, ndc = ocm ^ cm, odc ^ dc
                if ncm == 0 and ndc == 0:
                    del out[u]
                else:
                    out[u] = (ncm, ndc)
            else:
                if cm != 0 or dc != 0:
                    out[u] = (cm, dc)
        return out

    def add_term(d, u, cm, dc):
        if cm == 0 and dc == 0:
            return
        if u in d:
            ocm, odc = d[u]
            ncm, ndc = ocm ^ cm, odc ^ dc
            if ncm == 0 and ndc == 0:
                del d[u]
            else:
                d[u] = (ncm, ndc)
        else:
            d[u] = (cm, dc)

    def rec(f):
        tag = f[0]
        if tag == "const":
            return 0, f[1] & 1, {}
        if tag == "var":
            return (1 << f[1]), 0, {}
        if tag == "xor":
            lm1, bc1, cd1 = rec(f[1])
            lm2, bc2, cd2 = rec(f[2])
            return lm1 ^ lm2, bc1 ^ bc2, merge_dicts(cd1, cd2)
        if tag == "gate":
            c_val, active, args = f[1], f[2], f[3]
            lm_tot, bc_tot, cd_tot = 0, c_val & 1, {}
            for i, arg in enumerate(args):
                lmi, bci, cdi = rec(arg)
                if i in active:
                    lm_tot ^= lmi
                    bc_tot ^= bci
                    cd_tot = merge_dicts(cd_tot, cdi)
            return lm_tot, bc_tot, cd_tot
        if tag in ("D", "B"):
            lm, bc, cd = rec(f[1])
            if lm == 0:
                out_cd = dict(cd)
                if bc == 1:
                    add_term(out_cd, (), 0, 1)
                return 0, 0, out_cd
            u_lm = gf2_rref_basis([lm])
            out_cd = {}
            if tag == "D":
                add_term(out_cd, (), 0, 1)
                add_term(out_cd, u_lm, lm, 1 ^ bc)
            else:
                add_term(out_cd, u_lm, lm, bc)
            for u, (cm, dc) in cd.items():
                u_new = gf2_rref_basis(list(u) + [lm])
                add_term(out_cd, u_new, cm, dc)
            return 0, 0, out_cd
        raise ValueError(tag)

    lm, bc, cd = rec(formula)
    add_term(cd, (), lm, bc)
    if not cd:
        return False, None, None
    best_u = min(cd.keys(), key=lambda u: len(u))
    cm, dc = cd[best_u]
    if dc == 1:
        u0 = 0
    else:
        lsb = (cm & -cm).bit_length() - 1
        u0 = 1 << lsb
    w_perp = ortho_complement(best_u, nvars)
    worlds = [u0] + [u0 ^ d for d in w_perp]
    return True, worlds, best_u


def suite_2_fsat_ptime():
    print("=== [Suite 2] Theorem 1: P-Time Subspace Algorithm for FSAT(S5, M, 1, B) ===")
    seed = 987654321
    def nxt(m):
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        return (seed >> 16) % m

    # Test arbitrary finite B bases:
    # Base 0: {xor, 1}
    # Base 1: {xor} (L_0)
    # Base 2: {iff, x^y^z, 0} via ("gate", c, active, args)
    def gen_base(d, nv, allow_const, allow_box, allow_dia, mixed_gates):
        if d == 0 or nxt(4) == 0:
            if allow_const and nxt(3) == 0:
                return ("const", nxt(2))
            return ("var", nxt(nv))
        r = nxt(5)
        if r <= 2:
            if mixed_gates and nxt(2) == 0:
                # 3-ary gate: e.g., x^y^z (c=0, {0,1,2}), or x^y^1 (c=1, {0,1}), or dummy x^0 (c=0, {0})
                kind = nxt(3)
                a0, a1, a2 = gen_base(d - 1, nv, allow_const, allow_box, allow_dia, mixed_gates), \
                             gen_base(d - 1, nv, allow_const, allow_box, allow_dia, mixed_gates), \
                             gen_base(d - 1, nv, allow_const, allow_box, allow_dia, mixed_gates)
                if kind == 0:
                    return ("gate", 0, {0, 1, 2}, [a0, a1, a2])
                if kind == 1 and allow_const:
                    return ("gate", 1, {0, 1}, [a0, a1])
                return ("gate", 0, {0}, [a0, a1])
            return ("xor",
                    gen_base(d - 1, nv, allow_const, allow_box, allow_dia, mixed_gates),
                    gen_base(d - 1, nv, allow_const, allow_box, allow_dia, mixed_gates))
        if allow_box and allow_dia:
            op = "D" if r == 3 else "B"
        elif allow_box:
            op = "B"
        else:
            op = "D"
        return (op, gen_base(d - 1, nv, allow_const, allow_box, allow_dia, mixed_gates))

    sat_cnt = 0
    unsat_cnt = 0
    configs = [
        (True, True, True, False),   # {xor, 1} + {D, B}
        (False, False, True, False), # {xor} (L_0) + {D}
        (False, True, False, False), # {xor} (L_0) + {B}
        (True, True, True, True),    # mixed B <= L gates + {D, B}
    ]
    for cfg in configs:
        allow_c, allow_b, allow_d, mix = cfg
        for idx in range(75):
            nv = 2 if idx < 45 else 3
            dep = 4
            f = gen_base(dep, nv, allow_c, allow_b, allow_d, mix)
            # Inject deliberate N=1-cancelling modal structures every 3rd formula:
            if idx % 3 == 0:
                f1 = gen_base(3, nv, allow_c, allow_b, allow_d, mix)
                f2 = gen_base(3, nv, allow_c, allow_b, allow_d, mix)
                op = "B" if (allow_b and not allow_d) else "D"
                if allow_c:
                    f = ("xor", (op, ("xor", f1, ("D" if allow_d else "B", f2))),
                         (op, ("xor", f1, ("B" if allow_b else "D", f2))))
                else:
                    f = ("xor", (op, ("xor", f1, (op, f2))), ("xor", (op, f1), (op, f2)))
            is_sat, worlds, _ = solve_fsat_s5_k1_ptime(f, nv)
            if is_sat:
                assert len(worlds) <= nv + 1
                assert eval_formula_on_world_vecs(f, worlds)[0] == 1
                sat_cnt += 1
            else:
                # Exhaustively verify UNSAT on ALL subsets S <= F_2^nv up to size nv+1 (and all affine subspaces!):
                # Any S <= F_2^nv has W_S <= F_2^nv with <= nv+1 basis worlds; checking ALL tuples of
                # worlds of size N=1..nv+1 (actually checking all (u0, W) pairs + all subsets S for nv=2)
                for u0 in range(1 << nv):
                    # All pairs/subsets up to size 4 for nv=2, all canonical W for nv=3:
                    if nv == 2:
                        all_u = range(4)
                        for mask in range(1, 16):
                            sub_s = [u for u in all_u if (mask >> u) & 1]
                            assert eval_formula_on_world_vecs(f, sub_s)[0] == 0
                    else:
                        # Check all canonical S5 models (u0, W) across all subspaces of F_2^3 (only 16 subspaces!)
                        seen_w = set()
                        for v1 in range(8):
                            for v2 in range(8):
                                for v3 in range(8):
                                    w_b = gf2_rref_basis([v1, v2, v3])
                                    if w_b in seen_w:
                                        continue
                                    seen_w.add(w_b)
                                    wp = ortho_complement(w_b, 3)
                                    ws = [u0] + [u0 ^ d for d in wp]
                                    assert eval_formula_on_world_vecs(f, ws)[0] == 0
                unsat_cnt += 1

    print(f"  Verified {sat_cnt + unsat_cnt} formulas across L/L_0/{{D,B}}/mixed-B: {sat_cnt} SAT (<=n+1 witness == 1), {unsat_cnt} UNSAT (exhaustive S5 == 0)")
    print("[Suite 2] Theorem 1 PASS")


# ============================================================================
# Suite 3: Theorem 2 — NP-Completeness of CSAT(S5, M, 1, B) over L and L_0
# ============================================================================

def compile_3sat_to_s5_circuit(nvars, clauses, op="D", use_const1=False):
    """Exact logspace 3SAT -> CSAT(S5, {op}, 1, B) reduction."""
    gates = []

    def add(node):
        gates.append(node)
        return len(gates) - 1

    x_ids = [add(("var", i)) for i in range(nvars)]
    if use_const1:
        h0 = add(("const", 1))
        nprops = nvars
    else:
        t_var = add(("var", nvars))
        h0 = add((op, t_var))
        nprops = nvars + 1

    def gate_pos(i, h):
        # g_i & h = op(x_i ^ h) ^ op(x_i)
        return add(("xor", add((op, add(("xor", x_ids[i], h)))), add((op, x_ids[i]))))

    def gate_neg(i, h):
        # (1 ^ g_i) & h = h ^ gate_pos(i, h)
        return add(("xor", h, gate_pos(i, h)))

    def gate_lit(v, is_pos, h):
        return gate_pos(v, h) if is_pos else gate_neg(v, h)

    h = h0
    for cl in clauses:
        t = h
        for v, is_pos in reversed(cl):
            t = gate_lit(v, not is_pos, t)
        h = add(("xor", h, t))
    return gates, h, nprops


def suite_3_csat_np_complete():
    print("=== [Suite 3] Theorem 2: NP-Completeness of CSAT(S5, M, 1, B) ===")
    sat_instances = [
        (3, [
            [(0, True), (1, True), (2, False)],
            [(0, False), (1, False), (2, True)],
            [(0, True), (1, False), (2, True)],
            [(0, False), (1, True), (2, True)],
        ], [1, 1, 1]),
        (3, [
            [(0, False), (1, False), (2, False)],
            [(0, True), (1, False), (2, True)],
            [(0, True), (1, True), (2, False)],
        ], [1, 1, 0]),
    ]
    for nv, cls, alpha in sat_instances:
        for cl in cls:
            assert any((alpha[v] == 1) == pos for v, pos in cl)
    unsat_instances = [
        # Full unsatisfiable 2-var 3-CNF (all 4 combinations of x0, x1):
        (2, [
            [(0, True), (1, True), (0, True)],
            [(0, False), (1, True), (0, False)],
            [(0, True), (1, False), (0, True)],
            [(0, False), (1, False), (0, False)],
        ]),
        # Asymmetric mixed 2-var UNSAT:
        (2, [
            [(0, True), (1, True), (1, True)],
            [(0, False), (1, True), (0, False)],
            [(1, False), (0, True), (1, False)],
            [(0, False), (1, False), (1, False)],
        ]),
    ]

    for op in ("D", "B"):
        for use_c1 in (False, True):
            # 1) Completeness on SAT instances with explicit 2-world S5_1 witnesses:
            for nv, cls, alpha in sat_instances:
                gates, out_id, np_cnt = compile_3sat_to_s5_circuit(nv, cls, op=op, use_const1=use_c1)
                assert len(gates) <= 25 * len(cls) + 5
                # 2-world S5 model: w0 has x_i=0, w1 has x_i=1-alpha_i; t=(1,1) if not use_const1:
                w0 = (1 << nv) if not use_c1 else 0
                w1 = (1 << nv) if not use_c1 else 0
                for i, a in enumerate(alpha):
                    if a == 0:
                        w1 |= 1 << i
                assert eval_circuit_on_world_vecs(gates, out_id, [w0, w1])[0] == 1

            # 2) Soundness on UNSAT instances: exhaustive check across ALL S5_1 models of size N=1,2,3!
            for nv, cls in unsat_instances:
                gates, out_id, np_cnt = compile_3sat_to_s5_circuit(nv, cls, op=op, use_const1=use_c1)
                # By Lemma 1, checking ALL pairs (u0, W) of F_2^np_cnt covers EVERY S5_1 model of ANY size!
                # Let's check ALL pairs (u0, W) across all subspaces of F_2^np_cnt (np_cnt <= 3 -> <= 16 subspaces x 8 u0 = 128 models)!
                seen_w = set()
                all_basis_triples = itertools.product(range(1 << np_cnt), repeat=np_cnt)
                for vecs in all_basis_triples:
                    w_b = gf2_rref_basis(vecs)
                    if w_b in seen_w:
                        continue
                    seen_w.add(w_b)
                    wp = ortho_complement(w_b, np_cnt)
                    for u0 in range(1 << np_cnt):
                        ws = [u0] + [u0 ^ d for d in wp]
                        assert eval_circuit_on_world_vecs(gates, out_id, ws)[0] == 0
                # Also check ALL concrete non-affine 3-world subsets directly for N=1,2,3:
                for n_w in (1, 2, 3):
                    for tup in itertools.product(range(1 << np_cnt), repeat=n_w):
                        assert eval_circuit_on_world_vecs(gates, out_id, list(tup))[0] == 0

    print("  Verified all 4 (op in {Dia,Box}) x (B in {L,L_0}) reductions: 2-world SAT witnesses + exhaustive ALL-S5 UNSAT")
    print("[Suite 3] Theorem 2 PASS")


# ============================================================================
# Suite 4: Formula-vs-Circuit Separation Consistency Checks
# ============================================================================

def suite_4_separation_checks():
    print("=== [Suite 4] Formula-vs-Circuit Separation & Edge-Case Checks ===")
    # 1) Variable-free formulas (nvars=0): 1^1 (UNSAT), D(1) (SAT), B(1^0) (SAT)
    assert solve_fsat_s5_k1_ptime(("xor", ("const", 1), ("const", 1)), 0)[0] is False
    assert solve_fsat_s5_k1_ptime(("D", ("const", 1)), 0)[0] is True
    assert solve_fsat_s5_k1_ptime(("B", ("xor", ("const", 1), ("const", 0))), 0)[0] is True

    # 2) Formula tree expansion of small 1-clause SAT circuit matches CSAT exactly:
    #    C = (y0 v y1 v y2) compiled to DAG circuit -> naive tree expansion gives FSAT=True
    gates, out_id, np_cnt = compile_3sat_to_s5_circuit(
        3, [[(0, True), (1, True), (2, False)]], op="D", use_const1=False
    )
    def expand_dag_to_tree(gid):
        node = gates[gid]
        if node[0] in ("const", "var"):
            return node
        if node[0] == "xor":
            return ("xor", expand_dag_to_tree(node[1]), expand_dag_to_tree(node[2]))
        return (node[0], expand_dag_to_tree(node[1]))

    tree_sat = expand_dag_to_tree(out_id)
    is_sat, ws, _ = solve_fsat_s5_k1_ptime(tree_sat, np_cnt)
    assert is_sat and eval_formula_on_world_vecs(tree_sat, ws)[0] == 1

    # 3) Minimal 2-clause UNSAT circuit on 1 variable: (y0) & (~y0)
    #    Proves Theorem 1's P-alg rejects even when expanded to a formula!
    gates_u, out_u, np_u = compile_3sat_to_s5_circuit(
        1, [[(0, True), (0, True), (0, True)], [(0, False), (0, False), (0, False)]], op="D", use_const1=True
    )
    def expand_u(gid):
        node = gates_u[gid]
        if node[0] in ("const", "var"):
            return node
        if node[0] == "xor":
            return ("xor", expand_u(node[1]), expand_u(node[2]))
        return (node[0], expand_u(node[1]))

    tree_unsat = expand_u(out_u)
    assert solve_fsat_s5_k1_ptime(tree_unsat, np_u)[0] is False
    print("  Verified variable-free edge cases, SAT expansion, & 1-var (y0)&(~y0) circuit->FSAT UNSAT check")
    print("[Suite 4] Formula-vs-circuit separation checks PASS")


if __name__ == "__main__":
    suite_0_ast_audit()
    suite_1_affine_hull_lemma()
    suite_2_fsat_ptime()
    suite_3_csat_np_complete()
    suite_4_separation_checks()
    print("ALL VERIFICATION SUITES PASS")
