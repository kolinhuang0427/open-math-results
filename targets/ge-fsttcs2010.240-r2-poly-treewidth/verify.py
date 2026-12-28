#!/usr/bin/env python3
"""Zero-float exact verification for ge-fsttcs2010.240-r2-poly-treewidth.

Verifies:
1. Lemma 1: unique canonical representative modulo N(V_R, V_C) over F_2.
2. Lemma 2: Gaussian binomial bound, exponent inequalities, exact |S(B1, B2)|.
3. Lemma 3 & Definition 2: Gauss-Jordan reduction preserves exact rank with
   arbitrary future blocks (A_BF, A_FB, A_FF).
4. Join block-multiplication identity.
5. End-to-end nice-TD DP for R_2(G; q, mu) and R'_2(G; lambda, mu) against
   brute force over all 2^|E| subsets on diverse graphs (incl. disconnected,
   empty, FSTTCS p. 241 examples, C_3..C_6, K_4, K_{2,3}, K_{3,3}, Q_3,
   2-tree with Join nodes, and edge-weighted / rational evaluation checks).
6. Theorem 4 (#BIS identity), eq. (4) (R_2(q,mu) = R'_2(q^2,mu)), matchings,
   perfect matchings, and AST cleanliness (zero float, complex, /, //).
"""

import ast
import itertools
import math
import random


# ---------------------------------------------------------------------------
# F_2 linear algebra helpers (pure integer bitmasks, zero floats, zero divs)
# ---------------------------------------------------------------------------

def popcount(x):
    return x.bit_count()


def rank_f2_rows(rows):
    """Exact rank over F_2 of a list of integer row bitmasks."""
    basis = []
    for r in rows:
        cur = r
        for b in basis:
            lb = b & -b
            if cur & lb:
                cur ^= b
        if cur:
            basis.append(cur)
    return len(basis)


def rref_f2_rows(rows, ncols):
    """Return (rref_rows, pivot_cols) for subspace spanned by integer row masks.

    Row mask has bit c set iff column c is 1 (0 <= c < ncols).
    Pivot cols sorted ascending; rref_rows[i] has bit pivot_cols[i] set and no
    other pivot_cols[j] (j != i) set.
    """
    basis_map = {}  # pivot_col -> row_mask
    for r in rows:
        cur = r & ((1 << ncols) - 1)
        for epc in sorted(basis_map.keys()):
            if (cur >> epc) & 1:
                cur ^= basis_map[epc]
        if cur:
            lb = cur & -cur
            pc = lb.bit_length() - 1
            for epc in list(basis_map.keys()):
                if (basis_map[epc] >> pc) & 1:
                    basis_map[epc] ^= cur
            basis_map[pc] = cur
    pivots = tuple(sorted(basis_map.keys()))
    rref = tuple(basis_map[p] for p in pivots)
    return rref, pivots


def rref_f2_cols(cols, nrows):
    """Reduced column-echelon basis: identical algebra with row indices as bits."""
    return rref_f2_rows(cols, nrows)


def mat_mul_f2(A, B, inner):
    """Multiply A (m x inner) and B (inner x p) over F_2; list of row masks."""
    out = []
    for row in A:
        acc = 0
        x = row
        while x:
            lb = x & -x
            k = lb.bit_length() - 1
            acc ^= B[k]
            x ^= lb
        out.append(acc)
    return out


def mat_transpose_f2(A, ncols):
    out = [0] * ncols
    for i, row in enumerate(A):
        x = row
        while x:
            lb = x & -x
            c = lb.bit_length() - 1
            out[c] |= 1 << i
            x ^= lb
    return out


def canon_matrix_f2(M_rows, b_r, p_r, b_c, p_c, nrows, ncols):
    """Compute unique canon_{V_R, V_C}(M) per Lemma 1.

    M_rows: tuple/list of nrows integer masks (bit c = entry (r, c)).
    b_r: RREF rows of V_R (len d_R), p_r: pivot cols in [0, ncols).
    b_c: RCE cols of V_C (len d_C, bit r = entry (r, c)), p_c: pivot rows in [0, nrows).
    """
    m = list(M_rows)
    # Step 1: M1 = M - B_C * M[P_C, :]
    # For each row r in [0, nrows), subtract sum_{j: (b_c[j]>>r)&1} M[p_c[j], :]
    if p_c:
        m1 = [0] * nrows
        for r in range(nrows):
            val = m[r]
            for j, pr in enumerate(p_c):
                if (b_c[j] >> r) & 1:
                    val ^= m[pr]
            m1[r] = val
    else:
        m1 = m

    # Step 2: M0 = M1 - M1[:, P_R] * B_R
    if p_r:
        m0 = [0] * nrows
        for r in range(nrows):
            val = m1[r]
            for i, pc in enumerate(p_r):
                if (val >> pc) & 1:
                    val ^= b_r[i]
            m0[r] = val
    else:
        m0 = m1

    return tuple(m0)


