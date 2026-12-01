#!/usr/bin/env python3
"""Independent verification script for targets/bauland-0805.0498-ltl-mc-affine/PROOF.md.
Pure exact integer arithmetic (zero floats, zero divisions, zero randomness).
"""
import ast
import os
import sys
from collections import deque
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))


def suite_0_audit():
    # Verify AST purity: no Float, no Div, no float(), no random module
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float constant found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (Div) found in verify.py")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("Forbidden call to float()")
        if isinstance(node, ast.Import):
            for al in node.names:
                if al.name == "random":
                    raise AssertionError("Forbidden import random")
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            raise AssertionError("Forbidden import from random")

    # Verify primary source location and key claims
    tex_path = os.path.join(REPO, "tools", ".arxiv_cache", "eprint", "0805.0498", "ltl_modelchecking.tex")
    if os.path.exists(tex_path):
        with open(tex_path, "r", encoding="utf-8", errors="replace") as fh:
            tex = fh.read()
        assert "tab:overview" in tex
        assert "lemma:const" in tex
        assert "sec:concl" in tex
        assert "binary \\XOR-operator" in tex
        print("Suite 0 PASS: AST pure (0 floats, 0 divs, 0 random) and primary source 0805.0498 verified.")
    else:
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        print("Suite 0 PASS: AST pure (0 floats, 0 divs, 0 random).")


def suite_1_lemma1_short_xor():
    # Test Lemma 1 across representative finite affine bases generating L0 or L
    # Each base operator is represented as (name, arity, c0, active_indices)
    # meaning f(x_0,...,x_{r-1}) = c0 ^ xor_{j in active} x_j.
    def eval_op(op_spec, args):
        _, _, c0, active = op_spec
        val = c0
        for idx in active:
            val ^= args[idx]
        return val

    def build_and_check_base(base_name, zero_builder, g_spec):
        # zero_builder(u_ast) returns an AST computing 0 identically in {B}
        # g_spec = (op_name, arity, c0, active) with len(active) >= 2
        op_name, arity, c0, active = g_spec
        assert len(active) >= 2
        j1, j2 = active[0], active[1]

        def count_vars(node, counts):
            if node[0] == "var":
                counts[node[1]] = counts.get(node[1], 0) + 1
            elif node[0] == "op":
                for ch in node[2]:
                    count_vars(ch, counts)

        def eval_ast(node, env):
            if node[0] == "var":
                return env[node[1]]
            spec, children = node[1], node[2]
            return eval_op(spec, [eval_ast(ch, env) for ch in children])

        u_ast = ("var", "u")
        zero_ast = zero_builder(u_ast)
        for u_val in (0, 1):
            assert eval_ast(zero_ast, {"u": u_val}) == 0, f"{base_name}: zero_ast failed at u={u_val}"

        def make_h2(x_ast, y_ast):
            args = []
            for idx in range(arity):
                if idx == j1:
                    args.append(x_ast)
                elif idx == j2:
                    args.append(y_ast)
                else:
                    args.append(zero_ast)
            return ("op", g_spec, tuple(args))

        def make_h1(z_ast):
            args = []
            for idx in range(arity):
                if idx == j1:
                    args.append(z_ast)
                else:
                    args.append(zero_ast)
            return ("op", g_spec, tuple(args))

        x_ast = ("var", "x")
        y_ast = ("var", "y")
        h2 = make_h2(x_ast, y_ast)
        xor_ast = h2 if c0 == 0 else make_h1(h2)

        counts = {}
        count_vars(xor_ast, counts)
        assert counts.get("x", 0) == 1, f"{base_name}: x count={counts.get('x', 0)}"
        assert counts.get("y", 0) == 1, f"{base_name}: y count={counts.get('y', 0)}"

        for xv, yv, uv in product((0, 1), repeat=3):
            got = eval_ast(xor_ast, {"x": xv, "y": yv, "u": uv})
            assert got == (xv ^ yv), f"{base_name}: mismatch at ({xv},{yv},{uv})"

    # Base 1: {x0 ^ x1} (L0)
    op_xor2 = ("xor2", 2, 0, (0, 1))
    build_and_check_base("B={xor2}", lambda u: ("op", op_xor2, (u, u)), op_xor2)

    # Base 2: {x0 ^ x1 ^ x2 ^ x3} (L0)
    op_xor4 = ("xor4", 4, 0, (0, 1, 2, 3))
    build_and_check_base("B={xor4}", lambda u: ("op", op_xor4, (u, u, u, u)), op_xor4)

    # Base 3: {x0 ^ x1 ^ x2, x0 ^ x1} (L0, odd + even)
    op_xor3 = ("xor3", 3, 0, (0, 1, 2))
    build_and_check_base("B={xor3, xor2}", lambda u: ("op", op_xor2, (u, u)), op_xor3)

    # Base 4: {1 ^ x0 ^ x1, 0} (L with c0=1)
    op_nxor2 = ("nxor2", 2, 1, (0, 1))
    op_c0 = ("c0", 1, 0, ())
    build_and_check_base("B={nxor2, 0}", lambda u: ("op", op_c0, (u,)), op_nxor2)

    # Base 5: {1 ^ x0 ^ x1 ^ x2, 1 ^ x0 ^ x1} (L without explicit 0)
    op_nxor3 = ("nxor3", 3, 1, (0, 1, 2))
    one_from_nxor2 = lambda u: ("op", op_nxor2, (u, u))
    zero_from_nxor32 = lambda u: ("op", op_nxor3, (one_from_nxor2(u), one_from_nxor2(u), one_from_nxor2(u)))
    build_and_check_base("B={nxor3, nxor2}", zero_from_nxor32, op_nxor3)

    # Bases in L1, L2, L3 routed through B' = B U {0, 1} (Lemma lemma:const)
    # Base 6 (L1): B = {nxor2} -> B' = {nxor2, 0, 1}
    build_and_check_base("L1: B'={nxor2, 0, 1}", lambda u: ("op", op_c0, (u,)), op_nxor2)
    # Base 7 (L2): B = {xor3} -> B' = {xor3, 0, 1}
    build_and_check_base("L2: B'={xor3, 0, 1}", lambda u: ("op", op_c0, (u,)), op_xor3)
    # Base 8 (L3): B = {nxor3} -> B' = {nxor3, 0, 1}
    build_and_check_base("L3: B'={nxor3, 0, 1}", lambda u: ("op", op_c0, (u,)), op_nxor3)

    print("Suite 1 PASS: Lemma 1 single-occurrence xor_B' verified on 8 representative L2..L bases.")


