#!/usr/bin/env python3
"""
Exact zero-float, zero-truediv verification script for targets/wehr-1101.2705-nondet-thrifty-bp.

Mechanically verifies:
  1. Self-AST audit: zero float literals, zero float() calls, zero ast.Div ('/') operators.
  2. Lemma 1 & Lemma 3: Constant-function hard input set E_const(G, k), query completeness,
     single-segment cut-and-paste splicing, exact tag injectivity U(I) != U(J), and
     S(S-1) >= k^R / C(n-1, R) on explicit cyclic, non-read-once, white-pebble NTBPs
     for T^2(2), T^2(3), Pi_2(2), and Pi_3(2).
  3. Lemma 2: Constructive execution of the recursive interval-union-tree no-sliding black
     pebbling algorithm P*(r_T, root, empty) across T^3, T^4, T^5 (including recursive
     adversarial sequence W(root)), Pyramids Pi_2..Pi_6, and 200 random connected rooted DAGs,
     mechanically checking every no-sliding pebbling move and peak <= 2*M*ceil(log2(L)) + 1.
  4. Lemma 4: Exact closure cl_{T^I}({1}) and nondeterministic GEN[m] -> DE_G(k) simulation
     (including dummy cycles, nondeterministic dummy branches, and q_start in Q_dummy)
     verified exhaustively on all 64 inputs of Pi_2(2) (m=22) and sampled/constant inputs
     of Pi_3(2) (m=43).
  5. Lemma 5 (Cook 1974): Exact verification of the h-1 pairwise vertex-disjoint off-gamma
     root-leaf branch paths beta_1..beta_{h-1} for ALL 2^{h-1} root-leaf paths of Pi_h
     for h = 2..7.
  6. Theorem 1, 2, 3 integer inequalities: 3^r * r! > r^r for r = 1..200, exact integer
     contradiction 2D <= T-1 => 2^{2D} > 2^R => 2D > T, and concrete Pyramid/PTC77 parameter tables.
"""
import ast
import itertools
import math
import random
from collections import deque
from pathlib import Path


def ast_audit_self():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"ast.Div ('/') at line {node.lineno}")
    print("AST_ZERO_FLOAT_AND_TRUEDIV_OK")


def ceil_log2(x):
    assert x >= 1
    return 0 if x == 1 else (x - 1).bit_length()


def ceil_div(a, b):
    assert b > 0
    return (a + b - 1) // b


# =====================================================================
# DAG Constructors & Utilities
# =====================================================================
def make_tree(h):
    n = (1 << h) - 1
    children = [[] for _ in range(n)]
    for u in range(n):
        if 2 * u + 2 < n:
            children[u] = [2 * u + 1, 2 * u + 2]
    return n, 0, children


def make_pyramid(h):
    idx = {}
    cnt = 0
    for i in range(h):
        for j in range(i + 1):
            idx[(i, j)] = cnt
            cnt += 1
    children = [[] for _ in range(cnt)]
    for i in range(h - 1):
        for j in range(i + 1):
            children[idx[(i, j)]] = [idx[(i + 1, j)], idx[(i + 1, j + 1)]]
    return cnt, 0, children


def build_descendants(n, children):
    desc = [set() for _ in range(n)]
    changed = True
    while changed:
        changed = False
        for u in range(n):
            for c in children[u]:
                before = len(desc[u])
                desc[u].add(c)
                desc[u] |= desc[c]
                if len(desc[u]) > before:
                    changed = True
    return desc


def topo_order(nodes, children):
    nodes_set = set(nodes)
    visited = set()
    order = []

    def dfs(u):
        visited.add(u)
        for c in children[u]:
            if c not in visited:
                dfs(c)
        if u in nodes_set:
            order.append(u)

    for u in sorted(nodes):
        if u not in visited:
            dfs(u)
    return order


def child_boundary(Q, children):
    bd = set()
    for u in Q:
        for c in children[u]:
            if c not in Q:
                bd.add(c)
    return bd


# =====================================================================
# LEMMA 2: Constructive Interval Union-Tree -> No-Sliding Black Pebbling
# =====================================================================
class IntervalNode:
    def __init__(self, a, b, Q, left=None, right=None):
        self.a = a
        self.b = b
        self.Q = Q
        self.left = left
        self.right = right
        self.ht = 0 if left is None else 1 + max(left.ht, right.ht)


