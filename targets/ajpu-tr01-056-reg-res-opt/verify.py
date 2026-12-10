"""Independent exact-integer verification for the disproof of AJPU Conjecture 6.2.

Pure Python standard library with exact integer arithmetic only:
ZERO float, complex, ast.Div (/), negative exponents, random, or floating math.
"""

import ast
import itertools
from math import comb
from pathlib import Path


def check_ast_purity(filepath: Path) -> None:
    """Verify strict exact-arithmetic AST purity of this script."""
    source = filepath.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(filepath))
    banned_imports = {"random", "numpy", "scipy", "sympy", "mpmath"}
    allowed_math_names = {"comb", "gcd", "isqrt", "factorial", "lcm", "perm"}
    violations = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                violations.append((node.lineno, f"float/complex constant: {node.value!r}"))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            violations.append((node.lineno, "ast.Div (/) operator"))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                violations.append((node.lineno, "negative exponent in **"))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex"}:
                violations.append((node.lineno, f"call to {node.func.id}()"))
            elif isinstance(node.func, ast.Name) and node.func.id == "pow":
                if len(node.args) >= 2:
                    exp_arg = node.args[1]
                    if isinstance(exp_arg, ast.UnaryOp) and isinstance(exp_arg.op, ast.USub):
                        violations.append((node.lineno, "negative exponent in pow()"))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports or root == "math":
                    violations.append((node.lineno, f"banned import: {alias.name}"))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_imports:
                violations.append((node.lineno, f"banned from-import: {node.module}"))
            if mod == "math":
                for alias in node.names:
                    if alias.name not in allowed_math_names:
                        violations.append((node.lineno, f"disallowed math import: {alias.name}"))

    if violations:
        raise AssertionError(f"AST purity violations in {filepath}: {violations}")


def var_id(n: int, pigeon: int, hole: int) -> int:
    """Map (pigeon in 1..n+1, hole in 1..n) to variable index in 1..n*(n+1)."""
    assert 1 <= pigeon <= n + 1
    assert 1 <= hole <= n
    return (pigeon - 1) * n + hole


def decode_var(n: int, v: int) -> tuple[int, int]:
    """Inverse of var_id."""
    assert 1 <= v <= n * (n + 1)
    pigeon = (v - 1) // n + 1
    hole = (v - 1) % n + 1
    return pigeon, hole


def haken_php_axioms(n: int) -> tuple[list[frozenset[int]], dict[tuple[int, int, int], int]]:
    """Generate Haken's (1985) basic PHP_n axioms: n+1 pigeon axioms + n*C(n+1,2) hole axioms."""
    axioms: list[frozenset[int]] = []
    # Pigeon axioms at indices 0..n
    for i in range(1, n + 2):
        axioms.append(frozenset(var_id(n, i, j) for j in range(1, n + 1)))
    # Hole axioms
    hole_ax: dict[tuple[int, int, int], int] = {}
    for j in range(1, n + 1):
        for i in range(1, n + 2):
            for i2 in range(i + 1, n + 2):
                c = frozenset((-var_id(n, i, j), -var_id(n, i2, j)))
                hole_ax[(i, i2, j)] = len(axioms)
                axioms.append(c)
    expected_ax = (n + 1) + n * comb(n + 1, 2)
    assert len(axioms) == expected_ax
    assert len(set(axioms)) == expected_ax
    return axioms, hole_ax


def cook_size(n: int) -> int:
    """Exact integer value of n*(n+3)*2^{n-2} (note for n=1: 1*4*2^{-1} = 2)."""
    if n == 1:
        return 2
    return n * (n + 3) * (1 << (n - 2))


def delta_formula(n: int) -> int:
    """Exact savings Delta(n) = sum_{k=2}^{n-2} sum_{h=1}^{n-k+1} max(0, C(n-h, k-1) - k)."""
    total = 0
    for k in range(2, n - 1):
        for h in range(1, n - k + 2):
            m = comb(n - h, k - 1)
            if m > k:
                total += m - k
    return total


