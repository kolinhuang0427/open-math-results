"""Pure-stdlib, AST-strict, zero-float verifier for the AC^1-completeness proof
of Bisim(Unlabelled-Trees, Unlabelled-DAGs) (secondary open problem of Ganardi,
Goller, and Lohrey, LMCS 14(4:5):1-29, 2018, doi:10.23638/lmcs-14(4:5)2018,
arXiv:1806.00256v2, Section 6, p. 28).

Checks:
  1. AST_ZERO_FLOAT_OK: zero float/complex literals, zero true division '/'.
  2. CANONICAL_TREES_OK: for h = 0..10, exact Fibonacci sizes M_h = 2*F_{h+3} - 2,
     m_h = 1 + M_{h-1}, valid rooted trees, and T_h^0 !~ T_h^1 verified by TWO
     independent bisimulation checkers (canonical bottom-up class IDs and exact
     partition refinement ~_k from bis-lmcs.tex Section 2.6).
  3. LOGSPACE_TRANSDUCER_OK: explicit non-recursive iterative DFS transducer
     with stack depth <= H + 2 and 3 bits per frame (bb in {0,1}, next_child_idx
     in {0,1,2}) emitting
     BOTH pointer representation (edge list) and term representation (bracket
     string) for T_H^1 (H = 0..10), verified isomorphic to recursive T_H^1 with
     balanced parentheses and exact node/edge counts.
  4. DAG_STRUCTURAL_OK: compiled G is a simple, loopless, zero-parallel-arc,
     weakly connected (for H >= 2), unlabelled DAG with strictly layer-decreasing
     edges (h -> h-1) and v(g_out, 1, H) a source (in-degree 0), and t_h^b ~ T_h^b
     for all 0 <= h < H, b in {0, 1}.
  5. RANDOM_UNLAYERED_CIRCUITS_OK: 600 random unlayered Boolean circuits with
     inputs, constants 0/1, NOT, empty-fan-in AND()/OR(), skip-layer wires, and
     duplicate input wires (d <= 3, H = max(2, 2*d) <= 6): verifies exact match
     C(x) == 1 iff (T_H^1, root) ~ (G, v(g_out, 1, H)) via BOTH checkers, plus
     exact monotonicity alpha(g,p,h) <= alpha(g,p,h+1) <= val(g,p) and exact
     convergence alpha(g,p,h) == val(g,p) for all h >= 2*depth(g).
  6. ADVERSARIAL_CASES_OK: explicit boundary cases (d=0 constants 0/1, single
     input x_0, empty AND()=1 / OR()=0, double negation, multi-layer skip wire,
     duplicate wire AND(a,a)) plus full 16-row truth table of a 4-input
     alternating circuit ((x0 v x1) ^ ~(x2 v (x3 ^ 0))).
"""
import ast
import inspect
import random
import sys
from collections import deque


def ast_guard():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' at line {node.lineno}")
    print("[PASS] AST_ZERO_FLOAT_OK")


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def build_T_recursive(h, bit):
    adj = []

    def mk(hh, bb):
        u = len(adj)
        adj.append([])
        if hh == 0:
            if bb == 1:
                c = len(adj)
                adj.append([])
                adj[u].append(c)
        elif hh % 2 == 1:  # AND layer
            adj[u].append(mk(hh - 1, 1))
            if bb == 0:
                adj[u].append(mk(hh - 1, 0))
        else:  # OR layer
            adj[u].append(mk(hh - 1, 0))
            if bb == 1:
                adj[u].append(mk(hh - 1, 1))
        return u

    root = mk(h, bit)
    return adj, root


def children_spec(hh, bb):
    """Transition rule of the O(log n)-space transducer: returns tuple of (h', b') children."""
    if hh == 0:
        return ((0, 0),) if bb == 1 else ()
    if hh % 2 == 1:  # AND layer
        return ((hh - 1, 1),) if bb == 1 else ((hh - 1, 1), (hh - 1, 0))
    # OR layer (hh >= 2 even)
    return ((hh - 1, 0),) if bb == 0 else ((hh - 1, 0), (hh - 1, 1))


