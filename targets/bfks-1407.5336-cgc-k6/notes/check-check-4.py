"""Independent pure-stdlib zero-float verifier for targets/bfks-1407.5336-cgc-k6.

Written directly from PROOF.md and arXiv:1407.5336v1 TeX sources BEFORE reading
finder's verify.py. Pure int, AST-verified zero float and zero ast.Div.
"""

import ast
from collections import deque


def build_G(n_vars, clauses):
    """Build simple undirected graph G_phi exactly per PROOF.md §1.

    clauses: list of lists of (var_idx, is_pos), each 1 <= len <= 3,
             no literal duplicated within a clause, each literal <= 2 occurrences.
    Returns (adj, edges, meta).
    """
    m = len(clauses)
    assert n_vars >= 1 and m >= 1
    adj = {}
    edges = set()

    def add_v(u):
        if u not in adj:
            adj[u] = set()

    def add_e(u, v):
        assert u != v, f"Self-loop {u}"
        add_v(u)
        add_v(v)
        e = (u, v) if u < v else (v, u)
        assert e not in edges, f"Parallel edge {e}"
        edges.add(e)
        adj[u].add(v)
        adj[v].add(u)

    # 1. Start-lock & variable gadget
    for a, b in [("a1", "a2"), ("a2", "a3"), ("a1", "a3"), ("a3", "u5"), ("a3", "a4"), ("a4", "v"), ("a0", "v")]:
        add_e(a, b)
    for i in range(n_vars):
        xi, nxi = f"x{i}", f"nx{i}"
        add_e("v", xi)
        add_e("v", nxi)
        add_e(xi, nxi)

    # 2. Clause chain P_2 & degree-3 literal copies
    for j in range(m):
        cj = f"c{j}"
        for s in ("s1", "s2", "s3"):
            add_e(cj, s)
    add_e("a0", "p0b")
    add_e("p0b", "c0")
    add_e("a0", "c0")
    for j in range(1, m):
        add_e(f"c{j-1}", f"p{j}a")
        add_e(f"p{j}a", f"p{j}b")
        add_e(f"p{j}b", f"c{j}")
        add_e(f"p{j}a", f"c{j}")
    lit_copies = []
    for j, cl in enumerate(clauses):
        assert 1 <= len(cl) <= 3
        for r, (vi, pos) in enumerate(cl):
            lv = f"l_{j}_{r}"
            lam = f"x{vi}" if pos else f"nx{vi}"
            add_e(lv, "v")
            add_e(lv, lam)
            add_e(lv, f"c{j}")
            lit_copies.append((lv, j, r, lam))

    # 3. One-way valve F
    for a, b in [
        (f"c{m-1}", "fpre0"), ("fpre0", "fpre"),
        ("fpre", "fa"), ("fa", "f0"),
        ("fpre", "fd"), ("fd", "fd2"), ("fd2", "f0"),
        ("fpre", "fb"), ("fb", "fb2"), ("fb2", "fc"), ("fb", "fc"), ("fc", "f0"),
    ]:
        add_e(a, b)

    # 4. Target gadget RIGHT
    for a, b in [
        ("f0", "e1a"), ("e1a", "e1b"), ("e1b", "s1"),
        ("f0", "e2"), ("e2", "s2"),
        ("f0", "e3a"), ("e3a", "e3b"), ("e3b", "s3"), ("e3a", "s3"),
        ("f0", "u5"), ("f0", "d1u5"), ("d1u5", "u5"), ("f0", "q2a"), ("q2a", "d2u5"), ("d2u5", "u5"),
        ("f0", "u1"), ("u1", "t"),
        ("s1", "u2"), ("u2", "t"),
        ("s1", "u3"), ("s2", "u3"), ("u3", "t"),
        ("s1", "u4"), ("s2", "u4"), ("s3", "u4"), ("u4", "t"),
        ("u5", "t"),
    ]:
        add_e(a, b)

    return adj, edges, lit_copies


def components_without(adj, banned):
    rem = set(adj.keys()) - set(banned)
    comps = []
    seen = set()
    for s in sorted(rem):
        if s in seen:
            continue
        comp = {s}
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w in rem and w not in comp:
                    comp.add(w)
                    q.append(w)
        seen |= comp
        comps.append(comp)
    return comps


def run_connected_first_fit(adj, order):
    assert len(order) == len(adj) and set(order) == set(adj.keys())
    colored = {}
    for idx, u in enumerate(order):
        if idx > 0:
            assert any(w in colored for w in adj[u]), f"Ordering disconnected at {idx}: {u}"
        used = {colored[w] for w in adj[u] if w in colored}
        c = 1
        while c in used:
            c += 1
        colored[u] = c
    # Double-check properness
    for u, nbs in adj.items():
        for w in nbs:
            assert colored[u] != colored[w]
    return colored


def build_completeness_order(n_vars, clauses, assignment):
    m = len(clauses)
    order = ["a1", "a2", "a3", "a4", "v"]
    for i in range(n_vars):
        if assignment[i]:
            order.extend([f"x{i}", f"nx{i}"])
        else:
            order.extend([f"nx{i}", f"x{i}"])
    for j, cl in enumerate(clauses):
        for r in range(len(cl)):
            order.append(f"l_{j}_{r}")
    order.extend(["a0", "p0b", "c0"])
    for j in range(1, m):
        order.extend([f"p{j}a", f"p{j}b", f"c{j}"])
    order.extend(["fpre0", "fpre", "fa", "fd", "fd2", "fb", "fb2", "fc", "f0"])
    order.extend([
        "e1a", "e1b", "s1", "e2", "s2", "e3a", "e3b", "s3",
        "u2", "u3", "u4", "u1", "d1u5", "q2a", "d2u5", "u5", "t",
    ])
    return order


