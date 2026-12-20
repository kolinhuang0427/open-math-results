"""Zero-float, pure-stdlib verifier for targets/adamus-0711.4394-long-cycle-conjecture.

Run: .venv/bin/python -B -W error -u targets/adamus-0711.4394-long-cycle-conjecture/verify.py
"""

import ast
import itertools


def ast_self_audit(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "itertools"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed import-from: {node.module}"
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Disallowed ast.Div at line {node.lineno}")
        elif isinstance(node, ast.Pow):
            raise AssertionError(f"Disallowed ast.Pow at line {node.lineno}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"pow", "float", "complex"}:
                raise AssertionError(f"Disallowed call {node.func.id} at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in {"float", "complex"}, f"Disallowed {tname} literal at line {node.lineno}"
        elif isinstance(node, ast.Name) and node.id in {"float", "complex"}:
            raise AssertionError(f"Disallowed name {node.id} at line {node.lineno}")


def build_adj(n: int, edges: list[tuple[int, int]]) -> list[int]:
    adj = [0] * n
    seen = set()
    for u, v in edges:
        assert 0 <= u < v < n, f"Invalid edge {(u, v)}"
        assert (u, v) not in seen, f"Duplicate edge {(u, v)}"
        seen.add((u, v))
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def is_2connected(n: int, adj: list[int]) -> bool:
    if n < 3:
        return False
    full = (1 << n) - 1
    for skip in range(n):
        start = 1 if skip == 0 else 0
        seen = (1 << start) | (1 << skip)
        stack = [start]
        while stack:
            u = stack.pop()
            rem = adj[u] & ~seen
            while rem:
                b = rem & -rem
                seen |= b
                stack.append(b.bit_length() - 1)
                rem ^= b
        if seen != full:
            return False
    return True


def is_bipartite(n: int, adj: list[int]) -> bool:
    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            rem = adj[u]
            while rem:
                b = rem & -rem
                v = b.bit_length() - 1
                rem ^= b
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    stack.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def all_cycle_lengths(n: int, adj: list[int]) -> list[int]:
    lengths: set[int] = set()
    for s in range(n):
        stack = [(s, 1 << s, 1)]
        while stack:
            u, vis, ln = stack.pop()
            if ln >= 3 and ((adj[u] >> s) & 1):
                lengths.add(ln)
            rem = adj[u] & ~vis
            while rem:
                b = rem & -rem
                v = b.bit_length() - 1
                rem ^= b
                if v > s:
                    stack.append((v, vis | b, ln + 1))
    return sorted(lengths)


def check_counterexample(name: str, n: int, k: int, edges: list[tuple[int, int]], expected_cycles: list[int], expected_min_sum: int) -> None:
    target_len = n - k
    assert n >= 3 and n not in (5, 7)
    assert 2 * k < n
    adj = build_adj(n, edges)
    assert is_2connected(n, adj), f"{name}: not 2-connected"
    bip = is_bipartite(n, adj)
    assert not (bip and (target_len % 2 == 1)), f"{name}: triggers bipartite-odd exception"
    assert not bip, f"{name}: expected non-bipartite"

    degs = [adj[i].bit_count() for i in range(n)]
    non_adj_sums = [
        degs[i] + degs[j]
        for i in range(n)
        for j in range(i + 1, n)
        if not ((adj[i] >> j) & 1)
    ]
    assert non_adj_sums, f"{name}: complete graph"
    min_sum = min(non_adj_sums)
    assert min_sum == expected_min_sum, f"{name}: expected min_sum={expected_min_sum}, got {min_sum}"
    assert min_sum >= target_len, f"{name}: degree-sum bound failed"

    clens = all_cycle_lengths(n, adj)
    assert clens == expected_cycles, f"{name}: expected cycles {expected_cycles}, got {clens}"
    assert target_len not in clens, f"{name}: unexpectedly contains cycle of length {target_len}"
    print(
        f"  [REFUTED] {name}: n={n}, k={k}, L={target_len}, |E|={len(edges)}, "
        f"degs={degs}, min_nonadj_sum={min_sum}>={target_len}, bip={bip}, cycles={clens}"
    )


def main() -> None:
    ast_self_audit(__file__)
    print("AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow)")

    print("=== Suite 1: Explicit counterexamples to Adamus Conjecture (0711.4394) ===")
    g6_edges = [(0, 1), (0, 5), (1, 3), (1, 5), (2, 4), (2, 5), (3, 4)]
    check_counterexample("G_6 (Thm 1, minimal)", 6, 2, g6_edges, [3, 5, 6], 4)

    h41_edges = [
        (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
        (0, 5), (0, 6), (4, 5), (4, 6), (5, 6),
        (1, 7), (4, 7),
    ]
    check_counterexample("H(4,1) (Thm 2a)", 8, 3, h41_edges, [3, 4, 6, 7, 8], 5)

    g42_edges = h41_edges + [(1, 8), (4, 8), (7, 8)]
    check_counterexample("G_{4,2} (Thm 2b, strict 6>5)", 9, 4, g42_edges, [3, 4, 6, 7, 8, 9], 6)

    b1 = [p for p in itertools.combinations([0, 1, 2, 3, 4], 2) if p != (0, 1)]
    b2 = [p for p in itertools.combinations([0, 5, 6, 7, 8], 2) if p != (0, 5)]
    h52_edges = sorted(b1 + b2 + [(1, 9), (9, 10), (5, 10)])
    check_counterexample("H(5,2) (Thm 2c)", 11, 5, h52_edges, [3, 4, 5, 7, 8, 9, 10, 11], 6)

    print("=== Suite 2: Sanity controls (excluded C_5, C_7; k=1 holds on G_6) ===")
    c5 = [(i, (i + 1) % 5) for i in range(4)] + [(0, 4)]
    assert all_cycle_lengths(5, build_adj(5, c5)) == [5]
    c7 = [(i, (i + 1) % 7) for i in range(6)] + [(0, 6)]
    assert all_cycle_lengths(7, build_adj(7, c7)) == [7]
    assert 5 in all_cycle_lengths(6, build_adj(6, g6_edges))
    print("  C_5 cycles=[5], C_7 cycles=[7], G_6 at k=1 has C_5 [PASS]")
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
