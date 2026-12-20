"""Pure-stdlib zero-float exact verifier for arXiv:1308.3281v1 (even hyperbanana nullity).

For b = 2, 3, 4, 5, 6 (d = 2b):
1. Builds H^+_{d,b} and the explicit {0, 1, 2}-coordinate embedding p* from PROOF.md.
2. Checks vertex count 5b, pairwise distinctness, disjoint hyperplanes sigma in {0, 1, 2},
   exact Maxwell edge count |F| = d|V| - C(d+1, 2), and affine independence of U, V1, V2
   (via exact rank over F_p, p = 1000000007, which lower-bounds rank over Q and R).
3. Constructs all C(d+1, 2) + C(b, 2) explicit integer kernel basis vectors (translations,
   SO(d) rotations, and trailing SO(b) relative rotations on V2), verifies M_F(p*) v == 0
   identically over Z for every basis vector, and verifies their linear independence over F_p
   (certifying nullity_R(M_F(p*)) >= C(d+1, 2) + C(b, 2)).
4. Computes rank_{F_p}(M_F(p*)) = |F| - C(b, 2), certifying
   nullity_R(M_F(p*)) <= d|V| - rank_{F_p}(M_F(p*)) = C(d+1, 2) + C(b, 2),
   hence exact equality nullity_R(M_F(p*)) = C(d+1, 2) + C(b, 2).
5. Checks randomized integer embeddings for b = 2, 3, 4 achieve the exact same nullity.
6. AST self-audit confirming zero float, zero complex, zero ast.Div, zero ast.Pow, zero pow calls.
"""

import ast
import random

PRIME = 1000000007


def mod_inv(a, p):
    """Modular inverse a^(p-2) mod p by binary exponentiation (no pow / **)."""
    a = a % p
    assert a != 0
    exp = p - 2
    res = 1
    base = a
    while exp > 0:
        if exp & 1:
            res = (res * base) % p
        base = (base * base) % p
        exp = exp >> 1
    return res