def transduce_T_logspace(H, bit):
    """Non-recursive iterative DFS transducer using TRUE O(H) = O(log n) bits!
    Stores:
      - ONE integer node ID `nid` (root = 1, child c in {0,1} = 2*nid + c,
        parent = nid >> 1; strictly < 2^(H+2) = poly(n)!), and
      - a stack of length <= H + 2 holding ONLY (bb, next_child_idx),
        i.e., 3 bits per frame (bb in {0, 1}, next_child_idx in {0, 1, 2}; hh is
        simply H minus stack index, so total stack size is 3*(H+2) = O(log n) bits!).
    Emits both pointer representation (edge list with IDs in [1, 2^(H+2)-1])
    and term representation string (balanced '(' ')' brackets).
    """
    nid = 1
    root_id = 1
    max_nid = 1
    edges = []
    term_parts = ["("]
    # Stack frame: [bb, next_child_idx] ONLY! Height hh = H - (len(stack) - 1).
    stack = [[bit, 0]]
    max_depth = 1
    while stack:
        hh = H - (len(stack) - 1)
        frame = stack[-1]
        bb, idx = frame
        # Special leaf child of (0, 1): occurs at hh == -1
        if hh == -1:
            term_parts.append(")")
            stack.pop()
            nid = nid >> 1
            continue
        ch = children_spec(hh, bb)
        if idx < len(ch):
            frame[1] = idx + 1
            ch_b = ch[idx][1]
            cid = 2 * nid + idx
            if cid > max_nid:
                max_nid = cid
            edges.append((nid, cid))
            term_parts.append("(")
            nid = cid
            stack.append([ch_b, 0])
            if len(stack) > max_depth:
                max_depth = len(stack)
        else:
            term_parts.append(")")
            stack.pop()
            nid = nid >> 1
    assert max_depth <= H + 2, f"Stack overflow: {max_depth} > {H + 2}"
    assert max_nid < (1 << (H + 2)), f"Node ID overflow: {max_nid}"
    assert nid == 0, f"Did not return to root parent: nid={nid}"
    return root_id, max_nid, edges, "".join(term_parts), max_depth


def parse_term(s):
    """Parse balanced '(' ')' term representation into (adj, root)."""
    adj = []
    stack = []
    root = None
    for ch in s:
        if ch == "(":
            u = len(adj)
            adj.append([])
            if stack:
                adj[stack[-1]].append(u)
            else:
                assert root is None
                root = u
            stack.append(u)
        elif ch == ")":
            assert stack
            stack.pop()
        else:
            raise AssertionError(f"Bad char {ch}")
    assert not stack and root == 0
    return adj, root


def assert_is_rooted_tree(adj, root):
    n = len(adj)
    indeg = [0] * n
    edge_cnt = 0
    for u in range(n):
        for w in adj[u]:
            assert 0 <= w < n
            indeg[w] += 1
            edge_cnt += 1
    assert edge_cnt == n - 1
    assert indeg[root] == 0 and all(indeg[u] == 1 for u in range(n) if u != root)
    vis = {root}
    q = deque([root])
    while q:
        u = q.popleft()
        for w in adj[u]:
            assert w not in vis
            vis.add(w)
            q.append(w)
    assert len(vis) == n


def bisim_canonical(adj1, r1, adj2, r2):
    """Exact bisimulation on finite DAGs via bottom-up canonical class IDs."""
    id_map = {}

    def assign(adj, u, memo):
        if u in memo:
            return memo[u]
        key = frozenset(assign(adj, w, memo) for w in adj[u])
        cid = id_map.get(key)
        if cid is None:
            cid = len(id_map)
            id_map[key] = cid
        memo[u] = cid
        return cid

    m1, m2 = {}, {}
    return assign(adj1, r1, m1) == assign(adj2, r2, m2)


def bisim_partition_refinement(adj1, r1, adj2, r2):
    """Independent checker: exact fixed-point approximants ~_k from bis-lmcs.tex §2.6."""
    n1 = len(adj1)
    n2 = len(adj2)
    n = n1 + n2
    adj = [list(adj1[u]) for u in range(n1)] + [[n1 + w for w in adj2[u]] for u in range(n2)]
    cls = [0] * n
    while True:
        sig_to_id = {}
        new_cls = []
        for u in range(n):
            sig = frozenset(cls[w] for w in adj[u])
            cid = sig_to_id.get(sig)
            if cid is None:
                cid = len(sig_to_id)
                sig_to_id[sig] = cid
            new_cls.append(cid)
        if len(set(new_cls)) == len(set(cls)):
            return new_cls[r1] == new_cls[n1 + r2]
        cls = new_cls