def build_kripke_and_formula(n_vars, clauses):
    m = len(clauses)
    edges = {}
    labels = {}

    def add_node(name, labs=()):
        edges[name] = []
        labels[name] = set(labs)

    for j in range(m):
        add_node(f"s_{j}")
        for r in range(3):
            add_node(f"b_{j}_{r}", (f"sel_{j}_{r}",))
    for i in range(n_vars):
        add_node(f"u_{i}")
        add_node(f"v_{i+1}_T", (f"xp_{i+1}",))
        add_node(f"v_{i+1}_F", (f"xm_{i+1}",))
    add_node("w_loop")

    for j in range(m):
        nxt = f"s_{j+1}" if j + 1 < m else "u_0"
        for r in range(3):
            edges[f"s_{j}"].append(f"b_{j}_{r}")
            edges[f"b_{j}_{r}"].append(nxt)
    for i in range(n_vars):
        nxt = f"u_{i+1}" if i + 1 < n_vars else "w_loop"
        edges[f"u_{i}"].append(f"v_{i+1}_T")
        edges[f"u_{i}"].append(f"v_{i+1}_F")
        edges[f"v_{i+1}_T"].append(nxt)
        edges[f"v_{i+1}_F"].append(nxt)
    edges["w_loop"].append("w_loop")

    def E(X, Y):
        return ("xor", ("F", X), ("xor", ("F", Y), ("F", ("xor", X, Y))))

    psis = []
    for j, cl in enumerate(clauses):
        terms = []
        for r, lit in enumerate(cl):
            sel = ("var", f"sel_{j}_{r}")
            lvar = ("var", f"xp_{lit}" if lit > 0 else f"xm_{-lit}")
            terms.append(E(sel, lvar))
        psis.append(("xor", terms[0], ("xor", terms[1], terms[2])))

    def build_tree(arr):
        if len(arr) == 1:
            return arr[0]
        mid = len(arr) >> 1
        return E(build_tree(arr[:mid]), build_tree(arr[mid:]))

    return edges, labels, "s_0", build_tree(psis), psis


