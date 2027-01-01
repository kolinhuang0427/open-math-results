"""Independent pure-integer verifier for targets/kutin-cjtcs2007.001-lnn-reversal-depth.

Uses strictly +, -, * (imports strictly ast, signal, sys; zero floats/complex/
Decimal/Fraction, zero /, //, %, divmod, **, pow, round, bitwise/shift ops,
and zero dynamic execution helpers).

Verifies:
1. KMS Figure 8 explicit LNN CNOT reversal circuit (n = 2..12): yields P_n,
   dropping the last slice fails, depth = 3 (n = 2) / 2n + 2 (n = 3..12),
   size = n^2 - 1, and exact tightness (m_- = m_+ = n - 1, a + b = n - 1,
   every first firing of cut k = 0..n-2 has dc = -1).
2. Exact exhaustive GL_3(2) (168 matrices, 672 edges) and GL_4(2) (20,160
   matrices, 120,960 edges) checks of Lemma 1 (D_i and U_i component deltas,
   split characterization, Bruhat-length deltas, exact Case 2a / 2b pivot
   formulas, and Phase 1/2 invariants), plus exact minimum depth and size
   of P_3 (8, 8) and P_4 (10, 15).
3. BN-pair identities (D_i = U_i s_i U_i, involutions, P_n-conjugation
   P_n U_i P_n = D_{n-2-i}) for n = 2..8.
4. Deterministic LFSR-based Phase 1/2 split checks on n = 5..9 (>= 200 Case 2a
   and >= 200 Case 2b splits) plus arbitrary mixed GL_n(2) edge checks.
5. KMS Lemma 5.2 block-rank bounds (explicit on n = 3..25, closed-form on
   n = 3..200) and Cut-Pairing Reduction inequalities ruling out depth 2n + 1
   (and hence <= 2n by empty-slice padding) for all n = 3..200.
"""

import ast
import signal
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
    )
    banned_calls = {
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "float",
        "complex",
        "Decimal",
        "Fraction",
    }
    imports = set()
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, banned_ops):
            raise AssertionError("Disallowed op: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("Disallowed call: " + node.func.id)
    if not imports.issubset(allowed_imports):
        raise AssertionError("Disallowed imports: " + str(sorted(imports)))
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(imports))
        + " nodes="
        + str(nodes)
    )


def half_floor(x):
    h = 0
    while h + h + 1 < x:
        h += 1
    return h


def is_odd(x):
    h = half_floor(x)
    return x - (h + h) == 1