def gauss_jordan_reduce_f2(H11, H12, H21, H22, p, q, b1, b2):
    """Lemma 3 reduction over F_2.

    H11: p row masks of width q.
    H12: p row masks of width b2.
    H21: b1 row masks of width q.
    H22: b1 row masks of width b2.
    Returns (delta_r, (b_r, p_r, b_c, p_c, m0)).
    """
    a11 = list(H11)
    a12 = list(H12)
    a21 = list(H21)
    a22 = list(H22)

    piv_rows = []
    piv_cols = []
    used_row = [False] * p
    used_col = [False] * q

    # Pivot elimination inside H11
    for r in range(p):
        cand = a11[r]
        found_c = -1
        tmp = cand
        while tmp:
            lb = tmp & -tmp
            c = lb.bit_length() - 1
            if not used_col[c]:
                found_c = c
                break
            tmp ^= lb
        if found_c == -1:
            continue
        used_row[r] = True
        used_col[found_c] = True
        piv_rows.append(r)
        piv_cols.append(found_c)

        # Eliminate column found_c from all other rows (internal and boundary)
        for rr in range(p):
            if rr != r and ((a11[rr] >> found_c) & 1):
                a11[rr] ^= a11[r]
                a12[rr] ^= a12[r]
        for br in range(b1):
            if (a21[br] >> found_c) & 1:
                a21[br] ^= a11[r]
                a22[br] ^= a12[r]

    delta_r = len(piv_rows)
    rem_rows = [a12[r] for r in range(p) if not used_row[r]]
    # Remaining internal columns of a21 (those not in used_col) form C
    rem_cols = []
    for c in range(q):
        if not used_col[c]:
            cmask = 0
            for br in range(b1):
                if (a21[br] >> c) & 1:
                    cmask |= 1 << br
            rem_cols.append(cmask)

    # Note: eliminating internal pivot columns into non-pivot internal columns
    # leaves rows in rem_rows unchanged (their entries in pivot cols are 0) and
    # leaves columns in rem_cols unchanged (pivot cols were already zeroed on
    # non-pivot rows, wait: check if row r in piv_rows has 1 in non-pivot col c'!).
    # Yes: we MUST also eliminate row r's 1s in non-pivot cols c' via col ops!
    # Wait: those col ops add pivot col found_c (which is 0 on all non-pivot
    # internal rows and 0 on ALL boundary rows after eliminating a21[br]!) into c'.
    # Therefore they leave a12, rem_rows, rem_cols, and a22 completely UNCHANGED!
    # Check directly by verifying against exact rank with random future blocks.

    b_r, p_r = rref_f2_rows(rem_rows, b2)
    b_c, p_c = rref_f2_cols(rem_cols, b1)
    m0 = canon_matrix_f2(a22, b_r, p_r, b_c, p_c, b1, b2)
    return delta_r, (b_r, p_r, b_c, p_c, m0)


def rand_mat_f2(rng, rows, cols):
    if cols == 0:
        return [0] * rows
    mask = (1 << cols) - 1
    return [rng.randrange(mask + 1) for _ in range(rows)]


# ---------------------------------------------------------------------------
# Bivariate polynomial arithmetic: dict (r, s) -> coeff (int)
# ---------------------------------------------------------------------------

def poly_add(p1, p2, scale=1, dr=0, ds=0):
    for (r, s), c in p2.items():
        if c:
            key = (r + dr, s + ds)
            nv = p1.get(key, 0) + c * scale
            if nv:
                p1[key] = nv
            elif key in p1:
                del p1[key]


def poly_mul(p1, p2):
    out = {}
    for (r1, s1), c1 in p1.items():
        for (r2, s2), c2 in p2.items():
            key = (r1 + r2, s1 + s2)
            out[key] = out.get(key, 0) + c1 * c2
    return {k: v for k, v in out.items() if v}


def poly_eval_rat(poly, qa, qb, ma, mb, max_r, max_s):
    """Exact rational evaluation returning integer num such that val = num / (qb^max_r * mb^max_s)."""
    total = 0
    for (r, s), c in poly.items():
        total += c * (qa ** r) * (qb ** (max_r - r)) * (ma ** s) * (mb ** (max_s - s))
    return total


# ---------------------------------------------------------------------------
# Verification 1: Lemma 1 uniqueness and dimension
# ---------------------------------------------------------------------------

def all_subspaces_f2(dim):
    """Enumerate all linear subspaces of F_2^dim as (rref_rows, pivot_cols)."""
    subs = set()
    universe = list(range(1 << dim))
    # BFS by adding basis vectors
    empty = ((), ())
    subs.add(empty)
    frontier = [empty]
    seen_basis = {empty}
    while frontier:
        b, p = frontier.pop()
        if len(b) == dim:
            continue
        for v in universe:
            if v == 0:
                continue
            nb, np = rref_f2_rows(list(b) + [v], dim)
            if len(nb) > len(b) and (nb, np) not in seen_basis:
                seen_basis.add((nb, np))
                subs.add((nb, np))
                frontier.append((nb, np))
    return sorted(subs)


