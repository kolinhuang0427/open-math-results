"""
Pure-integer verification script for the non-elementary tower lower bound on
the uniform closure ordinal of Datalog over linear orders:
    ucl(Pi_m, LO) >= 1 + sum_{k=0}^{m} (1 + tow(k)) > tow(m)
refuting the singly-exponential conjecture of Grohe & Schwandtner (LMCS 2009,
Section 7 p. 18 and Section 9 p. 20).

Strict arithmetic discipline:
  - Imports ONLY `ast` and `sys`.
  - Uses ONLY exact integer +, -, * (and unary/boolean ops); zero floats,
    complex numbers, division, modulo, exponentiation, bitwise, or shift ops.
"""
import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = set()
    bad = []
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
                if alias.name not in ("ast", "sys"):
                    bad.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            bad.append("from:" + str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad.append("float_const:" + repr(node.value))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                bad.append("binop:" + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_bin):
                bad.append("augop:" + type(node.op).__name__)
    assert imports == {"ast", "sys"}, "Unexpected imports: " + repr(imports)
    assert not bad, "AST audit failed: " + repr(bad)
    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + repr(sorted(imports))
        + " bad=[]"
    )


def pow2_exact(exp):
    """Exact 2^exp using only integer addition."""
    val = 1
    for _ in range(exp):
        val = val + val
    return val


def tow_list(m):
    """Return [tow(0), tow(1), ..., tow(m)] with tow(0)=1, tow(k+1)=2^tow(k)."""
    seq = [1]
    for _ in range(m):
        seq.append(pow2_exact(seq[-1]))
    return seq


# =============================================================================
# 1. Syntactic AST + Connected-Component Audit of Pi_m (m = 1..5)
# =============================================================================
def build_pi_m_syntax(m):
    """
    Build the exact syntactic Datalog program Pi_m over {<}.
    Returns list of rules: (head_pred, head_vars, body_idbs, body_lt_edges).
      body_idbs: list of (pred, vars_tuple)
      body_lt_edges: list of (u, v) representing u < v.
    """
    rules = []

    # Level 0: P_0(u1, u2, v1, v2)
    rules.append((
        "P_0",
        ("u1", "u2", "v1", "v2"),
        [],
        [("u1", "u2"), ("v1", "w"), ("w", "v2")],
    ))
    rules.append((
        "P_0",
        ("u1", "u2", "v1", "v2"),
        [],
        [("u1", "w"), ("w", "u2"), ("v1", "v2")],
    ))

    def guard_vars(level):
        gv = []
        for j in range(1, level + 1):
            s = str(j)
            gv.extend(["a1_" + s, "a2_" + s, "b1_" + s, "b2_" + s])
        return tuple(gv)

    # Levels k = 1..m: P_k(G_{k-1}, a1, a2, b1, b2, u1, u2, v1, v2)
    for k in range(1, m + 1):
        pk = "P_" + str(k)
        pprev = "P_" + str(k - 1)
        g = guard_vars(k - 1)
        # Base rule 1: (u, v) = (1, 2)
        rules.append((
            pk,
            g + ("a1", "a2", "b1", "b2", "u1", "u2", "v1", "v2"),
            [
                (pprev, g + ("w1", "w2", "b1", "w")),
                (pprev, g + ("w3", "w4", "w", "b2")),
            ],
            [("a1", "a2"), ("u1", "u2"), ("v1", "w5"), ("w5", "v2")],
        ))
        # Base rule 2: (u, v) = (2, 1)
        rules.append((
            pk,
            g + ("a1", "a2", "b1", "b2", "u1", "u2", "v1", "v2"),
            [
                (pprev, g + ("w1", "w2", "b1", "w")),
                (pprev, g + ("w3", "w4", "w", "b2")),
            ],
            [("a1", "a2"), ("u1", "w5"), ("w5", "u2"), ("v1", "v2")],
        ))
        # Recursive rule
        rules.append((
            pk,
            g + ("a1", "a2", "b1", "b2", "u1", "u3", "v1", "v3"),
            [
                (pk, g + ("a1", "a2", "a1", "z", "u1", "u2", "v1", "v2")),
                (pk, g + ("a1", "a2", "a1", "z", "u2", "u3", "v2", "v3")),
                (pprev, g + ("z", "a2", "b1", "b2")),
            ],
            [],
        ))

    # Final level (m + 1 without u, v): Final(G_m, a1, a2, b1, b2)
    gm = guard_vars(m)
    pm = "P_" + str(m)
    rules.append((
        "Final",
        gm + ("a1", "a2", "b1", "b2"),
        [
            (pm, gm + ("w1", "w2", "b1", "w")),
            (pm, gm + ("w3", "w4", "w", "b2")),
        ],
        [("a1", "a2")],
    ))
    rules.append((
        "Final",
        gm + ("a1", "a2", "b1", "b2"),
        [
            ("Final", gm + ("a1", "a2", "a1", "z")),
            (pm, gm + ("z", "a2", "b1", "b2")),
        ],
        [],
    ))
    return rules


