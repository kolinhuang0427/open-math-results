"""Zero-float, pure-stdlib verifier for targets/foucaud-perarnau-1103.3756-nonforced-bound.

Run: .venv/bin/python -B -W error -u targets/foucaud-perarnau-1103.3756-nonforced-bound/verify.py
"""

import ast
import itertools
import sys


def ast_self_audit(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "itertools", "sys"}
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


def build_closed_nbrs(n: int, edges: list[tuple[int, int]]) -> list[int]:
    nbr = [1 << i for i in range(n)]
    for u, v in edges:
        nbr[u] |= 1 << v
        nbr[v] |= 1 << u
    return nbr


def components(n: int, nbr: list[int]) -> list[list[int]]:
    seen = 0
    comps: list[list[int]] = []
    for start in range(n):
        if (seen >> start) & 1:
            continue
        comp: list[int] = []
        stack = [start]
        seen |= 1 << start
        while stack:
            u = stack.pop()
            comp.append(u)
            rem = nbr[u] & ~seen
            while rem:
                b = rem & -rem
                seen |= b
                stack.append(b.bit_length() - 1)
                rem ^= b
        comps.append(comp)
    return comps


def is_identifying_code(n: int, nbr: list[int], code_mask: int) -> bool:
    sigs = set()
    for u in range(n):
        sig = nbr[u] & code_mask
        if sig == 0 or sig in sigs:
            return False
        sigs.add(sig)
    return True


def forcing_triples(n: int, nbr: list[int]) -> list[tuple[int, int, int]]:
    triples: list[tuple[int, int, int]] = []
    for a in range(n):
        na = nbr[a]
        for b in range(n):
            if a == b:
                continue
            nb = nbr[b]
            if (na & nb) == na:
                diff = nb ^ na
                if diff and (diff & (diff - 1)) == 0:
                    v = diff.bit_length() - 1
                    triples.append((a, b, v))
    return triples


def check_graph_all_invariants(n: int, nbr: list[int], full_code_check: bool = True) -> tuple[bool, int, int, list[list[int]]]:
    """Check Observation, Lemma 1 (F1, F4, F5), Lemma 2, Steps 2-3, and Parts 1-2.

    Returns (is_extremal, d, s_size, comps).
    """
    full_mask = (1 << n) - 1
    for i in range(n):
        assert nbr[i] != (1 << i), "Isolated vertex passed"
    assert len(set(nbr)) == n, "Twin passed"

    triples = forcing_triples(n, nbr)
    forced_by_triple = 0
    by_target: dict[int, list[tuple[int, int]]] = {}
    for a, b, v in triples:
        forced_by_triple |= 1 << v
        by_target.setdefault(v, []).append((a, b))
        # (F1)
        assert a != b and a != v and b != v
        assert ((nbr[a] >> b) & 1) == 1
        assert ((nbr[b] >> v) & 1) == 1
        assert ((nbr[a] >> v) & 1) == 0
        assert nbr[b].bit_count() == nbr[a].bit_count() + 1

    # Verify (F4) and (F5) after by_target is fully built
    for a, b, v in triples:
        for p, q in by_target.get(a, []):
            assert p == v, f"(F4) failed on ({a},{b})|-{v} and ({p},{q})|-{a}"
        for p, q in by_target.get(b, []):
            assert q == v, f"(F5) failed on ({a},{b})|-{v} and ({p},{q})|-{b}"

    # Verify Observation: v forced iff V\{v} fails identifying code
    if full_code_check:
        forced_by_code = 0
        for v in range(n):
            if not is_identifying_code(n, nbr, full_mask ^ (1 << v)):
                forced_by_code |= 1 << v
        assert forced_by_triple == forced_by_code

    s_mask = full_mask ^ forced_by_triple
    # Lemma 2 (Ber01): S dominates V
    dom = 0
    tmp = s_mask
    while tmp:
        b = tmp & -tmp
        dom |= nbr[b.bit_length() - 1]
        tmp ^= b
    assert dom == full_mask, "Lemma 2 (Ber01) failed"

    d = max(nbr[i].bit_count() - 1 for i in range(n))
    s_size = s_mask.bit_count()
    assert s_size * (d + 1) >= n, "Proposition f(G) >= 1/(d+1) failed"

    comps = components(n, nbr)
    is_extremal = (s_size * (d + 1) == n)
    if is_extremal:
        # Step 1: exact partition into N[s] for s in S
        pi = [-1] * n
        s_list: list[int] = []
        tmp = s_mask
        while tmp:
            b = tmp & -tmp
            s = b.bit_length() - 1
            s_list.append(s)
            assert nbr[s].bit_count() == d + 1
            blk = nbr[s]
            while blk:
                bb = blk & -blk
                u = bb.bit_length() - 1
                assert pi[u] == -1, "Blocks not disjoint"
                pi[u] = s
                blk ^= bb
            tmp ^= b
        assert all(p != -1 for p in pi)

        # Boundary vertices C
        boundary = 0
        for u in range(n):
            open_u = nbr[u] ^ (1 << u)
            while open_u:
                bb = open_u & -open_u
                w = bb.bit_length() - 1
                if pi[w] != pi[u]:
                    boundary |= 1 << u
                    break
                open_u ^= bb
        assert (boundary & s_mask) == 0

        # (F2), (F3), Step 2 (X empty), Step 3 (Y empty) and Corollary
        for a, b, v in triples:
            assert ((s_mask >> a) & 1) == 0, "(F3) failed"
            if ((s_mask >> v) & 1) == 0:
                assert pi[a] == pi[b], "(F2) failed"
                assert pi[b] == pi[v], "Step 2 failed"
                assert ((boundary >> b) & 1) == 0, "Step 3 failed"
                assert ((boundary >> a) & 1) == 0, "Corollary of Steps 2-3 failed"

        # Parts 1 and 2
        if len(comps) == 1:
            assert s_size == 1 and n == d + 1
            s0 = s_list[0]
            assert nbr[s0] == full_mask
        else:
            for comp in comps:
                assert len(comp) == d + 1
                comp_mask = 0
                for u in comp:
                    comp_mask |= 1 << u
                assert (s_mask & comp_mask).bit_count() == 1
                c_s = (s_mask & comp_mask).bit_length() - 1
                assert nbr[c_s] == comp_mask

    return is_extremal, d, s_size, comps