def verify_lemma1():
    # Exhaustive for a = b = 2
    a = b = 2
    subs = all_subspaces_f2(2)
    assert len(subs) == 5  # 1 + 3 + 1
    for b_r, p_r in subs:
        d_r = len(p_r)
        for b_c, p_c in subs:
            d_c = len(p_c)
            # Generate all matrices in N(V_R, V_C)
            n_set = set()
            row_choices = []
            for subset_mask in range(1 << d_r):
                v = 0
                for i in range(d_r):
                    if (subset_mask >> i) & 1:
                        v ^= b_r[i]
                row_choices.append(v)
            col_choices = []
            for subset_mask in range(1 << d_c):
                v = 0
                for j in range(d_c):
                    if (subset_mask >> j) & 1:
                        v ^= b_c[j]
                col_choices.append(v)
            x1_mats = list(itertools.product(row_choices, repeat=a))
            x2_cols = list(itertools.product(col_choices, repeat=b))
            x2_mats = [tuple(mat_transpose_f2(list(xc), a)) for xc in x2_cols]
            for x1 in x1_mats:
                for x2 in x2_mats:
                    n_set.add(tuple(x1[i] ^ x2[i] for i in range(a)))
            expected_n_dim = a * b - (a - d_c) * (b - d_r)
            assert len(n_set) == (1 << expected_n_dim)

            # Check every element of N maps to 0 and every matrix M maps
            # identically on its whole coset M + N and vanishes on P_C, P_R.
            for x in n_set:
                assert canon_matrix_f2(x, b_r, p_r, b_c, p_c, a, b) == (0,) * a
            seen_canon = set()
            for r0 in range(1 << b):
                for r1 in range(1 << b):
                    m = (r0, r1)
                    cm = canon_matrix_f2(m, b_r, p_r, b_c, p_c, a, b)
                    seen_canon.add(cm)
                    for pr in p_c:
                        assert cm[pr] == 0
                    for r in range(a):
                        for pc in p_r:
                            assert ((cm[r] >> pc) & 1) == 0
                    diff = tuple(cm[r] ^ m[r] for r in range(a))
                    assert diff in n_set
            assert len(seen_canon) == (1 << ((a - d_c) * (b - d_r)))

    # Randomized check for a = 3, b = 4
    rng = random.Random(2010240)
    for _ in range(100):
        b_r, p_r = rref_f2_rows(rand_mat_f2(rng, rng.randint(0, 4), 4), 4)
        b_c, p_c = rref_f2_cols(rand_mat_f2(rng, rng.randint(0, 3), 3), 3)
        m = rand_mat_f2(rng, 3, 4)
        cm = canon_matrix_f2(m, b_r, p_r, b_c, p_c, 3, 4)
        for pr in p_c:
            assert cm[pr] == 0
        for r in range(3):
            for pc in p_r:
                assert ((cm[r] >> pc) & 1) == 0
        # Add random element of N(V_R, V_C)
        y1 = rand_mat_f2(rng, 3, len(p_r))
        y2 = rand_mat_f2(rng, len(p_c), 4)
        x1 = mat_mul_f2(y1, b_r, len(p_r)) if p_r else [0, 0, 0]
        x2_t = mat_mul_f2(mat_transpose_f2(y2, 4), b_c, len(p_c)) if p_c else [0, 0, 0, 0]
        x2 = mat_transpose_f2(x2_t, 3)
        m2 = [m[r] ^ x1[r] ^ x2[r] for r in range(3)]
        assert canon_matrix_f2(m2, b_r, p_r, b_c, p_c, 3, 4) == cm
    print("LEMMA1_CANON_OK")


# ---------------------------------------------------------------------------
# Verification 2: Lemma 2 exact inequalities & counts
# ---------------------------------------------------------------------------

def qbinom2(m, d):
    if d < 0 or d > m:
        return 0
    num = 1
    den = 1
    for i in range(d):
        num *= (1 << m) - (1 << i)
        den *= (1 << d) - (1 << i)
    q, rem = divmod(num, den)
    assert rem == 0
    return q


def verify_lemma2():
    # Exact product lower bound prod_{j=1}^d (1 - 2^-j) >= 1/4 in integers:
    # Multiply by 2^(d*(d+1)/2): prod_{j=1}^d (2^j - 1) >= 2^(d*(d+1)/2 - 2)
    for d in range(1, 30):
        lhs = 1
        rhs_exp = ((d * (d + 1)) >> 1) - 2
        for j in range(1, d + 1):
            lhs *= (1 << j) - 1
        assert lhs >= (1 << max(0, rhs_exp))

    # Check qbinom2(m, d) <= 4 * 2^(d*(m-d)) and exact exponent identity
    for a in range(11):
        for b in range(11):
            exact_s = 0
            for x in range(a + 1):
                qx = qbinom2(a, x)
                assert qx <= 4 * (1 << (x * (a - x)))
                for y in range(b + 1):
                    qy = qbinom2(b, y)
                    assert qy <= 4 * (1 << (y * (b - y)))
                    f = x * (a - x) + y * (b - y) + (a - x) * (b - y)
                    # Exact identity multiplied by 4 (zero divisions!):
                    # (a+b)^2 - 4*f == (2y - 2x - (b-a))^2 + 4*x*y
                    lhs = (a + b) * (a + b) - 4 * f
                    rhs = (2 * y - 2 * x - (b - a)) ** 2 + 4 * x * y
                    assert lhs == rhs and lhs >= 0
                    if a == b:
                        assert 2 * (b * b - f) == x * x + y * y + (x - y) * (x - y)
                    exact_s += qx * qy * (1 << ((a - x) * (b - y)))
            # Bound: exact_s <= 16*(a+1)*(b+1)*2^(((a+b)^2)>>2)
            assert exact_s <= 16 * (a + 1) * (b + 1) * (1 << (((a + b) * (a + b)) >> 2))
            if a == b:
                assert exact_s <= 16 * (b + 1) * (b + 1) * (1 << (b * b))
    # Verify exact |S(2, 2)| matches enumeration
    subs2 = all_subspaces_f2(2)
    enum_s22 = sum(1 << ((2 - len(p_c)) * (2 - len(p_r))) for _, p_r in subs2 for _, p_c in subs2)
    formula_s22 = sum(qbinom2(2, x) * qbinom2(2, y) * (1 << ((2 - x) * (2 - y))) for x in range(3) for y in range(3))
    assert enum_s22 == formula_s22
    print(f"LEMMA2_COUNTS_OK S(2,2)={enum_s22}")


# ---------------------------------------------------------------------------
# Verification 3: Lemma 3 rank preservation with arbitrary future blocks
# ---------------------------------------------------------------------------

def build_bordered_rank(a_ii, a_ib, a_bi, a_bb, a_bf, a_fb, a_ff, i2, b2, f2):
    rows = []
    for k in range(len(a_ii)):
        rows.append((a_ii[k] << (b2 + f2)) | (a_ib[k] << f2))
    for k in range(len(a_bi)):
        rows.append((a_bi[k] << (b2 + f2)) | (a_bb[k] << f2) | a_bf[k])
    for k in range(len(a_fb)):
        rows.append((a_fb[k] << f2) | a_ff[k])
    return rank_f2_rows(rows)


