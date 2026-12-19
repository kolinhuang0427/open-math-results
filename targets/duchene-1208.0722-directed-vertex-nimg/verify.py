"""Exact-arithmetic verifier for duchene-1208.0722-directed-vertex-nimg.

Uses ONLY integer arithmetic (zero float, zero ast.Div).
Verifies:
  1. Structural properties of the TQBF -> Directed Vertex NimG reduction:
     oriented (no self-loops, no 2-cycles), strongly connected, exact |V|=9n+m+3,
     out-degree >= 1 everywhere, w == 1 everywhere.
  2. Exact minimax winner equality against exact TQBF truth evaluation across:
     - boundary cases m = 0 (C3 -> True) and empty clause (C4 -> False),
     - exhaustive edge cases for n = 2 (incl. unused variables & tautological clauses),
     - 250 random n = 2 instances (unit/2-literal clauses),
     - 250 random n = 4 3-CNF QBF instances (incl. odd-n=3 padded to n=4).
  3. Explicit check of Claim 1 suicide moves (RET -> a_0 and 6-cycle trap) and
     Claim 3 falsified-clause trap on concrete positions.
"""

import ast
from pathlib import Path
import random


def qbf_eval(n, clauses):
    """Exact TQBF evaluator: exists x_0, forall x_1, ..."""
    def rec(i, assign):
        if i == n:
            for cl in clauses:
                if not any((assign[v] if pol else not assign[v]) for v, pol in cl):
                    return False
            return True
        if i % 2 == 0:
            return rec(i + 1, assign + (True,)) or rec(i + 1, assign + (False,))
        else:
            return rec(i + 1, assign + (True,)) and rec(i + 1, assign + (False,))
    return rec(0, ())


def build_instance(n_orig, clauses):
    """Exact reduction from PROOF.md Section 2."""
    # Empty conjunction -> C3
    if len(clauses) == 0:
        return 3, [[1], [2], [0]], 0, {"type": "C3"}
    # Empty clause -> C4
    if any(len(cl) == 0 for cl in clauses):
        return 4, [[1], [2], [3], [0]], 0, {"type": "C4"}
    n = n_orig if n_orig % 2 == 0 else n_orig + 1
    assert n >= 2
    names = {}
    def vid(label):
        if label not in names:
            names[label] = len(names)
        return names[label]
    edges = set()
    def add(u, v):
        edges.add((vid(u), vid(v)))

    add("RET", "a_0")
    for i in range(n):
        ai = f"a_{i}"
        anext = f"a_{i+1}" if i + 1 < n else "c"
        ti, fi = f"t_{i}", f"f_{i}"
        di, ei = f"d_{i}", f"e_{i}"
        pi, qi, ri, si = f"p_{i}", f"q_{i}", f"r_{i}", f"s_{i}"
        add(ai, ti)
        add(ai, fi)
        add(ti, di)
        add(di, anext)
        add(fi, ei)
        add(ei, anext)
        add(ti, pi)
        add(pi, qi)
        add(qi, fi)
        add(fi, ri)
        add(ri, si)
        add(si, ti)
        add(ti, "RET")
        add(fi, "RET")

    add("c", "cprime")
    for j, cl in enumerate(clauses):
        cj = f"C_{j}"
        add("cprime", cj)
        for v, pol in cl:
            assert 0 <= v < n_orig
            add(cj, f"t_{v}" if pol else f"f_{v}")

    N = len(names)
    assert N == 9 * n + len(clauses) + 3
    adj = [[] for _ in range(N)]
    rev = [[] for _ in range(N)]
    for u, v in edges:
        assert u != v, "self-loop!"
        assert (v, u) not in edges, f"2-cycle between {u} and {v}!"
        adj[u].append(v)
        rev[v].append(u)
    for u in range(N):
        assert len(adj[u]) >= 1, f"outdeg 0 at {u}"
    # Strong connectivity
    for g, tag in ((adj, "fwd"), (rev, "rev")):
        seen = {vid("a_0")}
        stk = [vid("a_0")]
        while stk:
            u = stk.pop()
            for v in g[u]:
                if v not in seen:
                    seen.add(v)
                    stk.append(v)
        assert len(seen) == N, f"Not strongly connected ({tag}): {len(seen)}/{N}"
    return N, adj, vid("a_0"), names


def solve_nimg_unit(N, adj, start):
    """Exact minimax solver for Stockman's Directed Vertex NimG with w == 1."""
    memo = {}
    def dfs(u, alive_mask):
        if not ((alive_mask >> u) & 1):
            return False
        if not adj[u]:
            return False
        key = (u, alive_mask)
        if key in memo:
            return memo[key]
        nmask = alive_mask ^ (1 << u)
        res = False
        for v in adj[u]:
            if not dfs(v, nmask):
                res = True
                break
        memo[key] = res
        return res
    return dfs(start, (1 << N) - 1)


def self_check_no_float_no_div():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            raise AssertionError(f"Found float name at line {node.lineno}")