def build_interval_tree(sigma, a, b):
    if a == b:
        return IntervalNode(a, b, frozenset([sigma[a]]))
    m = (a + b) // 2
    L = build_interval_tree(sigma, a, m)
    R = build_interval_tree(sigma, m + 1, b)
    return IntervalNode(a, b, L.Q | R.Q, L, R)


def find_max_boundary_node(node, children):
    best_bd = child_boundary(node.Q, children)
    best_node = node
    if node.left is not None:
        nL, bdL = find_max_boundary_node(node.left, children)
        if len(bdL) > len(best_bd):
            best_node, best_bd = nL, bdL
        nR, bdR = find_max_boundary_node(node.right, children)
        if len(bdR) > len(best_bd):
            best_node, best_bd = nR, bdR
    return best_node, best_bd


def execute_lemma2_pebbling(n, root, children, sigma):
    assert set(sigma) == set(range(n))
    desc = build_descendants(n, children)
    T = build_interval_tree(sigma, 0, len(sigma) - 1)
    _, max_bd = find_max_boundary_node(T, children)
    M = len(max_bd)
    assert T.ht == ceil_log2(len(sigma))

    pebbles = set()
    peak = 0

    def place(u):
        nonlocal peak
        assert u not in pebbles
        for c in children[u]:
            assert c in pebbles, f"Illegal place on {u}: child {c} missing"
        pebbles.add(u)
        if len(pebbles) > peak:
            peak = len(pebbles)

    def remove(u):
        assert u in pebbles
        pebbles.remove(u)

    def solve(v, x, F):
        assert x in v.Q
        assert F == pebbles
        bd_v = child_boundary(v.Q, children)
        assert (bd_v & desc[x]).issubset(F)
        if x in F:
            return
        if v.ht == 0:
            place(x)
            assert pebbles == F | {x}
            return
        w_main = v.left if x in v.left.Q else v.right
        bd_L = child_boundary(v.left.Q, children)
        bd_R = child_boundary(v.right.Q, children)
        B = (((bd_L & v.right.Q) | (bd_R & v.left.Q)) & desc[x]) - F
        assert len(B) <= 2 * M
        assert x not in B
        B_ordered = topo_order(B, children)
        cur_F = set(F)
        for y in B_ordered:
            w_y = v.right if y in (bd_L & v.right.Q) else v.left
            solve(w_y, y, frozenset(cur_F))
            cur_F.add(y)
            assert pebbles == cur_F
            assert len(pebbles - F) <= 2 * M * v.ht
        solve(w_main, x, frozenset(cur_F))
        assert pebbles == cur_F | {x}
        assert len(pebbles - F) <= 2 * M * v.ht + 1
        for y in B_ordered:
            remove(y)
        assert pebbles == F | {x}

    solve(T, root, frozenset())
    assert pebbles == {root}
    assert peak <= 2 * M * T.ht + 1
    return M, T.ht, peak


def check_lemma2():
    rng = random.Random(2026)
    for h in [3, 4, 5]:
        n, root, children = make_tree(h)
        for _ in range(15):
            seq = list(range(n)) + [rng.randrange(n) for _ in range(rng.randint(0, 3 * n))]
            rng.shuffle(seq)
            execute_lemma2_pebbling(n, root, children, seq)
        if h <= 4:
            def W(u):
                if not children[u]:
                    return [u]
                return W(children[u][0]) + W(children[u][1]) + [u] + W(children[u][0]) + W(children[u][1])
            M, ht, peak = execute_lemma2_pebbling(n, root, children, W(root))
            assert M == 2 and peak >= h
    for h in [2, 3, 4, 5, 6]:
        n, root, children = make_pyramid(h)
        for _ in range(20):
            seq = list(range(n)) + [rng.randrange(n) for _ in range(rng.randint(0, 3 * n))]
            rng.shuffle(seq)
            M, ht, peak = execute_lemma2_pebbling(n, root, children, seq)
            assert peak >= h
        seq_bu = list(reversed(range(n)))
        M, ht, peak = execute_lemma2_pebbling(n, root, children, seq_bu)
        assert peak >= h
    for _ in range(200):
        n = rng.randint(4, 15)
        children = [[] for _ in range(n)]
        for u in range(1, n):
            p = rng.randrange(u)
            children[p].append(u)
        for u in range(n):
            for c in range(u + 1, n):
                if c not in children[u] and len(children[u]) < 3 and rng.randrange(4) == 0:
                    children[u].append(c)
        seq = list(range(n)) + [rng.randrange(n) for _ in range(rng.randint(0, 2 * n))]
        rng.shuffle(seq)
        execute_lemma2_pebbling(n, 0, children, seq)
    print("LEMMA_2_CONSTRUCTIVE_PEBBLING_PASS")