def check_invariants_and_separators(adj, n_vars, clauses, lit_copies):
    m = len(clauses)
    exp_v = 31 + 2 * n_vars + 3 * m + sum(len(cl) for cl in clauses)
    assert len(adj) == exp_v
    assert len(components_without(adj, set())) == 1  # connected

    # Degree bounds required by Claim 1
    big_allowed = {"v", "f0", "t", "u5", "s1", "s2", "s3"} | {f"c{j}" for j in range(m)}
    for u, nbs in adj.items():
        if u not in big_allowed:
            assert len(nbs) <= 4, f"Unexpected deg > 4 at {u}: {len(nbs)}"
    assert len(adj["v"]) == 2 + 2 * n_vars + sum(len(cl) for cl in clauses)
    assert all(len(adj[w]) <= 4 for w in adj["v"])
    assert adj["f0"] == {"fa", "fd2", "fc", "e1a", "e2", "e3a", "u1", "d1u5", "q2a", "u5"}
    assert all(len(adj[w]) <= 3 for w in adj["f0"] if w != "u5")
    assert adj["t"] == {"u1", "u2", "u3", "u4", "u5"}
    assert adj["u5"] == {"a3", "d1u5", "d2u5", "f0", "t"}
    assert adj["a3"] == {"a1", "a2", "a4", "u5"}
    assert all(len(adj[w]) <= 2 for w in adj["a3"] if w != "u5")
    assert {u: len(adj[u]) for u in ["u1", "u2", "u3", "u4", "u5"]} == {"u1": 2, "u2": 2, "u3": 3, "u4": 4, "u5": 5}
    assert {u: len(adj[u]) for u in ["d1u5", "d2u5", "a3", "t"]} == {"d1u5": 2, "d2u5": 2, "a3": 4, "t": 5}
    c_set = {f"c{j}" for j in range(m)}
    assert adj["s1"] - c_set == {"e1b", "u2", "u3", "u4"}
    assert adj["s2"] - c_set == {"e2", "u3", "u4"}
    assert adj["s3"] - c_set == {"e3a", "e3b", "u4"}
    for j in range(m):
        assert all(len(adj[w]) <= 3 for w in adj[f"c{j}"] - {"s1", "s2", "s3"})

    # All exact cutset separations used in Claims 1, 3, 4!
    def check_isolated(banned, expected_sets):
        comps = components_without(adj, banned)
        for es in expected_sets:
            # Verify es is a union of connected components (zero edges to V \ (banned U es))
            covered = set()
            for comp in comps:
                if comp & es:
                    assert comp <= es, f"Removing {banned} did not separate {es}: leaked via {comp - es}"
                    covered |= comp
            assert covered == es

    # Claim 1 (incl. our L100 catch: {f0, u5} splits {d1u5} and {q2a, d2u5} separately!)
    check_isolated({"f0", "u5"}, [{"d1u5"}, {"q2a", "d2u5"}])
    # Claim 3(1), 3(2), 3(3), 3(4)
    check_isolated({"a3"}, [{"a1", "a2"}])
    check_isolated({"f0", "s1"}, [{"e1a", "e1b"}])
    check_isolated({"f0", "s2"}, [{"e2"}])
    check_isolated({"f0", "s3"}, [{"e3a", "e3b"}])
    check_isolated({"fpre", "f0"}, [{"fa", "fd", "fd2", "fb", "fb2", "fc"}])
    check_isolated({f"c{m-1}", "f0"}, [{"fpre0", "fpre", "fa", "fd", "fd2", "fb", "fb2", "fc"}])
    check_isolated({"a4", "u5"}, [{"a1", "a2", "a3"}])
    check_isolated({"v", "u5"}, [{"a1", "a2", "a3", "a4"}])
    # Claim 4
    check_isolated({"c0", "v"}, [{"a0", "p0b"}])
    for j in range(1, m):
        check_isolated({f"c{j-1}", f"c{j}"}, [{f"p{j}a", f"p{j}b"}])
    for lv, j, r, lam in lit_copies:
        assert adj[lv] == {"v", lam, f"c{j}"}


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    suite = [
        (1, [[(0, True)]], [True]),
        (2, [[(0, True)], [(0, False), (1, True)]], [True, True]),
        (3, [[(0, True), (1, True)], [(0, False), (2, True)], [(1, False), (2, False)]], [False, True, False]),
        (
            4,
            [
                [(0, True), (1, False), (2, True)],
                [(0, False), (1, True), (3, True)],
                [(2, False), (3, False), (0, True)],
                [(1, True), (2, False), (3, False)],
            ],
            [True, True, False, False],
        ),
    ]
    for n_vars, clauses, asgn in suite:
        # Check assignment really satisfies
        for cl in clauses:
            assert any((asgn[vi] if pos else not asgn[vi]) for vi, pos in cl)
        adj, _, lit_copies = build_G(n_vars, clauses)
        check_invariants_and_separators(adj, n_vars, clauses, lit_copies)
        order = build_completeness_order(n_vars, clauses, asgn)
        col = run_connected_first_fit(adj, order)
        assert col["a1"] == 1 and col["a2"] == 2 and col["a3"] == 3 and col["a4"] == 1 and col["v"] == 2
        assert col["f0"] == 4 and col["s1"] == 1 and col["s2"] == 2 and col["s3"] == 3
        assert col["u5"] == 5 and col["t"] == 6
        for j in range(len(clauses)):
            assert col[f"c{j}"] == 4
        print(f"OK n={n_vars}, m={len(clauses)}, |V|={len(adj)}: all invariants/cutsets & exact 6-coloring verified")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