def canon_graph(n: int, edges: list[tuple[int, int]]) -> tuple[tuple[int, int], ...]:
    eset = frozenset(edges)
    best = None
    for p in itertools.permutations(range(n)):
        cand = tuple(sorted((min(p[i], p[j]), max(p[i], p[j])) for i, j in eset))
        if best is None or cand < best:
            best = cand
    assert best is not None
    return best


def suite_exhaustive(max_n: int) -> None:
    print(f"=== Suite 1: Exhaustive twin-free graphs without isolated vertices (n=2..{max_n}) ===")
    for n in range(2, max_n + 1):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = len(pairs)
        tf_conn = 0
        tf_disc = 0
        ext_conn = 0
        ext_disc = 0
        ext_conn_iso: set[tuple[tuple[int, int], ...]] = set()
        ext_disc_iso: set[tuple[tuple[int, int], ...]] = set()
        for mask in range(1 << m):
            nbr = [1 << i for i in range(n)]
            mm = mask
            while mm:
                b = mm & -mm
                idx = b.bit_length() - 1
                i, j = pairs[idx]
                nbr[i] |= 1 << j
                nbr[j] |= 1 << i
                mm ^= b
            isolated = False
            for i in range(n):
                if nbr[i] == (1 << i):
                    isolated = True
                    break
            if isolated or len(set(nbr)) != n:
                continue
            is_ext, d, s_size, comps = check_graph_all_invariants(n, nbr, full_code_check=(n <= 5))
            if len(comps) == 1:
                tf_conn += 1
                if is_ext:
                    ext_conn += 1
                    edges = [(i, j) for i, j in pairs if (nbr[i] >> j) & 1]
                    ext_conn_iso.add(canon_graph(n, edges))
            else:
                tf_disc += 1
                if is_ext:
                    ext_disc += 1
                    edges = [(i, j) for i, j in pairs if (nbr[i] >> j) & 1]
                    ext_disc_iso.add(canon_graph(n, edges))
        print(
            f"  n={n}: conn_tf={tf_conn} (ext={ext_conn}, iso={len(ext_conn_iso)}), "
            f"disc_tf={tf_disc} (ext={ext_disc}, iso={len(ext_disc_iso)})"
        )
        if n == 6:
            assert ext_conn == 0, "Unexpected extremal graph at n=6"