def verify_lemma3_and_join():
    rng = random.Random(2010241)
    for trial in range(150):
        i1 = rng.randint(0, 5)
        i2 = rng.randint(0, 5)
        b1 = rng.randint(0, 4)
        b2 = rng.randint(0, 4)
        f1 = rng.randint(0, 4)
        f2 = rng.randint(0, 4)
        a_ii = rand_mat_f2(rng, i1, i2)
        a_ib = rand_mat_f2(rng, i1, b2)
        a_bi = rand_mat_f2(rng, b1, i2)
        a_bb = rand_mat_f2(rng, b1, b2)
        a_bf = rand_mat_f2(rng, b1, f2)
        a_fb = rand_mat_f2(rng, f1, b2)
        a_ff = rand_mat_f2(rng, f1, f2)

        rk_full = build_bordered_rank(a_ii, a_ib, a_bi, a_bb, a_bf, a_fb, a_ff, i2, b2, f2)
        r_red, (b_r, p_r, b_c, p_c, m0) = gauss_jordan_reduce_f2(a_ii, a_ib, a_bi, a_bb, i1, i2, b1, b2)

        # Reduced matrix: [[0, B_R, 0], [B_C, M0, A_BF], [0, A_FB, A_FF]]
        d_c = len(p_c)
        rk_red = build_bordered_rank(
            [0] * len(p_r),
            list(b_r),
            mat_transpose_f2(list(b_c), b1) if d_c else [0] * b1,
            list(m0),
            a_bf,
            a_fb,
            a_ff,
            d_c,
            b2,
            f2,
        )
        assert rk_full == r_red + rk_red

    # Join identity check
    for trial in range(100):
        i1a, i2a = rng.randint(0, 3), rng.randint(0, 3)
        i1b, i2b = rng.randint(0, 3), rng.randint(0, 3)
        b1, b2 = rng.randint(0, 4), rng.randint(0, 4)
        f1, f2 = rng.randint(0, 3), rng.randint(0, 3)

        A1 = (rand_mat_f2(rng, i1a, i2a), rand_mat_f2(rng, i1a, b2), rand_mat_f2(rng, b1, i2a), rand_mat_f2(rng, b1, b2))
        A2 = (rand_mat_f2(rng, i1b, i2b), rand_mat_f2(rng, i1b, b2), rand_mat_f2(rng, b1, i2b), rand_mat_f2(rng, b1, b2))
        a_bf = rand_mat_f2(rng, b1, f2)
        a_fb = rand_mat_f2(rng, f1, b2)
        a_ff = rand_mat_f2(rng, f1, f2)

        # Combined prefix matrix
        j_ii = [row << i2b for row in A1[0]] + list(A2[0])
        j_ib = list(A1[1]) + list(A2[1])
        j_bi = [(A1[2][k] << i2b) | A2[2][k] for k in range(b1)]
        j_bb = [A1[3][k] ^ A2[3][k] for k in range(b1)]
        rk_full = build_bordered_rank(j_ii, j_ib, j_bi, j_bb, a_bf, a_fb, a_ff, i2a + i2b, b2, f2)

        r1, (br1, pr1, bc1, pc1, m1) = gauss_jordan_reduce_f2(*A1, i1a, i2a, b1, b2)
        r2, (br2, pr2, bc2, pc2, m2) = gauss_jordan_reduce_f2(*A2, i1b, i2b, b1, b2)
        br, pr = rref_f2_rows(list(br1) + list(br2), b2)
        bc, pc = rref_f2_cols(list(bc1) + list(bc2), b1)
        m_sum = [m1[k] ^ m2[k] for k in range(b1)]
        m0 = canon_matrix_f2(m_sum, br, pr, bc, pc, b1, b2)

        d_c = len(pc)
        rk_join = r1 + r2 + build_bordered_rank(
            [0] * len(pr),
            list(br),
            mat_transpose_f2(list(bc), b1) if d_c else [0] * b1,
            list(m0),
            a_bf,
            a_fb,
            a_ff,
            d_c,
            b2,
            f2,
        )
        assert rk_full == rk_join
    print("LEMMA3_AND_JOIN_OK trials=250")


# ---------------------------------------------------------------------------
# Nice tree decomposition builder + end-to-end DP for R_2 and R'_2
# ---------------------------------------------------------------------------

class NiceNode:
    def __init__(self, kind, bag, children=(), vertex=None, edge=None):
        self.kind = kind          # 'leaf', 'intro_v', 'intro_e', 'forget_v', 'join'
        self.bag = tuple(bag)     # sorted tuple of vertices
        self.children = children
        self.vertex = vertex
        self.edge = edge


def verify_nice_td(root, n, edges):
    """Check all nice-TD invariants and return max width."""
    max_bag = 0
    seen_edges = []
    vertex_nodes = {v: [] for v in range(n)}
    nid = [0]

    def dfs(node):
        nonlocal max_bag
        my_id = nid[0]
        nid[0] += 1
        max_bag = max(max_bag, len(node.bag))
        assert list(node.bag) == sorted(set(node.bag))
        for v in node.bag:
            vertex_nodes[v].append(my_id)
        if node.kind == "leaf":
            assert node.bag == () and len(node.children) == 0
            return {my_id}
        if node.kind == "intro_v":
            assert len(node.children) == 1
            c = node.children[0]
            assert set(node.bag) == set(c.bag) | {node.vertex}
            assert node.vertex not in c.bag
            return dfs(c) | {my_id}
        if node.kind == "forget_v":
            assert len(node.children) == 1
            c = node.children[0]
            assert set(c.bag) == set(node.bag) | {node.vertex}
            assert node.vertex not in node.bag
            return dfs(c) | {my_id}
        if node.kind == "intro_e":
            assert len(node.children) == 1
            c = node.children[0]
            assert node.bag == c.bag
            u, v = node.edge
            assert u in node.bag and v in node.bag
            seen_edges.append(tuple(sorted(node.edge)))
            return dfs(c) | {my_id}
        if node.kind == "join":
            assert len(node.children) == 2
            c1, c2 = node.children
            assert node.bag == c1.bag == c2.bag
            return dfs(c1) | dfs(c2) | {my_id}
        raise AssertionError(node.kind)

    dfs(root)
    assert root.bag == ()
    assert sorted(seen_edges) == sorted(tuple(sorted(e)) for e in edges)
    # Check connectedness of bags containing each vertex (simple check via parent map)
    parent = {}
    node_map = {}

    def map_tree(node, par):
        node_map[id(node)] = node
        parent[id(node)] = par
        for ch in node.children:
            map_tree(ch, id(node))

    map_tree(root, None)
    for v in range(n):
        nodes_v = {nd_id for nd_id, nd in node_map.items() if v in nd.bag}
        if nodes_v:
            # Find highest node(s) in nodes_v (those whose parent is not in nodes_v)
            tops = [x for x in nodes_v if parent[x] not in nodes_v]
            assert len(tops) == 1, f"Vertex {v} disconnected in TD"
    return max(0, max_bag - 1)