# =====================================================================
# LEMMA 1 & 3: Explicit Cyclic/White-Pebble NTBPs & Tag Injectivity
# =====================================================================
class NTBP:
    """
    Nondeterministic k-way BP for DE_G(k).
    states: 0 = start, S-1 = ACCEPT.
    query[q]: ('leaf', u) or ('int', u, (a1, a2)) for q != ACCEPT.
    edges[q]: list of (label_in_1..k, next_state).
    """
    def __init__(self, n, root, children, k):
        self.n = n
        self.root = root
        self.children = children
        self.k = k
        self.query = {}
        self.edges = {}
        self.start = 0
        self.accept = None

    def eval_var(self, q, inp):
        kind = self.query[q][0]
        if kind == "leaf":
            return inp["leaf"][self.query[q][1]]
        _, u, args = self.query[q]
        return inp["func"][u][args]

    def shortest_accepting_path(self, inp):
        """BFS returning list of (q, label, q_next) edges of a shortest accepting computation."""
        parent = {self.start: None}
        queue = deque([self.start])
        while queue:
            q = queue.popleft()
            if q == self.accept:
                path = []
                cur = q
                while parent[cur] is not None:
                    prev_q, lbl = parent[cur]
                    path.append((prev_q, lbl, cur))
                    cur = prev_q
                path.reverse()
                return path
            val = self.eval_var(q, inp)
            for lbl, nxt in self.edges.get(q, []):
                if lbl == val and nxt not in parent:
                    parent[nxt] = (q, lbl)
                    queue.append(nxt)
        return None

    def is_accepting_walk_thrifty(self, walk, inp, node_vals):
        assert walk[0][0] == self.start and walk[-1][2] == self.accept
        for q, lbl, nxt in walk:
            assert (lbl, nxt) in self.edges[q]
            assert self.eval_var(q, inp) == lbl
            if self.query[q][0] == "int":
                _, u, args = self.query[q]
                expected = tuple(node_vals[c] for c in self.children[u])
                if args != expected:
                    return False
        return True


def make_const_input(n, children, k, vals):
    """Build constant-function input I_v in E_const(G, k) with node values `vals` (1-indexed values in 1..k)."""
    leaf = {}
    func = {}
    for u in range(n):
        if not children[u]:
            leaf[u] = vals[u]
        else:
            d = len(children[u])
            func[u] = {args: vals[u] for args in itertools.product(range(1, k + 1), repeat=d)}
    return {"leaf": leaf, "func": func}


def build_white_pebble_cyclic_ntbp_pi2(k):
    """
    Build a white-pebble (guess-then-verify), NON-READ-ONCE, CYCLIC nondeterministic thrifty BP
    solving DE_{Pi_2}(k) (Pi_2 = T^2: root 0, leaves 1, 2):
      - q_start=0 queries leaf 1, branches to (1, a1) for a1 in 1..k.
      - At state ('guess', a1), queries root f_0(a1, a2) by NONDETERMINISTICALLY guessing a2 in 1..k!
        Wait: state label is fixed, so start state queries leaf 1 with k*k edges labeled a1 -> state (f_0(a1, a2))!
      - State q = ('root', a1, a2) queries f_0(a1, a2); on label 1, goes to ('verify', a2) (and also
        includes a re-query cycle back to ('recheck', a1, a2) querying leaf 1 again -> cyclic & non-read-once!).
      - State ('verify', a2) queries leaf 2; on label a2, goes to ACCEPT!
    """
    n, root, children = make_pyramid(2)  # 0 -> [1, 2]
    bp = NTBP(n, root, children, k)
    sid = {}

    def get_id(key):
        if key not in sid:
            sid[key] = len(sid)
        return sid[key]

    s_start = get_id(("start",))
    bp.start = s_start
    bp.query[s_start] = ("leaf", 1)
    bp.edges[s_start] = []

    s_acc = get_id(("ACCEPT",))
    bp.accept = s_acc

    for a1 in range(1, k + 1):
        for a2 in range(1, k + 1):
            s_root = get_id(("root", a1, a2))
            s_ver = get_id(("ver", a2))
            s_cyc = get_id(("cyc", a1, a2))
            bp.query[s_root] = ("int", 0, (a1, a2))
            bp.query[s_ver] = ("leaf", 2)
            bp.query[s_cyc] = ("leaf", 1)
            bp.edges.setdefault(s_root, [])
            bp.edges.setdefault(s_ver, [])
            bp.edges.setdefault(s_cyc, [])
            # Nondeterministic guess of a2 right out of start state!
            bp.edges[s_start].append((a1, s_root))
            # On root == 1, either go straight to verify leaf 2 OR loop through s_cyc (cyclic + non-read-once!)
            bp.edges[s_root].append((1, s_ver))
            bp.edges[s_root].append((1, s_cyc))
            bp.edges[s_cyc].append((a1, s_root))
            if (a2, s_acc) not in bp.edges[s_ver]:
                bp.edges[s_ver].append((a2, s_acc))
    return bp, len(sid)