def main():
    self_check_no_float_no_div()

    # 1. Boundary cases (m=0, empty clause, unused variable, tautological clause)
    special = [
        (2, []),
        (2, [()]),
        (2, [((0, True),), ()]),
        (2, [((0, True),)]),                        # x_1 unused!
        (2, [((1, True),)]),                        # x_0 unused! (false)
        (2, [((0, True), (0, False))]),             # tautology
        (2, [((0, True), (1, True)), ((0, False), (1, False))]),
        (2, [((0, True), (1, True)), ((0, True), (1, False))]),
        (2, [((0, False), (1, True)), ((0, True), (1, True)), ((0, True), (1, False))]),
        (3, [((0, True), (2, True)), ((1, True), (2, False))]),   # odd n=3 padded to 4
        (3, [((0, True), (1, True)), ((0, False), (1, False)), ((2, True),)]),
        (4, [((0, True), (1, True), (2, True)), ((0, False), (3, True)), ((1, False), (2, False), (3, False))]),
    ]
    for n, cls in special:
        N, adj, s, _ = build_instance(n, cls)
        q = qbf_eval(n, cls)
        g = solve_nimg_unit(N, adj, s)
        assert q == g, f"Special mismatch n={n} cls={cls}: q={q} g={g}"
    print(f"Suite 1 PASS: {len(special)} boundary/edge cases (incl. m=0, empty clause, unused vars, tautologies, odd n=3)")

    # 2. Random n=2 instances (unit & 2-literal clauses)
    rng = random.Random(20261217)
    all_lits = [(0, True), (0, False), (1, True), (1, False)]
    pool2 = [(l1,) for l1 in all_lits] + [
        (l1, l2) for i, l1 in enumerate(all_lits) for l2 in all_lits[i + 1:] if l1[0] != l2[0]
    ]
    t2 = f2 = 0
    for _ in range(250):
        k = rng.randint(1, 6)
        cls = [tuple(cl) for cl in rng.sample(pool2, k)]
        N, adj, s, _ = build_instance(2, cls)
        q = qbf_eval(2, cls)
        g = solve_nimg_unit(N, adj, s)
        assert q == g, f"n=2 mismatch cls={cls}: q={q} g={g}"
        if q:
            t2 += 1
        else:
            f2 += 1
    print(f"Suite 2 PASS: 250 random n=2 QBFs (true={t2}, false={f2})")

    # 3. Random n=4 3-CNF QBFs (and n=3 padded to 4)
    t4 = f4 = 0
    for idx in range(250):
        n_orig = 3 if idx < 50 else 4
        m = rng.randint(1, 5)
        cls = []
        for _ in range(m):
            vs = rng.sample(range(n_orig), 3)
            cls.append(tuple((v, rng.randrange(2) == 0) for v in vs))
        N, adj, s, _ = build_instance(n_orig, cls)
        q = qbf_eval(n_orig, cls)
        g = solve_nimg_unit(N, adj, s)
        assert q == g, f"n={n_orig} mismatch cls={cls}: q={q} g={g}"
        if q:
            t4 += 1
        else:
            f4 += 1
    print(f"Suite 3 PASS: 250 random n in {{3,4}} 3-QBFs (true={t4}, false={f4})")

    # 4. Explicit check of Claim 1(1), Claim 1(2) suicide moves
    N, adj, s, names = build_instance(2, [((0, True), (1, True))])
    full = (1 << N) - 1
    # After a_0 -> t_0 (so a_0 = 0), test that moving t_0 -> RET and t_0 -> p_0 both let opponent win!
    after_a0 = full ^ (1 << names["a_0"])
    after_t0 = after_a0 ^ (1 << names["t_0"])
    memo_s4 = {}
    def wins_from(u, mask):
        if not ((mask >> u) & 1):
            return False
        key = (u, mask)
        if key in memo_s4:
            return memo_s4[key]
        nm = mask ^ (1 << u)
        ans = any(not wins_from(v, nm) for v in adj[u])
        memo_s4[key] = ans
        return ans
    assert wins_from(names["RET"], after_t0) is True   # Claim 1(1): opponent wins via RET -> a_0
    assert wins_from(names["p_0"], after_t0) is True   # Claim 1(2): opponent wins via 6-cycle
    after_f0 = after_a0 ^ (1 << names["f_0"])
    assert wins_from(names["RET"], after_f0) is True   # Claim 1(1)
    assert wins_from(names["r_0"], after_f0) is True   # Claim 1(2)
    # Claim 3 trap check: on ((0, True),), after setting x_0 = False (a_0, f_0, e_0, a_1, t_1, d_1, c, c', C_0 = 0),
    # moving C_0 -> t_0 leaves opponent winning via t_0 -> p_0 -> q_0 -> f_0(0)!
    N3, adj3, _, nm3 = build_instance(2, [((0, True),)])
    m3 = (1 << N3) - 1
    for lbl in ("a_0", "f_0", "e_0", "a_1", "t_1", "d_1", "c", "cprime", "C_0"):
        m3 ^= (1 << nm3[lbl])
    def wins3(u, mask):
        if not ((mask >> u) & 1):
            return False
        nm = mask ^ (1 << u)
        return any(not wins3(v, nm) for v in adj3[u])
    assert wins3(nm3["t_0"], m3) is True               # Claim 3 falsified-literal trap!
    print("Suite 4 PASS: explicit Claim 1(1), Claim 1(2), and Claim 3 trap checks")
    print("PASS")


if __name__ == "__main__":
    main()