def pow2(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def xor_bit(a, b):
    return 0 if a == b else 1


def build_bit_tables(n):
    size = pow2(n)
    bits = [[0] * n for _ in range(size)]
    for x in range(1, size):
        rem = x
        for c in range(n):
            h = half_floor(rem)
            b = rem - (h + h)
            bits[x][c] = b
            rem = h
    xor_tbl = [[0] * size for _ in range(size)]
    first_bit = [-1] * size
    for x in range(size):
        bx = bits[x]
        for c in range(n):
            if bx[c] == 1:
                first_bit[x] = c
                break
        row = xor_tbl[x]
        for y in range(size):
            by = bits[y]
            out = 0
            place = 1
            for c in range(n):
                if bx[c] != by[c]:
                    out += place
                place = place + place
            row[y] = out
    return bits, xor_tbl, first_bit


def identity_rows(n):
    out = []
    for i in range(n):
        row = [0] * n
        row[i] = 1
        out.append(row)
    return out


def reversal_rows(n):
    out = []
    for i in range(n):
        row = [0] * n
        row[n - 1 - i] = 1
        out.append(row)
    return out


def clone_rows(M):
    return [r[:] for r in M]


def apply_gate_rows(M, dst, src):
    out = clone_rows(M)
    rd = out[dst]
    rs = out[src]
    for c in range(len(rd)):
        if rs[c] == 1:
            rd[c] = 1 - rd[c]
    return out


def mat_mul_f2(A, B):
    n = len(A)
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                if A[i][k] == 1 and B[k][j] == 1:
                    s = 1 - s
            out[i][j] = s
    return out


def conjugate_p(M):
    n = len(M)
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        src = M[n - 1 - i]
        dst = out[i]
        for j in range(n):
            dst[j] = src[n - 1 - j]
    return out


def elem_u(n, i):
    return apply_gate_rows(identity_rows(n), i, i + 1)


def elem_d(n, i):
    return apply_gate_rows(identity_rows(n), i + 1, i)


def elem_s(n, i):
    out = identity_rows(n)
    out[i], out[i + 1] = out[i + 1], out[i]
    return out


def bipartite_components_rows(M):
    """Returns (num_comps, row_comp_id) for bipartite support graph G(M)."""
    n = len(M)
    total = n + n
    parent = list(range(total))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra = find(a)
        rb = find(b)
        if ra != rb:
            parent[rb] = ra

    for r in range(n):
        row = M[r]
        for c in range(n):
            if row[c] == 1:
                union(r, n + c)
    seen = [False] * total
    cnt = 0
    for x in range(total):
        rx = find(x)
        if not seen[rx]:
            seen[rx] = True
            cnt += 1
    row_comp = [find(r) for r in range(n)]
    return cnt, row_comp


def inversions(w):
    inv = 0
    n = len(w)
    for i in range(n):
        wi = w[i]
        for j in range(i + 1, n):
            if wi > w[j]:
                inv += 1
    return inv


def bruhat_u_rows(M):
    """Bottom-to-top leftmost-pivot elimination yielding (w_U, ell_U)."""
    n = len(M)
    A = clone_rows(M)
    w = [-1] * n
    for r in range(n - 1, -1, -1):
        row = A[r]
        piv = -1
        for c in range(n):
            if row[c] == 1:
                piv = c
                break
        assert piv != -1, "Singular matrix"
        w[r] = piv
        for rp in range(r):
            rrow = A[rp]
            if rrow[piv] == 1:
                for c in range(piv, n):
                    if row[c] == 1:
                        rrow[c] = 1 - rrow[c]
    return tuple(w), inversions(w)


def bruhat_l_rows(M):
    return bruhat_u_rows(conjugate_p(M))


def row_add_inplace(dst, src):
    for c in range(len(dst)):
        if src[c] == 1:
            dst[c] = 1 - dst[c]


def row_min_supp(row):
    for c in range(len(row)):
        if row[c] == 1:
            return c
    return -1


def check_split_phase12(M, i):
    """Explicitly verifies Lemma 1(1,2) incl. Phase 1/2 invariants for D_i M."""
    n = len(M)
    Mp = apply_gate_rows(M, i + 1, i)
    c_m, _ = bipartite_components_rows(M)
    c_mp, rcomp_mp = bipartite_components_rows(Mp)
    assert c_mp == c_m + 1
    assert rcomp_mp[i] != rcomp_mp[i + 1]
    comp_a = rcomp_mp[i + 1]
    comp_b = rcomp_mp[i]
    # Component column sets in G(M')
    col_comp = [-1] * n
    for r in range(n):
        rc = rcomp_mp[r]
        for c in range(n):
            if Mp[r][c] == 1:
                if col_comp[c] == -1:
                    col_comp[c] = rc
                else:
                    assert col_comp[c] == rc
    # Phase 1 parallel elimination (r = n-1 down to i+2)
    A_m = clone_rows(M)
    A_mp = clone_rows(Mp)
    wp = [-1] * n
    w = [-1] * n
    for r in range(n - 1, i + 1, -1):
        # Invariant: every row t of A_mp stays supported in col_comp == rcomp_mp[t]
        for t in range(n):
            if t != i + 1:
                assert A_m[t] == A_mp[t]
            else:
                for c in range(n):
                    assert A_m[t][c] == xor_bit(A_mp[i + 1][c], A_mp[i][c])
            for c in range(n):
                if A_mp[t][c] == 1:
                    assert col_comp[c] == rcomp_mp[t]
        piv_p = row_min_supp(A_mp[r])
        piv = row_min_supp(A_m[r])
        assert piv_p != -1 and piv_p == piv
        wp[r] = piv_p
        w[r] = piv
        rp_row = A_mp[r]
        r_row = A_m[r]
        for t in range(r):
            if A_mp[t][piv_p] == 1:
                row_add_inplace(A_mp[t], rp_row)
            if A_m[t][piv] == 1:
                row_add_inplace(A_m[t], r_row)
    # Check Phase 1 post-condition just before rows i+1, i
    Q = clone_rows(A_mp)
    for t in range(n):
        if t != i + 1:
            assert A_m[t] == Q[t]
        else:
            for c in range(n):
                assert A_m[t][c] == xor_bit(Q[i + 1][c], Q[i][c])
    c_a = row_min_supp(Q[i + 1])
    c_b = row_min_supp(Q[i])
    assert c_a != -1 and c_b != -1 and c_a != c_b
    assert col_comp[c_a] == comp_a and col_comp[c_b] == comp_b
    assert Q[i][c_a] == 0 and Q[i + 1][c_b] == 0
    # Phase 2 on M'
    wp[i + 1] = c_a
    wp[i] = c_b
    for t in range(i):
        if A_mp[t][c_a] == 1:
            row_add_inplace(A_mp[t], Q[i + 1])
        if A_mp[t][c_b] == 1:
            row_add_inplace(A_mp[t], Q[i])
    # Phase 2 on M
    if c_a < c_b:
        case = "2a"
        w[i + 1] = c_a
        row_m_ip1 = A_m[i + 1][:]
        assert A_m[i][c_a] == 0
        w[i] = c_b
        for t in range(i):
            if A_m[t][c_a] == 1:
                row_add_inplace(A_m[t], row_m_ip1)
            if A_m[t][c_b] == 1:
                row_add_inplace(A_m[t], Q[i])
    else:
        case = "2b"
        w[i + 1] = c_b
        row_m_ip1 = A_m[i + 1][:]
        assert A_m[i][c_b] == 1
        row_add_inplace(A_m[i], row_m_ip1)
        assert A_m[i] == Q[i + 1]
        w[i] = c_a
        for t in range(i):
            if A_m[t][c_b] == 1:
                row_add_inplace(A_m[t], row_m_ip1)
            if A_m[t][c_a] == 1:
                row_add_inplace(A_m[t], Q[i + 1])
    # All rows t < i match identically
    for t in range(i):
        assert A_m[t] == A_mp[t]
    # Phase 3
    for r in range(i - 1, -1, -1):
        piv_p = row_min_supp(A_mp[r])
        piv = row_min_supp(A_m[r])
        assert piv_p == piv and piv_p != -1
        wp[r] = piv_p
        w[r] = piv
        for t in range(r):
            if A_mp[t][piv_p] == 1:
                row_add_inplace(A_mp[t], A_mp[r])
            if A_m[t][piv] == 1:
                row_add_inplace(A_m[t], A_m[r])
    # Verify exact Case 2a / 2b relation against bruhat_u_rows
    wu_m, ell_m = bruhat_u_rows(M)
    wu_mp, ell_mp = bruhat_u_rows(Mp)
    assert tuple(w) == wu_m and tuple(wp) == wu_mp
    if case == "2a":
        assert wu_mp == wu_m and ell_mp == ell_m
    else:
        swapped = list(wu_m)
        swapped[i], swapped[i + 1] = swapped[i + 1], swapped[i]
        assert wu_mp == tuple(swapped) and ell_mp == ell_m - 1
    return case


def check_kms_fig8():
    for n in range(2, 13):
        I = identity_rows(n)
        P = reversal_rows(n)
        hf_n = half_floor(n)
        hf_nm1 = half_floor(n - 1)
        slices = []
        for t in range(n + 1):
            if not is_odd(t):
                s1 = [(k + k, k + k + 1) for k in range(hf_n)]
                s2 = [(k + k + 2, k + k + 1) for k in range(hf_nm1)]
            else:
                s1 = [(k + k + 1, k + k) for k in range(hf_n)]
                s2 = [(k + k + 1, k + k + 2) for k in range(hf_nm1)]
            if s1:
                slices.append(s1)
            if s2:
                slices.append(s2)
        expected_depth = 3 if n == 2 else (n + n + 2)
        assert len(slices) == expected_depth
        # Execute full circuit and track exact Bruhat/component metrics
        M = clone_rows(I)
        gates = []
        for s in slices:
            for dst, src in s:
                M = apply_gate_rows(M, dst, src)
                gates.append((dst, src))
        assert M == P
        assert len(gates) == n * n - 1
        # Dropping last slice fails
        M_short = clone_rows(I)
        for s in slices[:-1]:
            for dst, src in s:
                M_short = apply_gate_rows(M_short, dst, src)
        assert M_short != P
        # Trace serialized sequence
        M_cur = clone_rows(I)
        c_cur, _ = bipartite_components_rows(M_cur)
        m_minus = 0
        m_plus = 0
        num_u = 0
        num_d = 0
        first_seen = [False] * (n - 1)
        first_dc = []
        for dst, src in gates:
            if dst < src:
                cut = dst
                num_u += 1
            else:
                cut = src
                num_d += 1
            M_next = apply_gate_rows(M_cur, dst, src)
            c_next, _ = bipartite_components_rows(M_next)
            dc = c_next - c_cur
            assert dc in (-1, 0, 1)
            if dc == -1:
                m_minus += 1
            elif dc == 1:
                m_plus += 1
            if not first_seen[cut]:
                first_seen[cut] = True
                assert dc == -1
                first_dc.append(dc)
            M_cur = M_next
            c_cur = c_next
        assert len(first_dc) == n - 1
        assert m_minus == n - 1 and m_plus == n - 1
        tri = half_floor(n * (n - 1))
        a = num_u - tri
        b = num_d - tri
        assert a >= 0 and b >= 0 and a + b == n - 1
        if n in (2, 3, 4, 6, 12):
            print(
                "KMS_FIG8 n="
                + str(n)
                + " depth="
                + str(len(slices))
                + " size="
                + str(len(gates))
                + " m-="
                + str(m_minus)
                + " m+="
                + str(m_plus)
                + " a="
                + str(a)
                + " b="
                + str(b)
                + " first_cut_dc=all_-1"
            )
    print("KMS_FIG8_ALL_OK n=2..12")


def check_bn_and_conjugation():
    for n in range(2, 9):
        I = identity_rows(n)
        P = reversal_rows(n)
        assert conjugate_p(I) == I
        assert conjugate_p(P) == P
        _, ell_u_i = bruhat_u_rows(I)
        _, ell_l_i = bruhat_l_rows(I)
        _, ell_u_p = bruhat_u_rows(P)
        _, ell_l_p = bruhat_l_rows(P)
        tri = half_floor(n * (n - 1))
        assert ell_u_i == 0 and ell_l_i == 0
        assert ell_u_p == tri and ell_l_p == tri
        ci, _ = bipartite_components_rows(I)
        cp, _ = bipartite_components_rows(P)
        assert ci == n and cp == n
        for i in range(n - 1):
            U = elem_u(n, i)
            D = elem_d(n, i)
            S = elem_s(n, i)
            assert mat_mul_f2(U, U) == I
            assert mat_mul_f2(D, D) == I
            assert mat_mul_f2(S, S) == I
            assert mat_mul_f2(mat_mul_f2(U, S), U) == D
            assert conjugate_p(U) == elem_d(n, n - 2 - i)
            assert conjugate_p(D) == elem_u(n, n - 2 - i)
            # Check BN-pair delta ell_U in {-1, 0, 1} on P and U_k*D_k combos
            _, el_d_p = bruhat_u_rows(mat_mul_f2(D, P))
            assert el_d_p - ell_u_p in (-1, 0, 1)
            assert bruhat_u_rows(mat_mul_f2(U, P))[1] == ell_u_p
            assert bruhat_l_rows(mat_mul_f2(D, P))[1] == ell_l_p
            assert bruhat_l_rows(mat_mul_f2(U, P))[1] - ell_l_p in (-1, 0, 1)
    print("BN_AND_CONJUGATION_OK n=2..8")


def fast_comp_tuple(M, n, bits):
    total = n + n
    parent = list(range(total))
    for r in range(n):
        br = bits[M[r]]
        for c in range(n):
            if br[c] == 1:
                x = r
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                y = n + c
                while parent[y] != y:
                    parent[y] = parent[parent[y]]
                    y = parent[y]
                if x != y:
                    parent[y] = x
    roots = [0] * total
    cnt = 0
    for x in range(total):
        y = x
        while parent[y] != y:
            parent[y] = parent[parent[y]]
            y = parent[y]
        if roots[y] == 0:
            cnt += 1
            roots[y] = cnt
        roots[x] = roots[y]
    return cnt, tuple(roots[:n])


def fast_bruhat_u(M, n, bits, xor_tbl, first_bit):
    A = list(M)
    w = [0] * n
    for r in range(n - 1, -1, -1):
        row = A[r]
        piv = first_bit[row]
        w[r] = piv
        for rp in range(r):
            if bits[A[rp]][piv] == 1:
                A[rp] = xor_tbl[A[rp]][row]
    inv = 0
    for i in range(n):
        wi = w[i]
        for j in range(i + 1, n):
            if wi > w[j]:
                inv += 1
    return tuple(w), inv


def fast_conjugate_p_tuple(M, n, rev_tbl):
    return tuple(rev_tbl[M[n - 1 - i]] for i in range(n))


def rows_from_tuple(M, bits):
    return [bits[x][:] for x in M]


def all_slices(n):
    res = []

    def bt(i, cur):
        if i >= n - 1:
            if cur:
                res.append(tuple(cur))
            return
        bt(i + 1, cur)
        bt(i + 2, cur + [(i, i + 1)])
        bt(i + 2, cur + [(i + 1, i)])

    bt(0, [])
    return res


def check_exhaustive_gl(n, expected_mats, expected_min_depth, expected_min_size, expected_2a, expected_2b):
    bits, xor_tbl, first_bit = build_bit_tables(n)
    size = pow2(n)
    rev_tbl = [0] * size
    for x in range(size):
        bx = bits[x]
        val = 0
        place = 1
        for c in range(n):
            if bx[n - 1 - c] == 1:
                val += place
            place = place + place
        rev_tbl[x] = val
    I = tuple(pow2(i) for i in range(n))
    P = tuple(pow2(n - 1 - i) for i in range(n))
    gates = [(i, i + 1) for i in range(n - 1)] + [(i + 1, i) for i in range(n - 1)]
    # Sequential BFS for full GL_n(2) and min size
    dist_s = {I: 0}
    frontier = [I]
    while frontier:
        nf = []
        for M in frontier:
            d = dist_s[M] + 1
            for dst, src in gates:
                L = list(M)
                L[dst] = xor_tbl[L[dst]][L[src]]
                M2 = tuple(L)
                if M2 not in dist_s:
                    dist_s[M2] = d
                    nf.append(M2)
        frontier = nf
    assert len(dist_s) == expected_mats
    assert dist_s[P] == expected_min_size
    # Depth BFS for min depth
    sl = all_slices(n)
    dist_d = {I: 0}
    frontier = [I]
    while frontier:
        nf = []
        for M in frontier:
            d = dist_d[M] + 1
            for s in sl:
                L = list(M)
                for dst, src in s:
                    L[dst] = xor_tbl[L[dst]][L[src]]
                M2 = tuple(L)
                if M2 not in dist_d:
                    dist_d[M2] = d
                    nf.append(M2)
        frontier = nf
    assert len(dist_d) == expected_mats
    assert dist_d[P] == expected_min_depth
    # Precompute c, rcomp, w_U, ell_U for every matrix in GL_n(2)
    comp_c = {}
    comp_rc = {}
    wu_map = {}
    ell_u = {}
    for M in dist_s:
        cc, rc = fast_comp_tuple(M, n, bits)
        comp_c[M] = cc
        comp_rc[M] = rc
        w, el = fast_bruhat_u(M, n, bits, xor_tbl, first_bit)
        wu_map[M] = w
        ell_u[M] = el
    # Check every D_i and U_i edge across all of GL_n(2)
    splits_2a = 0
    splits_2b = 0
    edges = 0
    for M in dist_s:
        cm = comp_c[M]
        wum = wu_map[M]
        eum = ell_u[M]
        pM = fast_conjugate_p_tuple(M, n, rev_tbl)
        elm = ell_u[pM]
        for i in range(n - 1):
            # D_i: row i+1 ^= row i
            Ld = list(M)
            Ld[i + 1] = xor_tbl[Ld[i + 1]][Ld[i]]
            Md = tuple(Ld)
            edges += 1
            cmd = comp_c[Md]
            dc = cmd - cm
            assert dc in (-1, 0, 1)
            rcd = comp_rc[Md]
            is_split = rcd[i] != rcd[i + 1]
            assert (dc == 1) == is_split
            eumd = ell_u[Md]
            assert eumd - eum in (-1, 0, 1)
            elmd = ell_u[fast_conjugate_p_tuple(Md, n, rev_tbl)]
            assert elmd == elm
            if dc == 1:
                assert eumd in (eum - 1, eum)
                wumd = wu_map[Md]
                if eumd == eum:
                    assert wumd == wum
                    splits_2a += 1
                else:
                    sw = list(wum)
                    sw[i], sw[i + 1] = sw[i + 1], sw[i]
                    assert wumd == tuple(sw)
                    splits_2b += 1
                # Full Phase 1/2 invariant check on GL_3(2) (all 60) and sample of GL_4(2)
                if n == 3 or (splits_2a + splits_2b <= 120):
                    c_res = check_split_phase12(rows_from_tuple(M, bits), i)
                    assert (c_res == "2a") == (eumd == eum)
            # U_i: row i ^= row i+1
            Lu = list(M)
            Lu[i] = xor_tbl[Lu[i]][Lu[i + 1]]
            Mu = tuple(Lu)
            edges += 1
            cmu = comp_c[Mu]
            dcu = cmu - cm
            assert dcu in (-1, 0, 1)
            rcu = comp_rc[Mu]
            assert (dcu == 1) == (rcu[i] != rcu[i + 1])
            assert ell_u[Mu] == eum
            elmu = ell_u[fast_conjugate_p_tuple(Mu, n, rev_tbl)]
            assert elmu - elm in (-1, 0, 1)
            if dcu == 1:
                assert elmu in (elm - 1, elm)
    assert splits_2a == expected_2a and splits_2b == expected_2b
    print(
        "EXHAUSTIVE_GL"
        + str(n)
        + " n_mats="
        + str(expected_mats)
        + " edges="
        + str(edges)
        + " min_depth="
        + str(expected_min_depth)
        + " min_size="
        + str(expected_min_size)
        + " splits_2a="
        + str(splits_2a)
        + " splits_2b="
        + str(splits_2b)
        + " ALL_OK"
    )


class LfsrRng:
    """Deterministic 31-bit maximal-length LFSR using pure list/XOR operations."""

    def __init__(self, seed_bits):
        self.state = seed_bits[:]

    def next_bit(self):
        # x^31 + x^28 + 1
        nb = xor_bit(self.state[30], self.state[27])
        self.state = [nb] + self.state[:-1]
        return nb

    def rand_below(self, m):
        # Rejection sampling using smallest power of 2 >= m (pure + and *)
        nbits = 0
        cap = 1
        while cap < m:
            cap = cap + cap
            nbits += 1
        while True:
            val = 0
            place = 1
            for _ in range(nbits):
                if self.next_bit() == 1:
                    val += place
                place = place + place
            if val < m:
                return val


def random_invertible_block(k, rng):
    """Generates a well-mixed matrix in GL_k(2) via random transvections & swaps."""
    M = identity_rows(k)
    if k <= 1:
        return M
    steps = k * k + 6
    for _ in range(steps):
        a = rng.rand_below(k)
        b = rng.rand_below(k - 1)
        if b >= a:
            b += 1
        if rng.next_bit() == 0:
            row_add_inplace(M[a], M[b])
        else:
            M[a], M[b] = M[b], M[a]
    return M


def random_perm(n, rng):
    p = list(range(n))
    for i in range(n - 1, 0, -1):
        j = rng.rand_below(i + 1)
        p[i], p[j] = p[j], p[i]
    return p


def check_random_phase12():
    seed = [1 if is_odd(k * k + 3 * k + 1) else 0 for k in range(31)]
    rng = LfsrRng(seed)
    cnt_2a = 0
    cnt_2b = 0
    # Structured 2-block (and 3-block) split tests with random row/col perms
    for n in (5, 6, 7, 8, 9):
        for _ in range(120):
            split_k = 1 + rng.rand_below(n - 1)
            A = random_invertible_block(split_k, rng)
            B = random_invertible_block(n - split_k, rng)
            Mp_base = [[0] * n for _ in range(n)]
            for r in range(split_k):
                for c in range(split_k):
                    Mp_base[r][c] = A[r][c]
            for r in range(n - split_k):
                for c in range(n - split_k):
                    Mp_base[split_k + r][split_k + c] = B[r][c]
            # Randomly permute columns and rows so i in A, i+1 in B (or vice versa)
            rp = random_perm(n, rng)
            cp = random_perm(n, rng)
            Mp = [[Mp_base[rp[r]][cp[c]] for c in range(n)] for r in range(n)]
            # Pick a cut i whose two rows lie in opposite blocks
            cand = []
            for i in range(n - 1):
                in_a_i = rp[i] < split_k
                in_a_ip1 = rp[i + 1] < split_k
                if in_a_i != in_a_ip1:
                    cand.append(i)
            i = cand[rng.rand_below(len(cand))]
            M = apply_gate_rows(Mp, i + 1, i)
            case = check_split_phase12(M, i)
            if case == "2a":
                cnt_2a += 1
            else:
                cnt_2b += 1
    # Also run arbitrary well-mixed GL_n(2) edge checks (n = 5..8)
    arb_edges = 0
    arb_splits = 0
    for n in (5, 6, 7, 8):
        for _ in range(40):
            M = random_invertible_block(n, rng)
            cm, _ = bipartite_components_rows(M)
            _, eum = bruhat_u_rows(M)
            _, elm = bruhat_l_rows(M)
            for _ in range(10):
                i = rng.rand_below(n - 1)
                if rng.next_bit() == 0:
                    M2 = apply_gate_rows(M, i + 1, i)
                    c2, _ = bipartite_components_rows(M2)
                    _, eu2 = bruhat_u_rows(M2)
                    _, el2 = bruhat_l_rows(M2)
                    assert c2 - cm in (-1, 0, 1)
                    assert eu2 - eum in (-1, 0, 1)
                    assert el2 == elm
                    if c2 == cm + 1:
                        assert eu2 in (eum - 1, eum)
                        arb_splits += 1
                else:
                    M2 = apply_gate_rows(M, i, i + 1)
                    c2, _ = bipartite_components_rows(M2)
                    _, eu2 = bruhat_u_rows(M2)
                    _, el2 = bruhat_l_rows(M2)
                    assert c2 - cm in (-1, 0, 1)
                    assert eu2 == eum
                    assert el2 - elm in (-1, 0, 1)
                    if c2 == cm + 1:
                        assert el2 in (elm - 1, elm)
                        arb_splits += 1
                arb_edges += 1
                M, cm, eum, elm = M2, c2, eu2, el2
    assert cnt_2a >= 200 and cnt_2b >= 200
    print(
        "RANDOM_PHASE12_OK n=5..9 splits_2a="
        + str(cnt_2a)
        + " splits_2b="
        + str(cnt_2b)
        + " arb_edges="
        + str(arb_edges)
        + " arb_splits="
        + str(arb_splits)
    )


def f2_rank(rows):
    if not rows or not rows[0]:
        return 0
    m = len(rows)
    k = len(rows[0])
    A = [r[:] for r in rows]
    rank = 0
    for c in range(k):
        piv = -1
        for r in range(rank, m):
            if A[r][c] == 1:
                piv = r
                break
        if piv == -1:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        prow = A[rank]
        for r in range(rank + 1, m):
            if A[r][c] == 1:
                for j in range(c, k):
                    if prow[j] == 1:
                        A[r][j] = 1 - A[r][j]
        rank += 1
    return rank


def check_lemma52_and_cut_pairing():
    # Explicit block-rank verification of KMS Lemma 5.2 for n = 3..25
    for n in range(3, 26):
        I = identity_rows(n)
        P = reversal_rows(n)
        for k in range(n - 1):
            top = k + 1
            bot = n - 1 - k
            q = top if top < bot else bot
            W_i = [I[r][:top] for r in range(top)]
            X_i = [I[r][top:] for r in range(top)]
            Y_i = [I[r][:top] for r in range(top, n)]
            Z_i = [I[r][top:] for r in range(top, n)]
            W_p = [P[r][:top] for r in range(top)]
            X_p = [P[r][top:] for r in range(top)]
            Y_p = [P[r][:top] for r in range(top, n)]
            Z_p = [P[r][top:] for r in range(top, n)]
            assert f2_rank(X_i) == 0 and f2_rank(X_p) == q
            assert f2_rank(Y_i) == 0 and f2_rank(Y_p) == q
            assert f2_rank(W_i) == top and f2_rank(W_p) == top - q
            assert f2_rank(Z_i) == bot and f2_rank(Z_p) == bot - q
    # Cut-Pairing Reduction for T = 2n + 1 (and <= 2n by empty-slice padding) on n = 3..200
    for n in range(3, 201):
        T = n + n + 1
        target_size = n * n - 1
        cuts = list(range(n - 1))
        lb = [2 * (k + 1 if k + 1 < n - 1 - k else n - 1 - k) + 1 for k in cuts]
        r = half_floor(n)
        covered = []
        if is_odd(n):
            # n = 2r + 1: r disjoint pairs
            assert n == r + r + 1
            ub = 0
            for j in range(r):
                covered.extend([j + j, j + j + 1])
                ub += T
            expected_ub = r * (4 * r + 3)
            assert ub == expected_ub == target_size - r
            thresh = r + 1
        elif not is_odd(r):
            # n = 2r, r = 2m: (m-1) left pairs, triple (r-2, r-1, r), (m-1) right pairs
            assert n == r + r
            m = half_floor(r)
            assert r == m + m and m >= 1
            ub = 0
            for j in range(m - 1):
                covered.extend([j + j, j + j + 1])
                ub += T
            covered.extend([r - 2, r - 1, r])
            ub += (T + T) - lb[r - 1]
            for j in range(m - 1):
                base = r + 1 + j + j
                covered.extend([base, base + 1])
                ub += T
            expected_ub = r * (4 * r + 1) - (r + r + 1)
            assert ub == expected_ub == target_size - r
            thresh = r
        else:
            # n = 2r, r = 2m + 1: m left pairs, cut r-1 paired with r-2, m right pairs
            assert n == r + r
            m = half_floor(r)
            assert r == m + m + 1 and m >= 1
            ub = 0
            for j in range(m):
                covered.extend([j + j, j + j + 1])
                ub += T
            covered.append(r - 1)
            ub += T - lb[r - 2]
            for j in range(m):
                base = r + j + j
                covered.extend([base, base + 1])
                ub += T
            expected_ub = (r - 1) * (4 * r + 1) + (r + r + 2)
            assert ub == expected_ub == target_size - (r - 2)
            thresh = r + 2
        assert sorted(covered) == cuts
        assert ub < target_size
        # Also verify Part 1's excess lower bound a + b >= n - 1 meets/exceeds thresh
        assert n - 1 >= thresh
    print("KMS_LEMMA52_AND_CUT_PAIRING_OK n=3..200")


def main():
    signal.alarm(30)
    self_audit()
    check_kms_fig8()
    check_bn_and_conjugation()
    check_exhaustive_gl(3, 168, 8, 8, 30, 30)
    check_exhaustive_gl(4, 20160, 10, 15, 2196, 2196)
    check_random_phase12()
    check_lemma52_and_cut_pairing()
    print("ALL_KUTIN_REVERSAL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