def make_nice_td_from_raw(n, edges, raw_bags, raw_adj):
    """Convert any valid tree decomposition (list of bags, adjacency dict) into a nice TD."""
    if not raw_bags:
        assert n == 0 and len(edges) == 0
        return NiceNode("leaf", ())

    # Root at 0 and orient
    children_map = {i: [] for i in range(len(raw_bags))}
    visited = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in raw_adj[u]:
            if w not in visited:
                visited.add(w)
                children_map[u].append(w)
                stack.append(w)
    assert len(visited) == len(raw_bags)

    def transition(child_node, target_bag):
        cur = child_node
        cur_set = set(cur.bag)
        tgt_set = set(target_bag)
        for v in sorted(cur_set - tgt_set):
            cur_set.remove(v)
            cur = NiceNode("forget_v", sorted(cur_set), (cur,), vertex=v)
        for v in sorted(tgt_set - cur_set):
            cur_set.add(v)
            cur = NiceNode("intro_v", sorted(cur_set), (cur,), vertex=v)
        return cur

    def build(u):
        bag_u = tuple(sorted(raw_bags[u]))
        chs = children_map[u]
        if not chs:
            leaf = NiceNode("leaf", ())
            return transition(leaf, bag_u)
        built = [transition(build(c), bag_u) for c in chs]
        cur = built[0]
        for nxt in built[1:]:
            cur = NiceNode("join", bag_u, (cur, nxt))
        return cur

    root = transition(build(0), ())

    # Attach each edge exactly once above a single node containing both endpoints
    edge_placed = [False] * len(edges)

    def attach(node):
        new_children = tuple(attach(c) for c in node.children)
        cur = NiceNode(node.kind, node.bag, new_children, vertex=node.vertex, edge=node.edge)
        bset = set(cur.bag)
        for idx, (u, v) in enumerate(edges):
            if not edge_placed[idx] and u in bset and v in bset:
                edge_placed[idx] = True
                cur = NiceNode("intro_e", cur.bag, (cur,), edge=(u, v))
        return cur

    root = attach(root)
    assert all(edge_placed)
    return root


