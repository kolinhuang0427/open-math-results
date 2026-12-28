"""Exact pure-integer verifier for 2-CONSENSUS NP-completeness (Pena, JAIR 2011, p. 669).

Verifies:
1. AST self-audit (imports only ast and sys; zero floats/complex/div/mod/pow/shifts/bitwise).
2. Exact I(C0_no) <= I(G1) cap I(G2) and I(C0_yes) <= I(G1) cap I(G2) on all 4608 triples
   of a 9-node edge component, plus I(G1) cap I(G2) <= I(C1) cap I(C2) cap I(C3) on 1 edge.
3. Exact 3-step DAG + covered-arc-reversal proofs G1 -> C0(Y) and G2 -> C0(Y) on 1-edge,
   2-edge path/fork/collider (all 12 YES/NO combos), 3-cycle + chord (incl. anti-parallel
   2-cycle, 31 nodes), and 10 deterministic degree-<=3 digraphs.
4. Exhaustive Lemma 3 enumeration of all acyclic forced-adjacency closures on S_out(e)
   (ABVC, states 9,2,9,3) and S_in(e) (DEGFV, states 9,9,2,2,9), plus single-arc proper
   supergraphs of C1[S_out(e)] (min +14) and C1[S_in(e)] (min +16).
5. Exhaustive Lemma 4 vertex-charging inequality check across all (in_d, out_d) with
   in_d + out_d <= 3 and all tuples of Lemma 3 envelope points (0 failures).
6. Step 3 forced-adjacency checks on {B, C, F} (in G1) and {C, E, F} (in G2), plus
   Step 1 forced skeleton checks on all 7 arcs of C1 and {C, F}.
7. End-to-end 3-cycle reduction (k=1, params(C1)=624, d=656, causal-list check for
   I(C0) <= I(G1) cap I(G2)).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    allowed_un = (ast.Not, ast.USub)
    forbidden_calls = {
        "eval", "exec", "compile", "__import__", "float", "complex", "round", "divmod", "pow"
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex, bytes)):
                raise AssertionError("forbidden constant type: " + repr(type(node.value)))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError("forbidden binop: " + type(node.op).__name__)
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("forbidden augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_un):
                raise AssertionError("forbidden unop: " + type(node.op).__name__)
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    assert sorted(imports) == ["ast", "sys"], "unexpected imports: " + repr(sorted(imports))
    return node_count, sorted(imports), sorted(binops), sorted(augops), sorted(unops)


class LaggedFibRNG:
    def __init__(self, seed):
        self.mod = 2147483647
        buf = []
        x = seed
        for i in range(17):
            x = x + x + x + i + 19
            while x >= self.mod:
                x = x - self.mod
            buf.append(x)
        self.buf = buf
        self.idx = 0
        for _ in range(64):
            self.next_raw()

    def next_raw(self):
        a = self.buf[self.idx]
        j = self.idx + 12
        if j >= 17:
            j = j - 17
        b = self.buf[j]
        val = a + b
        if val >= self.mod:
            val = val - self.mod
        self.buf[self.idx] = val
        self.idx = self.idx + 1
        if self.idx >= 17:
            self.idx = 0
        return val

    def below(self, limit):
        val = self.next_raw()
        while val >= limit:
            step = limit
            while step + step <= val:
                step = step + step
            val = val - step
        return val


def ipow(base, exp):
    out = 1
    for _ in range(exp):
        out = out * base
    return out


def topo_order(nodes, arcs):
    """Return topological ordering list if DAG, else None."""
    indeg = {}
    ch = {}
    for v in nodes:
        indeg[v] = 0
        ch[v] = []
    for u, v in arcs:
        ch[u].append(v)
        indeg[v] = indeg[v] + 1
    queue = sorted([v for v in nodes if indeg[v] == 0])
    order = []
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        order.append(u)
        for w in ch[u]:
            indeg[w] = indeg[w] - 1
            if indeg[w] == 0:
                queue.append(w)
    if len(order) != len(nodes):
        return None
    return order


def is_dag(nodes, arcs):
    return topo_order(nodes, arcs) is not None


def params_of(arcs, states):
    pa = {}
    for v in states:
        pa[v] = []
    for u, v in arcs:
        pa[v].append(u)
    total = 0
    for v in states:
        p = states[v] - 1
        for u in pa[v]:
            p = p * states[u]
        total = total + p
    return total


def bayes_ball(nodes, arcs, x, y, z_set):
    """Exact Bayes-Ball d-separation: returns True iff x _|_ y | z_set in (nodes, arcs)."""
    pa = {}
    ch = {}
    for v in nodes:
        pa[v] = []
        ch[v] = []
    for u, v in arcs:
        ch[u].append(v)
        pa[v].append(u)
    anc = set(z_set)
    stack = list(z_set)
    while stack:
        v = stack.pop()
        for p in pa[v]:
            if p not in anc:
                anc.add(p)
                stack.append(p)
    visited = set()
    # dir 0: entered from parent; dir 1: entered from child.
    st = [(x, 0), (x, 1)]
    while st:
        u, d = st.pop()
        if (u, d) in visited:
            continue
        visited.add((u, d))
        if u == y:
            return False
        if d == 1:
            if u not in z_set:
                for p in pa[u]:
                    st.append((p, 1))
                for c in ch[u]:
                    st.append((c, 0))
        else:
            if u not in z_set:
                for c in ch[u]:
                    st.append((c, 0))
            if u in anc:
                for p in pa[u]:
                    st.append((p, 1))
    return True


def bayes_ball_sets(nodes, arcs, x, y_set, z_set):
    """Returns True iff x _|_ y_set | z_set."""
    for y in y_set:
        if not bayes_ball(nodes, arcs, x, y, z_set):
            return False
    return True


def causal_list_implies(nodes, c_arcs, target_arcs):
    """Check I(c_arcs) <= I(target_arcs) via Theorem 3 (Pena 2011, p. 669)."""
    alpha = topo_order(nodes, c_arcs)
    assert alpha is not None
    pa = {}
    for v in nodes:
        pa[v] = set()
    for u, v in c_arcs:
        pa[v].add(u)
    pre = set()
    for v in alpha:
        pa_v = pa[v]
        rem = pre.difference(pa_v)
        if rem:
            if not bayes_ball_sets(nodes, target_arcs, v, rem, pa_v):
                return False
        pre.add(v)
    return True


def all_subsets(items):
    out = [[]]
    for x in items:
        extra = [sub + [x] for sub in out]
        out = out + extra
    return out


def gen_bit_tuples(length):
    if length == 0:
        return [[]]
    prev = gen_bit_tuples(length - 1)
    out = []
    for t in prev:
        out.append(t + [0])
        out.append(t + [1])
    return out


def build_reduction(n_v, edges, yes_set):
    nodes = set(["V" + str(i) for i in range(n_v)])
    states = {}
    for i in range(n_v):
        states["V" + str(i)] = 9
    c1 = set()
    g1 = set()
    g2 = set()
    c0 = set()
    for i, j in edges:
        tag = str(i) + "_" + str(j)
        A = "A_" + tag
        B = "B_" + tag
        C = "C_" + tag
        D = "D_" + tag
        E = "E_" + tag
        F = "F_" + tag
        G = "G_" + tag
        Vi = "V" + str(i)
        Vj = "V" + str(j)
        for nm, rv in [(A, 9), (B, 2), (C, 3), (D, 9), (E, 2), (F, 2), (G, 9)]:
            nodes.add(nm)
            states[nm] = rv
        ec1 = set([(A, B), (Vi, B), (B, C), (D, E), (G, E), (E, F), (F, Vj)])
        c1 = c1.union(ec1)
        g1 = g1.union(set([(A, B), (Vi, B), (B, C), (F, C), (D, E), (G, E), (F, Vj)]))
        g2 = g2.union(set([(A, B), (Vi, B), (D, E), (G, E), (E, F), (C, F), (F, Vj)]))
        if (i, j) in yes_set:
            c0 = c0.union(ec1).union(set([(B, F), (C, F)]))
        else:
            c0 = c0.union(ec1).union(set([(E, C), (F, C)]))
    return nodes, states, c1, g1, g2, c0


def verify_covered_seq(nodes, start, target, add1, rev, add2):
    cur = set(start)
    assert is_dag(nodes, cur)
    for a in add1:
        assert a not in cur
        cur.add(a)
        assert is_dag(nodes, cur)
    for u, v in rev:
        assert (u, v) in cur
        pa_u = set([x for x, y in cur if y == u])
        pa_v = set([x for x, y in cur if y == v])
        assert pa_v == pa_u.union(set([u]))
        cur.remove((u, v))
        cur.add((v, u))
        assert is_dag(nodes, cur)
    for a in add2:
        assert a not in cur
        cur.add(a)
        assert is_dag(nodes, cur)
    assert cur == target


def verify_forward_proof(n_v, edges, yes_set):
    nodes, states, c1, g1, g2, c0 = build_reduction(n_v, edges, yes_set)
    assert is_dag(nodes, g1) and is_dag(nodes, g2) and is_dag(nodes, c0)
    yes_list = [e for e in edges if e in yes_set]
    no_list = [e for e in edges if e not in yes_set]
    # G1 -> C0
    add1 = [("B_" + str(i) + "_" + str(j), "F_" + str(i) + "_" + str(j)) for i, j in yes_list]
    rev1 = [("F_" + str(i) + "_" + str(j), "C_" + str(i) + "_" + str(j)) for i, j in yes_list]
    add2 = [("E_" + str(i) + "_" + str(j), "F_" + str(i) + "_" + str(j)) for i, j in edges]
    for i, j in no_list:
        add2.append(("E_" + str(i) + "_" + str(j), "C_" + str(i) + "_" + str(j)))
    verify_covered_seq(nodes, g1, c0, add1, rev1, add2)
    # G2 -> C0
    b1 = [("E_" + str(i) + "_" + str(j), "C_" + str(i) + "_" + str(j)) for i, j in no_list]
    rev2 = [("C_" + str(i) + "_" + str(j), "F_" + str(i) + "_" + str(j)) for i, j in no_list]
    b2 = [("B_" + str(i) + "_" + str(j), "C_" + str(i) + "_" + str(j)) for i, j in edges]
    for i, j in yes_list:
        b2.append(("B_" + str(i) + "_" + str(j), "F_" + str(i) + "_" + str(j)))
    verify_covered_seq(nodes, g2, c0, b1, rev2, b2)
    assert causal_list_implies(nodes, c0, g1)
    assert causal_list_implies(nodes, c0, g2)
    p_c1 = params_of(c1, states)
    p_c0 = params_of(c0, states)
    assert p_c0 == p_c1 + 10 * len(edges) + 2 * len(no_list)
    return len(nodes), p_c1, p_c0


def missing_adj(nodes, arcs, g1, g2):
    nl = sorted(nodes)
    bad = []
    for i in range(len(nl)):
        for j in range(i + 1, len(nl)):
            x = nl[i]
            y = nl[j]
            if (x, y) in arcs or (y, x) in arcs:
                continue
            rem = [v for v in nl if v != x and v != y]
            ok = False
            for z_list in all_subsets(rem):
                zs = set(z_list)
                if (
                    bayes_ball(nodes, arcs, x, y, zs)
                    and bayes_ball(nodes, g1, x, y, zs)
                    and bayes_ball(nodes, g2, x, y, zs)
                ):
                    ok = True
                    break
            if not ok:
                bad.append((x, y))
    return bad


def enum_lemma3(nodes, states, internal, g1, g2, c1, skel, base_cost):
    best = {}
    for bits in gen_bit_tuples(len(skel)):
        base = set()
        for idx in range(len(skel)):
            u, v = skel[idx]
            if bits[idx] == 0:
                base.add((u, v))
            else:
                base.add((v, u))
        if not is_dag(nodes, base):
            continue
        stack = [base]
        seen = set()
        while stack:
            cur = stack.pop()
            key = frozenset(cur)
            if key in seen:
                continue
            seen.add(key)
            ma = missing_adj(nodes, cur, g1, g2)
            if not ma:
                pa = {}
                for v in internal:
                    pa[v] = []
                mult = 1
                for u, v in cur:
                    if v in pa:
                        pa[v].append(u)
                    if v == "V":
                        mult = mult * states[u]
                sp = 0
                for v in internal:
                    c = states[v] - 1
                    for u in pa[v]:
                        c = c * states[u]
                    sp = sp + c
                delta = sp - base_cost
                is_dev = cur != c1
                bk = (mult, is_dev)
                if bk not in best or delta < best[bk]:
                    best[bk] = delta
            else:
                x, y = ma[0]
                for e in [(x, y), (y, x)]:
                    nxt = set(cur)
                    nxt.add(e)
                    if is_dag(nodes, nxt):
                        stack.append(nxt)
    # Also verify minimum (mult, delta) of every proper acyclic single-arc supergraph of c1!
    nl = sorted(nodes)
    sup_pairs = set()
    for u in nl:
        for v in nl:
            if u == v or (u, v) in c1 or (v, u) in c1:
                continue
            sup = set(c1)
            sup.add((u, v))
            if not is_dag(nodes, sup):
                continue
            pa = {}
            for w in internal:
                pa[w] = []
            mult = 1
            for a, b in sup:
                if b in pa:
                    pa[b].append(a)
                if b == "V":
                    mult = mult * states[a]
            sp = 0
            for w in internal:
                c = states[w] - 1
                for a in pa[w]:
                    c = c * states[a]
                sp = sp + c
            dlt = sp - base_cost
            sup_pairs.add((mult, dlt))
    return best, sorted(sup_pairs)


def product_tuples(pool, count):
    if count == 0:
        return [[]]
    prev = product_tuples(pool, count - 1)
    out = []
    for p in prev:
        for item in pool:
            out.append(p + [item])
    return out


def run_all():
    nodes_ast, imports, binops, augops, unops = ast_self_audit(sys.argv[0])

    # 1. Single edge component exhaustive triple checks (4608 triples).
    nodes1, st1, c1_1, g1_1, g2_1, c0_no = build_reduction(2, [(0, 1)], set())
    _, _, _, _, _, c0_yes = build_reduction(2, [(0, 1)], set([(0, 1)]))
    c2_1 = set([("B_0_1", "C_0_1"), ("F_0_1", "C_0_1")])
    c3_1 = set([("C_0_1", "F_0_1"), ("E_0_1", "F_0_1")])
    nl1 = sorted(nodes1)
    triples_1 = 0
    only_g = 0
    only_c = 0
    for i in range(len(nl1)):
        for j in range(i + 1, len(nl1)):
            x = nl1[i]
            y = nl1[j]
            rem = [v for v in nl1 if v != x and v != y]
            for z_list in all_subsets(rem):
                zs = set(z_list)
                triples_1 = triples_1 + 1
                in_g1 = bayes_ball(nodes1, g1_1, x, y, zs)
                in_g2 = bayes_ball(nodes1, g2_1, x, y, zs)
                in_g = in_g1 and in_g2
                if bayes_ball(nodes1, c0_no, x, y, zs):
                    assert in_g
                if bayes_ball(nodes1, c0_yes, x, y, zs):
                    assert in_g
                in_c = (
                    bayes_ball(nodes1, c1_1, x, y, zs)
                    and bayes_ball(nodes1, c2_1, x, y, zs)
                    and bayes_ball(nodes1, c3_1, x, y, zs)
                )
                if in_g and not in_c:
                    only_g = only_g + 1
                if in_c and not in_g:
                    only_c = only_c + 1
    assert triples_1 == 4608 and only_g == 0

    # Step 1 skeleton check on single component (all 7 C1 arcs + {C, F}).
    forced_pairs = list(c1_1) + [("C_0_1", "F_0_1")]
    for u, v in forced_pairs:
        assert not (bayes_ball(nodes1, g1_1, u, v, set()) and bayes_ball(nodes1, g2_1, u, v, set()))

    # Step 3 middle-collider checks on {B, C, F} and {C, E, F}.
    s_bcf = set(["B_0_1", "C_0_1", "F_0_1"])
    g1_bcf = set([("B_0_1", "C_0_1"), ("F_0_1", "C_0_1")])
    c_bcf = set([("B_0_1", "C_0_1"), ("C_0_1", "F_0_1")])
    for z_list in all_subsets(["C_0_1"]):
        zs = set(z_list)
        assert not (bayes_ball(s_bcf, c_bcf, "B_0_1", "F_0_1", zs) and bayes_ball(s_bcf, g1_bcf, "B_0_1", "F_0_1", zs))
    s_cef = set(["C_0_1", "E_0_1", "F_0_1"])
    g2_cef = set([("C_0_1", "F_0_1"), ("E_0_1", "F_0_1")])
    c_cef = set([("E_0_1", "F_0_1"), ("F_0_1", "C_0_1")])
    for z_list in all_subsets(["F_0_1"]):
        zs = set(z_list)
        assert not (bayes_ball(s_cef, c_cef, "C_0_1", "E_0_1", zs) and bayes_ball(s_cef, g2_cef, "C_0_1", "E_0_1", zs))

    # 2. Forward covered-arc-reversal proofs across graphs.
    fwd_cases = 0
    for yes in [set(), set([(0, 1)])]:
        verify_forward_proof(2, [(0, 1)], yes)
        fwd_cases = fwd_cases + 1
    for edges2 in [
        [(0, 1), (1, 2)],
        [(0, 1), (0, 2)],
        [(0, 2), (1, 2)],
    ]:
        for sub in all_subsets(edges2):
            verify_forward_proof(3, edges2, set(sub))
            fwd_cases = fwd_cases + 1
    # 3-cycle + chord + anti-parallel 2-cycle (31 nodes, 4 edges).
    verify_forward_proof(3, [(0, 1), (1, 2), (2, 0), (0, 2)], set([(0, 1), (1, 2), (0, 2)]))
    fwd_cases = fwd_cases + 1
    # 10 deterministic random degree-<=3 simple digraphs with valid acyclic YES.
    rng = LaggedFibRNG(20111201)
    for _ in range(10):
        nv = 4 + rng.below(3)
        deg = [0] * nv
        cand = []
        for i in range(nv):
            for j in range(nv):
                if i != j:
                    cand.append((i, j))
        # Shuffle deterministically.
        idx = len(cand) - 1
        while idx > 0:
            sw = rng.below(idx + 1)
            tmp = cand[idx]
            cand[idx] = cand[sw]
            cand[sw] = tmp
            idx = idx - 1
        edges_r = []
        yes_r = set()
        for u, v in cand:
            if deg[u] < 3 and deg[v] < 3:
                edges_r.append((u, v))
                deg[u] = deg[u] + 1
                deg[v] = deg[v] + 1
                # Include in YES iff forward in natural vertex order (acyclic!).
                if u < v:
                    yes_r.add((u, v))
        if edges_r:
            verify_forward_proof(nv, edges_r, yes_r)
            fwd_cases = fwd_cases + 1

    # 3. Exhaustive Lemma 3 lower envelopes.
    out_best, out_sup = enum_lemma3(
        set(["A", "B", "V", "C"]),
        {"A": 9, "B": 2, "V": 9, "C": 3},
        ["A", "B", "C"],
        set([("A", "B"), ("V", "B"), ("B", "C")]),
        set([("A", "B"), ("V", "B")]),
        set([("A", "B"), ("V", "B"), ("B", "C")]),
        [("A", "B"), ("V", "B"), ("B", "C")],
        93,
    )
    assert out_best == {
        (1, False): 0,
        (1, True): 64,
        (2, True): 56,
        (3, True): 80,
        (18, True): -72,
        (27, True): 176,
    }
    assert out_sup == [(1, 32), (1, 64), (9, 0)]

    in_best, in_sup = enum_lemma3(
        set(["D", "G", "E", "F", "V"]),
        {"D": 9, "G": 9, "E": 2, "F": 2, "V": 9},
        ["D", "G", "E", "F"],
        set([("D", "E"), ("G", "E"), ("F", "V")]),
        set([("D", "E"), ("G", "E"), ("E", "F"), ("F", "V")]),
        set([("D", "E"), ("G", "E"), ("E", "F"), ("F", "V")]),
        [("D", "E"), ("G", "E"), ("E", "F"), ("F", "V")],
        99,
    )
    assert in_best == {
        (1, True): 72,
        (2, False): 0,
        (2, True): 16,
        (9, True): 152,
        (81, True): 664,
    }
    assert in_sup == [(2, 16), (2, 64), (4, 0), (18, 0)]

    # 4. Exhaustive Lemma 4 vertex-charging inequality (incl. all proper supergraph pairs).
    out_pool = [(1, False, 0), (1, True, 32), (2, True, 56), (3, True, 80), (9, True, 0), (18, True, -72), (27, True, 176)]
    in_pool = [(1, True, 72), (2, False, 0), (2, True, 16), (4, True, 0), (9, True, 152), (18, True, 0), (81, True, 664)]
    charge_tuples = 0
    min_slack = None
    for in_d in range(4):
        for out_d in range(4 - in_d):
            for ins in product_tuples(in_pool, in_d):
                for outs in product_tuples(out_pool, out_d):
                    mult = 1
                    sd = 0
                    ndev = 0
                    for m, dv, dlt in ins:
                        mult = mult * m
                        sd = sd + dlt
                        if dv:
                            ndev = ndev + 1
                    for m, dv, dlt in outs:
                        mult = mult * m
                        sd = sd + dlt
                        if dv:
                            ndev = ndev + 1
                    lhs = 8 * mult - 8 * ipow(2, in_d) + sd
                    rhs = 12 * ndev
                    slack = lhs - rhs
                    assert slack >= 0
                    if min_slack is None or slack < min_slack:
                        min_slack = slack
                    charge_tuples = charge_tuples + 1

    # 5. End-to-end 3-cycle reduction witness (k=1 -> d=656).
    n3, pc1_3, pc0_3 = verify_forward_proof(3, [(0, 1), (1, 2), (2, 0)], set([(0, 1), (1, 2)]))
    assert n3 == 24 and pc1_3 == 624 and pc0_3 == 656
    _, _, _, _, _, c0_cyc = build_reduction(3, [(0, 1), (1, 2), (2, 0)], set([(0, 1), (1, 2), (2, 0)]))
    assert not is_dag(set(["V0", "V1", "V2"]) .union(set([u for u, _ in c0_cyc])).union(set([v for _, v in c0_cyc])), c0_cyc)

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes_ast)
        + " imports=" + repr(imports)
        + " binops=" + repr(binops)
        + " augops=" + repr(augops)
        + " unops=" + repr(unops)
        + " | TRIPLES_1=" + str(triples_1)
        + " ONLY_G=" + str(only_g)
        + " ONLY_C=" + str(only_c)
        + " | FWD_CASES=" + str(fwd_cases)
        + " OUT_SUP=" + str(out_sup)
        + " IN_SUP=" + str(in_sup)
        + " | CHARGE_TUPLES=" + str(charge_tuples)
        + " MIN_SLACK=" + str(min_slack)
        + " | CYC3=(n:" + str(n3) + ",c1:" + str(pc1_3) + ",c0:" + str(pc0_3) + ")"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    run_all()
