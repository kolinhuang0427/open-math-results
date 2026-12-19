"""Independent exact-arithmetic verifier for targets/duchene-1208.0722-directed-vertex-nimg.

Written strictly from arXiv:1208.0722v1 (v6.tex L74-78, L135-137) and PROOF.md
without reading verify.py or notes/.
Uses exact integer/Boolean arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/duchene-1208.0722-directed-vertex-nimg/notes/check_c_chk_1.py
"""

import ast
import collections
import itertools
import pathlib
import random


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


def eval_tqbf_even(n, clauses):
    """Exact evaluation of E x_0 A x_1 E x_2 A x_3 ... bigwedge clauses.
    n must be even >= 2. Each clause is a list of (var_idx, pos_bool).
    """
    assert n >= 2 and n % 2 == 0

    def rec(idx, assign):
        if idx == n:
            for cl in clauses:
                if not any((assign[v] == 1 if pos else assign[v] == 0) for v, pos in cl):
                    return False
            return True
        if idx % 2 == 0:
            # Exists
            return rec(idx + 1, assign + (0,)) or rec(idx + 1, assign + (1,))
        else:
            # Forall
            return rec(idx + 1, assign + (0,)) and rec(idx + 1, assign + (1,))

    return rec(0, ())


def build_reduction(n, clauses):
    """Exact PROOF.md Section 2 reduction."""
    assert n >= 2 and n % 2 == 0
    if not clauses:
        # C_3
        adj = {0: {1}, 1: {2}, 2: {0}}
        return adj, 0, {"type": "C3"}
    if any(len(cl) == 0 for cl in clauses):
        # C_4
        adj = {0: {1}, 1: {2}, 2: {3}, 3: {0}}
        return adj, 0, {"type": "C4"}

    m = len(clauses)
    names = ["c", "cp", "RET"]
    for i in range(n):
        names.extend([f"a_{i}", f"t_{i}", f"f_{i}", f"d_{i}", f"e_{i}", f"p_{i}", f"q_{i}", f"r_{i}", f"s_{i}"])
    for j in range(m):
        names.append(f"C_{j}")
    idx = {nm: k for k, nm in enumerate(names)}
    adj = {k: set() for k in range(len(names))}

    def add_arc(u, v):
        adj[idx[u]].add(idx[v])

    add_arc("c", "cp")
    add_arc("RET", "a_0")
    for i in range(n):
        nxt_a = f"a_{i + 1}" if i + 1 < n else "c"
        add_arc(f"a_{i}", f"t_{i}")
        add_arc(f"a_{i}", f"f_{i}")
        add_arc(f"t_{i}", f"d_{i}")
        add_arc(f"d_{i}", nxt_a)
        add_arc(f"f_{i}", f"e_{i}")
        add_arc(f"e_{i}", nxt_a)
        add_arc(f"t_{i}", f"p_{i}")
        add_arc(f"p_{i}", f"q_{i}")
        add_arc(f"q_{i}", f"f_{i}")
        add_arc(f"f_{i}", f"r_{i}")
        add_arc(f"r_{i}", f"s_{i}")
        add_arc(f"s_{i}", f"t_{i}")
        add_arc(f"t_{i}", "RET")
        add_arc(f"f_{i}", "RET")
    for j, cl in enumerate(clauses):
        add_arc("cp", f"C_{j}")
        for v, pos in cl:
            add_arc(f"C_{j}", f"t_{v}" if pos else f"f_{v}")
    return adj, idx["a_0"], {"type": "main", "idx": idx, "names": names}


def check_oriented_sc(adj):
    nv = len(adj)
    # Simple oriented digraph: no self-loops, no 2-cycles, outdeg >= 1
    for u, nb in adj.items():
        assert u not in nb, f"self-loop at {u}"
        assert len(nb) >= 1, f"outdeg 0 at {u}"
        for v in nb:
            assert u not in adj[v], f"2-cycle {u} <-> {v}"
    # Strongly connected: BFS from every vertex
    for src in range(nv):
        vis = {src}
        q = collections.deque([src])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in vis:
                    vis.add(v)
                    q.append(v)
        assert len(vis) == nv, f"not strongly connected from {src}"


def solve_vertex_nimg_unit(adj, start_u, init_mask=None):
    """Exact minimax solver for w === 1 Directed Vertex NimG (remove-then-move, 0 kept, starting at 0 loses).
    bit i == 1 means w(i) == 1; bit i == 0 means w(i) == 0.
    """
    if init_mask is None:
        init_mask = (1 << len(adj)) - 1
    memo = {}

    def win(u, mask):
        if not ((mask >> u) & 1):
            return False
        nb = adj[u]
        if not nb:
            return False
        key = (u, mask)
        if key in memo:
            return memo[key]
        nmask = mask & ~(1 << u)
        for v in nb:
            if not win(v, nmask):
                memo[key] = True
                return True
        memo[key] = False
        return False

    return win(start_u, init_mask), memo