def dp_r2(root, bipartite_U=None):
    """Exact DP computing R_2(G; q, mu) (bipartite_U=None) or R'_2(G; lambda, mu)."""
    is_bip = bipartite_U is not None

    def split_bag(bag):
        if not is_bip:
            return bag, bag
        b1 = tuple(v for v in bag if v in bipartite_U)
        b2 = tuple(v for v in bag if v not in bipartite_U)
        return b1, b2

    def eval_node(node):
        b1, b2 = split_bag(node.bag)
        n1, n2 = len(b1), len(b2)
        idx1 = {v: i for i, v in enumerate(b1)}
        idx2 = {v: i for i, v in enumerate(b2)}

        if node.kind == "leaf":
            return {((), (), (), (), ()): {(0, 0): 1}}

        if node.kind == "intro_v":
            ch = node.children[0]
            ctab = eval_node(ch)
            cb1, cb2 = split_bag(ch.bag)
            v = node.vertex
            add1 = v in idx1
            add2 = v in idx2
            pos1 = idx1[v] if add1 else None
            pos2 = idx2[v] if add2 else None

            def ins_bit(mask, pos):
                if pos is None:
                    return mask
                low = mask & ((1 << pos) - 1)
                high = (mask >> pos) << (pos + 1)
                return high | low

            out = {}
            for (br, pr, bc, pc, m0), poly in ctab.items():
                nbr = tuple(ins_bit(row, pos2) for row in br)
                npr = tuple(c + 1 if (pos2 is not None and c >= pos2) else c for c in pr)
                nbc = tuple(ins_bit(col, pos1) for col in bc)
                npc = tuple(r + 1 if (pos1 is not None and r >= pos1) else r for r in pc)
                nm0 = []
                old_r = 0
                for r in range(n1):
                    if pos1 is not None and r == pos1:
                        nm0.append(0)
                    else:
                        nm0.append(ins_bit(m0[old_r], pos2))
                        old_r += 1
                sig = (nbr, npr, nbc, npc, tuple(nm0))
                assert sig not in out
                out[sig] = dict(poly)
            return out

        if node.kind == "intro_e":
            ch = node.children[0]
            ctab = eval_node(ch)
            u, v = node.edge
            out = {}
            for sig, poly in ctab.items():
                br, pr, bc, pc, m0 = sig
                # Exclude e
                bucket = out.setdefault(sig, {})
                poly_add(bucket, poly)
                # Include e
                nm = list(m0)
                if is_bip:
                    if u in bipartite_U:
                        nm[idx1[u]] ^= 1 << idx2[v]
                    else:
                        nm[idx1[v]] ^= 1 << idx2[u]
                else:
                    if u == v:
                        nm[idx1[u]] ^= 1 << idx2[u]
                    else:
                        nm[idx1[u]] ^= 1 << idx2[v]
                        nm[idx1[v]] ^= 1 << idx2[u]
                cm = canon_matrix_f2(nm, br, pr, bc, pc, n1, n2)
                sig2 = (br, pr, bc, pc, cm)
                bucket2 = out.setdefault(sig2, {})
                poly_add(bucket2, poly, scale=1, dr=0, ds=1)
            return out

        if node.kind == "forget_v":
            ch = node.children[0]
            ctab = eval_node(ch)
            cb1, cb2 = split_bag(ch.bag)
            cn1, cn2 = len(cb1), len(cb2)
            cidx1 = {v: i for i, v in enumerate(cb1)}
            cidx2 = {v: i for i, v in enumerate(cb2)}
            v = node.vertex
            rem1 = v in cidx1
            rem2 = v in cidx2
            rpos = cidx1[v] if rem1 else None
            cpos = cidx2[v] if rem2 else None

            def split_mask(mask, drop_pos, width):
                if drop_pos is None:
                    return 0, mask
                bit = (mask >> drop_pos) & 1
                low = mask & ((1 << drop_pos) - 1)
                high = (mask >> (drop_pos + 1)) << drop_pos
                return bit, high | low

            out = {}
            for (br, pr, bc, pc, m0), poly in ctab.items():
                d_r = len(pr)
                d_c = len(pc)
                # Build H11, H12, H21, H22 per PROOF.md Section 3.4
                h11 = []
                h12 = []
                for row in br:
                    b_v, rest = split_mask(row, cpos, cn2)
                    h11.append(b_v << d_c if rem2 else 0)
                    h12.append(rest)
                if rem1:
                    row_bc = 0
                    for j in range(d_c):
                        if (bc[j] >> rpos) & 1:
                            row_bc |= 1 << j
                    m_vv, m_vrest = split_mask(m0[rpos], cpos, cn2)
                    if rem2:
                        row_bc |= m_vv << d_c
                    h11.append(row_bc)
                    h12.append(m_vrest)

                h21 = []
                h22 = []
                for r in range(cn1):
                    if rem1 and r == rpos:
                        continue
                    row_bc = 0
                    for j in range(d_c):
                        if (bc[j] >> r) & 1:
                            row_bc |= 1 << j
                    m_rv, m_rrest = split_mask(m0[r], cpos, cn2)
                    if rem2:
                        row_bc |= m_rv << d_c
                    h21.append(row_bc)
                    h22.append(m_rrest)

                p_int = d_r + (1 if rem1 else 0)
                q_int = d_c + (1 if rem2 else 0)
                dr, sig_new = gauss_jordan_reduce_f2(h11, h12, h21, h22, p_int, q_int, n1, n2)
                if is_bip:
                    assert dr in (0, 1)
                else:
                    assert dr in (0, 1, 2)
                bucket = out.setdefault(sig_new, {})
                poly_add(bucket, poly, scale=1, dr=dr, ds=0)
            return out

        if node.kind == "join":
            t1 = eval_node(node.children[0])
            t2 = eval_node(node.children[1])
            out = {}
            for (br1, pr1, bc1, pc1, m1), p1 in t1.items():
                for (br2, pr2, bc2, pc2, m2), p2 in t2.items():
                    br, pr = rref_f2_rows(list(br1) + list(br2), n2)
                    bc, pc = rref_f2_cols(list(bc1) + list(bc2), n1)
                    m_sum = [m1[r] ^ m2[r] for r in range(n1)]
                    m0 = canon_matrix_f2(m_sum, br, pr, bc, pc, n1, n2)
                    sig = (br, pr, bc, pc, m0)
                    bucket = out.setdefault(sig, {})
                    poly_add(bucket, poly_mul(p1, p2))
            return out

        raise AssertionError(node.kind)

    root_tab = eval_node(root)
    assert list(root_tab.keys()) == [((), (), (), (), ())]
    return root_tab[((), (), (), (), ())]


# ---------------------------------------------------------------------------
# Brute-force reference evaluators
# ---------------------------------------------------------------------------

def brute_r2(n, edges):
    poly = {}
    m = len(edges)
    for mask in range(1 << m):
        rows = [0] * n
        sz = 0
        for i in range(m):
            if (mask >> i) & 1:
                u, v = edges[i]
                if u == v:
                    rows[u] ^= 1 << u
                else:
                    rows[u] ^= 1 << v
                    rows[v] ^= 1 << u
                sz += 1
        rk = rank_f2_rows(rows)
        poly[(rk, sz)] = poly.get((rk, sz), 0) + 1
    return poly


def brute_r2_prime(n, edges, U):
    u_list = sorted(U)
    w_list = sorted(set(range(n)) - U)
    ui = {v: i for i, v in enumerate(u_list)}
    wi = {v: i for i, v in enumerate(w_list)}
    poly = {}
    m = len(edges)
    for mask in range(1 << m):
        rows = [0] * len(u_list)
        sz = 0
        for i in range(m):
            if (mask >> i) & 1:
                u, v = edges[i]
                if u in ui:
                    rows[ui[u]] ^= 1 << wi[v]
                else:
                    rows[ui[v]] ^= 1 << wi[u]
                sz += 1
        rk = rank_f2_rows(rows)
        poly[(rk, sz)] = poly.get((rk, sz), 0) + 1
    return poly


def brute_bis_count(n, edges, U):
    w_list = sorted(set(range(n)) - U)
    u_list = sorted(U)
    adj_u = {u: 0 for u in u_list}
    wi = {w: i for i, w in enumerate(w_list)}
    for u, v in edges:
        if u in adj_u:
            adj_u[u] |= 1 << wi[v]
        else:
            adj_u[v] |= 1 << wi[u]
    total = 0
    for mask in range(1 << len(u_list)):
        blocked = 0
        for i, u in enumerate(u_list):
            if (mask >> i) & 1:
                blocked |= adj_u[u]
        free_w = len(w_list) - popcount(blocked)
        total += 1 << free_w
    return total