def check_syntax_and_pair_independence():
    """
    Verify syntactic parameters AND prove inductively for every rule of Pi_m
    that replacing each body IDB atom by pair-edges (v_{2i} -> v_{2i+1}) leaves
    every head pair (h_{2i}, h_{2i+1}) in its OWN distinct connected component
    with a directed path h_{2i} -> ... -> h_{2i+1} and ZERO directed cycles!
    """
    summary = []
    for m in range(1, 6):
        rules = build_pi_m_syntax(m)
        idbs = sorted({r[0] for r in rules})
        assert len(idbs) == m + 2
        assert len(rules) == 3 * m + 4
        max_arity = max(len(r[1]) for r in rules)
        assert max_arity == 4 * m + 4
        max_body_idbs = max(len(r[2]) for r in rules)
        assert max_body_idbs == 3
        max_rule_vars = 0
        total_var_occs = 0
        for head_p, hvars, bidbs, lts in rules:
            all_v = set(hvars)
            total_var_occs = total_var_occs + len(hvars)
            # Build directed + undirected graph assuming each body IDB induces
            # edges v_{2i} -> v_{2i+1} on its disjoint pairs
            adj_dir = {}
            adj_und = {}

            def add_edge(u, v):
                adj_dir.setdefault(u, set()).add(v)
                adj_und.setdefault(u, set()).add(v)
                adj_und.setdefault(v, set()).add(u)
                all_v.add(u)
                all_v.add(v)

            for u, v in lts:
                add_edge(u, v)
                total_var_occs = total_var_occs + 2
            for _, bvars in bidbs:
                total_var_occs = total_var_occs + len(bvars)
                idx = 0
                while idx < len(bvars):
                    add_edge(bvars[idx], bvars[idx + 1])
                    idx = idx + 2
            if len(all_v) > max_rule_vars:
                max_rule_vars = len(all_v)
            # Verify acyclicity via Kahn's algorithm
            indeg = {v: 0 for v in all_v}
            for u, nbrs in adj_dir.items():
                for v in nbrs:
                    indeg[v] = indeg[v] + 1
            q = [v for v in all_v if indeg[v] == 0]
            visited = 0
            while q:
                u = q.pop()
                visited = visited + 1
                for v in adj_dir.get(u, ()):
                    indeg[v] = indeg[v] - 1
                    if indeg[v] == 0:
                        q.append(v)
            assert visited == len(all_v), "Cycle found in rule of " + head_p
            # Verify head pairs lie in PAIRWISE DISJOINT undirected components
            # AND each pair has a directed path h_{2i} ->* h_{2i+1}
            comp_id = {}
            cid = 0
            for v in all_v:
                if v in comp_id:
                    continue
                stack = [v]
                comp_id[v] = cid
                while stack:
                    cur = stack.pop()
                    for nb in adj_und.get(cur, ()):
                        if nb not in comp_id:
                            comp_id[nb] = cid
                            stack.append(nb)
                cid = cid + 1
            seen_cids = set()
            idx = 0
            while idx < len(hvars):
                u = hvars[idx]
                v = hvars[idx + 1]
                assert comp_id[u] == comp_id[v], "Head pair disconnected: " + head_p
                assert comp_id[u] not in seen_cids, "Cross-pair leak in " + head_p
                seen_cids.add(comp_id[u])
                # Directed reachability u ->* v
                reach = {u}
                st = [u]
                while st:
                    cur = st.pop()
                    for nb in adj_dir.get(cur, ()):
                        if nb not in reach:
                            reach.add(nb)
                            st.append(nb)
                assert v in reach, "No directed path for head pair in " + head_p
                idx = idx + 2
        assert max_rule_vars == 4 * m + 10
        summary.append((m, len(rules), max_arity, max_rule_vars, total_var_occs))
    print("SYNTAX_AND_INDEPENDENCE_OK summary=" + repr(summary))


