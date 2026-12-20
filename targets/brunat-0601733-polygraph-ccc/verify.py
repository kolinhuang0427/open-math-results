"""Pure-stdlib exact verifier for the disproof of Brunat-Montes
Conjecture 1 (arXiv:math/0601733v1, ccc) and Conjecture 14 (arXiv:math/0601731v2, cd).

All arithmetic is exact in Z[i, sqrt(3)] represented as 4-tuples (a, b, c, d)
denoting a + b*i + c*sqrt(3) + d*i*sqrt(3) with Python ints only.
Zero floats, zero complex, zero ast.Div, zero ast.Pow, zero pow.
"""

import ast
import sys

# --- Exact ring Z[i, sqrt(3)] ---
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)


def z_add(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2], u[3] + v[3])


def z_sub(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2], u[3] - v[3])


def z_neg(u):
    return (-u[0], -u[1], -u[2], -u[3])


def z_scale(k, u):
    return (k * u[0], k * u[1], k * u[2], k * u[3])


def z_mul(u, v):
    # (a + bi + cs + dis)(e + fi + gs + his), where i^2 = -1, s^2 = 3, i*s = is.
    a, b, c, d = u
    e, f, g, h = v
    r0 = a * e - b * f + 3 * c * g - 3 * d * h
    r1 = a * f + b * e + 3 * c * h + 3 * d * g
    r2 = a * g - b * h + c * e - d * f
    r3 = a * h + b * g + c * f + d * e
    return (r0, r1, r2, r3)


def z_const(a, b=0, c=0, d=0):
    return (a, b, c, d)


# --- Exact univariate polynomials over Z[i, sqrt(3)], low-to-high degree ---
def p_trim(p):
    p = list(p)
    while p and p[-1] == ZERO:
        p.pop()
    return p


def p_add(p, q):
    n = max(len(p), len(q))
    out = []
    for k in range(n):
        u = p[k] if k < len(p) else ZERO
        v = q[k] if k < len(q) else ZERO
        out.append(z_add(u, v))
    return p_trim(out)


def p_sub(p, q):
    n = max(len(p), len(q))
    out = []
    for k in range(n):
        u = p[k] if k < len(p) else ZERO
        v = q[k] if k < len(q) else ZERO
        out.append(z_sub(u, v))
    return p_trim(out)


def p_mul(p, q):
    if not p or not q:
        return []
    out = [ZERO] * (len(p) + len(q) - 1)
    for i, u in enumerate(p):
        if u == ZERO:
            continue
        for j, v in enumerate(q):
            if v == ZERO:
                continue
            out[i + j] = z_add(out[i + j], z_mul(u, v))
    return p_trim(out)


def p_diff(p):
    return p_trim([z_scale(k, p[k]) for k in range(1, len(p))])


def p_eval(p, x):
    acc = ZERO
    for coeff in reversed(p):
        acc = z_add(z_mul(acc, x), coeff)
    return acc


def p_from_roots(lead, roots):
    poly = [lead]
    for r in roots:
        poly = p_mul(poly, [z_neg(r), ONE])
    return p_trim(poly)


# --- Bivariate polynomial representation: list of univariate polys in x, indexed by y^j ---
def bp_trim(bp):
    bp = [p_trim(c) for c in bp]
    while bp and not bp[-1]:
        bp.pop()
    return bp


def bp_eval_x(bp, u):
    # Returns univariate polynomial in y obtained by substituting x = u.
    return p_trim([p_eval(coeff_x, u) for coeff_x in bp])


def bp_eval(bp, u, v):
    return p_eval(bp_eval_x(bp, u), v)


def bp_swap(bp):
    max_x = max((len(c) for c in bp), default=0)
    out = []
    for i in range(max_x):
        col = [bp[j][i] if i < len(bp[j]) else ZERO for j in range(len(bp))]
        out.append(p_trim(col))
    return bp_trim(out)


def bp_mul_y_plus_x(bp):
    # Multiply bp(x, y) by (x + y).
    max_y = len(bp)
    out = [[] for _ in range(max_y + 1)]
    for j in range(max_y):
        # x * bp[j] contributes to y^j
        x_times = [ZERO] + bp[j]
        out[j] = p_add(out[j], x_times)
        # y * bp[j] contributes to y^{j+1}
        out[j + 1] = p_add(out[j + 1], bp[j])
    return bp_trim(out)


# --- Explicit counterexample data from PROOF.md ---
C19 = z_const(19, 0, 0, 0)
C_7S_M9I = z_const(0, -9, 7, 0)      # 7*sqrt(3) - 9*i
C_M7S_P9I = z_neg(C_7S_M9I)         # -7*sqrt(3) + 9*i
C_M4_MIS = z_const(-4, 0, 0, -1)    # -(4 + i*sqrt(3))
C_18_P14IS = z_const(18, 0, 0, 14)  # 18 + 14*i*sqrt(3)