def to_g_dual(node):
    op = node[0]
    if op == "var":
        return node
    if op == "1":
        return node
    if op == "xor":
        return ("xor", to_g_dual(node[1]), to_g_dual(node[2]))
    if op == "F":
        return ("xor", ("1",), ("G", ("xor", ("1",), to_g_dual(node[1]))))
    raise ValueError(op)


def to_xor4_base(node):
    # Expands every xor(A, B) into xor4(A, B, Z, Z) where Z = xor4(u, u, u, u) == 0
    Z = ("xor4", ("var", "_u"), ("var", "_u"), ("var", "_u"), ("var", "_u"))
    op = node[0]
    if op == "var":
        return node
    if op == "F":
        return ("F", to_xor4_base(node[1]))
    if op == "xor":
        return ("xor4", to_xor4_base(node[1]), to_xor4_base(node[2]), Z, Z)
    raise ValueError(op)


def eval_ltl_lasso(ast, path_states, loop_start, labels):
    # path_states: list of state names length L, loop from loop_start..L-1
    L = len(path_states)
    memo = {}

    def ev(node):
        if node in memo:
            return memo[node]
        op = node[0]
        if op == "1":
            res = [1] * L
        elif op == "0":
            res = [0] * L
        elif op == "var":
            v = node[1]
            res = [1 if v in labels[st] else 0 for st in path_states]
        elif op == "xor":
            a = ev(node[1])
            b = ev(node[2])
            res = [x ^ y for x, y in zip(a, b)]
        elif op == "xor4":
            vals = [ev(ch) for ch in node[1:]]
            res = [vals[0][t] ^ vals[1][t] ^ vals[2][t] ^ vals[3][t] for t in range(L)]
        elif op == "F":
            a = ev(node[1])
            seen = 1 if any(a[t] for t in range(loop_start, L)) else 0
            res = [0] * L
            for t in range(L - 1, -1, -1):
                if a[t]:
                    seen = 1
                res[t] = seen
        elif op == "G":
            a = ev(node[1])
            cur = 1 if all(a[t] for t in range(loop_start, L)) else 0
            res = [0] * L
            for t in range(L - 1, -1, -1):
                if not a[t]:
                    cur = 0
                res[t] = cur
        else:
            raise ValueError(op)
        memo[node] = res
        return res

    return ev(ast)


def solve_3sat_exact(n_vars, clauses):
    for bits in product((0, 1), repeat=n_vars):
        ok = True
        for cl in clauses:
            c_ok = False
            for lit in cl:
                val = bits[abs(lit) - 1]
                if lit < 0:
                    val ^= 1
                if val:
                    c_ok = True
                    break
            if not c_ok:
                ok = False
                break
        if ok:
            return True
    return False