# =============================================================================
# 2. Exact Stepper Recurrence f_r(t) = 3B + ceil(t / r) & Doubling Invariant
# =============================================================================
def minimize_nd(pts):
    pts = sorted(set(pts))
    res = []
    for p in pts:
        dom = False
        for q in res:
            ok = True
            for qi, pi in zip(q, p):
                if qi > pi:
                    ok = False
                    break
            if ok:
                dom = True
                break
        if not dom:
            res.append(p)
    return res


def check_stepper_exact_formula():
    """
    Verify for B in {1, 2, 4, 8, 16, 32, 64} that the 1-rule Stepper
        P(x1,x2,y1,y2) :- P(x1,x2,x1,z), Front(z,x2,y1,y2)
    satisfies f_r(t) = 3B + ceil(t / r) at EVERY stage r = 1..B and EVERY t = 1..B,
    and reaches fixed point at EXACT stage B.
    """
    checked = []
    for B in (1, 2, 4, 8, 16, 32, 64):
        # f[t] = minimal a for b <= 2B - t (t = 0..B); INF = 10*B + 100
        INF = 10 * B + 100
        f = [INF for _ in range(B + 1)]
        f[0] = 1
        stage = 0
        while True:
            f_next = list(f)
            for t in range(1, B + 1):
                best = f[t]
                for s in range(0, B + 1):
                    if f[s] >= INF:
                        continue
                    v2 = 3 * B + t - s
                    cand = f[s] if f[s] >= v2 else v2
                    if cand < best:
                        best = cand
                f_next[t] = best
            if f_next == f:
                break
            stage = stage + 1
            f = f_next
            # Verify EXACT closed form f_r(t) = 3B + ceil(t / r) without division!
            for t in range(1, B + 1):
                q = f[t] - 3 * B
                assert q >= 1
                assert stage * q >= t and stage * (q - 1) < t
        assert stage == B
        assert f[0] == 1 and all(f[t] == 3 * B + 1 for t in range(1, B + 1))
        checked.append((B, stage))
    print("STEPPER_CLOSED_FORM_OK checked=" + repr(checked))


