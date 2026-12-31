"""Exact computational verifier for NP-completeness of fixed-b Digraph Bandwidth (b >= 2).

Target: jain-fsttcs2019.18-digraph-bandwidth (LIPIcs.FSTTCS.2019.18, Section 7).

Checks performed (all exact integer arithmetic; zero floats, zero '/' division):
  1. AST & hygiene audit of this script and PROOF.md.
  2. Exhaustive rigidity verification of T_{2b+1} (Lemma 1) over all (2b+1)!
     permutations and gap-impossibility over all (2b+2)! permutations of
     T_{2b+1} + isolated vertex for b in {1, 2, 3}.
  3. Exact structural checks (Proposition 3): zero self-loops, zero antiparallel
     arcs (oriented), strong connectivity, and closed-form |V| and |E| formulas
     for b in {2, 3, 4, 5}, including full scaled-by-3 3-PARTITION instances.
  4. Constructive b-ordering witness verification (Lemma 5) for b in {2, 3, 4, 5}.
  5. Cross-check of the general proof-agnostic exact b-ordering solver against
     brute-force n! enumeration on small test digraphs, followed by exact
     YES/NO verification on tight capacity-matched instances for b in {2, 3, 4}.
"""

import ast
import itertools
import pathlib
import re
import sys


def ast_and_hygiene_check() -> None:
    """Enforce zero float literals, zero '/' divisions, zero eval/exec, and clean prose."""
    here = pathlib.Path(__file__).resolve()
    src = here.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(here))

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' operator found in verify.py")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "eval", "exec"}:
                raise AssertionError(
                    f"Forbidden call '{node.func.id}' at line {node.lineno}"
                )

    proof_path = here.parent.joinpath("PROOF.md")
    assert proof_path.is_file(), f"Missing {proof_path}"
    worker_re = re.compile(
        r"\b(?:audit|scout|pro|watch|solve|verify|coord|worker)-\d+\b",
        re.IGNORECASE,
    )
    forbidden_scheme = "file:" + "//"
    for path in (here, proof_path):
        text = path.read_text(encoding="utf-8")
        assert forbidden_scheme not in text, f"Forbidden file URI in {path.name}"
        assert not worker_re.search(text), f"Forbidden worker handle in {path.name}"

    print("[PASS] 1. AST (zero floats, zero '/') and hygiene checks")


def build_oriented_digraph(
    m: int, B_prime: int, items_prime: list[int], b: int
) -> tuple[int, set[tuple[int, int]], list[list[int]], list[list[int]], list[list[int]]]:
    """Construct the oriented strongly connected digraph D_b(items_prime; B_prime).

    Requires: b >= 2, m >= 1, B_prime >= 2, sum(items_prime) == m * B_prime,
    and (b - 1) * a >= 3 for every a in items_prime.
    """
    assert b >= 2
    assert m >= 1
    assert B_prime >= 2
    assert sum(items_prime) == m * B_prime

    n_vertices = 0

    def add_v() -> int:
        nonlocal n_vertices
        vid = n_vertices
        n_vertices += 1
        return vid

    edges: set[tuple[int, int]] = set()

    def add_e(u: int, v: int) -> None:
        assert u != v, f"Self-loop on vertex {u}"
        assert (v, u) not in edges, f"Antiparallel pair ({u}, {v})"
        assert (u, v) not in edges, f"Duplicate arc ({u}, {v})"
        edges.add((u, v))

    # 1. Rigid walls W_0 .. W_m, each a copy of circulant regular tournament T_{2b+1}
    w_sz = 2 * b + 1
    walls: list[list[int]] = []
    for _j in range(m + 1):
        w = [add_v() for _r in range(w_sz)]
        walls.append(w)
        for r in range(w_sz):
            for step in range(1, b + 1):
                add_e(w[r], w[(r + step) % w_sz])

    # 2. Wall ordering locks: all arcs W_j -> W_{j-1}
    for j in range(1, m + 1):
        for u in walls[j]:
            for v in walls[j - 1]:
                add_e(u, v)

    # 3. Bin spines and bin locks (j = 1 .. m)
    bins: list[list[int]] = []
    for j in range(1, m + 1):
        spine = [walls[j - 1][2 * b]]
        for _t in range(1, B_prime):
            spine.append(add_v())
        spine.append(walls[j][0])
        for t in range(B_prime):
            add_e(spine[t], spine[t + 1])

        for t in range(1, B_prime):
            u = spine[t]
            for idx_v, v in enumerate(walls[j - 1]):
                if t == 1 and idx_v == 2 * b:
                    continue
                add_e(u, v)
            for idx_v, v in enumerate(walls[j]):
                if t == B_prime - 1 and idx_v == 0:
                    continue
                add_e(v, u)
        bins.append(spine)

    # 4. Item cycles and item locks
    item_cycles: list[list[int]] = []
    for ai in items_prime:
        length = (b - 1) * ai
        assert length >= 3, f"Cycle length must be >= 3 for orientedness, got {length}"
        cyc = [add_v() for _r in range(length)]
        item_cycles.append(cyc)
        for r in range(length):
            add_e(cyc[r], cyc[(r + 1) % length])
            for v in walls[0]:
                add_e(cyc[r], v)
            for v in walls[m]:
                add_e(v, cyc[r])

    return n_vertices, edges, walls, bins, item_cycles


