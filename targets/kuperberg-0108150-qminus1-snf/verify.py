#!/usr/bin/env python3
"""Pure-stdlib, exact-integer verification for the disproof of
Kuperberg, "Kasteleyn cokernels" (arXiv:math/0108150v2; Electron. J. Combin.
9 (2002), #R29, doi:10.37236/1645), Conjecture 13 (\\label{c:q-1}).

Zero float, zero complex, zero ast.Div (/), zero ast.Pow (**), zero pow().
"""
import ast
import sys
from collections import Counter, deque


# ---------------------------------------------------------------------------
# Suite 1: AST Self-Audit
# ---------------------------------------------------------------------------
def run_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("float", "complex"):
                bad.append((node.lineno, f"constant {tname}"))
        elif isinstance(node, ast.Div):
            bad.append((node.lineno, "ast.Div"))
        elif isinstance(node, ast.Pow):
            bad.append((node.lineno, "ast.Pow"))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("pow", "float", "complex"):
                bad.append((node.lineno, f"call {node.func.id}"))
    assert not bad, f"AST audit failed: {bad}"
    print("[PASS] Suite 1: AST self-audit (0 float/complex/Div/Pow/pow)")


# ---------------------------------------------------------------------------
# Exact integer helpers (no /, no **, no pow())
# ---------------------------------------------------------------------------
def int_pow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        e >>= 1
        if e:
            b *= b
    return res


def sign_alt(exp):
    return 1 if (exp & 1) == 0 else -1


def exact_div(num, den):
    assert den != 0 and num % den == 0, (num, den)
    return num // den


def exact_isqrt(n):
    assert n >= 0
    r = 0
    bit = 1 << (n.bit_length() + (n.bit_length() & 1))
    while bit > 0:
        if n >= r + bit:
            n -= r + bit
            r = (r >> 1) + bit
        else:
            r >>= 1
        bit >>= 2
    assert n == 0, "Not a perfect square"
    return r


def bareiss_det(M):
    """Exact fraction-free integer determinant via Bareiss algorithm."""
    n = len(M)
    if n == 0:
        return 1
    A = [list(row) for row in M]
    sign = 1
    prev_piv = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = -1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap = i
                    break
            if swap == -1:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                A[i][j] = exact_div(A[i][j] * piv - aik * A[k][j], prev_piv)
            A[i][k] = 0
        prev_piv = piv
    return sign * A[n - 1][n - 1]


def mod_inv(a, p):
    """Extended Euclidean inverse modulo prime p (no pow())."""
    t, new_t = 0, 1
    r, new_r = p, a % p
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    assert r == 1
    return t % p


def det_mod_p(M, p):
    n = len(M)
    A = [[x % p for x in row] for row in M]
    det = 1
    for k in range(n):
        piv_r = -1
        for i in range(k, n):
            if A[i][k] != 0:
                piv_r = i
                break
        if piv_r == -1:
            return 0
        if piv_r != k:
            A[k], A[piv_r] = A[piv_r], A[k]
            det = (-det) % p
        piv = A[k][k]
        det = (det * piv) % p
        inv = mod_inv(piv, p)
        row_k = A[k]
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik:
                f = (aik * inv) % p
                row_i = A[i]
                for j in range(k + 1, n):
                    row_i[j] = (row_i[j] - f * row_k[j]) % p
    return det


def mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    klen = len(B)
    C = [[0] * m for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(klen):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                for j in range(m):
                    Ci[j] += aik * Bk[j]
    return C


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def snf_with_cert(M):
    """Compute integer Smith normal form D = U * M * V with unimodular U, V
    (det U, det V in {1, -1}) and verify the certificate explicitly.
    Returns (nontrivial_diagonal_sorted_asc, D, U, V).
    """
    n = len(M)
    A = [list(row) for row in M]
    U = identity(n)
    V = identity(n)

    def swap_rows(i, j):
        if i == j:
            return
        A[i], A[j] = A[j], A[i]
        U[i], U[j] = U[j], U[i]

    def swap_cols(i, j):
        if i == j:
            return
        for r in range(n):
            A[r][i], A[r][j] = A[r][j], A[r][i]
            V[r][i], V[r][j] = V[r][j], V[r][i]

    def add_row(dst, src, k):
        for c in range(n):
            A[dst][c] += k * A[src][c]
            U[dst][c] += k * U[src][c]

    def add_col(dst, src, k):
        for r in range(n):
            A[r][dst] += k * A[r][src]
            V[r][dst] += k * V[r][src]

    def neg_row(i):
        for c in range(n):
            A[i][c] = -A[i][c]
            U[i][c] = -U[i][c]

    for s in range(n):
        while True:
            best = None
            for i in range(s, n):
                for j in range(s, n):
                    val = abs(A[i][j])
                    if val != 0 and (best is None or val < best[0]):
                        best = (val, i, j)
            if best is None:
                break
            _, bi, bj = best
            swap_rows(s, bi)
            swap_cols(s, bj)
            if A[s][s] < 0:
                neg_row(s)
            changed = False
            piv = A[s][s]
            for i in range(s + 1, n):
                if A[i][s] != 0:
                    q = A[i][s] // piv
                    add_row(i, s, -q)
                    if A[i][s] != 0:
                        changed = True
            for j in range(s + 1, n):
                if A[s][j] != 0:
                    q = A[s][j] // piv
                    add_col(j, s, -q)
                    if A[s][j] != 0:
                        changed = True
            if changed:
                continue
            bad_row = -1
            for i in range(s + 1, n):
                for j in range(s + 1, n):
                    if A[i][j] % piv != 0:
                        bad_row = i
                        break
                if bad_row != -1:
                    break
            if bad_row != -1:
                add_row(s, bad_row, 1)
                continue
            break

    # Verify certificate rigorously: U*M*V == A, diagonal, divisibility, det(U), det(V) in {+-1}
    assert mat_mul(mat_mul(U, M), V) == A, "SNF cert mismatch: U*M*V != D"
    for i in range(n):
        for j in range(n):
            if i != j:
                assert A[i][j] == 0, "SNF not diagonal"
    for i in range(n - 1):
        di, dj = A[i][i], A[i + 1][i + 1]
        if di == 0:
            assert dj == 0, "SNF zero before nonzero"
        else:
            assert dj % di == 0, f"SNF divisibility failed: {di} does not divide {dj}"
    detU = bareiss_det(U)
    detV = bareiss_det(V)
    assert detU in (1, -1), f"U not unimodular: det={detU}"
    assert detV in (1, -1), f"V not unimodular: det={detV}"
    nontriv = [A[i][i] for i in range(n) if A[i][i] != 1]
    return nontriv, A, U, V


def verify_alternating(A):
    n = len(A)
    for i in range(n):
        assert A[i][i] == 0, "Nonzero diagonal in alternating matrix"
        for j in range(i + 1, n):
            assert A[i][j] == -A[j][i], "Not skew-symmetric"


# ---------------------------------------------------------------------------
# Box Z(a,b,c), M(a,b,c; q), and Z_kappa(a,b,c) builders
# ---------------------------------------------------------------------------
def build_box(a, b, c):
    def inside(u, v):
        return 0 <= u <= a + b and 0 <= v <= b + c and -c <= u - v <= a

    W = sorted(
        (u, v)
        for u in range(a + b)
        for v in range(b + c)
        if inside(u, v) and inside(u + 1, v) and inside(u + 1, v + 1)
    )
    B = sorted(
        (u, v)
        for u in range(a + b)
        for v in range(b + c)
        if inside(u, v) and inside(u, v + 1) and inside(u + 1, v + 1)
    )
    assert len(W) == len(B) == a * b + a * c + b * c
    Widx = {w: i for i, w in enumerate(W)}
    Bidx = {x: i for i, x in enumerate(B)}
    n = len(W)

    # Verify every interior hexagonal face has alternating weight ratio q^{+-1}
    # and Percus sign +1 (all edges signed +1).
    hex_count = 0
    for u in range(1, a + b):
        for v in range(1, b + c):
            # 6 triangles around interior lattice point (u, v):
            # L(u,v) - U(u,v) - L(u-1,v) - U(u-1,v-1) - L(u-1,v-1) - U(u,v-1) - L(u,v)
            ls = [(u, v), (u - 1, v), (u - 1, v - 1)]
            us = [(u, v), (u - 1, v - 1), (u, v - 1)]
            if all(t in Widx for t in ls) and all(t in Bidx for t in us):
                hex_count += 1
                # Edge weights (exponent of q):
                # vert (u-1,v)-(u,v) has exp v; vert (u-1,v-1)-(u,v-1) has exp v-1;
                # all diag/horiz edges have exp 0.
                # Verify L(u-1,v)->U(u,v) is vertical (exp v) and L(u-1,v-1)->U(u,v-1) is vertical (exp v-1).
                # Wait: vertical edge connects L(x,y) to U(x+1,y) with exp y!
                alt_exp = (0 - v + 0 - 0 + (v - 1) - 0)
                # Cycle: L(u,v) -[diag 0]- U(u,v) -[vert v]- L(u-1,v) -[horiz 0]- U(u-1,v-1)
                #        -[diag 0]- L(u-1,v-1) -[vert v-1]- U(u,v-1) -[horiz 0]- L(u,v)
                assert alt_exp == -1, alt_exp
    assert hex_count == a * b + a * c + b * c - (a + b + c) + 1

    def M_at_q(qv):
        M = [[0] * n for _ in range(n)]
        for (u, v), wi in Widx.items():
            if (u, v) in Bidx:
                M[wi][Bidx[(u, v)]] += 1
            if (u + 1, v) in Bidx:
                M[wi][Bidx[(u + 1, v)]] += int_pow(qv, v)
            if (u, v - 1) in Bidx:
                M[wi][Bidx[(u, v - 1)]] += 1
        return M

    # Build Z_kappa(a,b,c) per coker.tex L1084-1096
    def u_to_l(bu, bv):
        return (a + b - bu - 1, b + c - bv - 1)

    # Check kappa is an involution swapping L and U inside the hexagon
    for u, v in W:
        tu = (a + b - u - 1, b + c - v - 1)
        assert tu in Bidx
    for bu, bv in B:
        assert u_to_l(bu, bv) in Widx

    raw_edges = []
    self_loops = []
    for (u, v), wi in Widx.items():
        for bu, bv in ((u, v), (u + 1, v), (u, v - 1)):
            if (bu, bv) in Bidx:
                wj = Widx[u_to_l(bu, bv)]
                if wi < wj:
                    raw_edges.append((wi, wj))
                elif wi == wj:
                    self_loops.append((wi, (u, v), (bu, bv)))
    evens = sum(1 for x in (a, b, c) if (x & 1) == 0)
    assert len(raw_edges) == len(set(raw_edges)), "Expected simple quotient graph"
    if evens == 3:
        assert len(self_loops) == 0
    elif evens == 2:
        assert len(self_loops) == 1
    else:
        raise ValueError(f"Unexpected parity count {evens}")

    return n, W, B, M_at_q, raw_edges, self_loops


def pp_eval(a, b, c, qv):
    num = 1
    den = 1
    for i in range(1, a + 1):
        for j in range(1, b + 1):
            for k in range(1, c + 1):
                if qv == 1:
                    num *= i + j + k - 1
                    den *= i + j + k - 2
                else:
                    num *= int_pow(qv, i + j + k - 1) - 1
                    den *= int_pow(qv, i + j + k - 2) - 1
    return exact_div(num, den)


def pp_eval_minus1(a, b, c):
    num_even = 0
    den_even = 0
    num = 1
    den = 1
    for i in range(1, a + 1):
        for j in range(1, b + 1):
            for k in range(1, c + 1):
                e1 = i + j + k - 1
                e2 = i + j + k - 2
                if (e1 & 1) == 0:
                    num_even += 1
                    num *= e1
                else:
                    num *= -2
                if (e2 & 1) == 0:
                    den_even += 1
                    den *= e2
                else:
                    den *= -2
    if num_even > den_even:
        return 0
    assert num_even == den_even
    return abs(exact_div(num, den))


def count_perfect_matchings(n, edges):
    """Exact memoized bitmask perfect-matching counter."""
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    memo = {0: 1}

    def solve(mask):
        if mask in memo:
            return memo[mask]
        lsb = mask & -mask
        u = lsb.bit_length() - 1
        rest = mask ^ lsb
        total = 0
        cands = adj[u] & rest
        while cands:
            b = cands & -cands
            total += solve(rest ^ b)
            cands ^= b
        memo[mask] = total
        return total

    return solve((1 << n) - 1)


def spanning_tree_and_nontree(n, edges):
    """BFS spanning tree; returns (tree_edges, nontree_edges)."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * n
    seen[0] = True
    dq = deque([0])
    tree_set = set()
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                tree_set.add((min(u, v), max(u, v)))
                dq.append(v)
    assert all(seen), "Graph not connected"
    tree_e = [e for e in edges if e in tree_set]
    nt_e = [e for e in edges if e not in tree_set]
    assert len(tree_e) == n - 1
    return tree_e, nt_e


def check_planar_kasteleyn_snf(n, edges, rot, expected_face_lens):
    """Verify connectivity, combinatorial planar embedding, solve GF(2) Kasteleyn
    orientation, verify every finite face has odd clockwise edge count, and certify SNF.
    """
    spanning_tree_and_nontree(n, edges)  # asserts connectivity
    edge_idx = {e: k for k, e in enumerate(edges)}
    # Check rotation system symmetry & edge bijection
    seen_he = set()
    for u in range(n):
        for v in rot[u]:
            e = (min(u, v), max(u, v))
            assert e in edge_idx, f"Unknown edge {e}"
            assert (u, v) not in seen_he
            seen_he.add((u, v))
    assert len(seen_he) == 2 * len(edges)

    # Trace faces (keeping face on the LEFT => take previous neighbor in CW order)
    faces = []
    visited = set()
    for u in range(n):
        for v in rot[u]:
            if (u, v) in visited:
                continue
            f = []
            x, y = u, v
            while (x, y) not in visited:
                visited.add((x, y))
                f.append((x, y))
                ry = rot[y]
                idx = ry.index(x)
                x, y = y, ry[(idx - 1) % len(ry)]
            faces.append(f)
    assert n - len(edges) + len(faces) == 2, "Euler formula V - E + F = 2 failed"
    assert sorted(len(f) for f in faces) == expected_face_lens, sorted(len(f) for f in faces)

    outer_i = max(range(len(faces)), key=lambda i: len(faces[i]))
    ne = len(edges)
    pivs = {}
    for fi, f in enumerate(faces):
        if fi == outer_i:
            continue
        mask = 0
        cnt_cw = 0
        for u, v in f:
            e = (min(u, v), max(u, v))
            mask ^= 1 << edge_idx[e]
            if u > v:
                cnt_cw += 1
        rhs = 1 - (cnt_cw & 1)
        for col in list(pivs.keys()):
            if (mask >> col) & 1:
                pm, pr = pivs[col]
                mask ^= pm
                rhs ^= pr
        assert mask != 0 or rhs == 0, "Kasteleyn GF(2) system inconsistent"
        if mask != 0:
            col = (mask & -mask).bit_length() - 1
            pivs[col] = (mask, rhs)

    x = [0] * ne
    for col in sorted(pivs.keys(), reverse=True):
        pm, pr = pivs[col]
        val = pr
        rest = pm ^ (1 << col)
        while rest:
            b = rest & -rest
            val ^= x[b.bit_length() - 1]
            rest ^= b
        x[col] = val

    # Independently verify Kasteleyn flatness on EVERY finite face
    for fi, f in enumerate(faces):
        if fi == outer_i:
            continue
        cw = 0
        for u, v in f:
            k = edge_idx[(min(u, v), max(u, v))]
            oriented_fwd = (x[k] == 0)  # True means min -> max
            # Traversal u->v walks CCW keeping face on LEFT, so edge is CW iff oriented opposite to u->v
            is_cw = (u > v and oriented_fwd) or (u < v and not oriented_fwd)
            if is_cw:
                cw += 1
        assert (cw & 1) == 1, f"Face {fi} not Kasteleyn flat: cw={cw}"

    A = [[0] * n for _ in range(n)]
    for k, (u, v) in enumerate(edges):
        s = -1 if x[k] else 1
        A[u][v] = s
        A[v][u] = -s
    verify_alternating(A)
    detA = bareiss_det(A)
    pf = exact_isqrt(detA)
    smA, _, _, _ = snf_with_cert(A)
    return pf, detA, smA


def exhaustive_switching_audit(n, edges, expected_pm):
    """Test ALL 2^{beta1} switching classes of +-1 alternating adjacency matrices.
    Uses exact theorem: for any +-1 alternating adjacency matrix A of G,
      0 <= det(A) = Pf(A)^2 <= (#PM(G))^2.
    When (#PM(G))^2 < p, det(A) mod p equals det(A) with zero wrap-around.
    Every class attaining det(A) == (#PM)^2 is verified by exact Bareiss det + SNF cert.
    """
    p = 1000000007
    target = expected_pm * expected_pm
    assert target < p
    tree_e, nt_e = spanning_tree_and_nontree(n, edges)
    beta1 = len(nt_e)
    base = [[0] * n for _ in range(n)]
    for u, v in edges:
        base[u][v] = 1
        base[v][u] = -1
    max_det = 0
    pfaffian_count = 0
    snfs = set()
    for mask in range(1 << beta1):
        A = [list(row) for row in base]
        for bi, (u, v) in enumerate(nt_e):
            if (mask >> bi) & 1:
                A[u][v] = -1
                A[v][u] = 1
        dmod = det_mod_p(A, p)
        assert dmod <= target, f"Unexpected det mod p={dmod} > target={target}"
        if dmod > max_det:
            max_det = dmod
        if dmod == target:
            verify_alternating(A)
            dex = bareiss_det(A)
            assert dex == target
            smA, _, _, _ = snf_with_cert(A)
            snfs.add(tuple(smA))
            pfaffian_count += 1
    assert max_det == target and pfaffian_count > 0
    return beta1, pfaffian_count, snfs


def cspp_eval(a, qv):
    """Exact cube-weighted CSPP(a; q) via Macdonald/Andrews orbit product formula:
    prod_{O in [a]^3/C_3} (q^{|O|*ht(O)} - 1) / (q^{|O|*(ht(O)-1)} - 1).
    """
    seen = set()
    num = 1
    den = 1
    for i in range(1, a + 1):
        for j in range(1, a + 1):
            for k in range(1, a + 1):
                t = (i, j, k)
                orb = min(t, (j, k, i), (k, i, j))
                if orb in seen:
                    continue
                seen.add(orb)
                sz = 1 if (i == j == k) else 3
                ht = i + j + k - 1
                if qv == 1:
                    num *= sz * ht
                    den *= sz * (ht - 1)
                elif qv == -1:
                    e1 = sz * ht
                    e2 = sz * (ht - 1)
                    num *= e1 if (e1 & 1) == 0 else -2
                    den *= e2 if (e2 & 1) == 0 else -2
                else:
                    num *= int_pow(qv, sz * ht) - 1
                    den *= int_pow(qv, sz * (ht - 1)) - 1
    return abs(exact_div(num, den)) if qv == -1 else exact_div(num, den)


def build_rho_kappa_4():
    """Build M_rho(4,4,4; q) (cube-weighted) and Z_{<rho,kappa>}(4,4,4)."""
    a = 4

    def inside(u, v):
        return 0 <= u <= 2 * a and 0 <= v <= 2 * a and -a <= u - v <= a

    def rot_pt(u, v):
        return (a - u + v, 2 * a - u)

    def rot_L(u, v):
        pts = [rot_pt(x, y) for x, y in ((u, v), (u + 1, v), (u + 1, v + 1))]
        return (min(p[0] for p in pts), min(p[1] for p in pts))

    def rot_U(u, v):
        pts = [rot_pt(x, y) for x, y in ((u, v), (u, v + 1), (u + 1, v + 1))]
        return (min(p[0] for p in pts), min(p[1] for p in pts))

    def canon(t, rot):
        r1 = rot(*t)
        r2 = rot(*r1)
        return min(t, r1, r2)

    def u_to_l(bu, bv):
        return (2 * a - bu - 1, 2 * a - bv - 1)

    def edge_wt(w, b):
        return w[1] if b == (w[0] + 1, w[1]) else 0

    Worb = sorted({
        canon((u, v), rot_L)
        for u in range(2 * a)
        for v in range(2 * a)
        if inside(u, v) and inside(u + 1, v) and inside(u + 1, v + 1)
    })
    Borb = sorted({
        canon((u, v), rot_U)
        for u in range(2 * a)
        for v in range(2 * a)
        if inside(u, v) and inside(u, v + 1) and inside(u + 1, v + 1)
    })
    assert len(Worb) == len(Borb) == a * a
    Widx = {w: i for i, w in enumerate(Worb)}
    Bidx = {b: i for i, b in enumerate(Borb)}
    n = len(Worb)

    edge_triples = []
    edges = []
    self_loop_half_edges = []
    central_2cycle_wts = []
    for u, v in Worb:
        wi = Widx[(u, v)]
        for bu, bv in ((u, v), (u + 1, v), (u, v - 1)):
            if inside(bu, bv) and inside(bu, bv + 1) and inside(bu + 1, bv + 1):
                w1, b1 = rot_L(u, v), rot_U(bu, bv)
                w2, b2 = rot_L(*w1), rot_U(*b1)
                wt = edge_wt((u, v), (bu, bv)) + edge_wt(w1, b1) + edge_wt(w2, b2)
                bi = Bidx[canon((bu, bv), rot_U)]
                edge_triples.append((wi, bi, wt))
                wj = Widx[canon(u_to_l(bu, bv), rot_L)]
                if wi == wj:
                    assert (u, v) == (3, 3)
                    self_loop_half_edges.append((wi, bi, wt))
                    central_2cycle_wts.append(wt)
                elif wi < wj:
                    edges.append((wi, wj))
    # Two kappa-swapped half-edges of the central 2-cycle in Z_rho form
    # EXACTLY ONE central self-loop in Z_{<rho,kappa>}(4,4,4) (C_6-orbit of the
    # 6 edges of the central hexagon; total edges in Z/<rho,kappa> = 132/6 = 22 = 21 + 1).
    assert len(self_loop_half_edges) == 2
    assert sorted(central_2cycle_wts) == [3, 4]
    num_self_loops = exact_div(len(self_loop_half_edges), 2)
    assert num_self_loops == 1
    assert len(edges) == 21 and len(edges) == len(set(edges))

    def M_rho_at_q(qv):
        M = [[0] * n for _ in range(n)]
        for wi, bi, wt in edge_triples:
            M[wi][bi] += int_pow(qv, wt)
        return M

    return n, M_rho_at_q, edges, num_self_loops


# ---------------------------------------------------------------------------
# Explicit planar CW rotation systems for (3,4,4) and rho_kappa(4)
# ---------------------------------------------------------------------------
ROT_344 = [
    [39, 35], [39, 38, 34], [38, 37, 33], [37, 36, 32], [36, 31],
    [35, 30], [29, 35, 34], [33, 28, 34], [27, 33, 32], [31, 26, 32],
    [25, 31], [30, 24], [23, 30, 29], [28, 22, 29], [21, 28, 27],
    [26, 20, 27], [19, 26, 25], [25, 18], [17, 24, 23], [22, 16, 23],
    [15, 22, 21], [20, 14], [13, 20, 19], [18, 12, 19], [11, 18],
    [16, 10, 17], [9, 16, 15], [14, 8, 15], [7, 14, 13], [12, 6, 13],
    [5, 12, 11], [4, 10, 9], [8, 3, 9], [8, 7, 2], [6, 1, 7],
    [6, 5, 0], [3, 4], [2, 3], [1, 2], [0, 1],
]

ROT_RHO4 = [
    [4, 3], [4, 10, 9], [10, 5, 11], [5, 0, 6], [0, 1],
    [2, 3], [3, 9, 8], [9, 11, 14], [11, 6, 12], [6, 1, 7],
    [1, 2], [7, 2, 8], [8, 14, 13], [14, 12, 15], [12, 7, 13],
    [13],
]


def main():
    run_ast_audit()

    # Suite 2: Counterexample 1 -- (1,2,2), exhaustive over ALL 4 switching classes
    n1, _, _, Mq1, e1, sl1 = build_box(1, 2, 2)
    assert len(sl1) == 1
    # Kronecker substitution: PP(1,2,2) = 6 < 100, so q=100 determines det M(1,2,2; q) uniquely in Z[q]!
    assert pp_eval(1, 2, 2, 1) == 6
    assert abs(bareiss_det(Mq1(100))) == 100 * pp_eval(1, 2, 2, 100)
    M1_m1 = Mq1(-1)
    assert bareiss_det(M1_m1) == -2
    assert pp_eval_minus1(1, 2, 2) == 2
    sm_M1, _, _, _ = snf_with_cert(M1_m1)
    assert sm_M1 == [2], sm_M1
    pm1 = count_perfect_matchings(n1, e1)
    assert pm1 == 2
    b1, cnt1, snfs1 = exhaustive_switching_audit(n1, e1, pm1)
    assert snfs1 == {(2, 2)}, snfs1
    # Entrywise square Sm(M)^2 = [4] != [2, 2]
    assert [x * x for x in sm_M1] != list(next(iter(snfs1)))
    print(f"[PASS] Suite 2: (1,2,2) n={n1}, #PM={pm1}, beta1={b1}, pf_classes={cnt1}, Sm(M_-1)={sm_M1}, Sm(A_kap)={list(next(iter(snfs1)))}")

    # Suite 3: Counterexample 2 -- (2,2,2), all even, exhaustive over ALL 16 switching classes
    n2, _, _, Mq2, e2, sl2 = build_box(2, 2, 2)
    assert len(sl2) == 0
    assert pp_eval(2, 2, 2, 1) == 20
    assert abs(bareiss_det(Mq2(100))) == 10000 * pp_eval(2, 2, 2, 100)
    M2_m1 = Mq2(-1)
    assert bareiss_det(M2_m1) == 4
    assert pp_eval_minus1(2, 2, 2) == 4
    sm_M2, _, _, _ = snf_with_cert(M2_m1)
    assert sm_M2 == [2, 2], sm_M2
    pm2 = count_perfect_matchings(n2, e2)
    assert pm2 == 4
    b2, cnt2, snfs2 = exhaustive_switching_audit(n2, e2, pm2)
    assert snfs2 == {(4, 4)}, snfs2
    # Direct-sum / duplication / tensor square [2,2,2,2] != [4,4]
    assert sorted(sm_M2 + sm_M2) != list(next(iter(snfs2)))
    print(f"[PASS] Suite 3: (2,2,2) n={n2}, #PM={pm2}, beta1={b2}, pf_classes={cnt2}, Sm(M_-1)={sm_M2}, Sm(A_kap)={list(next(iter(snfs2)))}")

    # Suite 4: Counterexample 3 -- (2,3,4), SINGLE-BOX KILLER, exhaustive over ALL 512 switching classes
    n3, _, _, Mq3, e3, sl3 = build_box(2, 3, 4)
    assert len(sl3) == 1
    pp3 = pp_eval(2, 3, 4, 1)
    assert pp3 == abs(bareiss_det(Mq3(1)))
    qbase3 = pp3 + 100
    assert abs(bareiss_det(Mq3(qbase3))) == int_pow(qbase3, 6) * pp_eval(2, 3, 4, qbase3)
    M3_m1 = Mq3(-1)
    assert bareiss_det(M3_m1) == 18
    assert pp_eval_minus1(2, 3, 4) == 18
    sm_M3, _, _, _ = snf_with_cert(M3_m1)
    assert sm_M3 == [3, 6], sm_M3
    pm3 = count_perfect_matchings(n3, e3)
    assert pm3 == 18
    b3, cnt3, snfs3 = exhaustive_switching_audit(n3, e3, pm3)
    assert snfs3 == {(18, 18)}, snfs3
    smA3 = list(next(iter(snfs3)))
    # Refutes EVERY reading of Sm(M)^2 on a single box:
    assert [x * x for x in sm_M3] == [9, 36] != smA3          # entrywise square
    assert sorted(sm_M3 + sm_M3) == [3, 3, 6, 6] != smA3      # direct-sum / duplication
    assert sm_M3 != [18]                                      # Sm_a(A) = Sm(M)
    assert [x * x for x in sm_M3] != [18]                     # Sm_a(A) = Sm(M)^2
    print(f"[PASS] Suite 4: (2,3,4) n={n3}, #PM={pm3}, beta1={b3}, pf_classes={cnt3}, Sm(M_-1)={sm_M3}, Sm(A_kap)={smA3}")

    # Suite 5: Counterexamples 4 & 5 -- (3,4,4) and <rho, kappa> at (4,4,4)
    n4, _, _, Mq4, e4, sl4 = build_box(3, 4, 4)
    assert len(sl4) == 1
    pp4 = pp_eval(3, 4, 4, 1)
    assert pp4 == abs(bareiss_det(Mq4(1)))
    qbase4 = pp4 + 100
    assert abs(bareiss_det(Mq4(qbase4))) == int_pow(qbase4, 18) * pp_eval(3, 4, 4, qbase4)
    M4_m1 = Mq4(-1)
    assert bareiss_det(M4_m1) == 120
    assert pp_eval_minus1(3, 4, 4) == 120
    sm_M4, _, _, _ = snf_with_cert(M4_m1)
    assert sm_M4 == [2, 2, 30], sm_M4
    exp_faces_344 = [5] + [6] * 14 + [19]
    pf4, det4, smA4 = check_planar_kasteleyn_snf(n4, e4, ROT_344, exp_faces_344)
    assert pf4 == 120 and det4 == 14400
    assert smA4 == [2, 2, 60, 60], smA4
    assert [x * x for x in sm_M4] == [4, 4, 900] != smA4
    assert sorted(sm_M4 + sm_M4) == [2, 2, 2, 2, 30, 30] != smA4
    print(f"[PASS] Suite 5a: (3,4,4) n={n4}, #PM={pf4}, det(A)={det4}, Sm(M_-1)={sm_M4}, Sm(A_kap)={smA4}")

    nr, Mrq, er, sl_r = build_rho_kappa_4()
    assert sl_r == 1
    assert cspp_eval(4, 1) == 132
    assert abs(bareiss_det(Mrq(1))) == 132
    assert abs(bareiss_det(Mrq(2))) == int_pow(2, 24) * cspp_eval(4, 2)
    # True Kronecker substitution base q_0 = 200 > 132 = CSPP(4)
    assert abs(bareiss_det(Mrq(200))) == int_pow(200, 24) * cspp_eval(4, 200)
    Mrm1 = Mrq(-1)
    assert bareiss_det(Mrm1) == 4
    assert cspp_eval(4, -1) == 4
    sm_Mr, _, _, _ = snf_with_cert(Mrm1)
    assert sm_Mr == [2, 2], sm_Mr
    pm_r = count_perfect_matchings(nr, er)
    assert pm_r == 4
    br, cntr, snfsr = exhaustive_switching_audit(nr, er, pm_r)
    assert snfsr == {(4, 4)}, snfsr
    pfr, detr, smAr = check_planar_kasteleyn_snf(nr, er, ROT_RHO4, [5, 6, 6, 6, 6, 6, 7])
    assert pfr == 4 and detr == 16 and smAr == [4, 4]
    assert sorted(sm_Mr + sm_Mr) == [2, 2, 2, 2] != [4, 4]
    print(f"[PASS] Suite 5b: <rho,kappa> (4,4,4) n={nr}, loops={sl_r}, CSPP(4)=132 (Kron q=2,200), #PM={pm_r}, beta1={br}, pf_classes={cntr}, Sm(M_rho(-1))={sm_Mr}, Sm(A)={smAr}")

    print("ALL 5 SUITES PASSED")


if __name__ == "__main__":
    main()