# =============================================================================
# 3. Literal Ground 8-Tuple Evaluation of Full Simultaneous Pi_1 on A_7
# =============================================================================
def check_literal_ground_pi1():
    """
    Evaluate ALL 7 rules of Pi_1 simultaneously on LITERAL ground tuples of
    A_7 = {0, 1, 2, 3, 4, 5, 6, 7} (8 elements), with ZERO abstractions.
    """
    N = 7
    A = list(range(N + 1))
    pairs = [(x, y) for x in A for y in A if x < y]
    lt2 = [(x, y) for x in A for y in A if y - x >= 2]

    P0 = set()
    P1 = set()
    Fin = set()
    witness = (0, 4, 0, 1, 0, 7, 0, 2)
    witness_first = None
    rnd = 0
    while True:
        rnd = rnd + 1
        P0_n = set(P0)
        for u1, u2 in pairs:
            for v1, v2 in lt2:
                P0_n.add((u1, u2, v1, v2))
        for u1, u2 in lt2:
            for v1, v2 in pairs:
                P0_n.add((u1, u2, v1, v2))

        P1_n = set(P1)
        if P0:
            p0_right = {(y1, y2) for (_, _, y1, y2) in P0}
            p0_by_l = {}
            for y1, y2 in p0_right:
                p0_by_l.setdefault(y1, []).append(y2)
            b_init = set()
            for b1, w in p0_right:
                for b2 in p0_by_l.get(w, ()):
                    b_init.add((b1, b2))
            uv_init = list(P0)
            for a1, a2 in pairs:
                for b1, b2 in b_init:
                    for u1, u2, v1, v2 in uv_init:
                        P1_n.add((a1, a2, b1, b2, u1, u2, v1, v2))
        if P1 and P0:
            p1_by_az = {}
            for a1, a2, c1, z, u1, u2, v1, v2 in P1:
                if c1 == a1:
                    p1_by_az.setdefault((a1, a2, z), []).append((u1, u2, v1, v2))
            p0_by_za2 = {}
            for z, a2, b1, b2 in P0:
                p0_by_za2.setdefault((z, a2), []).append((b1, b2))
            for key, uvs in p1_by_az.items():
                a1, a2, z = key
                bs = p0_by_za2.get((z, a2))
                if not bs:
                    continue
                by_start = {}
                for u1, u2, v1, v2 in uvs:
                    by_start.setdefault((u1, v1), []).append((u2, v2))
                uv_joined = set()
                for u1, u2, v1, v2 in uvs:
                    for u3, v3 in by_start.get((u2, v2), ()):
                        uv_joined.add((u1, u3, v1, v3))
                for b1, b2 in bs:
                    for u1, u3, v1, v3 in uv_joined:
                        P1_n.add((a1, a2, b1, b2, u1, u3, v1, v3))

        Fin_n = set(Fin)
        if P1:
            p1_right_by_ab = {}
            p1_by_ab_zc2 = {}
            for a1, a2, b1, b2, u1, u2, v1, v2 in P1:
                ab = (a1, a2, b1, b2)
                p1_right_by_ab.setdefault(ab, set()).add((v1, v2))
                p1_by_ab_zc2.setdefault((ab, u1, u2), []).append((v1, v2))
            for ab, vs in p1_right_by_ab.items():
                by_l = {}
                for d1, w in vs:
                    by_l.setdefault(d1, []).append(w)
                d_init = set()
                for d1, w in vs:
                    for d2 in by_l.get(w, ()):
                        d_init.add((d1, d2))
                if not d_init:
                    continue
                a1, a2, b1, b2 = ab
                for c1, c2 in pairs:
                    for d1, d2 in d_init:
                        Fin_n.add((a1, a2, b1, b2, c1, c2, d1, d2))
            for a1, a2, b1, b2, c1, c2, e1, z in Fin:
                if e1 != c1:
                    continue
                ds = p1_by_ab_zc2.get(((a1, a2, b1, b2), z, c2))
                if ds:
                    for d1, d2 in ds:
                        Fin_n.add((a1, a2, b1, b2, c1, c2, d1, d2))

        changed = (P0_n != P0) or (P1_n != P1) or (Fin_n != Fin)
        P0, P1, Fin = P0_n, P1_n, Fin_n
        if witness_first is None and witness in Fin:
            witness_first = rnd
        if not changed:
            closure = rnd - 1
            break

    assert witness_first == 6 and closure == 6
    print(
        "LITERAL_GROUND_PI1_OK N=7 witness_first=6 closure=6 |P0|="
        + str(len(P0))
        + " |P1|="
        + str(len(P1))
        + " |Fin|="
        + str(len(Fin))
    )