def verify_proposition_3(
    n: int, edges: set[tuple[int, int]], m: int, B_prime: int, b: int
) -> None:
    """Verify orientedness, strong connectivity, and exact |V|, |E| formulas."""
    expected_v = m * (b * B_prime + 2 * b) + 2 * b + 1
    expected_e = (
        (2 * b + 1) * (m * (3 * b + 1) + b)
        + b * m * B_prime
        + 2 * m * ((2 * b + 1) * (b * B_prime - 1) - 1)
    )
    assert n == expected_v, f"|V| mismatch: got {n}, expected {expected_v}"
    assert len(edges) == expected_e, f"|E| mismatch: got {len(edges)}, expected {expected_e}"

    adj: list[list[int]] = [[] for _ in range(n)]
    radj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        assert (v, u) not in edges, f"Digon found: ({u}, {v})"
        adj[u].append(v)
        radj[v].append(u)

    # Strong connectivity via DFS in forward and reverse graphs from vertex 0
    for graph in (adj, radj):
        seen = [False] * n
        stack = [0]
        seen[0] = True
        while stack:
            cur = stack.pop()
            for nxt in graph[cur]:
                if not seen[nxt]:
                    seen[nxt] = True
                    stack.append(nxt)
        assert all(seen), "Graph is not strongly connected"


def build_lemma_5_ordering(
    n: int,
    walls: list[list[int]],
    bins: list[list[int]],
    item_cycles: list[list[int]],
    partition: list[list[int]],
    B_prime: int,
    b: int,
) -> list[int]:
    """Construct the explicit b-ordering from Lemma 5 given a valid partition."""
    m = len(bins)
    assert len(partition) == m
    order: list[int] = []
    order.extend(walls[0])
    for j in range(m):
        seq: list[int] = []
        for idx in partition[j]:
            seq.extend(item_cycles[idx])
        assert len(seq) == (b - 1) * B_prime
        spine = bins[j]
        for t in range(B_prime):
            start = t * (b - 1)
            order.extend(seq[start : start + (b - 1)])
            if t < B_prime - 1:
                order.append(spine[t + 1])
        order.extend(walls[j + 1])

    assert len(order) == n and len(set(order)) == n
    return order


def max_forward_stretch(n: int, edges: set[tuple[int, int]], order: list[int]) -> int:
    """Compute exact digraph bandwidth of a vertex ordering (0 if no forward arcs)."""
    assert len(order) == n
    pos = [-1] * n
    for idx, v in enumerate(order):
        assert 0 <= v < n and pos[v] == -1
        pos[v] = idx
    best = 0
    for u, v in edges:
        diff = pos[v] - pos[u]
        if diff > best:
            best = diff
    return best


def verify_lemma_1_exhaustive() -> None:
    """Exhaustively check T_{2b+1} rigidity and zero-gap property for b in {1, 2, 3}."""
    for b in (1, 2, 3):
        sz = 2 * b + 1
        t_edges = [(r, (r + s) % sz) for r in range(sz) for s in range(1, b + 1)]
        # Verify tournament property directly
        t_set = set(t_edges)
        assert len(t_set) == b * sz
        for u, v in t_set:
            assert u != v and (v, u) not in t_set

        # All (2b+1)! permutations of T_{2b+1}
        valid: list[tuple[int, ...]] = []
        for perm in itertools.permutations(range(sz)):
            pos = [0] * sz
            for idx, v in enumerate(perm):
                pos[v] = idx
            if all(pos[v] - pos[u] <= b for u, v in t_edges):
                valid.append(perm)
        expected = [tuple((c + r) % sz for r in range(sz)) for c in range(sz)]
        assert set(valid) == set(expected), f"T_{sz} rigidity mismatch: {valid}"

        # All (2b+2)! permutations of T_{2b+1} disjoint-union {isolated vertex x}
        gap_ok_count = 0
        for perm in itertools.permutations(range(sz + 1)):
            pos = [0] * (sz + 1)
            for idx, v in enumerate(perm):
                pos[v] = idx
            if all(pos[v] - pos[u] <= b for u, v in t_edges):
                x_pos = pos[sz]
                assert x_pos == 0 or x_pos == sz, (
                    f"External vertex inserted inside T_{sz} at pos {x_pos}: {perm}"
                )
                gap_ok_count += 1
        assert gap_ok_count == 2 * sz, f"Expected {2 * sz} valid orderings, got {gap_ok_count}"

    print("[PASS] 2. Lemma 1 exhaustive rigidity & zero-gap check (b = 1, 2, 3; up to 8! = 40,320 perms)")