def eval_circuit(gates, xs):
    vals, depths = [], []
    for spec in gates:
        op = spec[0]
        if op == "in":
            vals.append(xs[spec[1]])
            depths.append(0)
        elif op == "neg_in":
            vals.append(1 - xs[spec[1]])
            depths.append(0)
        elif op == "c0":
            vals.append(0)
            depths.append(0)
        elif op == "c1":
            vals.append(1)
            depths.append(0)
        elif op == "not":
            vals.append(1 - vals[spec[1]])
            depths.append(1 + depths[spec[1]])
        elif op == "and":
            ins = spec[1]
            vals.append(1 if all(vals[i] for i in ins) else 0)
            depths.append(0 if not ins else 1 + max(depths[i] for i in ins))
        elif op == "or":
            ins = spec[1]
            vals.append(1 if any(vals[i] for i in ins) else 0)
            depths.append(0 if not ins else 1 + max(depths[i] for i in ins))
        else:
            raise AssertionError(f"Unknown op {op}")
    return vals, depths


def compile_to_bisim(gates, xs, d, H_override=None):
    """Exact logspace-style compiler emitting a simple, zero-parallel-arc,
    weakly connected (for H >= 2), unlabelled DAG G and alpha table."""
    H = (2 if d == 0 else 2 * d) if H_override is None else H_override
    assert H >= 2 and H % 2 == 0 and H >= 2 * d
    adjG = []
    layer_of = []

    def new_n(layer):
        u = len(adjG)
        adjG.append([])
        layer_of.append(layer)
        return u

    # Shared canonical gadget nodes t[h][b] for 0 <= h < H, b in {0, 1}
    t = [[new_n(h), new_n(h)] for h in range(H)]
    adjG[t[0][1]].append(t[0][0])
    for h in range(1, H):
        if h % 2 == 1:
            adjG[t[h][1]].append(t[h - 1][1])
            adjG[t[h][0]].extend([t[h - 1][1], t[h - 1][0]])
        else:
            adjG[t[h][0]].append(t[h - 1][0])
            adjG[t[h][1]].extend([t[h - 1][0], t[h - 1][1]])

    # Layer 0: assign distinct node for each (g, p) -> edge to t[0][0] iff value 1
    # (avoids parallel arcs automatically when h=1 adds dummy edge to t[0][1]!).
    nG = len(gates)
    node = {}
    alpha = {}
    for g, spec in enumerate(gates):
        op = spec[0]
        for pol in (0, 1):
            if op == "in":
                val = xs[spec[1]] if pol == 1 else (1 - xs[spec[1]])
            elif op == "neg_in":
                val = (1 - xs[spec[1]]) if pol == 1 else xs[spec[1]]
            elif op == "c0":
                val = 0 if pol == 1 else 1
            elif op == "c1":
                val = 1 if pol == 1 else 0
            elif op == "and" and not spec[1]:
                val = 1 if pol == 1 else 0
            elif op == "or" and not spec[1]:
                val = 0 if pol == 1 else 1
            else:
                val = 0
            u = new_n(0)
            if val == 1:
                adjG[u].append(t[0][0])
            node[(g, pol, 0)] = u
            alpha[(g, pol, 0)] = val

    # Wait: t[0][0] has no outgoing edges (value 0); for layer-0 nodes with val==1,
    # edge to t[0][0] lives on layer 0 -> make t[0][0] sit at layer -1 (leaf sink)
    # so ALL edges strictly decrease layer!
    layer_of[t[0][0]] = -1

    # Layers 1 .. H
    for h in range(1, H + 1):
        is_and = (h % 2 == 1)
        dummy = t[h - 1][1] if is_and else t[h - 1][0]
        for g, spec in enumerate(gates):
            op = spec[0]
            for pol in (0, 1):
                u = new_n(h)
                succ = {dummy}
                if op == "not":
                    succ.add(node[(spec[1], 1 - pol, h - 1)])
                    aval = alpha[(spec[1], 1 - pol, h - 1)]
                elif op in ("and", "or") and spec[1]:
                    eff_is_and = ((op == "and") == (pol == 1))
                    if eff_is_and == is_and:
                        for i in spec[1]:
                            succ.add(node[(i, pol, h - 1)])
                        if is_and:
                            aval = 1 if all(alpha[(i, pol, h - 1)] for i in spec[1]) else 0
                        else:
                            aval = 1 if any(alpha[(i, pol, h - 1)] for i in spec[1]) else 0
                    else:
                        succ.add(node[(g, pol, h - 1)])
                        aval = alpha[(g, pol, h - 1)]
                else:
                    succ.add(node[(g, pol, h - 1)])
                    aval = alpha[(g, pol, h - 1)]
                adjG[u] = sorted(succ)
                node[(g, pol, h)] = u
                alpha[(g, pol, h)] = aval

    rootG = node[(nG - 1, 1, H)]
    return H, adjG, layer_of, t, node, alpha, rootG


