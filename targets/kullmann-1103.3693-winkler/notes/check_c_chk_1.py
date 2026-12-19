"""Independent exact-arithmetic verifier for targets/kullmann-1103.3693-winkler.

Written strictly from arXiv:1103.3693v1 (main.tex) and COUNTEREXAMPLE.md without reading verify.py or notes/.
Uses exact integer/tuple arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/kullmann-1103.3693-winkler/notes/check_c_chk_1.py
"""

import ast
import collections
import itertools
import pathlib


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


def dist_matrix_k_ab(a, b):
    n = a + b
    adj = [set() for _ in range(n)]
    for i in range(a):
        for j in range(a, n):
            adj[i].add(j)
            adj[j].add(i)
    D = []
    for src in range(n):
        dist = [-1] * n
        dist[src] = 0
        q = collections.deque([src])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert all(d >= 0 for d in dist)
        D.append(tuple(dist))
    return tuple(D)


def clash_count(c1, c2):
    """Generalized clause vectors in prod_v (D_v u {None}). None = absent (*)."""
    return sum(1 for a, b in zip(c1, c2) if a is not None and b is not None and a != b)


def exists_realization(D, dom_sizes):
    """Exhaustive search for ANY generalized multi-clause-set H with domain sizes dom_sizes and CM(H) == D."""
    m = len(D)
    r = len(dom_sizes)
    # Build alphabet per coordinate: [None, 0, 1, ..., d-1]
    alphs = [[None] + list(range(d)) for d in dom_sizes]
    all_vecs = list(itertools.product(*alphs))
    # Canonicalize H_1: first nonzero/non-None value in each coord is 0 (by value relabeling)
    # In fact, fix H_1 over [None, 0] only!
    h1_cands = list(itertools.product([None, 0], repeat=r))
    # Filter symmetry: require H_1[j] == 0 or None, and backtrack H_2..H_m
    def bt(chosen, cands_per_slot):
        idx = len(chosen)
        if idx == m:
            return chosen
        # Pick candidates matching distances to all previously chosen clauses
        if idx == 0:
            pool = h1_cands
        else:
            pool = cands_per_slot[idx]
        for v in pool:
            # Prune by checking remaining slots still have >= 1 compatible vector
            ok = True
            next_cands = {}
            for nxt in range(idx + 1, m):
                want = D[idx][nxt]
                rem = [w for w in cands_per_slot[nxt] if clash_count(v, w) == want]
                if not rem:
                    ok = False
                    break
                next_cands[nxt] = rem
            if ok:
                res = bt(chosen + [v], next_cands)
                if res is not None:
                    return res
        return None

    # Initialize cands_per_slot for idx=0
    for h1 in h1_cands:
        init = {}
        ok = True
        for nxt in range(1, m):
            want = D[0][nxt]
            rem = [w for w in all_vecs if clash_count(h1, w) == want]
            if not rem:
                ok = False
                break
            init[nxt] = rem
        if ok:
            res = bt([h1], init)
            if res is not None:
                return res
    return None


def main():
    check_ast_clean()

    # 1. Verify K_{2,3} counterexample F directly
    D23 = dist_matrix_k_ab(2, 3)
    assert D23 == (
        (0, 2, 1, 1, 1),
        (2, 0, 1, 1, 1),
        (1, 1, 0, 2, 2),
        (1, 1, 2, 0, 2),
        (1, 1, 2, 2, 0),
    )
    # 0 = positive, 1 = negative, None = absent
    F = [
        (0, 0, None, None),
        (1, 1, None, None),
        (0, 1, None, None),
        (1, 0, 0, 0),
        (1, 0, 1, 1),
    ]
    assert len(set(F)) == 5
    # Check no pure literals (each var has both 0 and 1)
    for vi in range(4):
        vals = {c[vi] for c in F if c[vi] is not None}
        assert vals == {0, 1}
    # Check CM(F) == D23
    cm = tuple(tuple(clash_count(F[i], F[j]) for j in range(5)) for i in range(5))
    assert cm == D23
    # Deficiency of F and strict subset F0 = {C1, C2, C3}
    delta_F = len(F) - sum(1 for vi in range(4) if any(c[vi] is not None for c in F))
    F0 = F[:3]
    delta_F0 = len(F0) - sum(1 for vi in range(4) if any(c[vi] is not None for c in F0))
    assert delta_F == 1 and delta_F0 == 1
    # Check matching autarky phi = {x3: 1 (lit 0), x4: 0 (lit 1)}: touches {C4, C5},
    # C4 has lit 0 at x3 (sat by x3=1), C5 has lit 1 at x4 (sat by x4=0)
    assert F[3][2] == 0 and F[4][3] == 1
    assert all(c[2] is None and c[3] is None for c in F0)
    print("  K_{2,3} counterexample F (CM=D, no pure, delta(F)=delta(F0)=1, autarky): PASS")

    # 2. Exhaustive proof: NO generalized multi-clause-set with rd <= 3 realizes D(K_{2,3})
    for doms in ((2,), (3,), (4,), (2, 2), (3, 2), (2, 2, 2)):
        rd = sum(d - 1 for d in doms)
        assert rd <= 3
        sol = exists_realization(D23, doms)
        assert sol is None, f"Unexpected realization for {doms}: {sol}"
        print(f"  No generalized multi-clause-set for D(K_{{2,3}}) with domains {doms} (rd={rd}): PASS")

    # 3. Also verify K_{2,4} Boolean counterexample (rd_min^{bool} = 5, delta = 1)
    D24 = dist_matrix_k_ab(2, 4)
    F24 = [
        (0, 0, None, None, None),
        (1, 1, None, None, None),
        (0, 1, None, None, None),
        (1, 0, 0, 0, 0),
        (1, 0, 1, 1, 0),
        (1, 0, 1, 0, 1),
    ]
    cm24 = tuple(tuple(clash_count(F24[i], F24[j]) for j in range(6)) for i in range(6))
    # Wait: check (4,5): clash x3,x4 = 2; (4,6): clash x3,x5 = 2; (5,6): clash x4,x5 = 2!
    assert cm24 == D24
    assert exists_realization(D24, (2, 2, 2, 2)) is None
    print("  Bonus K_{2,4} Boolean counterexample (delta=1, no Boolean rd<=4 realization): PASS")
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
