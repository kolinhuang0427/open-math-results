"""Independent zero-float verifier for targets/cgw-1404.4020-frakA-closure.

Written directly from PROOF.md and arXiv:1404.4020v1 (Appendix.C.Invariant.tex,
7.1.Ternary.tex, 3.Preliminaries.tex) BEFORE reading finder's verify.py.
Pure stdlib int/Fraction, AST-verified zero float and zero `/`.
"""

import ast
from fractions import Fraction
import itertools
import sys


def contract_holant(kappa, n_verts, sigs, int_edges, ext_ports, points=None):
    """Exact raw Holant contraction over [kappa]^{|int_edges|} using pure int.

    sigs[u]: callable taking tuple of length deg(u) returning int.
    int_edges: list of ((u, slot_u), (v, slot_v)) (allows self-loops and parallel edges).
    ext_ports: list of (u, slot_u) of length r.
    Returns dict mapping x in points (or all of [kappa]^r) to exact int value.
    """
    arities = [0] * n_verts
    for (u, su), (v, sv) in int_edges:
        arities[u] = max(arities[u], su + 1)
        arities[v] = max(arities[v], sv + 1)
    for u, su in ext_ports:
        arities[u] = max(arities[u], su + 1)

    r = len(ext_ports)
    pts = list(itertools.product(range(kappa), repeat=r)) if points is None else list(points)
    all_sigmas = list(itertools.product(range(kappa), repeat=len(int_edges)))
    edge_slots = [(u, su, v, sv) for (u, su), (v, sv) in int_edges]
    out = {}
    for x in pts:
        total = 0
        base_args = [[0] * arities[u] for u in range(n_verts)]
        for j, (u, su) in enumerate(ext_ports):
            base_args[u][su] = x[j]
        for sigma in all_sigmas:
            args = [row[:] for row in base_args]
            for idx, (u, su, v, sv) in enumerate(edge_slots):
                val = sigma[idx]
                args[u][su] = val
                args[v][sv] = val
            prod = 1
            for u in range(n_verts):
                prod *= sigs[u](tuple(args[u]))
                if prod == 0:
                    break
            total += prod
        out[x] = total
    return out


def t1_sig(z):
    return lambda tup: z


def t2_sig(x, y):
    return lambda tup: x if tup[0] == tup[1] else y


def t3_sig(a, b, c):
    def f(tup):
        k = len({tup[0], tup[1], tup[2]})
        if k == 1:
            return a
        if k == 2:
            return b
        return c
    return f


def lambda_alt(F):
    return F[(0, 0, 0)] - F[(0, 0, 1)] - F[(0, 1, 0)] - F[(1, 0, 0)] + 2 * F[(0, 1, 2)]


def is_symmetric_t3(F, kappa):
    a = F[(0, 0, 0)]
    b = F[(0, 0, 1)]
    c = F[(0, 1, 2)]
    for x in itertools.product(range(kappa), repeat=3):
        k = len(set(x))
        exp = a if k == 1 else (b if k == 2 else c)
        if F[x] != exp:
            return False
    return True


def sym_triple(F):
    a = F[(0, 0, 0)]
    b = Fraction(F[(0, 0, 1)] + F[(0, 1, 0)] + F[(1, 0, 0)], 3)
    c = F[(0, 1, 2)]
    return (a, b, c)


def check_row_eigenvector(M):
    """Verify v^T M = lam * v^T for v^T = (1, -3, 2)."""
    v = [Fraction(1, 1), Fraction(-3, 1), Fraction(2, 1)]
    vM = [sum(v[i] * M[i][j] for i in range(3)) for j in range(3)]
    lam = vM[0]
    assert vM == [lam * v[j] for j in range(3)], f"v^T M = {vM} not proportional to (1,-3,2)"
    return lam


def matching_partitions(r):
    """Enumerate all matchings on {0, ..., r-1}."""
    res = []

    def bt(idx, used, cur):
        if idx == r:
            res.append(tuple(cur))
            return
        if used & (1 << idx):
            bt(idx + 1, used, cur)
            return
        # Leave idx unmatched
        bt(idx + 1, used, cur)
        # Match idx with some j > idx
        for j in range(idx + 1, r):
            if not (used & (1 << j)):
                bt(idx + 1, used | (1 << idx) | (1 << j), cur + [(idx, j)])

    bt(0, 0, [])
    return res