# Phi2(x, y) = A2(x)*y^2 + B2(x)*y + C2(x)
A2 = [C_M4_MIS, C_7S_M9I, C19]
B2 = [C_M7S_P9I, C_18_P14IS, C_7S_M9I]
C2 = [C19, C_M7S_P9I, C_M4_MIS]

PHI2 = [C2, B2, A2]
PHI = bp_mul_y_plus_x(PHI2)

# Bezout certificates from PROOF.md
U1 = [z_const(-438, 0, 0, 138), z_const(0, 246, 90, 0)]
V1 = [z_const(0, -213, -153, 0), z_const(27, 0, 0, -211)]
N1 = z_const(7296, 0, 0, 0)

U2 = [
    z_const(58608, 0, 0, 7920),
    z_const(0, -34140, -84212, 0),
    z_const(-34780, 0, 0, -4700),
]
V2 = [
    z_const(0, -7605, -18759, 0),
    z_const(-33337, 0, 0, -4505),
    z_const(0, 11355, 28009, 0),
    z_const(8695, 0, 0, 1175),
]
N2 = z_const(93155328, 0, 0, 0)

# Vertices V = {v0..v7}
V = [
    z_const(1, 0, 0, 0),    # v0 = 1
    z_const(-1, 0, 0, 0),   # v1 = -1
    z_const(0, 1, 0, 0),    # v2 = i
    z_const(0, -1, 0, 0),   # v3 = -i
    z_const(2, 0, 1, 0),    # v4 = 2 + sqrt(3)
    z_const(-2, 0, -1, 0),  # v5 = -2 - sqrt(3)
    z_const(2, 0, -1, 0),   # v6 = 2 - sqrt(3)
    z_const(-2, 0, 1, 0),   # v7 = -2 + sqrt(3)
]

# Edges of H = M union C8
MATCHING = [(0, 1), (2, 3), (4, 5), (6, 7)]
CYCLE_8 = [0, 3, 1, 4, 6, 2, 5, 7]
EDGES = set()
for a, b in MATCHING:
    EDGES.add((min(a, b), max(a, b)))
for k in range(8):
    a, b = CYCLE_8[k], CYCLE_8[(k + 1) % 8]
    EDGES.add((min(a, b), max(a, b)))


def suite1_standard_polynomial():
    # Symmetry of Phi2 and Phi
    assert bp_swap(PHI2) == bp_trim(PHI2), "Phi2 is not symmetric"
    assert bp_swap(PHI) == bp_trim(PHI), "Phi is not symmetric"
    # Partial degree 3 in y (and by symmetry in x)
    assert len(PHI) == 4 and PHI[3] == p_trim(A2) and A2 != [ZERO, ZERO, ZERO]
    # Gauss/Bezout: U1*A2 + V1*B2 == 7296 => gcd(A2, B2) = 1 => A(x) = B(y) = 1
    bez1 = p_add(p_mul(U1, A2), p_mul(V1, B2))
    assert bez1 == [N1], f"Bezout 1 failed: {bez1}"
    # Discriminant of Phi2 in y: disc2 = B2^2 - 4*A2*C2
    disc2 = p_sub(p_mul(B2, B2), p_mul([z_const(4)], p_mul(A2, C2)))
    assert len(disc2) == 5, f"Expected deg 4 disc2, got len {len(disc2)}"
    # Verify claimed closed-form factorization of disc2
    fac = p_mul(
        [z_const(74, 0, 0, -10)],
        [z_const(5), z_const(0, 0, -16), z_const(-22), z_const(0, 0, 16), z_const(5)],
    )
    assert disc2 == fac, f"disc2 factorization mismatch: {disc2} vs {fac}"
    # Bezout: U2*disc2 + V2*disc2' == 93155328 => disc2 squarefree (not a square in C[x])
    bez2 = p_add(p_mul(U2, disc2), p_mul(V2, p_diff(disc2)))
    assert bez2 == [N2], f"Bezout 2 failed: {bez2}"
    # Check Phi2(x, -x) != 0 (so x+y does not divide Phi2)
    phi2_mx = p_add(
        p_add(p_mul(A2, [ZERO, ZERO, ONE]), p_mul(B2, [ZERO, z_const(-1)])),
        C2,
    )
    assert phi2_mx == [C19, ZERO, z_const(-26, 0, 0, -16), ZERO, C19]
    assert phi2_mx[0] == C19 and C19 != ZERO
    # Check L(x) = Phi(x, x) != 0 via Phi(1, 1) == 96 + 24*i*sqrt(3)
    l1 = bp_eval(PHI, V[0], V[0])
    assert l1 == z_const(96, 0, 0, 24) and l1 != ZERO
    print("Suite 1 PASS: Phi is standard, symmetric, partial degree 3, Phi2 irreducible, Phi radical.")