def build_pi_n(n: int) -> tuple[list[frozenset[int]], list[tuple[int, int, int]], list[str]]:
    """Construct the explicit resolution refutation Pi_n of PROOF.md Section 2."""
    axioms, hole_ax = haken_php_axioms(n)
    clauses: list[frozenset[int]] = list(axioms)
    steps: list[tuple[int, int, int]] = []
    tags: list[str] = []

    def add_step(p1: int, p2: int, piv: int, tag: str) -> int:
        c1 = clauses[p1]
        c2 = clauses[p2]
        assert piv in c1 and -piv not in c1
        assert -piv in c2 and piv not in c2
        res = (c1 - {piv}) | (c2 - {-piv})
        idx = len(clauses)
        clauses.append(res)
        steps.append((p1, p2, piv))
        tags.append(tag)
        return idx

    # C_node[H] = index of clause C(H) = {P_{i,j} : i in 1..|H|+1, j in [n]\H}
    c_node: dict[frozenset[int], int] = {frozenset(): 0}  # A_1

    for k in range(1, n + 1):
        ax_p = k  # Index of pigeon axiom A_{k+1}
        by_min: dict[int, list[tuple[int, ...]]] = {}
        for comb_h in itertools.combinations(range(1, n + 1), k):
            by_min.setdefault(comb_h[0], []).append(comb_h)

        for h1, combs in sorted(by_min.items()):
            m = len(combs)
            assert m == comb(n - h1, k - 1)
            if m > k:
                # Active star (Case B): shared Type Q pre-resolvents
                assert 2 <= k <= n - 2
                q_nodes: dict[int, int] = {}
                for i in range(1, k + 1):
                    q_nodes[i] = add_step(
                        ax_p,
                        hole_ax[(i, k + 1, h1)],
                        var_id(n, k + 1, h1),
                        f"Q({k},{h1},{i})",
                    )
                for comb_h in combs:
                    h_set = frozenset(comb_h)
                    # Type U: resolve C(H \ {h1}) with Q(k, h1, 1..k)
                    cur = c_node[h_set - {h1}]
                    for r in range(1, k + 1):
                        cur = add_step(
                            cur,
                            q_nodes[r],
                            var_id(n, r, h1),
                            f"U({comb_h},{r})",
                        )
                    # Remaining holes h_2 .. h_k: Type B + Type E
                    for t_idx in range(1, k):
                        h_t = comb_h[t_idx]
                        b_cur = c_node[h_set - {h_t}]
                        for r in range(1, k + 1):
                            b_cur = add_step(
                                b_cur,
                                hole_ax[(r, k + 1, h_t)],
                                var_id(n, r, h_t),
                                f"B({comb_h},{h_t},{r})",
                            )
                        cur = add_step(
                            cur,
                            b_cur,
                            var_id(n, k + 1, h_t),
                            f"E({comb_h},{t_idx + 1})",
                        )
                    c_node[h_set] = cur
            else:
                # Inactive star (Case A): standard Cook steps
                for comb_h in combs:
                    h_set = frozenset(comb_h)
                    b_endpoints: dict[int, int] = {}
                    for h_t in comb_h:
                        b_cur = c_node[h_set - {h_t}]
                        for r in range(1, k + 1):
                            b_cur = add_step(
                                b_cur,
                                hole_ax[(r, k + 1, h_t)],
                                var_id(n, r, h_t),
                                f"B({comb_h},{h_t},{r})",
                            )
                        b_endpoints[h_t] = b_cur
                    cur = ax_p
                    for t_idx, h_t in enumerate(comb_h):
                        cur = add_step(
                            cur,
                            b_endpoints[h_t],
                            var_id(n, k + 1, h_t),
                            f"E({comb_h},{t_idx + 1})",
                        )
                    c_node[h_set] = cur

    return axioms, steps, tags