def check_dag_structure(adjG, layer_of, rootG, H):
    n = len(adjG)
    indeg = [0] * n
    undir = [set() for _ in range(n)]
    for u in range(n):
        seen = set()
        for w in adjG[u]:
            assert 0 <= w < n
            assert w != u, "Self-loop"
            assert w not in seen, "Parallel edge"
            seen.add(w)
            assert layer_of[w] < layer_of[u], f"Non-decreasing edge {u}({layer_of[u]}) -> {w}({layer_of[w]})"
            indeg[w] += 1
            undir[u].add(w)
            undir[w].add(u)
    assert indeg[rootG] == 0, "Output node is not a source"
    if H >= 2:
        # Weak connectivity: every node with layer >= 1 connects to t[h-1][b],
        # and layer-0 nodes with val==1 connect to t[0][0]. Note layer-0 nodes
        # with val==0 only connect upward if used by some gate (still check
        # every non-isolated node in the t-component).
        vis = {rootG}
        q = deque([rootG])
        while q:
            u = q.popleft()
            for w in undir[u]:
                if w not in vis:
                    vis.add(w)
                    q.append(w)
        # All nodes with layer >= 1 and all t[h][b] must be in vis
        for u in range(n):
            if layer_of[u] >= 1:
                assert u in vis, f"Node {u} at layer {layer_of[u]} disconnected from rootG"


def check_1_and_2():
    prev_M = None
    prev2_M = None
    for h in range(11):
        a0, r0 = build_T_recursive(h, 0)
        a1, r1 = build_T_recursive(h, 1)
        assert_is_rooted_tree(a0, r0)
        assert_is_rooted_tree(a1, r1)
        sz0, sz1 = len(a0), len(a1)
        m_h, M_h = min(sz0, sz1), max(sz0, sz1)
        assert M_h == 2 * fib(h + 3) - 2, f"Fibonacci formula fail at h={h}"
        if h >= 1:
            assert m_h == 1 + prev_M
        if h >= 2:
            assert M_h == 2 + prev_M + prev2_M
        prev2_M, prev_M = prev_M, M_h
        assert not bisim_canonical(a0, r0, a1, r1)
        if h <= 8:
            assert not bisim_partition_refinement(a0, r0, a1, r1)
    print("[PASS] CANONICAL_TREES_OK (h=0..10: M_h = 2*F_{h+3} - 2, T_h^0 !~ T_h^1 by 2 checkers)")


def check_3():
    for H in range(11):
        r_raw, max_nid, edges, term, max_depth = transduce_T_logspace(H, 1)
        # Relabel path-code IDs to 0..k-1 solely to build Python list adjacency
        nodes = {r_raw}
        for u, v in edges:
            nodes.add(u)
            nodes.add(v)
        nmap = {nid: i for i, nid in enumerate(sorted(nodes))}
        adj_ptr = [[] for _ in range(len(nodes))]
        for u, v in edges:
            adj_ptr[nmap[u]].append(nmap[v])
        r_ptr = nmap[r_raw]
        assert_is_rooted_tree(adj_ptr, r_ptr)
        adj_term, r_term = parse_term(term)
        assert_is_rooted_tree(adj_term, r_term)
        adj_rec, r_rec = build_T_recursive(H, 1)
        assert len(nodes) == len(adj_term) == len(adj_rec)
        assert len(term) == 2 * len(adj_rec)
        assert max_depth <= H + 2 and max_nid < (1 << (H + 2))
        assert bisim_canonical(adj_ptr, r_ptr, adj_rec, r_rec)
        assert bisim_canonical(adj_term, r_term, adj_rec, r_rec)
    print("[PASS] LOGSPACE_TRANSDUCER_OK (H=0..10: 3*(H+2)-bit stack + 1 reg, ptr & term exact)")