def suite2_component_and_nonsingularity():
    # Pairwise distinctness of V
    assert len(set(V)) == 8, "Vertices not distinct"
    # Build adjacency list of H
    adj = [set() for _ in range(8)]
    for a, b in EDGES:
        assert a != b
        adj[a].add(b)
        adj[b].add(a)
    assert len(EDGES) == 12
    for i in range(8):
        assert len(adj[i]) == 3, f"Vertex {i} degree {len(adj[i])} != 3"
    # Check matching and cycle partners and exact polynomial factorization
    m_partner = {}
    for a, b in MATCHING:
        m_partner[a] = b
        m_partner[b] = a
    c_nbrs = {}
    for k in range(8):
        u = CYCLE_8[k]
        c_nbrs[u] = (CYCLE_8[(k - 1) % 8], CYCLE_8[(k + 1) % 8])
    for i in range(8):
        u = V[i]
        mi = m_partner[i]
        p_i, q_i = c_nbrs[i]
        assert {mi, p_i, q_i} == adj[i]
        assert len({i, mi, p_i, q_i}) == 4
        # Check deg_y Phi(u, y) == 3 (A2(u) != 0)
        lead = p_eval(A2, u)
        assert lead != ZERO, f"Defective vertex {i}"
        # Check Phi2(u, y) == lead * (y - V[p_i]) * (y - V[q_i])
        phi2_u = bp_eval_x(PHI2, u)
        expected2 = p_from_roots(lead, [V[p_i], V[q_i]])
        assert phi2_u == expected2, f"Phi2 factorization failed at {i}: {phi2_u} != {expected2}"
        # Check Phi(u, y) == lead * (y - V[mi]) * (y - V[p_i]) * (y - V[q_i])
        phi_u = bp_eval_x(PHI, u)
        expected = p_from_roots(lead, [V[mi], V[p_i], V[q_i]])
        assert phi_u == expected, f"Phi factorization failed at {i}"
        # Check L(u) = Phi(u, u) != 0
        assert bp_eval(PHI, u, u) != ZERO, f"Loop at {i}"
    # Check non-zero discriminant at each v_i directly: disc(Phi2(u,y)) = lead^2 * (V[p_i]-V[q_i])^2 != 0
    # and Phi2(u, V[mi]) != 0 (already implied by distinct roots of Phi(u, y)).
    # Double check exact non-zero evaluations of disc2(v_i) and Phi2(v_i, -v_i).
    disc2 = p_sub(p_mul(B2, B2), p_mul([z_const(4)], p_mul(A2, C2)))
    for i in range(8):
        u = V[i]
        assert p_eval(disc2, u) != ZERO, f"disc2 vanished at {i}"
        assert bp_eval(PHI2, u, z_neg(u)) != ZERO, f"Phi2(u,-u) vanished at {i}"
    print("Suite 2 PASS: V induces exact non-singular 3-regular component H (and H^<->) in G(Phi)*.")


def suite3_graph_properties():
    adj = [set() for _ in range(8)]
    for a, b in EDGES:
        adj[a].add(b)
        adj[b].add(a)
    # Connectedness via BFS from 0
    seen = {0}
    queue = [0]
    while queue:
        u = queue.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                queue.append(w)
    assert len(seen) == 8, "H is not connected"
    # Triangle count per vertex
    tri_counts = []
    for v in range(8):
        nb = sorted(adj[v])
        t = 0
        for i in range(len(nb)):
            for j in range(i + 1, len(nb)):
                if nb[j] in adj[nb[i]]:
                    t += 1
        tri_counts.append(t)
    assert tri_counts[0] == 1, f"Vertex 0 triangles={tri_counts[0]}"
    assert tri_counts[4] == 0, f"Vertex 4 triangles={tri_counts[4]}"
    assert adj[0] == {1, 3, 7} and 3 in adj[1]
    assert adj[4] == {1, 5, 6} and 5 not in adj[1] and 6 not in adj[1] and 6 not in adj[5]
    # Also check symmetric digraph H^<-> has indeg = outdeg = 3 and same triangle asymmetry
    arcs = {(a, b) for a, b in EDGES} | {(b, a) for a, b in EDGES}
    assert len(arcs) == 24
    for v in range(8):
        assert sum(1 for a, b in arcs if a == v) == 3
        assert sum(1 for a, b in arcs if b == v) == 3
    print(f"Suite 3 PASS: H connected, 3-regular, triangle counts={tri_counts} => NOT vertex-transitive.")


def suite4_ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"constant:{type(node.value).__name__}@{node.lineno}")
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(f"op:{type(node).__name__}@{node.lineno}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "complex"):
                bad.append(f"call:{node.func.id}@{node.lineno}")
    assert not bad, f"AST audit failed: {bad}"
    print("Suite 4 PASS: AST clean (zero float/complex/Div/Pow/pow).")


def main():
    suite1_standard_polynomial()
    suite2_component_and_nonsingularity()
    suite3_graph_properties()
    suite4_ast_self_audit()
    print("ALL 4 SUITES PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