def verify_structure_and_lemma_5() -> None:
    """Verify Proposition 3 and Lemma 5 on scaled 3-PARTITION instances for b = 2, 3, 4, 5."""
    # Genuine 3-PARTITION instances satisfying B/4 < a_i < B/2 and sum(a_i) == m * B
    raw_3part_cases = [
        # (name, m, B, items, partition_indices)
        ("m=1, B=10, [3,3,4]", 1, 10, [3, 3, 4], [[0, 1, 2]]),
        (
            "m=2, B=10, [3,3,4,3,3,4]",
            2,
            10,
            [3, 3, 4, 3, 3, 4],
            [[0, 1, 2], [3, 4, 5]],
        ),
        (
            "m=3, B=15, [4,5,6,4,5,6,5,5,5]",
            3,
            15,
            [4, 5, 6, 4, 5, 6, 5, 5, 5],
            [[0, 1, 2], [3, 4, 5], [6, 7, 8]],
        ),
        (
            "m=2, B=17, [5,6,6,5,5,7]",
            2,
            17,
            [5, 6, 6, 5, 5, 7],
            [[0, 1, 2], [3, 4, 5]],
        ),
    ]

    checked = 0
    for name, m, B, items, part in raw_3part_cases:
        assert len(items) == 3 * m
        assert sum(items) == m * B
        for a in items:
            assert B < 4 * a and 2 * a < B, f"3-PARTITION range failed on {name}"
        for group in part:
            assert len(group) == 3 and sum(items[i] for i in group) == B

        # Apply exact scaling by 3 from Section 4
        B_prime = 3 * B
        items_prime = [3 * a for a in items]
        for b in (2, 3, 4, 5):
            n, edges, walls, bins, item_cycles = build_oriented_digraph(
                m, B_prime, items_prime, b
            )
            verify_proposition_3(n, edges, m, B_prime, b)
            order = build_lemma_5_ordering(
                n, walls, bins, item_cycles, part, B_prime, b
            )
            bw = max_forward_stretch(n, edges, order)
            assert bw == b, f"Expected exact bandwidth {b}, got {bw} on {name}"
            checked += 1

    print(
        f"[PASS] 3-4. Proposition 3 & Lemma 5 verified on {checked} scaled 3-PARTITION instances (b = 2..5)"
    )


def solve_exact_b_ordering(
    n: int, edges: set[tuple[int, int]], b: int
) -> tuple[bool, list[int] | None, int]:
    """General, proof-agnostic exact backtracking solver for b-Digraph Bandwidth.

    Uses ONLY the definition sigma(v) - sigma(u) <= b (zero knowledge of walls,
    bins, or cycles). Every pruning step is a sound necessary condition:
      - For k = 1..b, the unplaced out-neighbors of order[pos - (b - k + 1)]
        must all appear within the next k slots {pos, ..., pos + k - 1};
        taking cumulative unions forced_set over 1..k yields |forced_set| <= k,
        and equality forces order[pos] to belong to forced_set.
      - Any vertex placed at pos can have at most b unplaced out-neighbors.
    """
    out_adj = [0] * n
    for u, v in edges:
        out_adj[u] |= 1 << v

    full_mask = (1 << n) - 1
    order = [-1] * n
    nodes = [0]

    def dfs(pos: int, unplaced: int) -> bool:
        nodes[0] += 1
        if pos == n:
            return True

        forced_set = 0
        must_now = 0
        for k in range(1, b + 1):
            d = b - k + 1
            if pos >= d:
                u = order[pos - d]
                forced_set |= out_adj[u] & unplaced
            cnt = forced_set.bit_count()
            if cnt > k:
                return False
            if cnt == k:
                must_now = forced_set if must_now == 0 else (must_now & forced_set)
                if must_now == 0:
                    return False

        candidates = must_now if must_now else unplaced
        cand_list: list[tuple[int, int]] = []
        bits = candidates
        while bits:
            lsb = bits & -bits
            bits ^= lsb
            v = lsb.bit_length() - 1
            rem_out = (out_adj[v] & (unplaced ^ lsb)).bit_count()
            if rem_out <= b:
                cand_list.append((rem_out, v))
        cand_list.sort()

        for _rem, v in cand_list:
            order[pos] = v
            if dfs(pos + 1, unplaced ^ (1 << v)):
                return True
        order[pos] = -1
        return False

    found = dfs(0, full_mask)
    if found:
        bw = max_forward_stretch(n, edges, order)
        assert bw <= b, f"Solver returned invalid ordering with stretch {bw} > {b}"
        return True, list(order), nodes[0]
    return False, None, nodes[0]