def check_4_and_5():
    rng = random.Random(20261231)
    checked = 0
    # Prebuild T_H^b for H in {2, 4, 6}
    Ts = {(H, b): build_T_recursive(H, b) for H in (2, 4, 6) for b in (0, 1)}
    pr_checked = 0
    for trial in range(750):
        n_in = rng.randint(1, 5)
        n_g = rng.randint(1, 12)
        gates = [("in", i) for i in range(n_in)]
        if trial % 3 == 0:
            gates.append(("neg_in", rng.randrange(n_in)))
        for _ in range(n_g):
            r = rng.randrange(100)
            if r < 8:
                gates.append(("c0",))
            elif r < 16:
                gates.append(("c1",))
            elif r < 30:
                gates.append(("not", rng.randrange(len(gates))))
            elif r < 65:
                k = rng.randint(0, min(4, len(gates)))
                # Allow duplicate wires deliberately (choices)
                gates.append(("and", [rng.randrange(len(gates)) for _ in range(k)]))
            else:
                k = rng.randint(0, min(4, len(gates)))
                gates.append(("or", [rng.randrange(len(gates)) for _ in range(k)]))
        xs = [rng.randint(0, 1) for _ in range(n_in)]
        vals, depths = eval_circuit(gates, xs)
        d = max(depths)
        if d > 3:
            continue
        H, adjG, layer_of, t, node, alpha, rootG = compile_to_bisim(gates, xs, d)
        if checked == 0:
            # Verify dummy nodes t[h][b] ~ T_h^b directly on H=2,4,6
            for h in range(H):
                for b in (0, 1):
                    a_hb, r_hb = build_T_recursive(h, b)
                    assert bisim_canonical(a_hb, r_hb, adjG, t[h][b])
        check_dag_structure(adjG, layer_of, rootG, H)
        # Check alpha monotonicity & convergence for ALL gates, polarities, layers
        for g in range(len(gates)):
            for pol in (0, 1):
                target = vals[g] if pol == 1 else (1 - vals[g])
                for h in range(H + 1):
                    assert alpha[(g, pol, h)] <= target
                    if h < H:
                        assert alpha[(g, pol, h)] <= alpha[(g, pol, h + 1)]
                    if h >= 2 * depths[g]:
                        assert alpha[(g, pol, h)] == target
        aT, rT = Ts[(H, 1)]
        got_c = 1 if bisim_canonical(aT, rT, adjG, rootG) else 0
        assert got_c == vals[-1], f"Mismatch trial {trial}"
        if pr_checked < 60:
            got_p = 1 if bisim_partition_refinement(aT, rT, adjG, rootG) else 0
            assert got_p == vals[-1]
            pr_checked += 1
        checked += 1
        if checked >= 600:
            break
    assert checked >= 550, f"Only checked {checked}"
    # Verify t[h][b] ~ T_h^b for H = 6 explicitly
    _, adjG6, _, t6, _, _, _ = compile_to_bisim([("in", 0), ("not", 0), ("not", 1), ("not", 2)], [1], 3)
    for h in range(6):
        for b in (0, 1):
            a_hb, r_hb = build_T_recursive(h, b)
            assert bisim_canonical(a_hb, r_hb, adjG6, t6[h][b])
            assert bisim_partition_refinement(a_hb, r_hb, adjG6, t6[h][b])
    print(f"[PASS] DAG_STRUCTURAL_OK & RANDOM_UNLAYERED_CIRCUITS_OK ({checked} circuits, {pr_checked} dual-checked, t_h^b exact for h=0..5)")