# =============================================================================
# 4. Full Simultaneous Multi-Dimensional Pareto Closure of Pi_1, Pi_2, Pi_3
# =============================================================================
def check_full_simultaneous_pareto():
    """
    Exact full simultaneous parallel-round Pareto evaluation of ALL rules of
    Pi_m over (Z, <) for m = 1, 2, 3 (with ZERO guard-slice restriction!).
    """
    results = []
    for m in (1, 2, 3):
        B = tow_list(m)
        Ps = [[] for _ in range(m + 1)]
        Fin = []
        witness_fin = []
        for k in range(m + 1):
            witness_fin.append(3 * B[k] + 1)
            witness_fin.append(B[k])
        witness_fin = tuple(witness_fin)

        T_exp = 1
        for k in range(m + 1):
            T_exp = T_exp + 1 + B[k]

        def covered(pts, target):
            for q in pts:
                ok = True
                for qi, ti in zip(q, target):
                    if qi > ti:
                        ok = False
                        break
                if ok:
                    return True
            return False

        first_seen = None
        rnd = 0
        while True:
            rnd = rnd + 1
            Ps_n = [list(x) for x in Ps]
            Ps_n[0] = minimize_nd(Ps_n[0] + [(1, 2), (2, 1)])
            for k in range(1, m + 1):
                prev = Ps[k - 1]
                cur = Ps[k]
                cand = list(cur)
                if prev:
                    proj_gv = minimize_nd([p[:-2] + (p[-1],) for p in prev])
                    b_inits = []
                    for p1 in proj_gv:
                        g1, v1 = p1[:-1], p1[-1]
                        for p2 in proj_gv:
                            g2, v2 = p2[:-1], p2[-1]
                            gm = tuple(x if x >= y else y for x, y in zip(g1, g2))
                            b_inits.append(gm + (v1 + v2,))
                    b_inits = minimize_nd(b_inits)
                    for gb in b_inits:
                        g, bval = gb[:-1], gb[-1]
                        cand.append(g + (1, bval, 1, 2))
                        cand.append(g + (1, bval, 2, 1))
                if cur and prev:
                    pairs_k = []
                    for p1 in cur:
                        g1, a1, b1, u1, v1 = p1[:-4], p1[-4], p1[-3], p1[-2], p1[-1]
                        for p2 in cur:
                            g2, a2, b2, u2, v2 = p2[:-4], p2[-4], p2[-3], p2[-2], p2[-1]
                            gm = tuple(x if x >= y else y for x, y in zip(g1, g2))
                            ma = a1 if a1 >= a2 else a2
                            mb = b1 if b1 >= b2 else b2
                            pairs_k.append(gm + (ma, mb, u1 + u2, v1 + v2))
                    pairs_k = minimize_nd(pairs_k)
                    for pk in pairs_k:
                        gk, ak, bk, uk, vk = pk[:-4], pk[-4], pk[-3], pk[-2], pk[-1]
                        for pp in prev:
                            gp, C, D = pp[:-2], pp[-2], pp[-1]
                            gm = tuple(x if x >= y else y for x, y in zip(gk, gp))
                            bc = bk + C
                            na = ak if ak >= bc else bc
                            cand.append(gm + (na, D, uk, vk))
                Ps_n[k] = minimize_nd(cand)

            cand_f = list(Fin)
            prev_m = Ps[m]
            if prev_m:
                proj_gv = minimize_nd([p[:-2] + (p[-1],) for p in prev_m])
                b_inits = []
                for p1 in proj_gv:
                    g1, v1 = p1[:-1], p1[-1]
                    for p2 in proj_gv:
                        g2, v2 = p2[:-1], p2[-1]
                        gm = tuple(x if x >= y else y for x, y in zip(g1, g2))
                        b_inits.append(gm + (v1 + v2,))
                b_inits = minimize_nd(b_inits)
                for gb in b_inits:
                    g, bval = gb[:-1], gb[-1]
                    cand_f.append(g + (1, bval))
            if Fin and prev_m:
                for pf in Fin:
                    gf, af, bf = pf[:-2], pf[-2], pf[-1]
                    for pp in prev_m:
                        gp, C, D = pp[:-2], pp[-2], pp[-1]
                        gm = tuple(x if x >= y else y for x, y in zip(gf, gp))
                        bc = bf + C
                        na = af if af >= bc else bc
                        cand_f.append(gm + (na, D))
            Fin_n = minimize_nd(cand_f)

            changed = (Ps_n != Ps) or (Fin_n != Fin)
            Ps, Fin = Ps_n, Fin_n
            if first_seen is None and covered(Fin, witness_fin):
                first_seen = rnd
            if not changed:
                closure = rnd - 1
                break
        assert first_seen == T_exp and closure == T_exp
        results.append((m, B[-1], first_seen, closure, len(Fin)))
    print("FULL_SIMULTANEOUS_PARETO_OK results=" + repr(results))


# =============================================================================
# 5. Bonus: Zero-Testable Resettable 2-Counter Machine Check (B = 1..5)
# =============================================================================
def check_2counter_bonus():
    checked = []
    for B in (1, 2, 3, 4, 5):
        front = [(B + t, 2 * B - t) for t in range(B + 1)]
        P = [(1, 2 * B, 1, 2 * B)]
        stage = 0
        while True:
            cand = list(P)
            for a1, b1, a2, b2 in P:
                for C, D in front:
                    v = b2 + C
                    cand.append((a1, b1, a2 if a2 >= v else v, D))
                m1 = a1 if a1 >= a2 else a2
                v2 = b2 + 2 * B + 1
                base_m = m1 if m1 >= v2 else v2
                for C, D in front:
                    v3 = b1 + C
                    cand.append((base_m if base_m >= v3 else v3, D, 1, 2 * B))
            P_n = minimize_nd(cand)
            if P_n == P:
                break
            stage = stage + 1
            P = P_n
        exp = (B + 1) * (B + 1) - 1
        assert stage == exp
        assert (3 * B + 1, B, 3 * B + 1, B) in P
        checked.append((B, stage))
    print("RESETTABLE_2COUNTER_OK checked=" + repr(checked))


def main():
    ast_self_audit()
    check_syntax_and_pair_independence()
    check_stepper_exact_formula()
    check_literal_ground_pi1()
    check_full_simultaneous_pareto()
    check_2counter_bonus()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