def rref_solve(A, b):
    """Exact Fraction Gaussian elimination: check consistency and return solution."""
    m = len(A)
    n = len(A[0])
    aug = [A[i][:] + [b[i]] for i in range(m)]
    pivots = []
    row = 0
    for col in range(n):
        piv = None
        for r in range(row, m):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        aug[row], aug[piv] = aug[piv], aug[row]
        pv = aug[row][col]
        aug[row] = [Fraction(x.numerator * pv.denominator, x.denominator * pv.numerator) for x in aug[row]]
        for r in range(m):
            if r != row and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[row][c] for c in range(n + 1)]
        pivots.append((row, col))
        row += 1
    for r in range(row, m):
        if aug[r][n] != 0:
            return None
    sol = [Fraction(0, 1)] * n
    for r, c in pivots:
        sol[c] = aug[r][n]
    return sol


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == "check_ast_zero_float":
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"Float literal at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"Division '/' at line {node.lineno}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError(f"'float' name at line {node.lineno}")


def main():
    check_ast_zero_float(__file__)

    # 1. Step 1 basis identities & Lambda(P_M) == 0 for kappa=3,4,5
    m3 = matching_partitions(3)
    assert len(m3) == 4
    for kappa in (3, 4, 5):
        for pm in m3:
            F = {
                x: Fraction(1 if all(x[i] == x[j] for i, j in pm) else 0, 1)
                for x in itertools.product(range(kappa), repeat=3)
            }
            assert lambda_alt(F) == 0
        for b, c in [(0, 1), (2, -5), (7, 3)]:
            a = 3 * b - 2 * c
            for x in itertools.product(range(kappa), repeat=3):
                t0 = 1
                t1 = (1 if x[0] == x[1] else 0) + (1 if x[1] == x[2] else 0) + (1 if x[0] == x[2] else 0)
                assert t3_sig(a, b, c)(x) == c * t0 + (b - c) * t1
    print("OK Step 1 basis identities and Lambda(P_M)=0 (kappa=3..5)")

    # 2. Local holographic transformation gadget (7.1.Ternary.tex lem:ternary:construct_abb)
    for kappa in (3, 4, 5, 6):
        for x_val, y_val in [(2, -1), (5, 3), (4, 4)]:
            # Build 3x3 matrix M by contracting basis e1=(1,0,0), e2=(0,1,0), e3=(0,0,1)
            cols = []
            for basis in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
                sigs = [t3_sig(*basis), t2_sig(x_val, y_val), t2_sig(x_val, y_val), t2_sig(x_val, y_val)]
                int_edges = [((0, 0), (1, 0)), ((0, 1), (2, 0)), ((0, 2), (3, 0))]
                ext_ports = [(1, 1), (2, 1), (3, 1)]
                F = contract_holant(kappa, 4, sigs, int_edges, ext_ports)
                assert is_symmetric_t3(F, kappa)
                cols.append((F[(0, 0, 0)], F[(0, 0, 1)], F[(0, 1, 2)]))
            M = [[Fraction(cols[j][i], 1) for j in range(3)] for i in range(3)]
            lam = check_row_eigenvector(M)
            assert lam == (x_val - y_val) ** 3
            # Also check published formulas in 7.1.Ternary.tex L78-83
            a, b, c = 5, 1, -1
            D = (b - c) * (x_val - y_val) + (a + (kappa - 3) * b - (kappa - 2) * c) * y_val
            A_val = a - 3 * b + 2 * c
            out_a = sum(M[0][j] * [a, b, c][j] for j in range(3))
            out_b = sum(M[1][j] * [a, b, c][j] for j in range(3))
            out_c = sum(M[2][j] * [a, b, c][j] for j in range(3))
            assert out_a - out_b == (x_val - y_val) ** 2 * (2 * D + A_val * (x_val - y_val))
            assert out_b - out_c == (x_val - y_val) ** 2 * D
    print("OK 7.1.Ternary.tex local holographic gadget (kappa=3..6, lam=(x-y)^3, incl. lam=0)")

    # 3. Triangle gadget (7.1.Ternary.tex lem:ternary:fixed_point)
    # (a) Equal <3s-2t, s, t> matches published L201-209 verbatim!
    for kappa in (3, 4, 5):
        for s, t in [(2, 1), (-1, 3)]:
            a = 3 * s - 2 * t
            f = t3_sig(a, s, t)
            sigs = [f, f, f]
            int_edges = [((0, 1), (1, 0)), ((1, 1), (2, 0)), ((2, 1), (0, 0))]
            ext_ports = [(0, 2), (1, 2), (2, 2)]
            F = contract_holant(kappa, 3, sigs, int_edges, ext_ports)
            assert is_symmetric_t3(F, kappa)
            assert lambda_alt(F) == 0
            sp = (
                (5 * kappa + 14) * s**3
                + (kappa**2 + 9 * kappa - 42) * s**2 * t
                + (7 * kappa**2 - 33 * kappa + 42) * s * t**2
                + (kappa - 2) * (kappa**2 - 6 * kappa + 7) * t**3
            )
            tp = (
                (kappa + 14) * s**3
                + 21 * (kappa - 2) * s**2 * t
                + 3 * (3 * kappa**2 - 15 * kappa + 14) * s * t**2
                + (kappa**3 - 9 * kappa**2 + 23 * kappa - 14) * t**3
            )
            assert F[(0, 0, 0)] == 3 * sp - 2 * tp
            assert F[(0, 0, 1)] == sp
            assert F[(0, 1, 2)] == tp
        # (b) Inhomogeneous triangle: 1 varying f_s + 2 distinct fixed F_A signatures -> row eigenvector!
        f1 = t3_sig(3 * 2 - 2 * 5, 2, 5)
        f2 = t3_sig(3 * (-3) - 2 * 1, -3, 1)
        cols = []
        for basis in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
            sigs = [t3_sig(*basis), f1, f2]
            int_edges = [((0, 1), (1, 0)), ((1, 1), (2, 0)), ((2, 1), (0, 0))]
            ext_ports = [(0, 2), (1, 2), (2, 2)]
            F = contract_holant(kappa, 3, sigs, int_edges, ext_ports)
            cols.append(sym_triple(F))
        M_tri = [[cols[j][i] for j in range(3)] for i in range(3)]
        check_row_eigenvector(M_tri)
    print("OK 7.1.Ternary.tex triangle gadget (exact L201-209 formulas + inhomogeneous row eigenvector)")

    # 4. Self-loops, parallel edges, asymmetric mixed gadget (with T1, T2, F_A), and non-planar K_4-based gadget
    # (a) Self-loop + parallel edges + T1 + T2 + F_A at kappa=3
    kappa = 3
    fA1 = t3_sig(3 * 2 - 2 * (-1), 2, -1)
    fA2 = t3_sig(3 * 4 - 2 * 3, 4, 3)
    # Vertex 0: fA1 with self-loop on (0,1), leg 2 to vertex 1
    # Vertex 1: fA2 with parallel double edge to vertex 2 (slots 1,2 <-> 0,1)
    # Vertex 2: fA1 with leg 2 to ext 0; Wait need 3 external edges!
    # Build 4-vertex mixed gadget:
    # v0: fA1, self-loop (0,1)-(0,2), (0,0) -> v2(0)
    # v1: T1(5) -> v2(1)
    # v2: fA2, (2,2) -> v3(0)
    # v3: fA1, (3,1) -> ext0, (3,2) -> ext1
    # v4: fA2, (4,0)-(4,1) parallel to v5(0)-(5,1), (4,2) -> ext2
    # Better: connected 4-vertex gadget with self-loop AND parallel edges AND 3 ext legs!
    # v0 (fA1): slots 0,1 self-loop; slot 2 -> v2(0)
    # v1 (T2(2,-3)): slot 0 -> v2(1); slot 1 -> v3(0)
    # v2 (fA2): slot 2 -> v3(1)  [parallel-ish cycle v1-v2-v3]
    # v3 (fA1): slot 2 -> ext0   [wait we want 3 ext legs -> add v4 (fA2) with double edge to v5 (fA1) -> nope!]
    # Simple connected 4-vertex gadget: v0,v1,v2,v3 (all degree 3) + v4 (T2) + v5 (T1):
    # v0 (fA1): (0,0)-(0,1) self-loop, (0,2)->v1(0)
    # v1 (fA2): (1,1)-(1,2) parallel with v2(0)-(2,1)
    # v2 (fA1): (2,2)->v3(0)
    # v3 (fA2): (3,1)->ext0, (3,2)->v4(0)
    # v4 (T2(3,-2)): (4,1)->v5(0)
    # v5 (fA1): (5,1)->ext1, (5,2)->ext2
    sigs = [fA1, fA2, fA1, fA2, t2_sig(3, -2), fA1]
    int_edges = [
        ((0, 0), (0, 1)),
        ((0, 2), (1, 0)),
        ((1, 1), (2, 0)),
        ((1, 2), (2, 1)),
        ((2, 2), (3, 0)),
        ((3, 2), (4, 0)),
        ((4, 1), (5, 0)),
    ]
    ext_ports = [(3, 1), (5, 1), (5, 2)]
    lam_pts = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 1, 2)]
    F_loop_par = contract_holant(kappa, 6, sigs, int_edges, ext_ports, points=lam_pts)
    assert lambda_alt(F_loop_par) == 0

    sigs_k4 = [fA1, fA2, fA1, fA2, fA1, fA2, fA1]
    # K_4 on 0,1,2,3; subdivide (0,1) by 4, (1,2) by 5, (2,0) by 6; ext ports on 4,5,6!
    int_edges_k4 = [
        ((0, 0), (3, 0)),
        ((1, 0), (3, 1)),
        ((2, 0), (3, 2)),
        ((0, 1), (4, 0)), ((4, 1), (1, 1)),
        ((1, 2), (5, 0)), ((5, 1), (2, 1)),
        ((2, 2), (6, 0)), ((6, 1), (0, 2)),
    ]
    ext_k4 = [(4, 2), (5, 2), (6, 2)]
    F_k4 = contract_holant(3, 7, sigs_k4, int_edges_k4, ext_k4, points=lam_pts)
    assert lambda_alt(F_k4) == 0

    # Linear recurrence with 1 varying f_s + parallel edges + T1 + F_A (testing exact row eigenvector!)
    cols = []
    for basis in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        sigs_rec = [t3_sig(*basis), fA1, fA2, fA2, t1_sig(7)]
        ie_rec = [
            ((0, 0), (1, 0)),
            ((0, 2), (2, 0)),
            ((1, 1), (3, 0)),
            ((1, 2), (3, 1)),
            ((2, 2), (4, 0)),
        ]
        ep_rec = [(0, 1), (2, 1), (3, 2)]
        F_rec = contract_holant(3, 5, sigs_rec, ie_rec, ep_rec, points=lam_pts)
        cols.append(sym_triple(F_rec))
    M_rec = [[cols[j][i] for j in range(3)] for i in range(3)]
    lam_rec = check_row_eigenvector(M_rec)
    print(f"OK self-loop/parallel/K4-subdiv gadgets (Lambda=0) & mixed recursive lam={lam_rec}")

    # 5. 4-ary matching-partition decomposition check (2 F_A vertices joined by 1 edge) at kappa=3,4
    m4 = matching_partitions(4)
    assert len(m4) == 10
    for kappa in (3, 4):
        f1 = t3_sig(3 * 2 - 2 * 7, 2, 7)
        f2 = t3_sig(3 * (-1) - 2 * 4, -1, 4)
        F4 = contract_holant(kappa, 2, [f1, f2], [((0, 2), (1, 2))], [(0, 0), (0, 1), (1, 0), (1, 1)])
        tuples = list(itertools.product(range(kappa), repeat=4))
        A_mat = [
            [Fraction(1 if all(x[i] == x[j] for i, j in pm) else 0, 1) for pm in m4]
            for x in tuples
        ]
        b_vec = [F4[x] for x in tuples]
        sol = rref_solve(A_mat, b_vec)
        assert sol is not None, f"4-ary contraction not in span of matchings for kappa={kappa}"
    print("OK 4-ary matching-partition exact span check (kappa=3,4)")

    # 6. Negative controls: EQ_3 = <1,0,0>, AD_{3,3} = <0,0,1>, and triangle with 1 fixed EQ_3
    assert lambda_alt({x: t3_sig(1, 0, 0)(x) for x in itertools.product(range(3), repeat=3)}) == 1
    assert lambda_alt({x: t3_sig(0, 0, 1)(x) for x in itertools.product(range(3), repeat=3)}) == 2
    F_bad = contract_holant(
        3,
        3,
        [t3_sig(1, 0, 0), fA1, fA2],
        [((0, 1), (1, 0)), ((1, 1), (2, 0)), ((2, 1), (0, 0))],
        [(0, 2), (1, 2), (2, 2)],
    )
    bad_lam = lambda_alt(F_bad)
    assert bad_lam != 0
    print(f"OK negative controls: Lambda(EQ_3)=1, Lambda(AD_3)=2, triangle with EQ_3 has Lambda={bad_lam} != 0")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