def build_white_pebble_ntbp_pi3(k):
    """
    White-pebble nondeterministic thrifty BP solving DE_{Pi_3}(k):
    Pi_3: 0 -> [1, 2]; 1 -> [3, 4]; 2 -> [4, 5]; leaves 3, 4, 5.
    Strategy:
      1) Query leaf 3 (v3), query leaf 4 (v4), compute node 1 = f_1(v3, v4) -> v1.
      2) Nondeterministically guess v2 in [k] and query root f_0(v1, v2) -> must be 1 (forget v3, v1!).
      3) Still remember (v4, v2); query leaf 5 (v5) and verify f_2(v4, v5) == v2 -> ACCEPT!
    Note: white-pebble guesses v2 BEFORE leaf 5 and node 2 are ever queried!
    """
    n, root, children = make_pyramid(3)
    bp = NTBP(n, root, children, k)
    sid = {}

    def gid(key):
        if key not in sid:
            sid[key] = len(sid)
        return sid[key]

    s_start = gid(("start",))
    bp.start = s_start
    bp.query[s_start] = ("leaf", 3)
    bp.edges[s_start] = []
    s_acc = gid(("ACCEPT",))
    bp.accept = s_acc

    for v3 in range(1, k + 1):
        s_l4 = gid(("l4", v3))
        bp.query[s_l4] = ("leaf", 4)
        bp.edges[s_l4] = []
        bp.edges[s_start].append((v3, s_l4))
        for v4 in range(1, k + 1):
            s_n1 = gid(("n1", v3, v4))
            bp.query[s_n1] = ("int", 1, (v3, v4))
            bp.edges[s_n1] = []
            bp.edges[s_l4].append((v4, s_n1))
            for v1 in range(1, k + 1):
                for v2 in range(1, k + 1):
                    s_r = gid(("root", v1, v2, v4))
                    bp.query[s_r] = ("int", 0, (v1, v2))
                    bp.edges.setdefault(s_r, [])
                    bp.edges[s_n1].append((v1, s_r))
                    s_l5 = gid(("l5", v2, v4))
                    bp.query[s_l5] = ("leaf", 5)
                    bp.edges.setdefault(s_l5, [])
                    if (1, s_l5) not in bp.edges[s_r]:
                        bp.edges[s_r].append((1, s_l5))
                    for v5 in range(1, k + 1):
                        s_n2 = gid(("n2", v2, v4, v5))
                        bp.query[s_n2] = ("int", 2, (v4, v5))
                        bp.edges.setdefault(s_n2, [])
                        if (v5, s_n2) not in bp.edges[s_l5]:
                            bp.edges[s_l5].append((v5, s_n2))
                        if (v2, s_acc) not in bp.edges[s_n2]:
                            bp.edges[s_n2].append((v2, s_acc))
    return bp, len(sid)


