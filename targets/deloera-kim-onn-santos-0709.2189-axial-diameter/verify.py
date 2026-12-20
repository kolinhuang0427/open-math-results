import ast
import collections
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(f"line {getattr(node, 'lineno', '?')}: forbidden op {type(node).__name__}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"line {getattr(node, 'lineno', '?')}: forbidden const {type(node.value).__name__}")
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("pow", "float", "complex"):
                bad.append(f"line {getattr(node, 'lineno', '?')}: forbidden call {fn.id}")
            if isinstance(fn, ast.Attribute) and fn.attr in ("pow", "float", "complex"):
                bad.append(f"line {getattr(node, 'lineno', '?')}: forbidden attr {fn.attr}")
    if bad:
        raise AssertionError("AST self-audit failed:\n" + "\n".join(bad))


def make_system():
    # Variables indexed e = 9*i + 3*j + k for i, j, k in {0, 1, 2}
    rows = []
    for i in range(3):
        r = [0] * 27
        for j in range(3):
            for k in range(3):
                r[9 * i + 3 * j + k] = 1
        rows.append(r)
    for j in range(2):
        r = [0] * 27
        for i in range(3):
            for k in range(3):
                r[9 * i + 3 * j + k] = 1
        rows.append(r)
    for k in range(2):
        r = [0] * 27
        for i in range(3):
            for j in range(3):
                r[9 * i + 3 * j + k] = 1
        rows.append(r)
    return rows


def solve_bareiss_multi(mat, rhss):
    # Exact fraction-free Bareiss Gauss-Jordan on a 7x7 integer matrix with multiple RHS columns.
    # Returns (det, sols) with det > 0 and mat * sols[t] == det * rhss[t].
    n = 7
    m = len(rhss)
    M = [list(mat[i]) + [rhss[t][i] for t in range(m)] for i in range(n)]
    prev_piv = 1
    for k in range(n):
        piv_row = -1
        for i in range(k, n):
            if M[i][k] != 0:
                piv_row = i
                break
        if piv_row == -1:
            return 0, None
        if piv_row != k:
            M[k], M[piv_row] = M[piv_row], M[k]
        piv = M[k][k]
        for i in range(n):
            if i == k:
                continue
            aik = M[i][k]
            for j in range(k + 1, n + m):
                num = M[i][j] * piv - aik * M[k][j]
                assert num % prev_piv == 0
                M[i][j] = num // prev_piv
            M[i][k] = 0
        prev_piv = piv
    det = prev_piv
    sols = [[M[i][n + t] for i in range(n)] for t in range(m)]
    if det < 0:
        det = -det
        sols = [[-v for v in vec] for vec in sols]
    return det, sols


def verify_axial_polytope():
    a = [4699, 2976, 4459]
    b = [1467, 1628, 9039]
    c = [3103, 1232, 7799]
    assert sum(a) == sum(b) == sum(c) == 12134
    assert b[2] + c[2] - sum(a) == 4704 > max(a)
    for j, k in ((0, 1), (0, 2), (1, 2)):
        assert a[j] + a[k] >= 4704

    A = make_system()
    cols = [[A[r][e] for r in range(7)] for e in range(27)]
    rhs = a + b[:2] + c[:2]

    seed = (3, 7, 8, 11, 15, 17, 26)
    verts = {seed: 0}
    adj = []
    q = collections.deque([seed])

    while q:
        B = q.popleft()
        u = verts[B]
        Bs = set(B)
        nb_vars = [e for e in range(27) if e not in Bs]
        mat = [[A[r][B[j]] for j in range(7)] for r in range(7)]
        det, sols = solve_bareiss_multi(mat, [rhs] + [cols[e] for e in nb_vars])
        assert det > 0, f"Singular basis {B}"
        xB = sols[0]
        # Verify exact solution against ALL 9 axial marginal equations
        x_full = [0] * 27
        for j in range(7):
            assert xB[j] > 0, f"Degenerate vertex {B}: xB={xB}"
            x_full[B[j]] = xB[j]
        for i in range(3):
            assert sum(x_full[9 * i + 3 * j + k] for j in range(3) for k in range(3)) == det * a[i]
        for j in range(3):
            assert sum(x_full[9 * i + 3 * j + k] for i in range(3) for k in range(3)) == det * b[j]
        for k in range(3):
            assert sum(x_full[9 * i + 3 * j + k] for i in range(3) for j in range(3)) == det * c[k]
        # Pigeonhole check on T = {8, 17, 26} = {x_{0,2,2}, x_{1,2,2}, x_{2,2,2}}
        assert sum(1 for e in (8, 17, 26) if e in Bs) >= 2

        while len(adj) <= u:
            adj.append(set())
        out_nbrs = set()
        for idx, e in enumerate(nb_vars):
            dv = sols[1 + idx]
            for r in range(7):
                assert sum(A[r][B[j]] * dv[j] for j in range(7)) == det * cols[e][r]
            best_num = 0
            best_den = 0
            lr = -1
            for r in range(7):
                if dv[r] > 0:
                    if lr == -1:
                        best_num, best_den, lr = xB[r], dv[r], r
                    else:
                        lhs = xB[r] * best_den
                        rhs_c = best_num * dv[r]
                        assert lhs != rhs_c, f"Degenerate pivot at {B} entering {e}"
                        if lhs < rhs_c:
                            best_num, best_den, lr = xB[r], dv[r], r
            assert lr != -1, f"Unbounded ray at {B} entering {e}"
            B2 = tuple(sorted((Bs - {B[lr]}) | {e}))
            assert B2 != B
            if B2 not in verts:
                verts[B2] = len(verts)
                q.append(B2)
            v = verts[B2]
            while len(adj) <= v:
                adj.append(set())
            out_nbrs.add(v)
            adj[u].add(v)
            adj[v].add(u)
        assert len(out_nbrs) == 20, f"Expected 20 distinct pivot neighbors at {B}"

    V = len(verts)
    assert V == 3241, f"Expected V=3241, got {V}"
    assert all(len(nb) == 20 for nb in adj), "Not simple (degree != 20)"

    absent_counts = [0] * 27
    present_counts = [0] * 27
    for B in verts:
        Bs = set(B)
        for e in range(27):
            if e in Bs:
                present_counts[e] += 1
            else:
                absent_counts[e] += 1
    assert all(ac > 0 and pc > 0 for ac, pc in zip(absent_counts, present_counts))
    print(f"PASS: Exact Bareiss enumeration V={V}, simple deg=20, f=27 (min_absent={min(absent_counts)}, min_present={min(present_counts)})")

    # Exact all-pairs diameter via Python integer bitmask BFS (zero float!)
    adj_mask = [0] * V
    for u in range(V):
        m = 0
        for v in adj[u]:
            m |= 1 << v
        adj_mask[u] = m

    full_mask = (1 << V) - 1
    diam = 0
    cnt_at_6 = 0
    for s in range(V):
        seen = 1 << s
        frontier = seen
        dist = 0
        while frontier:
            nxt = 0
            f = frontier
            while f:
                lsb = f & -f
                u = lsb.bit_length() - 1
                f ^= lsb
                nxt |= adj_mask[u]
            nxt &= ~seen
            if not nxt:
                break
            dist += 1
            seen |= nxt
            frontier = nxt
            if dist == 6:
                cnt_at_6 += nxt.bit_count()
        assert seen == full_mask, f"Disconnected from {s}"
        if dist > diam:
            diam = dist
        assert dist <= 6, f"Found distance {dist} > 6 from source {s}"

    assert diam == 6, f"Expected diam=6, got {diam}"
    assert cnt_at_6 % 2 == 0
    pairs_at_6 = cnt_at_6 // 2
    assert pairs_at_6 == 559606, f"Expected 559606 pairs at dist 6, got {pairs_at_6}"
    print(f"PASS: Exact all-pairs bitmask BFS diam={diam} < 7 = f-d (pairs_at_6={pairs_at_6})")


def main():
    ast_self_audit(sys.argv[0])
    print("PASS: AST self-audit (zero float, zero complex, zero Div/Pow/pow)")
    verify_axial_polytope()
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