def suite_2_reduction_and_duality():
    # Deterministic battery of SAT and UNSAT 3CNF instances
    cases = [
        ("SAT m=1", 3, [(1, -2, 3)]),
        ("SAT m=2", 2, [(1, 2, 2), (-1, -2, -2)]),
        ("UNSAT m=2 contra", 1, [(1, 1, 1), (-1, -1, -1)]),
        ("UNSAT m=4 all2", 2, [(1, 2, 2), (-1, 2, 2), (1, -2, -2), (-1, -2, -2)]),
        ("SAT m=5 nonpow2", 3, [(1, 2, 3), (-1, 2, -3), (1, -2, 3), (-1, -2, -3), (1, 1, 2)]),
        ("UNSAT m=5 nonpow2", 2, [(1, 2, 2), (-1, 2, 2), (1, -2, -2), (-1, -2, -2), (1, 1, 1)]),
        ("UNSAT m=5 3var", 3, [(1, 2, 3), (-1, -2, -3), (1, 1, 1), (-1, -1, -1), (2, -3, 1)]),
    ]

    # Add 16 deterministic LCG 3CNFs (n=2..3, m=2..4)
    seed = 135792468
    for idx in range(16):
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        nv = 2 if (seed & 1) == 0 else 3
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        mc = 2 + (seed % 3)
        cls = []
        for _ in range(mc):
            lits = []
            for _ in range(3):
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                v = 1 + (seed % nv)
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                sgn = 1 if (seed & 1) else -1
                lits.append(v * sgn)
            cls.append(tuple(lits))
        cases.append((f"LCG_{idx}", nv, cls))

    sat_seen = 0
    unsat_seen = 0
    for name, nv, cls in cases:
        m = len(cls)
        edges, labels, start, phi, psis = build_kripke_and_formula(nv, cls)
        # Check exact state/edge counts and totality
        assert len(edges) == 4 * m + 3 * nv + 1, f"{name}: bad state count"
        edge_cnt = sum(len(v) for v in edges.values())
        assert edge_cnt == 6 * m + 4 * nv + 1, f"{name}: bad edge count"
        for u, outs in edges.items():
            assert len(outs) >= 1, f"{name}: non-total state {u}"

        # Enumerate ALL paths starting at s_0 (total = 3^m * 2^n)
        paths = []
        def dfs(u, cur):
            if u == "w_loop":
                paths.append(list(cur))
                return
            for nxt in edges[u]:
                cur.append(nxt)
                dfs(nxt, cur)
                cur.pop()
        dfs(start, [start])
        assert len(paths) == (3 ** m) * (2 ** nv)

        phi_g = to_g_dual(phi)
        phi_xor4 = to_xor4_base(phi)

        # Verify Claim 2 + exact equivalence on smaller cases (m <= 5) and acceptance on all
        mc_f = False
        mc_g = False
        mc_b4 = False
        for p in paths:
            loop_idx = len(p) - 1
            res_f = eval_ltl_lasso(phi, p, loop_idx, labels)
            if res_f[0] == 1:
                mc_f = True
            # Check Claim 2 & duality on first 8 cases
            if not name.startswith("LCG_"):
                res_g = eval_ltl_lasso(phi_g, p, loop_idx, labels)
                assert res_g[0] == res_f[0]
                if res_g[0] == 1:
                    mc_g = True
                res_b4 = eval_ltl_lasso(phi_xor4, p, loop_idx, labels)
                assert res_b4[0] == res_f[0]
                if res_b4[0] == 1:
                    mc_b4 = True
                # Verify Claim 2 on every Psi_j
                # Determine assignment alpha and r_j from p
                alpha = {}
                for i in range(1, nv + 1):
                    alpha[i] = 1 if f"v_{i}_T" in p else 0
                for j, cl in enumerate(cls):
                    chosen_r = None
                    for r in range(3):
                        if f"b_{j}_{r}" in p:
                            chosen_r = r
                    lit = cl[chosen_r]
                    b_j = alpha[abs(lit)] if lit > 0 else (1 ^ alpha[abs(lit)])
                    psi_vals = eval_ltl_lasso(psis[j], p, loop_idx, labels)
                    for t in range(len(p)):
                        expected_t = 1 if (b_j == 1 and t <= 2 * j + 1) else 0
                        # Note 0-indexed j: clause j+1 has cutoff 2*(j+1)-1 = 2*j+1
                        assert psi_vals[t] == expected_t, f"{name}: Claim 2 mismatch at j={j}, t={t}"
            else:
                res_g = eval_ltl_lasso(phi_g, p, loop_idx, labels)
                if res_g[0] == 1:
                    mc_g = True
                res_b4 = eval_ltl_lasso(phi_xor4, p, loop_idx, labels)
                if res_b4[0] == 1:
                    mc_b4 = True

        exp_sat = solve_3sat_exact(nv, cls)
        if exp_sat:
            sat_seen += 1
        else:
            unsat_seen += 1
        assert mc_f == exp_sat, f"{name}: MC(F)={mc_f} != 3SAT={exp_sat}"
        assert mc_g == exp_sat, f"{name}: MC(G)={mc_g} != 3SAT={exp_sat}"
        assert mc_b4 == exp_sat, f"{name}: MC(xor4)={mc_b4} != 3SAT={exp_sat}"

    assert sat_seen > 0 and unsat_seen > 0
    print(f"Suite 2 PASS: All {len(cases)} 3SAT/MC cases ({sat_seen} SAT, {unsat_seen} UNSAT) + Claim 2 + G-dual + xor4 verified.")


