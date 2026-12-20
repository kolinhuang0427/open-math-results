"""Exact pure-stdlib verifier for targets/genest-math0701421-bicoloured-bijection/.

Verifies:
  1. AST self-audit: zero float/complex literals or names, zero ast.Div/ast.Pow/pow calls,
     pure stdlib imports only (ast, sys).
  2. Minimal counterexample G_2 = K_{4,4}-M (isomorphic to Q_3, 8 vertices, natural
     all-black bicolouring): connectedness, no isolated vertices, no twins (all 4 variants),
     explicit reduced parity word s_2 = [0,5][1,4][2,7][3,6] yielding exact labelled
     equality G_2 s_2 = G_2, Lemma lemme_arete cross-check, exhaustive enumeration of all
     256 subsets S (agreeing with det_{F_2}(A[S,S]) = 1 -> 56 complementation sets),
     full BFS of parity class [G_2] (-> 28 labelled bicoloured graphs), and exact 2-to-1
     pairing S <-> V \\ S.
  3. Infinite family G_k = K_{2k,2k}-M for k = 2..8 (n = 8..32): connectedness, odd regular
     degree 2k-1 (natural bicolouring = all black), no isolated vertices, no twins,
     step-by-step induction check H_t -> H'_t -> H_{t+1} via both Guvu and lemme_arete,
     and exact labelled equality G_k s_k = G_k.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"Disallowed import-from: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("Disallowed ast.Div (float division)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Disallowed ast.Pow")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError(f"Disallowed constant type: {tname}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("pow", "eval", "exec"):
                raise AssertionError(f"Disallowed call: {node.func.id}")
        elif isinstance(node, ast.Name):
            # Allow string names inside AST check only (not used as ast.Name here)
            if node.id in ("float", "complex"):
                raise AssertionError(f"Disallowed name: {node.id}")


def make_crown(k):
    m = 2 * k
    n = 2 * m
    adj = [0] * n
    for i in range(m):
        for j in range(m):
            if i != j:
                adj[i] |= 1 << (m + j)
                adj[m + j] |= 1 << i
    # Natural bicolouring: bit i = 1 iff degree(i) is odd (black), 0 iff even (white)
    col = 0
    for i in range(n):
        if adj[i].bit_count() & 1:
            col |= 1 << i
    return tuple(adj), col, n, m


def make_Ht(k, t):
    m = 2 * k
    n = 2 * m
    A = set(range(2 * t))
    B = set(range(2 * t, m))
    adj = [0] * n
    for i in A:
        for j in A:
            if i != j:
                adj[i] |= 1 << (m + j)
                adj[m + j] |= 1 << i
    for i in B:
        for j in B:
            if i != j:
                adj[i] |= 1 << (m + j)
                adj[m + j] |= 1 << i
    for i in A:
        for j in B:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
            adj[m + i] |= 1 << (m + j)
            adj[m + j] |= 1 << (m + i)
    col = (1 << n) - 1
    return tuple(adj), col


def is_connected(adj, n):
    seen = 1
    stack = [0]
    while stack:
        u = stack.pop()
        nb = adj[u] & ~seen
        while nb:
            lsb = nb & -nb
            v = lsb.bit_length() - 1
            seen |= lsb
            nb ^= lsb
            stack.append(v)
    return seen == (1 << n) - 1


def check_no_iso_no_twins(adj, n):
    full = (1 << n) - 1
    for u in range(n):
        assert adj[u] != 0, f"isolated vertex {u}"
    closed = [adj[u] | (1 << u) for u in range(n)]
    comp_open = [full ^ adj[u] for u in range(n)]
    comp_closed = [full ^ closed[u] for u in range(n)]
    assert len(set(adj)) == n, "open twins found"
    assert len(set(closed)) == n, "closed twins found"
    assert len(set(comp_open)) == n, "complement open twins found"
    assert len(set(comp_closed)) == n, "complement closed twins found"


def local_comp(adj, col, n, u):
    nadj = list(adj)
    nu = adj[u]
    nb = [j for j in range(n) if (nu >> j) & 1]
    for idx_i in range(len(nb)):
        x = nb[idx_i]
        for idx_j in range(idx_i + 1, len(nb)):
            y = nb[idx_j]
            nadj[x] ^= 1 << y
            nadj[y] ^= 1 << x
    ncol = col ^ nu if ((col >> u) & 1) == 0 else col
    return tuple(nadj), ncol


def toggle_complete_bip(nadj, mask1, mask2, n):
    m1 = [i for i in range(n) if (mask1 >> i) & 1]
    m2 = [j for j in range(n) if (mask2 >> j) & 1]
    for i in m1:
        for j in m2:
            if i != j:
                nadj[i] ^= 1 << j
                nadj[j] ^= 1 << i


def pivot_lemme_arete(adj, col, n, u, v):
    assert (adj[u] >> v) & 1, f"({u},{v}) not an edge"
    assert ((col >> u) & 1) == 1 and ((col >> v) & 1) == 1, "not both black"
    n_u = adj[u]
    n_v = adj[v]
    cn_u = n_u | (1 << u)
    cn_v = n_v | (1 << v)
    v_u = n_u & ~cn_v
    v_v = n_v & ~cn_u
    v_uv = n_u & n_v
    nadj = list(adj)
    toggle_complete_bip(nadj, (1 << u) | (1 << v), v_u | v_v, n)
    toggle_complete_bip(nadj, v_u, v_v, n)
    toggle_complete_bip(nadj, v_u, v_uv, n)
    toggle_complete_bip(nadj, v_v, v_uv, n)
    return tuple(nadj), col


def pivot_guvu(adj, col, n, u, v):
    assert (adj[u] >> v) & 1, f"({u},{v}) not an edge"
    assert ((col >> u) & 1) == 1 and ((col >> v) & 1) == 1, "not both black"
    a, c = local_comp(adj, col, n, u)
    a, c = local_comp(a, c, n, v)
    a, c = local_comp(a, c, n, u)
    return a, c


def det_f2(rows):
    m = list(rows)
    d = len(m)
    for c in range(d):
        piv = -1
        for r in range(c, d):
            if (m[r] >> c) & 1:
                piv = r
                break
        if piv == -1:
            return 0
        m[c], m[piv] = m[piv], m[c]
        mc = m[c]
        for r in range(d):
            if r != c and ((m[r] >> c) & 1):
                m[r] ^= mc
    return 1


def reduce_subset(adj, col, n, smask):
    a, c = adj, col
    rem = smask
    while rem:
        w = -1
        for i in range(n):
            if ((rem >> i) & 1) and (((c >> i) & 1) == 0):
                w = i
                break
        if w != -1:
            a, c = local_comp(a, c, n, w)
            rem ^= 1 << w
            continue
        found = False
        for i in range(n):
            if ((rem >> i) & 1) and (((c >> i) & 1) == 1):
                for j in range(i + 1, n):
                    if ((rem >> j) & 1) and (((c >> j) & 1) == 1) and ((a[i] >> j) & 1):
                        a, c = pivot_guvu(a, c, n, i, j)
                        rem ^= (1 << i) | (1 << j)
                        found = True
                        break
            if found:
                break
        if not found:
            return None
    return (a, c)


def verify_q3_isomorphism(adj, n):
    # Explicit isomorphism K_{4,4}-M -> Q_3 ({0..7} with edges popcount(p^q)==1)
    phi = [0b000, 0b011, 0b101, 0b110, 0b111, 0b100, 0b010, 0b001]
    assert len(set(phi)) == n
    for u in range(n):
        for v in range(n):
            e1 = (adj[u] >> v) & 1
            e2 = 1 if (phi[u] ^ phi[v]).bit_count() == 1 else 0
            assert e1 == e2, f"iso mismatch at ({u},{v})"


def verify_g2_exhaustive():
    adj, col, n, m = make_crown(2)
    assert n == 8 and m == 4 and col == (1 << 8) - 1
    assert is_connected(adj, n)
    check_no_iso_no_twins(adj, n)
    verify_q3_isomorphism(adj, n)

    # Check all 256 subsets and cross-check with det_{F_2}(A[S,S]) == 1
    full = (1 << n) - 1
    by_graph = {}
    comp_sets = []
    det_sets = []
    for smask in range(1 << n):
        res = reduce_subset(adj, col, n, smask)
        if res is not None:
            comp_sets.append(smask)
            by_graph.setdefault(res, []).append(smask)
        vs = [i for i in range(n) if (smask >> i) & 1]
        rows = []
        for u in vs:
            r = 0
            for j, v in enumerate(vs):
                if (adj[u] >> v) & 1:
                    r |= 1 << j
            rows.append(r)
        if det_f2(rows) == 1:
            det_sets.append(smask)

    assert comp_sets == det_sets, "parity-word sets differ from det_f2 sets"
    assert len(comp_sets) == 56, f"expected 56 comp sets, got {len(comp_sets)}"
    assert len(by_graph) == 28, f"expected 28 graphs in image, got {len(by_graph)}"

    # Every graph in [G_2] has exact preimage {S, V \ S}
    for grp, pre in by_graph.items():
        assert len(pre) == 2, f"expected preimage size 2, got {pre}"
        assert (pre[0] ^ pre[1]) == full, f"not complements: {pre}"
    assert by_graph[(adj, col)] == [0, full]

    # Independent full BFS over all parity words W^circ(G_2)
    start = (adj, col)
    visited = {start}
    queue = [start]
    while queue:
        a, c = queue.pop()
        for u in range(n):
            if ((c >> u) & 1) == 0:
                na, nc = local_comp(a, c, n, u)
                if (na, nc) not in visited:
                    visited.add((na, nc))
                    queue.append((na, nc))
            else:
                for v in range(u + 1, n):
                    if ((c >> v) & 1) == 1 and ((a[u] >> v) & 1):
                        na, nc = pivot_guvu(a, c, n, u, v)
                        if (na, nc) not in visited:
                            visited.add((na, nc))
                            queue.append((na, nc))
    assert visited == set(by_graph.keys()), "BFS parity class != image of comp sets"
    print(f"G_2 = K_{{4,4}}-M ~= Q_3: |comp_sets|={len(comp_sets)}, |[G_2]|={len(visited)}, exact 2-to-1 S<->V\\S verified")


def verify_family(max_k):
    for k in range(2, max_k + 1):
        adj, col, n, m = make_crown(k)
        assert col == (1 << n) - 1, f"k={k}: natural bicolouring not all black"
        assert all(adj[i].bit_count() == m - 1 for i in range(n))
        assert is_connected(adj, n)
        check_no_iso_no_twins(adj, n)

        ht0 = make_Ht(k, 0)
        assert ht0 == (adj, col), f"k={k}: H_0 != G_k"
        a, c = adj, col
        used = 0
        for t in range(k):
            p1 = (2 * t, m + 2 * t + 1)
            p2 = (2 * t + 1, m + 2 * t)
            for u, v in (p1, p2):
                assert ((used >> u) & 1) == 0 and ((used >> v) & 1) == 0
                used |= (1 << u) | (1 << v)
                a1, c1 = pivot_guvu(a, c, n, u, v)
                a2, c2 = pivot_lemme_arete(a, c, n, u, v)
                assert (a1, c1) == (a2, c2), f"k={k},t={t},({u},{v}): Guvu != lemme_arete"
                a, c = a1, c1
            expected_ht = make_Ht(k, t + 1)
            assert (a, c) == expected_ht, f"k={k},t={t}: result != H_{t+1}"
        assert used == (1 << n) - 1
        assert (a, c) == (adj, col), f"k={k}: G_k s_k != G_k"
        print(f"G_{k} = K_{{{m},{m}}}-M (n={n}): deg={m-1} (all black), twin-free, H_t induction OK, G_{k} s_{k} = G_{k}")


def main():
    ast_self_audit(__file__)
    print("AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow/pow)")
    verify_g2_exhaustive()
    verify_family(8)
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