def brute_matchings(n, edges):
    cnt = 0
    pm = 0
    m = len(edges)
    for mask in range(1 << m):
        used = 0
        ok = True
        sz = 0
        for i in range(m):
            if (mask >> i) & 1:
                u, v = edges[i]
                if u == v or ((used >> u) & 1) or ((used >> v) & 1):
                    ok = False
                    break
                used |= (1 << u) | (1 << v)
                sz += 1
        if ok:
            cnt += 1
            if 2 * sz == n:
                pm += 1
    return cnt, pm


def find_bipartition(n, edges):
    color = {}
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u == v:
            return None
        adj[u].append(v)
        adj[v].append(u)
    for s in range(n):
        if s in color:
            continue
        color[s] = 0
        q = [s]
        while q:
            u = q.pop()
            for w in adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]
                    q.append(w)
                elif color[w] == color[u]:
                    return None
    return {v for v, c in color.items() if c == 0}


# ---------------------------------------------------------------------------
# Verification 4: End-to-end DP on benchmark & random bounded-tw graphs
# ---------------------------------------------------------------------------

def test_graph(name, n, edges, raw_bags, raw_adj, check_papers_table=None):
    ntd = make_nice_td_from_raw(n, edges, raw_bags, raw_adj)
    tw = verify_nice_td(ntd, n, edges)
    dp = dp_r2(ntd, bipartite_U=None)
    bf = brute_r2(n, edges)
    assert dp == bf, f"{name}: R2 mismatch\n  dp={dp}\n  bf={bf}"

    if check_papers_table is not None:
        assert dp == check_papers_table, f"{name}: FSTTCS table mismatch"

    # Verify Lemma 2 (matchings): coeff of mu^0 in R_2(G; mu^{-1/2}, mu) = sum_{2s == r} c_{r,s}
    match_dp = sum(c for (r, s), c in dp.items() if 2 * s == r)
    match_bf, pm_bf = brute_matchings(n, edges)
    assert match_dp == match_bf, f"{name}: matching mismatch"
    # Verify Lemma 3 (perfect matchings): sum_{r == n and 2s == n} c_{r,s}
    pm_dp = sum(c for (r, s), c in dp.items() if r == n and 2 * s == n)
    assert pm_dp == pm_bf, f"{name}: perfect matching mismatch"
    # Verify even rank for simple graphs (zero diagonal symmetric over F_2)
    if all(u != v for u, v in edges):
        assert all((r & 1) == 0 for (r, _s) in dp.keys()), f"{name}: odd rank in simple graph!"

    # Verify coefficient bound 0 <= c_{r,s} <= comb(m, s)
    m = len(edges)
    for (r, s), c in dp.items():
        assert 0 < c <= math.comb(m, s)

    # Check bipartite R'_2, eq. (4), and Theorem 4 (#BIS)
    bip = find_bipartition(n, edges)
    if bip is not None:
        dpp = dp_r2(ntd, bipartite_U=bip)
        bfp = brute_r2_prime(n, edges, bip)
        assert dpp == bfp, f"{name}: R'_2 mismatch"
        # eq. (4): R_2(G; q, mu) == R'_2(G; q^2, mu)
        lifted = {(2 * r, s): c for (r, s), c in dpp.items()}
        assert dp == lifted, f"{name}: eq. (4) mismatch"
        # Theorem 4: #BIS(G) = 2^{|U|+|W|-|E|} R'_2(G; 1/2, 1)
        # Multiply both sides by 2^{|E|} (pure integers, zero divisions!):
        # #BIS * 2^{|E|} == 2^{n} * sum c_{r,s} * 2^{|E| - r}  -> actually
        # #BIS * 2^{|E|} == 2^{n + |E| - max_r} * poly_eval_rat(dpp, 1, 2, 1, 1, max_r, 0)
        # Even cleaner: multiply both sides by 2^{max_r}:
        max_r = max((r for r, _ in dpp.keys()), default=0)
        num = poly_eval_rat(dpp, 1, 2, 1, 1, max_r, 0)
        bis_bf = brute_bis_count(n, edges, bip)
        assert bis_bf * (1 << (m + max_r)) == (1 << n) * num, f"{name}: Theorem 4 #BIS mismatch"

    # Rational evaluation check at (q, mu) = (3/5, -2/7) and (0, 3/2)
    for qa, qb, ma, mb in [(3, 5, -2, 7), (0, 1, 3, 2), (1, 1, 1, 1), (-1, 1, 1, 1)]:
        ev_dp = poly_eval_rat(dp, qa, qb, ma, mb, n, m)
        ev_bf = poly_eval_rat(bf, qa, qb, ma, mb, n, m)
        assert ev_dp == ev_bf
        if qa == -1 and qb == 1 and ma == 1 and mb == 1 and all(u != v for u, v in edges):
            assert ev_dp == (1 << m)  # paper Remark p. 242: R_2(G; -1, 1) = 2^|E|
    return tw