def compress_lasso(edges, labels, path, loop_start, phi):
    """Exact constructive implementation of Lemma 2's small-lasso compression."""
    W_cnt = len(edges)
    # Collect temporal subformulas theta_1, ..., theta_k in bottom-up postorder
    thetas = []
    seen_th = set()
    def collect(node):
        op = node[0]
        if op in ("var", "1", "0"):
            return
        if op in ("xor", "xor4"):
            for ch in node[1:]:
                collect(ch)
            return
        if op in ("F", "G"):
            collect(node[1])
            if node not in seen_th:
                seen_th.add(node)
                thetas.append(node)
            return
        raise ValueError(op)
    collect(phi)
    k = len(thetas)

    # Evaluate temporal subformulas on original lasso
    L = len(path)
    vals_by_theta = [eval_ltl_lasso(th, path, loop_start, labels) for th in thetas]

    def vec_at(t):
        return tuple(vals_by_theta[i][t] for i in range(k))

    # Build change points in 0..L-1 (and note loop positions >= loop_start already have constant v_inf?
    # Wait: along the infinite unrolling of the loop, a temporal F/G value at t in [loop_start, L-1] IS constant
    # and equals v_inf because the loop repeats forever! Let's verify that.)
    v_inf = vec_at(loop_start)
    for t in range(loop_start, L):
        assert vec_at(t) == v_inf, "Loop must already have constant temporal subformula values"

    # Find block start indices 0 = t_0 < t_1 < ... < t_r <= loop_start
    block_starts = [0]
    for t in range(1, loop_start + 1):
        if vec_at(t) != vec_at(t - 1):
            block_starts.append(t)

    # Unroll until T = loop_start (since from loop_start onward every state is already in W_inf!)
    W_inf = set(path[loop_start:])
    # Induce strongly connected subgraph on W_inf using edges occurring in the loop!
    inf_edges = {w: set() for w in W_inf}
    for t in range(loop_start, L):
        u = path[t]
        nxt = path[t + 1] if t + 1 < L else path[loop_start]
        inf_edges[u].add(nxt)

    def shortest_cycle_or_path(adj, src, dst, non_empty=False):
        q = deque([(src, [src])])
        vis = set() if non_empty else {src}
        while q:
            u, pcur = q.popleft()
            for nxt in sorted(adj[u]):
                if nxt == dst:
                    return pcur + [nxt]
                if nxt not in vis:
                    vis.add(nxt)
                    q.append((nxt, pcur + [nxt]))
        raise AssertionError(f"Unreachable {src} -> {dst}")

    # Evaluate inner psi_i at (w, v_vec)
    def eval_inner(node, st, v_vec):
        theta_idx = {th: idx for idx, th in enumerate(thetas)}
        def ev(nd):
            if nd in theta_idx:
                return v_vec[theta_idx[nd]]
            op = nd[0]
            if op == "var":
                return 1 if nd[1] in labels[st] else 0
            if op == "1":
                return 1
            if op == "0":
                return 0
            if op == "xor":
                return ev(nd[1]) ^ ev(nd[2])
            if op == "xor4":
                r = 0
                for ch in nd[1:]:
                    r ^= ev(ch)
                return r
            raise ValueError(op)
        return ev(node)

    # Active tail witnesses in W_inf: (witness_state, first_index_in_loop)
    witnesses = []
    wit_first_idx = None
    for i, th in enumerate(thetas):
        if th[0] == "F" and v_inf[i] == 1:
            cand = [(idx, w) for idx, w in enumerate(path[loop_start:], start=loop_start) if eval_inner(th[1], w, v_inf) == 1]
            assert cand
            if wit_first_idx is None:
                wit_first_idx = cand[0][0]
            witnesses.append(cand[0][1])
        elif th[0] == "G" and v_inf[i] == 0:
            cand = [(idx, w) for idx, w in enumerate(path[loop_start:], start=loop_start) if eval_inner(th[1], w, v_inf) == 0]
            assert cand
            if wit_first_idx is None:
                wit_first_idx = cand[0][0]
            witnesses.append(cand[0][1])

    # Build tail loop L' inside W_inf starting at q* = w_1 (if witnesses exist) or path[loop_start]
    T_idx = wit_first_idx if wit_first_idx is not None else loop_start
    q_star = path[T_idx]
    loop_seq = [q_star]
    cur = q_star
    for w_wit in witnesses:
        if w_wit == cur:
            continue
        seg = shortest_cycle_or_path(inf_edges, cur, w_wit, non_empty=False)
        loop_seq.extend(seg[1:])
        cur = w_wit
    # Close loop back to q_star (must have >= 1 edge!)
    close_seg = shortest_cycle_or_path(inf_edges, cur, q_star, non_empty=(len(loop_seq) == 1))
    loop_seq.extend(close_seg[1:-1]) # exclude trailing q_star since it loops to loop_seq[0]

    # Shortcut cycles inside a slice path[a..b] inclusive
    def shortcut_slice(seq):
        res = []
        pos_in_res = {}
        for st in seq:
            if st in pos_in_res:
                keep_len = pos_in_res[st]
                # Remove evicted keys
                for removed in res[keep_len + 1:]:
                    del pos_in_res[removed]
                res = res[:keep_len + 1]
            else:
                pos_in_res[st] = len(res)
                res.append(st)
        return res

    # Build compressed prefix
    prefix = []
    r = len(block_starts) - 1
    for s in range(r):
        a = block_starts[s]
        b = block_starts[s + 1] - 1
        sc = shortcut_slice(path[a:b + 1])
        assert sc[0] == path[a] and sc[-1] == path[b]
        prefix.extend(sc)
    # Last prefix segment from block_starts[r] to T_idx - 1 (omitting trailing q* = path[T_idx])
    if block_starts[r] < T_idx:
        sc_last = shortcut_slice(path[block_starts[r]:T_idx])
        prefix.extend(sc_last)

    P_new = len(prefix)
    C_new = len(loop_seq)
    compressed_path = prefix + loop_seq

    assert P_new <= (k + 1) * W_cnt, f"P_new={P_new} > {(k+1)*W_cnt}"
    assert 1 <= C_new <= max(1, k) * W_cnt, f"C_new={C_new} > {max(1, k) * W_cnt}"
    # Validate all transitions in compressed_path
    for t in range(len(compressed_path) - 1):
        assert compressed_path[t + 1] in edges[compressed_path[t]]
    assert compressed_path[P_new] in edges[compressed_path[-1]]

    orig_val = eval_ltl_lasso(phi, path, loop_start, labels)[0]
    comp_val = eval_ltl_lasso(phi, compressed_path, P_new, labels)[0]
    assert orig_val == comp_val, f"Compression mismatch: orig={orig_val}, comp={comp_val}"
    return P_new, C_new