def verify_lemma1_lemma3_on_bp(bp, S, p_no_slide, label):
    n = bp.n
    k = bp.k
    D = ceil_log2(S)
    R = ceil_div(p_no_slide - 1, 2 * D)
    assert 1 <= R <= n - 1
    tags = {}
    # Enumerate ALL k^{n-1} inputs in E_const(G, k)
    non_root = [u for u in range(n) if u != bp.root]
    for assign in itertools.product(range(1, k + 1), repeat=n - 1):
        vals = {bp.root: 1}
        for u, val in zip(non_root, assign):
            vals[u] = val
        inp = make_const_input(n, bp.children, k, vals)
        path = bp.shortest_accepting_path(inp)
        assert path is not None, f"{label}: failed to accept YES input {vals}"
        assert bp.is_accepting_walk_thrifty(path, inp, vals)
        L_I = len(path)
        assert L_I <= S - 1
        sigma = [bp.query[q][1] for q, _, _ in path]
        # Lemma 1: every node of G queried!
        assert set(sigma) == set(range(n)), f"{label}: missed nodes on {vals}"
        # Lemma 2: interval tree node with |bd| >= R!
        T_tree = build_interval_tree(sigma, 0, L_I - 1)
        best_node, best_bd = find_max_boundary_node(T_tree, bp.children)
        assert len(best_bd) >= R
        assert bp.root not in best_bd
        s1 = path[best_node.a][0]
        s2 = path[best_node.b][2]
        A = tuple(sorted(best_bd)[:R])
        rest_vals = tuple(vals[u] for u in non_root if u not in A)
        tag = (s1, s2, A, rest_vals)
        assert tag not in tags, f"{label}: tag collision on {vals} vs {tags[tag]}"
        tags[tag] = vals
    assert len(tags) == k ** (n - 1)
    assert S * (S - 1) * math.comb(n - 1, R) >= k ** R
    # Also verify NO-instances (root = 2) are rejected!
    vals_no = {u: 1 for u in range(n)}
    vals_no[bp.root] = 2
    assert bp.shortest_accepting_path(make_const_input(n, bp.children, k, vals_no)) is None


def check_lemma1_lemma3():
    for k in [2, 3]:
        bp, S = build_white_pebble_cyclic_ntbp_pi2(k)
        verify_lemma1_lemma3_on_bp(bp, S, 3, f"Pi_2(k={k})")
    bp3, S3 = build_white_pebble_ntbp_pi3(2)
    verify_lemma1_lemma3_on_bp(bp3, S3, 4, "Pi_3(k=2)")
    print("LEMMA_1_AND_3_NTBP_INJECTIVITY_PASS")


# =====================================================================
# LEMMA 4: Nondeterministic GEN[m] -> DE_G(k) Simulation (with Dummy Cycles!)
# =====================================================================
def build_wehr_gen_map(n, root, children, k, m=None):
    """Build exact mnemonic map and T^I constructor for Wehr's GEN[m] reduction."""
    arcs = []
    for u in range(n):
        for c in children[u]:
            arcs.append((c, u))
    leaves = [u for u in range(n) if not children[u]]
    min_m = 3 * k * n + n + 1
    if m is None:
        m = min_m
    assert m >= min_m

    # Assign 1..n+1 to technical elements; assign node/arc mnemonics to n+2..m with <root,1> -> m
    nhasv = {}
    ehasv = {}
    cur = n + 2
    for u in range(n):
        for a in range(1, k + 1):
            if u == root and a == 1:
                nhasv[(u, a)] = m
            else:
                nhasv[(u, a)] = cur
                cur += 1
    for (v, u) in arcs:
        for a in range(1, k + 1):
            ehasv[(v, u, a)] = cur
            cur += 1
    assert cur <= m

    # Identify variable types (independent of I)
    used_type = {}
    for u in range(1, n + 1):
        used_type[(1, u)] = ("i", u + 1)
    used_type[(1, n + 1)] = ("ii", leaves[0])
    for t in range(len(leaves) - 1):
        for a in range(1, k + 1):
            used_type[(1, nhasv[(leaves[t], a)])] = ("ii", leaves[t + 1])
    for u in range(n):
        if children[u]:
            v1, v2 = children[u]
            assert v1 != v2
            for a in range(1, k + 1):
                used_type[(u + 1 + 1, nhasv[(v1, a)])] = ("iii", ehasv[(v1, u, a)])
                used_type[(u + 1 + 1, nhasv[(v2, a)])] = ("iii", ehasv[(v2, u, a)])
            for b1 in range(1, k + 1):
                for b2 in range(1, k + 1):
                    used_type[(ehasv[(v1, u, b1)], ehasv[(v2, u, b2)])] = ("iv", u, (b1, b2))

    # Note: Wehr indexes nodes 1..n, so u_wehr = u + 1 -> indexofnode(u_wehr) = u + 2!
    def make_TI(inp):
        T = {}
        for u in range(1, n + 1):
            T[(1, u)] = u + 1
        T[(1, n + 1)] = nhasv[(leaves[0], inp["leaf"][leaves[0]])]
        for t in range(len(leaves) - 1):
            for a in range(1, k + 1):
                T[(1, nhasv[(leaves[t], a)])] = nhasv[(leaves[t + 1], inp["leaf"][leaves[t + 1]])]
        for u in range(n):
            if children[u]:
                v1, v2 = children[u]
                for a in range(1, k + 1):
                    T[(u + 2, nhasv[(v1, a)])] = ehasv[(v1, u, a)]
                    T[(u + 2, nhasv[(v2, a)])] = ehasv[(v2, u, a)]
                for b1 in range(1, k + 1):
                    for b2 in range(1, k + 1):
                        T[(ehasv[(v1, u, b1)], ehasv[(v2, u, b2)])] = nhasv[(u, inp["func"][u][(b1, b2)])]
        return T

    return m, leaves, arcs, nhasv, ehasv, used_type, make_TI