def suite_universal_n7() -> None:
    print("=== Suite 2: All n=7, d=6 graphs with a universal vertex (32,768 graphs) ===")
    h_n = 6
    n = 7
    pairs = [(i, j) for i in range(h_n) for j in range(i + 1, h_n)]
    m = len(pairs)
    tf_count = 0
    ext_count = 0
    for mask in range(1 << m):
        nbr = [1 << i for i in range(n)]
        # vertex 6 is universal
        nbr[6] = (1 << n) - 1
        for i in range(h_n):
            nbr[i] |= 1 << 6
        mm = mask
        while mm:
            b = mm & -mm
            i, j = pairs[b.bit_length() - 1]
            nbr[i] |= 1 << j
            nbr[j] |= 1 << i
            mm ^= b
        if len(set(nbr)) != n:
            continue
        tf_count += 1
        is_ext, d, s_size, comps = check_graph_all_invariants(n, nbr, full_code_check=False)
        assert len(comps) == 1 and d == 6
        if is_ext:
            ext_count += 1
            assert s_size == 1
    print(f"  n=7 universal: tf={tf_count}, ext={ext_count} (all satisfy |S|=1, n=d+1)")
    assert ext_count > 0


def suite_witness_families() -> None:
    print("=== Suite 3: Witness families (A_k+x, W_5, disconnected t*P_3 & 2*(A_2+x), K_1) ===")
    # A_k + x for k = 1..5
    for k in range(1, 6):
        n = 2 * k + 1
        x = 2 * k
        edges: list[tuple[int, int]] = []
        for i in range(2 * k):
            edges.append((i, x))
            for j in range(i + 1, 2 * k):
                if j - i <= k - 1:
                    edges.append((i, j))
        nbr = build_closed_nbrs(n, edges)
        is_ext, d, s_size, comps = check_graph_all_invariants(n, nbr, full_code_check=(n <= 9))
        assert is_ext and d == 2 * k and s_size == 1 and len(comps) == 1
        print(f"  A_{k} + x: n={n}, d={d}, |S|={s_size} (extremal, connected)")

    # W_5 = C_4 + x (second extremal graph for n=5, d=4)
    w5_edges = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (4, 1)]
    nbr_w5 = build_closed_nbrs(5, w5_edges)
    is_ext, d, s_size, comps = check_graph_all_invariants(5, nbr_w5, full_code_check=True)
    assert is_ext and d == 4 and s_size == 1 and len(comps) == 1
    a2_edges = [(4, 0), (4, 1), (4, 2), (4, 3), (0, 1), (1, 2), (2, 3)]
    assert canon_graph(5, w5_edges) != canon_graph(5, a2_edges)
    print("  W_5 = C_4 + x: n=5, d=4, |S|=1 (extremal, connected, non-isomorphic to A_2 + x)")

    # Disconnected negative control: t * P_3 for t = 1..4
    for t in range(1, 5):
        edges = []
        for c in range(t):
            base = 3 * c
            edges.append((base, base + 1))
            edges.append((base + 1, base + 2))
        nbr = build_closed_nbrs(3 * t, edges)
        is_ext, d, s_size, comps = check_graph_all_invariants(3 * t, nbr, full_code_check=(t <= 3))
        assert is_ext and d == 2 and s_size == t and len(comps) == t
        print(f"  {t}*P_3: n={3 * t}, d={d}, |S|={s_size} (extremal, {t} components)")

    # Disconnected negative control: 2 * (A_2 + x)
    edges2 = []
    for c in range(2):
        base = 5 * c
        for i, j in a2_edges:
            edges2.append((base + i, base + j))
    nbr2 = build_closed_nbrs(10, edges2)
    is_ext, d, s_size, comps = check_graph_all_invariants(10, nbr2, full_code_check=True)
    assert is_ext and d == 4 and s_size == 2 and len(comps) == 2
    print("  2*(A_2 + x): n=10, d=4, |S|=2 (extremal, 2 components)")

    # K_1 (d=0) edge case: empty set does not dominate K_1, so |S|=0 != 1
    nbr_k1 = build_closed_nbrs(1, [])
    assert not is_identifying_code(1, nbr_k1, 0)
    assert is_identifying_code(1, nbr_k1, 1)
    print("  K_1: n=1, d=0, |S|=0 != n/(d+1)=1 (excluded correctly)")


def main() -> None:
    ast_self_audit(__file__)
    print("AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow)")
    suite_exhaustive(6)
    suite_universal_n7()
    suite_witness_families()
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