def suite_3_compressed_lasso_lemma2():
    # Deterministically test 40 random Kripke graphs (|W|=4..6), long detour lassos, and nested F/G formulas
    seed = 987654321
    def nxt_rng():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        return seed

    checked = 0
    for trial in range(40):
        W_cnt = 4 + (nxt_rng() % 3) # 4..6
        states = [f"w{i}" for i in range(W_cnt)]
        edges = {w: [] for w in states}
        for w in states:
            deg = 2 + (nxt_rng() % 2)
            outs = set()
            for _ in range(deg):
                outs.add(states[nxt_rng() % W_cnt])
            edges[w] = sorted(outs)
        labels = {}
        for w in states:
            labs = set()
            for v in ("p", "q", "r"):
                if nxt_rng() & 1:
                    labs.add(v)
            labels[w] = labs

        # Construct a long random lasso path (prefix 6..12, loop 4..8, guaranteed > (k+1)*W sometimes!)
        P_raw = 8 + (nxt_rng() % 5)
        C_raw = 4 + (nxt_rng() % 5)
        path = ["w0"]
        cur = "w0"
        for _ in range(P_raw - 1):
            outs = edges[cur]
            cur = outs[nxt_rng() % len(outs)]
            path.append(cur)
        loop_start = len(path) - 1
        # Make a cycle back to cur (= path[loop_start]) of length >= C_raw
        loop_cur = cur
        loop_nodes = [loop_cur]
        for _ in range(C_raw - 1):
            outs = edges[loop_cur]
            loop_cur = outs[nxt_rng() % len(outs)]
            loop_nodes.append(loop_cur)
        # Reach back to cur via BFS
        q = deque([(loop_cur, [loop_cur])])
        vis = {loop_cur}
        found_back = None
        while q:
            u, pcur = q.popleft()
            for nx in edges[u]:
                if nx == cur:
                    found_back = pcur
                    break
                if nx not in vis:
                    vis.add(nx)
                    q.append((nx, pcur + [nx]))
            if found_back is not None:
                break
        if found_back is None:
            # Ensure loop_cur -> cur exists so graph always yields a valid lasso
            edges[loop_cur] = sorted(set(edges[loop_cur]) | {cur})
            full_lasso = path + loop_nodes[1:]
        else:
            full_lasso = path + loop_nodes[1:] + found_back[1:]

        # Build a nested {F, G, XOR, 1} formula with k <= 4 temporal subformulas
        p, qv, r = ("var", "p"), ("var", "q"), ("var", "r")
        f1 = ("F", ("xor", p, ("G", qv)))
        f2 = ("G", ("xor", ("1",), ("F", ("xor", r, p))))
        phi = ("xor", f1, ("xor", f2, ("F", ("xor", f1, qv))))
        compress_lasso(edges, labels, full_lasso, loop_start, phi)
        checked += 1

    # Explicit P_4 witness-shift regression test (k=1, |W|=4, q*=0, w_1=3)
    p4_edges = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
    p4_labels = {0: set(), 1: set(), 2: set(), 3: {"c"}}
    p4_P, p4_C = compress_lasso(p4_edges, p4_labels, [0, 1, 2, 3, 2, 1], 0, ("F", ("var", "c")))
    assert p4_P <= 8 and 1 <= p4_C <= 4
    checked += 1

    # Explicit k=0 directed-cycle regression tests (K=C_2 and K=C_4, no self-loops)
    c2_edges = {"w0": ["w1"], "w1": ["w0"]}
    c2_labels = {"w0": {"x"}, "w1": set()}
    c2_P, c2_C = compress_lasso(c2_edges, c2_labels, ["w0", "w1"], 0, ("var", "x"))
    assert c2_P <= 2 and c2_C == 2 and c2_P + c2_C <= 4
    checked += 1

    c4_edges = {0: [1], 1: [2], 2: [3], 3: [0]}
    c4_labels = {0: {"x"}, 1: set(), 2: set(), 3: set()}
    c4_P, c4_C = compress_lasso(c4_edges, c4_labels, [0, 1, 2, 3], 0, ("var", "x"))
    assert c4_P <= 4 and c4_C == 4 and c4_P + c4_C <= 8
    checked += 1

    print(f"Suite 3 PASS: Lemma 2 compressed-lasso property verified across all {checked} cyclic Kripke structures & nested F/G/XOR formulas.")


if __name__ == "__main__":
    suite_0_audit()
    suite_1_lemma1_short_xor()
    suite_2_reduction_and_duality()
    suite_3_compressed_lasso_lemma2()
    print("PASS")