def closure_T(T, m):
    cl = {1}
    changed = True
    while changed:
        changed = False
        items = list(cl)
        for x in items:
            for y in items:
                z = T.get((x, y), 1)
                if z not in cl:
                    cl.add(z)
                    changed = True
    return cl


def eval_dag(n, children, inp):
    vals = {}
    for u in topo_order(range(n), children):
        if not children[u]:
            vals[u] = inp["leaf"][u]
        else:
            vals[u] = inp["func"][u][tuple(vals[c] for c in children[u])]
    return vals


def check_lemma4():
    # 1) Exhaustive closure verification on ALL 64 inputs of Pi_2(k=2), m=22 (and padded m=25!)
    n, root, children = make_pyramid(2)
    k = 2
    for m_pad in [22, 25]:
        m, leaves, arcs, nhasv, ehasv, used_type, make_TI = build_wehr_gen_map(n, root, children, k, m=m_pad)
        # All 2^2 leaf combos * 2^4 root-table combos = 64 inputs
        count = 0
        for l1 in [1, 2]:
            for l2 in [1, 2]:
                for fvals in itertools.product([1, 2], repeat=4):
                    func0 = {
                        (1, 1): fvals[0], (1, 2): fvals[1],
                        (2, 1): fvals[2], (2, 2): fvals[3],
                    }
                    inp = {"leaf": {1: l1, 2: l2}, "func": {0: func0}}
                    vals = eval_dag(n, children, inp)
                    T = make_TI(inp)
                    cl = closure_T(T, m)
                    expected_cl = set(range(1, n + 2))
                    for u in range(n):
                        expected_cl.add(nhasv[(u, vals[u])])
                    for (v, u) in arcs:
                        expected_cl.add(ehasv[(v, u, vals[v])])
                    assert cl == expected_cl
                    assert (m in cl) == (vals[root] == 1)
                    count += 1
        assert count == 64

    # 2) Construct a nondeterministic accepting-path closure-incremental GEN[22] BP B
    #    WITH q_start in Q_dummy, a DUMMY CYCLE, and NONDETERMINISTIC DUMMY BRANCHES!
    #    Run Lemma 4's exact B -> B' bypassing transformation and verify on all 64 inputs!
    m, leaves, arcs, nhasv, ehasv, used_type, make_TI = build_wehr_gen_map(n, root, children, k, m=22)
    # States of B:
    #   q0 (start, dummy Type-i (1,1)->2) --2--> q_cyc1 (dummy unused (m,m)->1) --1--> q_cyc2 (dummy Type-i (1,2)->3) --3--> q_l1
    #   and q_cyc2 --3--> q_cyc1 (DUMMY CYCLE!)
    #   q_l1 (Type-ii (1,4) -> <1, l1>) --<1,a1>--> q_e1(a1) (dummy Type-iii (2, <1,a1>) -> <1->0, a1>)
    #   q_e1(a1) --<1->0,a1>--> q_root(a1, a2) (nondet guess a2! Type-iv (<1->0,a1>, <2->0,a2>) -> <0, f0(a1,a2)>)
    #   q_root(a1, a2) --<0,1>--> q_l2(a1, a2) (Type-ii (1, <1,a1>) -> <2, l2>) --<2,a2>--> ACCEPT
    B_query = {}
    B_edges = {}
    sid = {}

    def gid(key):
        if key not in sid:
            sid[key] = len(sid)
        return sid[key]

    q0 = gid(("start",))
    q_cyc1 = gid(("cyc1",))
    q_cyc2 = gid(("cyc2",))
    q_l1 = gid(("l1",))
    q_acc = gid(("ACCEPT",))

    B_query[q0] = (1, 1)  # Type i -> 2
    B_query[q_cyc1] = (m, m)  # Unused -> 1
    B_query[q_cyc2] = (1, 2)  # Type i -> 3
    B_query[q_l1] = (1, n + 1)  # Type ii -> <1, l1>
    B_edges[q0] = [(2, q_cyc1), (5, q_acc)]  # dead label 5 edge!
    B_edges[q_cyc1] = [(1, q_cyc2)]
    B_edges[q_cyc2] = [(3, q_l1), (3, q_cyc1)]  # dummy cycle + forward!
    B_edges[q_l1] = []

    for a1 in [1, 2]:
        q_e1 = gid(("e1", a1))
        B_query[q_e1] = (2, nhasv[(1, a1)])  # Type iii -> <1->0, a1>
        B_edges[q_e1] = []
        B_edges[q_l1].append((nhasv[(1, a1)], q_e1))
        for a2 in [1, 2]:
            q_r = gid(("root", a1, a2))
            q_l2 = gid(("l2", a1, a2))
            B_query[q_r] = (ehasv[(1, 0, a1)], ehasv[(2, 0, a2)])  # Type iv -> <0, f0(a1,a2)>
            B_query[q_l2] = (1, nhasv[(1, a1)])  # Type ii -> <2, l2>
            B_edges[q_e1].append((ehasv[(1, 0, a1)], q_r))
            B_edges[q_r] = [(nhasv[(0, 1)], q_l2)]
            B_edges[q_l2] = [(nhasv[(2, a2)], q_acc)]

    S_B = len(sid)

    # Apply Lemma 4 exact transformation B -> B' (Case 2: q0 in Q_dummy!)
    Q_keep = {q_acc}
    for q, var in B_query.items():
        t = used_type.get(var, ("unused", 1))
        if t[0] in ("ii", "iv"):
            Q_keep.add(q)
    Q_dummy = set(range(S_B)) - Q_keep
    assert q0 in Q_dummy

    # Active dummy adjacency
    dummy_adj = {q: [] for q in Q_dummy}
    for q in Q_dummy:
        if q not in B_query:
            continue
        t = used_type.get(B_query[q], ("unused", 1))
        active_lbl = t[1]
        for lbl, nxt in B_edges.get(q, []):
            if lbl == active_lbl:
                dummy_adj[q].append(nxt)

    def reach_dummy(r):
        if r in Q_keep:
            return {r}
        vis = {r}
        dq = deque([r])
        found = set()
        while dq:
            cur = dq.popleft()
            for nxt in dummy_adj.get(cur, []):
                if nxt in Q_keep:
                    found.add(nxt)
                elif nxt not in vis:
                    vis.add(nxt)
                    dq.append(nxt)
        return found

    assert q_acc not in reach_dummy(q0)
    bp_prime = NTBP(n, root, children, k)
    bp_prime.start = q0
    bp_prime.accept = q_acc
    bp_prime.query[q0] = ("leaf", leaves[0])
    bp_prime.edges[q0] = [(b, qp) for b in range(1, k + 1) for qp in sorted(reach_dummy(q0))]

    for q in Q_keep - {q_acc}:
        t = used_type[B_query[q]]
        if t[0] == "ii":
            leaf_u = t[1]
            bp_prime.query[q] = ("leaf", leaf_u)
            bp_prime.edges[q] = []
            for lbl, r in B_edges.get(q, []):
                for b in range(1, k + 1):
                    if lbl == nhasv[(leaf_u, b)]:
                        for qp in sorted(reach_dummy(r)):
                            bp_prime.edges[q].append((b, qp))
        else:
            _, u, args = t
            bp_prime.query[q] = ("int", u, args)
            bp_prime.edges[q] = []
            for lbl, r in B_edges.get(q, []):
                for b in range(1, k + 1):
                    if lbl == nhasv[(u, b)]:
                        for qp in sorted(reach_dummy(r)):
                            bp_prime.edges[q].append((b, qp))

    S_Bp = len(Q_keep) + 1
    assert S_Bp <= S_B

    # Exhaustively verify B' on ALL 64 inputs of Pi_2(2): exact equivalence + thriftiness!
    for l1 in [1, 2]:
        for l2 in [1, 2]:
            for fvals in itertools.product([1, 2], repeat=4):
                inp = {
                    "leaf": {1: l1, 2: l2},
                    "func": {0: {(1, 1): fvals[0], (1, 2): fvals[1], (2, 1): fvals[2], (2, 2): fvals[3]}},
                }
                vals = eval_dag(n, children, inp)
                path = bp_prime.shortest_accepting_path(inp)
                if vals[root] == 1:
                    assert path is not None
                    assert bp_prime.is_accepting_walk_thrifty(path, inp, vals)
                else:
                    assert path is None

    # 3) Also check Pi_3(k=2) (m=43) closure on all 32 constant-function inputs + root-flipped NOs
    n3, root3, children3 = make_pyramid(3)
    m3, _, arcs3, nhasv3, ehasv3, _, make_TI3 = build_wehr_gen_map(n3, root3, children3, 2)
    assert m3 == 43
    for assign in itertools.product([1, 2], repeat=5):
        vals = {0: 1, 1: assign[0], 2: assign[1], 3: assign[2], 4: assign[3], 5: assign[4]}
        inp = make_const_input(n3, children3, 2, vals)
        cl = closure_T(make_TI3(inp), m3)
        assert m3 in cl
        vals_no = dict(vals)
        vals_no[0] = 2
        inp_no = make_const_input(n3, children3, 2, vals_no)
        cl_no = closure_T(make_TI3(inp_no), m3)
        assert m3 not in cl_no
    print("LEMMA_4_GEN_REDUCTION_AND_DUMMY_BYPASS_PASS")