def verify_end_to_end():
    cases = [
        # Empty & trivial
        ("empty", 0, [], [], {}),
        ("single_v", 1, [], [{0}], {0: []}),
        ("isolated_3", 3, [], [{0}, {1}, {2}], {0: [1], 1: [0, 2], 2: [1]}),
        # FSTTCS 2010 p. 241 exact examples
        ("claw_K13", 4, [(0, 1), (0, 2), (0, 3)], [{0, 1}, {0, 2}, {0, 3}], {0: [1, 2], 1: [0], 2: [0]},
         {(2, 3): 1, (2, 2): 3, (2, 1): 3, (0, 0): 1}),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], [{0, 1}, {1, 2}, {2, 3}], {0: [1], 1: [0, 2], 2: [1]},
         {(4, 3): 1, (4, 2): 1, (2, 2): 2, (2, 1): 3, (0, 0): 1}),
        ("C3", 3, [(0, 1), (1, 2), (2, 0)], [{0, 1, 2}], {0: []},
         {(2, 3): 1, (2, 2): 3, (2, 1): 3, (0, 0): 1}),
        # Cycles & non-bipartite
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [{0, 1, 2}, {0, 2, 3}], {0: [1], 1: [0]}),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], [{0, 1, 2}, {0, 2, 3}, {0, 3, 4}], {0: [1], 1: [0, 2], 2: [1]}),
        ("C6", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)],
         [{0, 1, 2}, {0, 2, 3}, {0, 3, 4}, {0, 4, 5}], {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}),
        # Multi-join tree (forces Join nodes!)
        ("star_of_C3", 7, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0), (0, 5), (5, 6), (6, 0)],
         [{0}, {0, 1, 2}, {0, 3, 4}, {0, 5, 6}], {0: [1, 2, 3], 1: [0], 2: [0], 3: [0]}),
        # Disconnected graph
        ("disconn_C3_C4_v", 8, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 6), (6, 3)],
         [{0, 1, 2}, {3, 4, 5}, {3, 5, 6}, {7}], {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}),
        # Width 3 graphs: K4, K_{2,3}, K_{3,3}, Q_3 (3-cube)
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [{0, 1, 2, 3}], {0: []}),
        ("K23", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)],
         [{0, 1, 2}, {0, 1, 3}, {0, 1, 4}], {0: [1, 2], 1: [0], 2: [0]}),
        ("K33", 6, [(u, w) for u in (0, 1, 2) for w in (3, 4, 5)],
         [{0, 1, 2, 3}, {0, 1, 2, 4}, {0, 1, 2, 5}], {0: [1, 2], 1: [0], 2: [0]}),
        ("Q3_cube", 8,
         [(0, 1), (0, 2), (0, 4), (1, 3), (1, 5), (2, 3), (2, 6), (3, 7), (4, 5), (4, 6), (5, 7), (6, 7)],
         [{0, 1, 2, 4}, {1, 2, 4, 7}, {1, 2, 3, 7}, {1, 4, 5, 7}, {2, 4, 6, 7}],
         {0: [1], 1: [0, 2, 3, 4], 2: [1], 3: [1], 4: [1]}),
        # 2-tree with branching Join nodes (9 vertices, 14 edges, tw = 2)
        ("branching_2tree", 9,
         [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (0, 4), (1, 4), (4, 5), (1, 5), (0, 6), (2, 6), (6, 7), (2, 7), (7, 8)],
         [{0, 1, 2}, {1, 2, 3}, {0, 1, 4}, {1, 4, 5}, {0, 2, 6}, {2, 6, 7}, {7, 8}],
         {0: [1, 2, 4], 1: [0], 2: [0, 3], 3: [2], 4: [0, 5], 5: [4, 6], 6: [5]}),
        # Self-loops check (toggle mod 2)
        ("with_loops", 3, [(0, 0), (0, 1), (1, 2), (2, 2), (0, 2)], [{0, 1, 2}], {0: []}),
    ]

    max_tw_seen = 0
    for item in cases:
        if len(item) == 5:
            name, n, edges, bags, adj = item
            tbl = None
        else:
            name, n, edges, bags, adj, tbl = item
        tw = test_graph(name, n, edges, bags, adj, tbl)
        max_tw_seen = max(max_tw_seen, tw)

    # Also test 20 random graphs generated from random width-2 and width-3 TDs (with Joins)
    rng = random.Random(2010242)
    for gi in range(20):
        k = 2 if gi < 12 else 3
        nbags = rng.randint(2, 6)
        raw_bags = []
        raw_adj = {i: [] for i in range(nbags)}
        next_v = k + 1
        raw_bags.append(set(range(k + 1)))
        for bi in range(1, nbags):
            p_idx = rng.randrange(bi)
            raw_adj[p_idx].append(bi)
            raw_adj[bi].append(p_idx)
            kept = rng.sample(sorted(raw_bags[p_idx]), rng.randint(1, min(k, len(raw_bags[p_idx]))))
            new_bag = set(kept)
            while len(new_bag) < k + 1 and rng.randrange(2) == 0:
                new_bag.add(next_v)
                next_v += 1
            raw_bags.append(new_bag)
        n = next_v
        cand_edges = set()
        for b in raw_bags:
            bl = sorted(b)
            for i in range(len(bl)):
                for j in range(i + 1, len(bl)):
                    cand_edges.add((bl[i], bl[j]))
        cand_list = sorted(cand_edges)
        max_m = 10 if k == 2 else 9
        if len(cand_list) > max_m:
            edges = rng.sample(cand_list, max_m)
        else:
            edges = [e for e in cand_list if rng.randrange(3) != 0]
        test_graph(f"rand_{gi}_tw{k}", n, edges, raw_bags, raw_adj)

    print(f"END_TO_END_OK named={len(cases)} random=20 max_tw={max_tw_seen}")


# ---------------------------------------------------------------------------
# AST cleanliness check (zero float, zero complex, zero / or //)
# ---------------------------------------------------------------------------

def verify_ast_clean():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    banned = ("fl" + "oat", "comp" + "lex")
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden Div at line {node.lineno}"
        assert not isinstance(node, ast.FloorDiv), f"Forbidden FloorDiv at line {node.lineno}"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in banned, f"Forbidden constant {node.value!r} at line {node.lineno}"
        if isinstance(node, ast.Name):
            assert node.id not in banned, f"Forbidden name {node.id} at line {node.lineno}"
    print("AST_CLEAN_OK")


def main():
    verify_lemma1()
    verify_lemma2()
    verify_lemma3_and_join()
    verify_end_to_end()
    verify_ast_clean()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