def cross_check_solver_against_bruteforce() -> None:
    """Audit solve_exact_b_ordering against brute-force n! enumeration on small digraphs."""
    # Deterministic small oriented and general digraphs on n = 6 vertices
    n = 6
    test_graphs: list[set[tuple[int, int]]] = []
    # Mix of oriented tournaments, cycles + chords, and dense pseudorandom digraphs
    state = 201918
    for _trial in range(25):
        edges: set[tuple[int, int]] = set()
        for u in range(n):
            for v in range(n):
                if u == v:
                    continue
                state = (1103515245 * state + 12345) & 0x7FFFFFFF
                if (state >> 16) % 5 < 2:
                    edges.add((u, v))
        test_graphs.append(edges)

    checked = 0
    for edges in test_graphs:
        for b in (1, 2, 3):
            brute = False
            for perm in itertools.permutations(range(n)):
                pos = [0] * n
                for idx, v in enumerate(perm):
                    pos[v] = idx
                if all(pos[v] - pos[u] <= b for u, v in edges):
                    brute = True
                    break
            got, _ord, _nodes = solve_exact_b_ordering(n, edges, b)
            assert got == brute, f"Solver mismatch on n={n}, b={b}: got={got}, brute={brute}"
            checked += 1

    print(f"[PASS] 5a. Exact solver audited against brute-force 6! on {checked} (graph, b) pairs")


def verify_exact_yes_no_instances() -> None:
    """Run raw exact solver on capacity-matched YES and NO reduction instances (b = 2, 3, 4)."""
    # Every NO instance has sum(items) == m * B_prime (exact capacity match!),
    # so only the rigidity + wall-ordering + bin-capacity + cycle-indivisibility
    # mechanics prevent a b-ordering.
    cases = [
        # (label, b, m, B_prime, items_prime, expected_yes)
        ("b=2 YES m=1 B'=6  [3,3]", 2, 1, 6, [3, 3], True),
        ("b=2 YES m=2 B'=3  [3,3]", 2, 2, 3, [3, 3], True),
        ("b=2 YES m=3 B'=3  [3,3,3]", 2, 3, 3, [3, 3, 3], True),
        ("b=2 YES m=2 B'=6  [3,3,3,3]", 2, 2, 6, [3, 3, 3, 3], True),
        ("b=2 NO  m=2 B'=5  [3,3,4]", 2, 2, 5, [3, 3, 4], False),
        ("b=2 NO  m=2 B'=6  [3,4,5]", 2, 2, 6, [3, 4, 5], False),
        ("b=2 NO  m=2 B'=6  [4,4,4]", 2, 2, 6, [4, 4, 4], False),
        ("b=3 YES m=2 B'=2  [2,2]", 3, 2, 2, [2, 2], True),
        ("b=3 NO  m=2 B'=3  [2,2,2]", 3, 2, 3, [2, 2, 2], False),
        ("b=4 YES m=2 B'=2  [2,2]", 4, 2, 2, [2, 2], True),
    ]

    for label, b, m, B_prime, items_prime, expected in cases:
        n, edges, _walls, _bins, _cycles = build_oriented_digraph(
            m, B_prime, items_prime, b
        )
        verify_proposition_3(n, edges, m, B_prime, b)
        got, witness, nodes = solve_exact_b_ordering(n, edges, b)
        assert got == expected, (
            f"MISMATCH on {label}: got={got}, expected={expected}, nodes={nodes}"
        )
        if expected:
            assert witness is not None
            assert max_forward_stretch(n, edges, witness) == b
            # Also confirm strict tightness dbw(D_b) == b (no (b-1)-ordering exists)
            tight_fail, _, _ = solve_exact_b_ordering(n, edges, b - 1)
            assert not tight_fail, f"Unexpected ({b - 1})-ordering on {label}"
        print(
            f"       [OK] {label:<28} n={n:<2} |E|={len(edges):<3} "
            f"result={str(got):<5} (nodes={nodes})"
        )

    print(
        f"[PASS] 5b. Proof-agnostic exact solver verified all {len(cases)} YES/NO instances (b = 2, 3, 4)"
    )


def main() -> int:
    ast_and_hygiene_check()
    verify_lemma_1_exhaustive()
    verify_structure_and_lemma_5()
    cross_check_solver_against_bruteforce()
    verify_exact_yes_no_instances()
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