# =====================================================================
# LEMMA 5: Cook (1974) Disjoint Branch Paths in Pyramid Pi_h (h = 2..7)
# =====================================================================
def check_lemma5():
    for h in range(2, 8):
        # Enumerate ALL 2^{h-1} root-leaf paths gamma: c_1=1, c_{i+1} in {c_i, c_i+1}
        for bits in itertools.product([0, 1], repeat=h - 1):
            c = [1]
            for b in bits:
                c.append(c[-1] + b)
            gamma = [(i + 1, c[i]) for i in range(h)]
            gamma_set = set(gamma)
            all_sets = [gamma_set]
            for i in range(1, h):  # i in 1..h-1
                ci = c[i - 1]
                ci_next = c[i]
                if ci_next == ci + 1:
                    # left-branch: constant column ci for rows r = i+1..h
                    beta = [(r, ci) for r in range(i + 1, h + 1)]
                else:
                    # right-branch: constant diagonal r - j = i - ci -> j = ci + r - i
                    beta = [(r, ci + r - i) for r in range(i + 1, h + 1)]
                # Verify valid downward path in Pi_h and connects to (i, ci)
                assert all(1 <= j <= r <= h for (r, j) in beta)
                assert beta[0] in ((i + 1, ci), (i + 1, ci + 1)) and beta[0] != (i + 1, ci_next)
                for idx in range(len(beta) - 1):
                    r1, j1 = beta[idx]
                    r2, j2 = beta[idx + 1]
                    assert r2 == r1 + 1 and j2 in (j1, j1 + 1)
                beta_set = set(beta)
                for prev in all_sets:
                    assert beta_set.isdisjoint(prev), f"Overlap in Pi_{h} for bits={bits}!"
                all_sets.append(beta_set)
            assert len(all_sets) == h
    print("LEMMA_5_PYRAMID_DISJOINT_PATHS_PASS")