def rank_mod(rows, ncols, p):
    mat = [[x % p for x in r] for r in rows]
    rank = 0
    n_rows = len(mat)
    for c in range(ncols):
        piv = -1
        for r in range(rank, n_rows):
            if mat[r][c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        if piv != rank:
            mat[rank], mat[piv] = mat[piv], mat[rank]
        inv = mod_inv(mat[rank][c], p)
        prow = mat[rank]
        for r in range(rank + 1, n_rows):
            val = mat[r][c]
            if val != 0:
                fac = (val * inv) % p
                row = mat[r]
                for j in range(c, ncols):
                    row[j] = (row[j] - fac * prow[j]) % p
        rank = rank + 1
    return rank


def comb2(n):
    return (n * (n - 1)) // 2


def build_hyperbanana(b):
    d = 2 * b
    # U: 0..b-1, V1: b..3b-1 (x_1..x_b, z_1..z_b), V2: 3b..5b-1 (y_1..y_b, w_1..w_b)
    U = list(range(b))
    V1 = list(range(b, 3 * b))
    V2 = list(range(3 * b, 5 * b))
    edges = []
    for i in range(len(V1)):
        for j in range(i + 1, len(V1)):
            edges.append((V1[i], V1[j]))
    for i in range(len(V2)):
        for j in range(i + 1, len(V2)):
            edges.append((V2[i], V2[j]))
    for u in U:
        for v in V1:
            edges.append((u, v))
        for v in V2:
            edges.append((u, v))
    for k in range(b):
        edges.append((V1[k], V2[k]))
    return d, U, V1, V2, edges


def explicit_embedding(b):
    d = 2 * b
    pts = []
    # U: u_0 = 0, u_j = e_{j-1} (0-indexed: j=1..b-1 -> idx 0..b-2)
    pts.append([0] * d)
    for j in range(1, b):
        v = [0] * d
        v[j - 1] = 1
        pts.append(v)
    # V1: x_1..x_{b-1} = e_{b-1} + e_{k-1}, x_b = e_{b-1}, z_1..z_b = e_{b-1+j}
    for k in range(1, b):
        v = [0] * d
        v[b - 1] = 1
        v[k - 1] = 1
        pts.append(v)
    xb = [0] * d
    xb[b - 1] = 1
    pts.append(xb)
    for j in range(1, b + 1):
        v = [0] * d
        v[b - 1 + j] = 1
        pts.append(v)
    # V2: y_1..y_b = 2 e_{b-1+k}, w_1..w_{b-1} = 2 e_{b-1} + 2 e_{j-1}, w_b = 2 e_{b-1}
    for k in range(1, b + 1):
        v = [0] * d
        v[b - 1 + k] = 2
        pts.append(v)
    for j in range(1, b):
        v = [0] * d
        v[b - 1] = 2
        v[j - 1] = 2
        pts.append(v)
    wb = [0] * d
    wb[b - 1] = 2
    pts.append(wb)
    return pts


def rigidity_edges_sparse(d, pts, edges):
    """Return sparse representation of rigidity matrix rows: (u, v, diff_vec)."""
    out = []
    for u, v in edges:
        diff = [pts[u][c] - pts[v][c] for c in range(d)]
        out.append((u, v, diff))
    return out


def verify_exact_b(b):
    d, U, V1, V2, edges = build_hyperbanana(b)
    pts = explicit_embedding(b)
    n_v = 5 * b
    assert len(pts) == n_v
    assert len({tuple(p) for p in pts}) == n_v

    # Check Maxwell count
    maxwell = d * n_v - comb2(d + 1)
    assert len(edges) == maxwell

    # Check disjoint hyperplanes sigma(x) = sum_{r=b-1}^{2b-1} x_r in {0, 1, 2}
    for u in U:
        assert sum(pts[u][b - 1:]) == 0
    for v in V1:
        assert sum(pts[v][b - 1:]) == 1
    for v in V2:
        assert sum(pts[v][b - 1:]) == 2

    # Check affine independence of U, V1, V2 via exact rank mod PRIME
    u_diffs = [[pts[u][c] - pts[U[0]][c] for c in range(d)] for u in U[1:]]
    assert rank_mod(u_diffs, d, PRIME) == b - 1
    v1_diffs = [[pts[v][c] - pts[V1[0]][c] for c in range(d)] for v in V1[1:]]
    assert rank_mod(v1_diffs, d, PRIME) == d - 1
    v2_diffs = [[pts[v][c] - pts[V2[0]][c] for c in range(d)] for v in V2[1:]]
    assert rank_mod(v2_diffs, d, PRIME) == d - 1

    # Check exact matrix rank mod PRIME
    ncols = d * n_v
    sparse = rigidity_edges_sparse(d, pts, edges)
    dense_rows = []
    for u, v, diff in sparse:
        row = [0] * ncols
        base_u = u * d
        base_v = v * d
        for c in range(d):
            row[base_u + c] = diff[c]
            row[base_v + c] = -diff[c]
        dense_rows.append(row)
    rk_mod = rank_mod(dense_rows, ncols, PRIME)
    expected_null = comb2(d + 1) + comb2(b)
    expected_rk = ncols - expected_null
    assert rk_mod == expected_rk, "rank mismatch at b=" + str(b)

    # Construct all C(d+1, 2) + C(b, 2) explicit integer kernel vectors
    basis = []
    # d translations
    for c in range(d):
        vec = [0] * ncols
        for z in range(n_v):
            vec[z * d + c] = 1
        basis.append(vec)
    # C(d, 2) global infinitesimal rotations E_{ij} - E_{ji}
    for i in range(d):
        for j in range(i + 1, d):
            vec = [0] * ncols
            for z in range(n_v):
                vec[z * d + i] = pts[z][j]
                vec[z * d + j] = -pts[z][i]
            basis.append(vec)
    # C(b, 2) relative rotations on V2 in trailing b coordinates (indices b..2b-1)
    for i in range(b, d):
        for j in range(i + 1, d):
            vec = [0] * ncols
            for z in V2:
                vec[z * d + i] = pts[z][j]
                vec[z * d + j] = -pts[z][i]
            basis.append(vec)

    assert len(basis) == expected_null

    # Verify M_F(p*) v == 0 identically over Z for every basis vector
    for vec in basis:
        for u, v, diff in sparse:
            dot = 0
            base_u = u * d
            base_v = v * d
            for c in range(d):
                dot = dot + diff[c] * (vec[base_u + c] - vec[base_v + c])
            assert dot == 0

    # Verify linear independence of basis over F_p (hence over Q and R)
    assert rank_mod(basis, ncols, PRIME) == expected_null

    print(
        "b=" + str(b)
        + " d=" + str(d)
        + " |V|=" + str(n_v)
        + " |F|=" + str(len(edges))
        + " rk=" + str(rk_mod)
        + " nullity=" + str(expected_null)
        + " (exact Z-kernel + F_p rank PASS)"
    )


def verify_random_embeddings():
    rng = random.Random(20261220)
    for b in (2, 3, 4):
        d, U, V1, V2, edges = build_hyperbanana(b)
        n_v = 5 * b
        ncols = d * n_v
        expected_null = comb2(d + 1) + comb2(b)
        expected_rk = ncols - expected_null
        for trial in range(3):
            pts = [[rng.randint(-100, 100) for _ in range(d)] for _ in range(n_v)]
            rows = []
            for u, v in edges:
                row = [0] * ncols
                for c in range(d):
                    diff = pts[u][c] - pts[v][c]
                    row[u * d + c] = diff
                    row[v * d + c] = -diff
                rows.append(row)
            assert rank_mod(rows, ncols, PRIME) == expected_rk
        print("Random embeddings b=" + str(b) + ": 3/3 match nullity=" + str(expected_null))


def main():
    for b in (2, 3, 4, 5, 6):
        verify_exact_b(b)
    verify_random_embeddings()

    # AST self-audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append(("const", type(node.value).__name__, node.lineno))
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(("op", type(node).__name__, node.lineno))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "complex"):
            bad.append(("call", node.func.id, node.lineno))
    assert not bad, "AST audit failed: " + str(bad)
    print("AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)")


if __name__ == "__main__":
    main()