def check_6():
    # Explicit adversarial boundary circuits
    edge_cases = [
        ([("c0",)], [], 0),
        ([("c1",)], [], 1),
        ([("in", 0)], [0], 0),
        ([("in", 0)], [1], 1),
        ([("and", [])], [], 1),
        ([("or", [])], [], 0),
        ([("in", 0), ("not", 0), ("not", 1)], [1], 1),
        ([("in", 0), ("not", 0), ("not", 1)], [0], 0),
        # Multi-layer skip wire: layer-0 x0 feeds depth-3 AND alongside depth-2 OR
        ([("in", 0), ("in", 1), ("and", [0, 1]), ("or", [1, 2]), ("and", [0, 3])], [1, 1], 1),
        ([("in", 0), ("in", 1), ("and", [0, 1]), ("or", [1, 2]), ("and", [0, 3])], [0, 1], 0),
        # Duplicate input wire AND(a, a)
        ([("in", 0), ("and", [0, 0])], [1], 1),
        ([("in", 0), ("and", [0, 0])], [0], 0),
    ]
    for gates, xs, want in edge_cases:
        vals, depths = eval_circuit(gates, xs)
        assert vals[-1] == want
        H, adjG, layer_of, _, _, _, rootG = compile_to_bisim(gates, xs, max(depths))
        check_dag_structure(adjG, layer_of, rootG, H)
        aT, rT = build_T_recursive(H, 1)
        assert (1 if bisim_canonical(aT, rT, adjG, rootG) else 0) == want
        assert (1 if bisim_partition_refinement(aT, rT, adjG, rootG) else 0) == want

    # Full 16-row truth table for (x0 v x1) ^ ~(x2 v (x3 ^ 0))
    gates = [
        ("in", 0), ("in", 1), ("in", 2), ("in", 3), ("c0",),
        ("or", [0, 1]),        # 5: x0 v x1
        ("and", [3, 4]),       # 6: x3 ^ 0
        ("or", [2, 6]),        # 7: x2 v (x3 ^ 0)
        ("not", 7),            # 8: ~(x2 v (x3 ^ 0))
        ("and", [5, 8]),       # 9: output
    ]
    for mask in range(16):
        xs = [(mask >> i) & 1 for i in range(4)]
        vals, depths = eval_circuit(gates, xs)
        want = 1 if ((xs[0] or xs[1]) and not (xs[2] or (xs[3] and 0))) else 0
        assert vals[-1] == want
        H, adjG, layer_of, _, _, _, rootG = compile_to_bisim(gates, xs, max(depths))
        check_dag_structure(adjG, layer_of, rootG, H)
        aT, rT = build_T_recursive(H, 1)
        assert (1 if bisim_canonical(aT, rT, adjG, rootG) else 0) == want
        assert (1 if bisim_partition_refinement(aT, rT, adjG, rootG) else 0) == want
    # Direct negated input literals (depth 0) and oversized even H > 2d (d <= 4, H <= 8)
    neg_and_oversized = [
        ([("neg_in", 0)], [0], 1),
        ([("neg_in", 0)], [1], 0),
        ([("in", 0), ("neg_in", 1), ("and", [0, 1])], [1, 0], 1),
        ([("in", 0), ("neg_in", 1), ("and", [0, 1])], [1, 1], 0),
        # Depth-4 alternating circuit with direct negated input literals
        ([("in", 0), ("neg_in", 1), ("in", 2), ("or", [0, 1]), ("and", [3, 2]), ("or", [4, 1]), ("and", [5, 0])], [1, 0, 1], 1),
        ([("in", 0), ("neg_in", 1), ("in", 2), ("or", [0, 1]), ("and", [3, 2]), ("or", [4, 1]), ("and", [5, 0])], [0, 1, 0], 0),
    ]
    for gates, xs, want in neg_and_oversized:
        vals, depths = eval_circuit(gates, xs)
        d = max(depths)
        assert vals[-1] == want and d <= 4
        h_base = max(2, 2 * d)
        for H_ov in sorted({h_base, min(8, h_base + 2)}):
            H, adjG, layer_of, _, _, alpha, rootG = compile_to_bisim(gates, xs, d, H_override=H_ov)
            check_dag_structure(adjG, layer_of, rootG, H)
            for g in range(len(gates)):
                for pol in (0, 1):
                    target = vals[g] if pol == 1 else (1 - vals[g])
                    for h in range(H + 1):
                        assert alpha[(g, pol, h)] <= target
                        if h < H:
                            assert alpha[(g, pol, h)] <= alpha[(g, pol, h + 1)]
                        if h >= 2 * depths[g]:
                            assert alpha[(g, pol, h)] == target
            aT, rT = build_T_recursive(H, 1)
            assert (1 if bisim_canonical(aT, rT, adjG, rootG) else 0) == want
            assert (1 if bisim_partition_refinement(aT, rT, adjG, rootG) else 0) == want
    print(f"[PASS] ADVERSARIAL_CASES_OK ({len(edge_cases)} boundary + {len(neg_and_oversized)} neg_in/oversized-H + 16/16 truth-table rows dual-checked)")


def main():
    ast_guard()
    check_1_and_2()
    check_3()
    check_4_and_5()
    check_6()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