# =====================================================================
# THEOREMS 1, 2, 3: Exact Integer Inequalities & Parameter Checks
# =====================================================================
def check_integer_bounds():
    # 1) Elementary factorial inequality 3^r * r! > r^r for r = 1..200
    fact = 1
    pow3 = 1
    for r in range(1, 201):
        fact *= r
        pow3 *= 3
        assert pow3 * fact > r ** r

    # 2) Exact Theorem 1 contradiction across Pyramid Pi_h (h = 10..200)
    for h in [10, 25, 50, 100, 200]:
        n = h * (h + 1) // 2
        p = h
        T = math.isqrt(p - 1)
        assert T * T <= p - 1 < (T + 1) * (T + 1)
        k = ceil_div(6 * n, T)
        assert k * T >= 6 * n
        # Verify for EVERY hypothetical 1 <= D such that 2*D <= T - 1, contradiction holds!
        for D in range(1, (T - 1) // 2 + 1):
            R = ceil_div(p - 1, 2 * D)
            assert R >= T + 1 and R <= n - 1
            # Check exact integer inequality: k^R > 2^{2D} * C(n-1, R)
            assert k ** R > (1 << (2 * D)) * math.comb(n - 1, R)
    print("THEOREM_1_2_3_INTEGER_INEQUALITIES_PASS")


def main():
    ast_audit_self()
    check_lemma2()
    check_lemma1_lemma3()
    check_lemma4()
    check_lemma5()
    check_integer_bounds()
    print("ALL WEHR-1101.2705 VERIFICATIONS PASSED")


if __name__ == "__main__":
    main()