def main():
    check_ast_clean()

    # 1. Exact edge cases (incl. m=0 C_3, empty clause C_4, tautological, duplicate lit, unused var, 1-lit)
    edge_cases = [
        ("m=0 (C_3, True)", 2, []),
        ("empty clause (C_4, False)", 2, [[]]),
        ("n=2 single pos x0 (True)", 2, [[(0, True)]]),
        ("n=2 single pos x1 (False)", 2, [[(1, True)]]),
        ("n=2 tautology x1 v ~x1 (True)", 2, [[(1, True), (1, False)]]),
        ("n=2 dup lit x0 v x0 (True)", 2, [[(0, True), (0, True)]]),
        ("n=2 x0<->x1 (False)", 2, [[(0, True), (1, False)], [(0, False), (1, True)]]),
        ("n=2 x0 v ~x1, x0 v x1 (True)", 2, [[(0, True), (1, False)], [(0, True), (1, True)]]),
        ("n=4 unused x1,x2,x3 (True)", 4, [[(0, True)]]),
        ("n=4 EA_x2==x0 (True)", 4, [[(0, True), (2, False)], [(0, False), (2, True)]]),
        ("n=4 EA_x3==x0 (False)", 4, [[(0, True), (3, False)], [(0, False), (3, True)]]),
        ("n=4 x0=x2 & x1=x3? no E x2=x1 (True)", 4, [[(1, True), (2, False)], [(1, False), (2, True)]]),
    ]
    for name, n, cls in edge_cases:
        want = eval_tqbf_even(n, cls)
        adj, start, meta = build_reduction(n, cls)
        check_oriented_sc(adj)
        if meta["type"] == "main":
            assert len(adj) == 9 * n + len(cls) + 3
            arc_count = sum(len(nb) for nb in adj.values())
            assert arc_count <= 14 * n + 2 + len(cls) + sum(len(c) for c in cls)
        got, _ = solve_vertex_nimg_unit(adj, start)
        assert got == want, f"{name}: got {got}, want {want}"
        print(f"  {name:38s}: TQBF={want}, NimG={got} PASS")

    # Note the minor off-by-one on PROOF.md L44: |E| == 14n + 2 + m + sum|C_j| (for distinct literals)
    adj_chk, _, _ = build_reduction(2, [[(0, True)]])
    exact_arcs = sum(len(nb) for nb in adj_chk.values())
    assert exact_arcs == 14 * 2 + 2 + 1 + 1
    print(f"  Arc-count exact check (n=2, m=1, |C|=1): |E|={exact_arcs} (= 14n + 2 + m + sum|C_j|)")

    # 2. Explicit Claim 1(1), Claim 1(2), and Claim 3 checks on n=2, clauses=[[x0 v x1]]
    adj, start, meta = build_reduction(2, [[(0, True), (1, True)]])
    idx = meta["idx"]
    full = (1 << len(adj)) - 1
    # Claim 1(1): at t_0 with w(a_0)=0, moving to RET loses (RET -> a_0 wins for opponent)
    m_c1 = full & ~(1 << idx["a_0"])
    win_ret, _ = solve_vertex_nimg_unit(adj, idx["RET"], m_c1 & ~(1 << idx["t_0"]))
    assert win_ret is True
    # Claim 1(2): at t_0, moving to p_0 loses immediately (p_0 -> q_0 -> f_0 -> r_0 -> s_0 -> t_0)
    win_p0, _ = solve_vertex_nimg_unit(adj, idx["p_0"], m_c1 & ~(1 << idx["t_0"]))
    assert win_p0 is True
    # Claim 3: from c' with x0=0, x1=0 (w(f_0)=0, w(f_1)=0, w(t_0)=1, w(t_1)=1), E loses!
    m_false = full
    for nm in ("a_0", "f_0", "e_0", "a_1", "f_1", "e_1", "c"):
        m_false &= ~(1 << idx[nm])
    win_c_false, _ = solve_vertex_nimg_unit(adj, idx["cp"], m_false)
    # Wait: at c', it's forall's turn, so win_c_false == True means forall wins (exists loses)!
    assert win_c_false is True
    # With x0=1, x1=0 (w(t_0)=0, w(f_1)=0), exists wins at c' (forall loses)!
    m_true = full
    for nm in ("a_0", "t_0", "d_0", "a_1", "f_1", "e_1", "c"):
        m_true &= ~(1 << idx[nm])
    win_c_true, _ = solve_vertex_nimg_unit(adj, idx["cp"], m_true)
    assert win_c_true is False
    print("  Explicit Claim 1(1), Claim 1(2), and Claim 3 checks: PASS")

    # 3. 300 random n=2 QBFs (exhaustive minimax)
    rng = random.Random(20261217)
    n2_true = n2_false = 0
    for _ in range(300):
        m = rng.randint(1, 5)
        clauses = []
        for _ in range(m):
            k = rng.randint(1, 3)
            clauses.append([(rng.randrange(2), rng.randrange(2) == 1) for _ in range(k)])
        want = eval_tqbf_even(2, clauses)
        adj, start, _ = build_reduction(2, clauses)
        check_oriented_sc(adj)
        got, _ = solve_vertex_nimg_unit(adj, start)
        assert got == want
        if want:
            n2_true += 1
        else:
            n2_false += 1
    print(f"  Random n=2 QBFs (300 instances: {n2_true} True, {n2_false} False): PASS")

    # 4. 100 random n=4 QBFs (1..3 clauses of length 2..4; exact minimax)
    # Note: in Phase 1, each of 4 var gadgets has only 2 sensible moves (t_i/f_i) plus immediate suicide moves,
    # so memoized exact minimax over all legal moves terminates super fast!
    n4_true = n4_false = 0
    for _ in range(100):
        m = rng.randint(1, 3)
        clauses = []
        for _ in range(m):
            k = rng.randint(2, 4)
            vs = rng.sample(range(4), min(k, 4))
            clauses.append([(v, rng.randrange(2) == 1) for v in vs])
        want = eval_tqbf_even(4, clauses)
        adj, start, _ = build_reduction(4, clauses)
        got, _ = solve_vertex_nimg_unit(adj, start)
        assert got == want
        if want:
            n4_true += 1
        else:
            n4_false += 1
    print(f"  Random n=4 QBFs (100 instances: {n4_true} True, {n4_false} False): PASS")

    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