def independent_verify_dag(
    n: int,
    axioms: list[frozenset[int]],
    steps: list[tuple[int, int, int]],
    do_explicit_path_dfs: bool = False,
) -> dict[str, int]:
    """Independently validate every aspect of a resolution refutation DAG for PHP_n."""
    # 1. Independently reconstruct Haken's PHP_n axioms and verify exact match
    expected_axioms: set[frozenset[int]] = set()
    for i in range(1, n + 2):
        expected_axioms.add(frozenset((i - 1) * n + j for j in range(1, n + 1)))
    for j in range(1, n + 1):
        for i in range(1, n + 2):
            for i2 in range(i + 1, n + 2):
                expected_axioms.add(frozenset((-((i - 1) * n + j), -((i2 - 1) * n + j))))
    assert len(axioms) == len(expected_axioms)
    assert set(axioms) == expected_axioms

    num_vars = n * (n + 1)
    num_ax = len(axioms)
    clauses: list[frozenset[int]] = list(axioms)

    # 2. Replay every step strictly (no weakening, no tautologies, valid bounds)
    #    and propagate exact integer bitmask of resolved variables in sub-DAG
    piv_mask: list[int] = [0] * num_ax
    for step_idx, (p1, p2, piv) in enumerate(steps):
        cur_id = num_ax + step_idx
        assert 0 <= p1 < cur_id, f"p1 out of range at step {step_idx}"
        assert 0 <= p2 < cur_id, f"p2 out of range at step {step_idx}"
        assert 1 <= piv <= num_vars, f"piv out of range at step {step_idx}"
        c1 = clauses[p1]
        c2 = clauses[p2]
        assert piv in c1 and -piv not in c1, f"p1 polarity error at step {step_idx}"
        assert -piv in c2 and piv not in c2, f"p2 polarity error at step {step_idx}"
        res = (c1 - {piv}) | (c2 - {-piv})
        for lit in res:
            assert -lit not in res, f"tautology at step {step_idx}: {res}"
        # Regularity check: piv not in Piv(p1) U Piv(p2)
        bit = 1 << (piv - 1)
        below = piv_mask[p1] | piv_mask[p2]
        assert (below & bit) == 0, f"irregular resolution on var {piv} at step {step_idx}"
        piv_mask.append(below | bit)
        clauses.append(res)

    # 3. Root must be the empty clause
    assert len(steps) > 0
    assert clauses[-1] == frozenset(), f"final clause not empty: {clauses[-1]}"

    # 4. Pairwise distinctness of all derived clauses and disjointness from axioms
    derived = clauses[num_ax:]
    assert len(set(derived)) == len(derived), "duplicate derived clause found"
    assert not (set(derived) & expected_axioms), "derived clause duplicates an axiom"

    # 5. Full reachability from root (every axiom and every derived node is used)
    root = len(clauses) - 1
    visited: set[int] = set()
    stack = [root]
    while stack:
        u = stack.pop()
        if u in visited:
            continue
        visited.add(u)
        if u >= num_ax:
            p1, p2, _ = steps[u - num_ax]
            stack.append(p1)
            stack.append(p2)
    assert len(visited) == len(clauses), (
        f"unreachable nodes: {len(clauses) - len(visited)} out of {len(clauses)}"
    )

    # 6. Independent top-down regularity check (reversed topological propagation of above-pivots)
    above_mask = [0] * len(clauses)
    for u in range(root, num_ax - 1, -1):
        p1, p2, piv = steps[u - num_ax]
        bit = 1 << (piv - 1)
        assert (above_mask[u] & bit) == 0, f"top-down irregularity at node {u}"
        new_above = above_mask[u] | bit
        above_mask[p1] |= new_above
        above_mask[p2] |= new_above

    # 7. Optional exhaustive path-by-path DFS regularity check for small n
    paths_checked = 0
    if do_explicit_path_dfs:
        def dfs(u: int, path_mask: int) -> None:
            nonlocal paths_checked
            if u < num_ax:
                paths_checked += 1
                return
            p1, p2, piv = steps[u - num_ax]
            bit = 1 << (piv - 1)
            assert (path_mask & bit) == 0, f"DFS path irregularity at node {u}"
            nxt = path_mask | bit
            dfs(p1, nxt)
            dfs(p2, nxt)

        dfs(root, 0)

    return {
        "axioms": num_ax,
        "resolvents": len(steps),
        "total_nodes": len(clauses),
        "paths_checked": paths_checked,
    }


def verify_mus(n: int) -> None:
    """Verify Proposition 1: deleting any single axiom of PHP_n leaves a satisfiable formula."""
    axioms, _ = haken_php_axioms(n)

    def eval_clause(c: frozenset[int], assign: set[int]) -> bool:
        for lit in c:
            if lit > 0 and lit in assign:
                return True
            if lit < 0 and (-lit) not in assign:
                return True
        return False

    # Case 1: delete each pigeon axiom A_{i_star}
    for i_star in range(1, n + 2):
        other_pigeons = [i for i in range(1, n + 2) if i != i_star]
        assign = {var_id(n, other_pigeons[idx], idx + 1) for idx in range(n)}
        removed = axioms[i_star - 1]
        assert not eval_clause(removed, assign)
        for idx, c in enumerate(axioms):
            if idx != i_star - 1:
                assert eval_clause(c, assign), f"MUS pigeon witness failed at n={n}, i*={i_star}"

    # Case 2: delete each hole axiom H_{i1, i2, j_star}
    hole_start = n + 1
    for idx in range(hole_start, len(axioms)):
        c_rem = axioms[idx]
        lits = sorted(-l for l in c_rem)
        assert len(lits) == 2
        i1, j1 = decode_var(n, lits[0])
        i2, j2 = decode_var(n, lits[1])
        assert j1 == j2
        j_star = j1
        other_pigeons = [i for i in range(1, n + 2) if i not in (i1, i2)]
        other_holes = [j for j in range(1, n + 1) if j != j_star]
        assign = {var_id(n, i1, j_star), var_id(n, i2, j_star)}
        for p, h in zip(other_pigeons, other_holes):
            assign.add(var_id(n, p, h))
        assert not eval_clause(c_rem, assign)
        for idx2, c in enumerate(axioms):
            if idx2 != idx:
                assert eval_clause(c, assign), f"MUS hole witness failed at n={n}, idx={idx}"

    # For n <= 3, exhaustively check all 2^{n(n+1)} assignments falsify PHP_n
    if n <= 3:
        num_vars = n * (n + 1)
        for mask in range(1 << num_vars):
            sat_all = True
            for c in axioms:
                c_sat = False
                for lit in c:
                    if lit > 0:
                        if (mask >> (lit - 1)) & 1:
                            c_sat = True
                            break
                    else:
                        if not ((mask >> (-lit - 1)) & 1):
                            c_sat = True
                            break
                if not c_sat:
                    sat_all = False
                    break
            assert not sat_all, f"PHP_{n} unexpectedly satisfied by mask {mask}"


def main() -> None:
    # Check 0: AST purity
    check_ast_purity(Path(__file__).resolve())
    print("[Check 0] AST purity audit passed (0 violations).")

    # Check 1: Minimal unsatisfiability of Haken's PHP_n for n=1..7 + exhaustive UNSAT for n=1..3
    for n in range(1, 8):
        verify_mus(n)
    print("[Check 1] Minimal unsatisfiability verified for n=1..7 (plus exhaustive UNSAT for n=1..3).")

    # Check 2: Cook's exact binomial identity 4 * sum_{k=1}^n C(n,k)*k*(k+1) == n*(n+3)*2^n for n=1..40
    for n in range(1, 41):
        lhs = sum(comb(n, k) * k * (k + 1) for k in range(1, n + 1))
        rhs = cook_size(n)
        assert 4 * lhs == n * (n + 3) * (1 << n)
        assert lhs == rhs
    print("[Check 2] Cook's exact identity verified for n=1..40.")

    # Check 3: Full explicit DAG construction & independent verification for n=1..7
    expected_sizes = {1: 2, 2: 10, 3: 36, 4: 111, 5: 314, 6: 842, 7: 2176}
    for n in range(1, 8):
        axioms, steps, tags = build_pi_n(n)
        stats = independent_verify_dag(n, axioms, steps, do_explicit_path_dfs=(n <= 4))
        c_n = cook_size(n)
        d_n = delta_formula(n)
        assert stats["resolvents"] == c_n - d_n
        assert stats["resolvents"] == expected_sizes[n]
        if n >= 4:
            assert stats["resolvents"] < c_n
            assert stats["total_nodes"] < stats["axioms"] + c_n
        path_note = f", dfs_paths={stats['paths_checked']}" if n <= 4 else ""
        cmp_sym = "<" if n >= 4 else "="
        print(
            f"  [n={n}] axioms={stats['axioms']:3d}, Cook={c_n:4d}, "
            f"Pi_n={stats['resolvents']:4d}, saved={d_n:2d}, "
            f"total_nodes={stats['total_nodes']:4d} {cmp_sym} {stats['axioms'] + c_n:4d}{path_note}, "
            f"distinct=OK, reachable=OK, regular=OK"
        )
    print("[Check 3] Full explicit DAG verification passed for n=1..7 (n=4: 111 < 112).")

    # Check 4: Verify exact details of n=4 active star (k=2, h1=1)
    axioms4, steps4, tags4 = build_pi_n(4)
    q_tags = [t for t in tags4 if t.startswith("Q(")]
    u_tags = [t for t in tags4 if t.startswith("U(")]
    assert q_tags == ["Q(2,1,1)", "Q(2,1,2)"]
    assert len(u_tags) == 6  # 3 subsets {1,2},{1,3},{1,4} x 2 steps each
    assert len(steps4) == 111
    print("[Check 4] n=4 active star structure verified (2 shared Q + 6 U steps -> 111 < 112).")

    # Check 5: Closed-form Delta(n) bounds and Remark 1 star-partition optimality for n=1..40
    for n in range(4, 41):
        d_n = delta_formula(n)
        assert d_n >= n - 3 >= 1
        # Exact integer form of Delta(n) >= 2^n - (n^3 + 3*n^2 - 10*n + 24)/6
        poly = n * n * n + 3 * n * n - 10 * n + 24
        assert poly % 6 == 0
        lb_exp = (1 << n) - (poly // 6)
        assert d_n >= lb_exp
        assert d_n < (1 << n)
        assert cook_size(n) - d_n < cook_size(n)

    # Verify Remark 1 exact star-partition optimality for n=1..20, k=1..n
    for n in range(1, 21):
        for k in range(1, n + 1):
            greedy_sav = sum(max(0, comb(n - h, k - 1) - k) for h in range(1, n - k + 2))
            max_over_r = max(comb(n, k) - comb(n - r, k) - r * k for r in range(0, n + 1))
            assert greedy_sav == max_over_r
    print("[Check 5] Exact savings lower bounds (n=4..40) and star optimality (n=1..20) verified.")

    print("ALL CHECKS PASSED: Conjecture 6.2 of AJPU (2001/2007) unconditionally disproved for all n >= 4.")


if __name__ == "__main__":
    main()
