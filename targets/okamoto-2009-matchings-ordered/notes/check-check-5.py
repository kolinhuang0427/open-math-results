"""Independent pure-integer verifier (check-5) for targets/okamoto-2009-matchings-ordered/.

Written strictly from TARGET.md, PROOF.md, and cached arXiv:2609.18132v1 TeX
BEFORE reading the author's verify.py.
Uses pure Python int arithmetic only (zero float, zero complex, zero ast.Div).
"""

import ast
import itertools
import math
import time


# ---------------------------------------------------------------------------
# 0. Self-AST purity audit
# ---------------------------------------------------------------------------

def audit_self(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=filepath)
    banned = {"float", "complex", "Fraction", "Decimal", "truediv"}
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            violations.append((node.lineno, f"literal {node.value!r}"))
        elif isinstance(node, ast.Div):
            violations.append((node.lineno, "ast.Div"))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append((node.lineno, "/="))
        elif isinstance(node, ast.Name) and node.id in banned:
            violations.append((node.lineno, f"name {node.id}"))
        elif isinstance(node, ast.Attribute) and node.attr in banned:
            violations.append((node.lineno, f"attr {node.attr}"))
    if violations:
        raise AssertionError(f"AST purity audit failed: {violations}")


# ---------------------------------------------------------------------------
# 1. Exact integer polynomial & linear algebra helpers
# ---------------------------------------------------------------------------

def poly_trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i, v in enumerate(a):
        res[i] += v
    for i, v in enumerate(b):
        res[i] += v
    return poly_trim(res)


def poly_sub(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i, v in enumerate(a):
        res[i] += v
    for i, v in enumerate(b):
        res[i] -= v
    return poly_trim(res)


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] += ai * bj
    return poly_trim(res)


def poly_scale(a, k):
    return poly_trim([x * k for x in a])


def poly_eval(p, x):
    val = 0
    for c in reversed(p):
        val = val * x + c
    return val


def poly_deg(p):
    p = poly_trim(p)
    if p == [0]:
        return -1
    return len(p) - 1


def falling_fact(s, a):
    res = 1
    for i in range(a):
        res *= (s - i)
    return res


def exact_matrix_rank_int(matrix):
    """Exact rank over Q using fraction-free elimination (pure int)."""
    rows = len(matrix)
    cols = len(matrix[0])
    m = [list(row) for row in matrix]
    r = 0
    prev_piv = 1
    for c in range(cols):
        if r == rows:
            break
        piv_r = -1
        for i in range(r, rows):
            if m[i][c] != 0:
                piv_r = i
                break
        if piv_r == -1:
            continue
        if piv_r != r:
            m[r], m[piv_r] = m[piv_r], m[r]
        piv = m[r][c]
        for i in range(r + 1, rows):
            for j in range(c + 1, cols):
                num = m[i][j] * piv - m[i][c] * m[r][j]
                assert num % prev_piv == 0
                m[i][j] = num // prev_piv
            m[i][c] = 0
        prev_piv = piv
        r += 1
    return r


def select_invertible_rows_and_solve(V, y):
    """Select an invertible square row subset of V (over Q) and solve V_S c = y_S exactly in Z.
    Returns (selected_row_indices, num_vec, denom) such that V_S * num_vec == denom * y_S.
    """
    m = len(V)
    k = len(V[0])
    # Select k linearly independent rows via fraction-free elimination on transposed V
    # Maintain row indices as columns of M = V^T
    A = [[V[j][i] for j in range(m)] for i in range(k)]
    col_ids = list(range(m))
    piv_cols = []
    prev_piv = 1
    r = 0
    for c in range(m):
        if r == k:
            break
        piv_r = -1
        for i in range(r, k):
            if A[i][c] != 0:
                piv_r = i
                break
        if piv_r == -1:
            continue
        if piv_r != r:
            A[r], A[piv_r] = A[piv_r], A[r]
        piv_cols.append(col_ids[c])
        piv = A[r][c]
        for i in range(r + 1, k):
            for j in range(c + 1, m):
                num = A[i][j] * piv - A[i][c] * A[r][j]
                assert num % prev_piv == 0
                A[i][j] = num // prev_piv
            A[i][c] = 0
        prev_piv = piv
        r += 1
    assert len(piv_cols) == k, f"Matrix not full column rank: got {len(piv_cols)} < {k}"

    # Solve k x k system V_S c = y_S via Bareiss elimination on augmented matrix
    aug = [list(V[idx]) + [y[idx]] for idx in piv_cols]
    prev_piv = 1
    for p in range(k):
        swap = -1
        for i in range(p, k):
            if aug[i][p] != 0:
                swap = i
                break
        assert swap != -1, "Selected rows must be nonsingular"
        if swap != p:
            aug[p], aug[swap] = aug[swap], aug[p]
        piv = aug[p][p]
        for i in range(k):
            if i == p:
                continue
            factor = aug[i][p]
            for j in range(p + 1, k + 1):
                num = aug[i][j] * piv - factor * aug[p][j]
                assert num % prev_piv == 0
                aug[i][j] = num // prev_piv
            aug[i][p] = 0
        prev_piv = piv

    # Now aug[i][i] == prev_piv for all i, and aug[i][k] / prev_piv is exact solution
    denom = prev_piv
    nums = [aug[i][k] for i in range(k)]
    # Verify exact solution!
    for idx in piv_cols:
        lhs = sum(V[idx][j] * nums[j] for j in range(k))
        assert lhs == denom * y[idx]
    return piv_cols, nums, denom


# ---------------------------------------------------------------------------
# 2. Exact matching counts, probe polynomials, and raw matching oracles
# ---------------------------------------------------------------------------

def fact_table(N):
    f = [1] * (N + 1)
    for i in range(1, N + 1):
        f[i] = f[i - 1] * i
    return f


def odd_double_fact(k):
    """(2k - 1)!! with (-1)!! = 1."""
    res = 1
    for i in range(1, k + 1):
        res *= (2 * i - 1)
    return res


def M_uv(u, v):
    """mu(K_{u, v}) = sum_{j=0}^{min(u, v)} C(u, j) C(v, j) j!."""
    tot = 0
    for j in range(min(u, v) + 1):
        tot += math.comb(u, j) * math.comb(v, j) * math.factorial(j)
    return tot


def I_s(s):
    """mu(K_s) = telephone number."""
    tot = 0
    for j in range(s // 2 + 1):
        tot += math.comb(s, 2 * j) * odd_double_fact(j)
    return tot


def raw_count_matchings(n, edges):
    """Exact backtracking over ALL matchings of simple graph (n, edges)."""
    m = len(edges)
    used = 0
    count = 0

    def dfs(idx, used_mask):
        nonlocal count
        if idx == m:
            count += 1
            return
        dfs(idx + 1, used_mask)
        u, v = edges[idx]
        bit = (1 << u) | (1 << v)
        if (used_mask & bit) == 0:
            dfs(idx + 1, used_mask | bit)

    dfs(0, used)
    return count


def build_bipartite_probe_polys(max_ab):
    """Exact Lemma 1 recurrences for P_{a,b}(s), R_{a,b}(s) in Z[s]."""
    P = {}
    R = {}
    P[(0, 0)] = [1]
    R[(0, 0)] = [0]
    P[(1, 1)] = [0]
    R[(1, 1)] = [0, 0, 1]  # s^2
    # Diagonal: a >= 1 -> (a+1, a+1)
    for a in range(1, max_ab):
        lin = [2 * (1 - a), 2]  # 2(s - a + 1)
        sq = poly_mul([1 - a, 1], [1 - a, 1])  # (s - a + 1)^2
        P[(a + 1, a + 1)] = poly_sub(poly_mul(lin, P[(a, a)]), poly_mul(sq, P[(a - 1, a - 1)]))
        R[(a + 1, a + 1)] = poly_sub(poly_mul(lin, R[(a, a)]), poly_mul(sq, R[(a - 1, a - 1)]))
    # First off-diagonal: (a, a+1)
    for a in range(max_ab):
        lin = [-a, 1]  # s - a
        P[(a, a + 1)] = poly_sub(poly_mul(lin, P[(a, a)]), P[(a + 1, a + 1)])
        R[(a, a + 1)] = poly_sub(poly_mul(lin, R[(a, a)]), R[(a + 1, a + 1)])
    # Remaining off-diagonals: b >= a + 2
    for a in range(max_ab + 1):
        for b in range(a + 2, max_ab + 1):
            lin = [2 - b, 1]  # s - b + 2
            P[(a, b)] = poly_sub(poly_mul(lin, P[(a, b - 2)]), poly_scale(P[(a, b - 1)], b - a))
            R[(a, b)] = poly_sub(poly_mul(lin, R[(a, b - 2)]), poly_scale(R[(a, b - 1)], b - a))
    # Symmetrize
    for a in range(max_ab + 1):
        for b in range(a + 1, max_ab + 1):
            P[(b, a)] = P[(a, b)]
            R[(b, a)] = R[(a, b)]
    return P, R


def build_clique_probe_polys(max_k):
    """Exact Lemma 2 recurrences for P_k(s), R_k(s) in Z[s]."""
    P = {0: [1], 1: [0]}
    R = {0: [0], 1: [0, 1]}
    for k in range(2, max_k + 1):
        lin = [2 - k, 1]  # s - k + 2
        P[k] = poly_sub(poly_mul(lin, P[k - 2]), P[k - 1])
        R[k] = poly_sub(poly_mul(lin, R[k - 2]), R[k - 1])
    return P, R


def weighted_matching_sum_bipartite_neg1(a, b):
    """Raw brute-force sum over all matchings of K_{a,b} with edge=-1 and unmatched=-1."""
    edges = [(i, a + j) for i in range(a) for j in range(b)]
    tot = 0
    m = len(edges)
    for mask in range(1 << m):
        used = 0
        ok = True
        k_edges = 0
        for idx, (u, v) in enumerate(edges):
            if (mask >> idx) & 1:
                bit = (1 << u) | (1 << v)
                if used & bit:
                    ok = False
                    break
                used |= bit
                k_edges += 1
        if ok:
            unmatched = (a + b) - 2 * k_edges
            tot += (-1) ** (k_edges + unmatched)
    return tot


def weighted_matching_sum_clique_neg1(k):
    """Raw brute-force sum over all matchings of K_k with edge=-1 and unmatched=-1."""
    edges = list(itertools.combinations(range(k), 2))
    tot = 0

    def dfs(idx, used, ec):
        nonlocal tot
        if idx == len(edges):
            unmatched = k - 2 * ec
            tot += (-1) ** (ec + unmatched)
            return
        dfs(idx + 1, used, ec)
        u, v = edges[idx]
        bit = (1 << u) | (1 << v)
        if (used & bit) == 0:
            dfs(idx + 1, used | bit, ec + 1)

    dfs(0, 0, 0)
    return tot


def test_lemma1_lemma2():
    # Verify M_uv and I_s vs raw matching count on small graphs
    for u in range(4):
        for v in range(4):
            edges = [(i, u + j) for i in range(u) for j in range(v)]
            assert raw_count_matchings(u + v, edges) == M_uv(u, v)
    for s in range(7):
        edges = list(itertools.combinations(range(s), 2))
        assert raw_count_matchings(s, edges) == I_s(s)

    # Lemma 1 checks
    P, R = build_bipartite_probe_polys(6)
    for a in range(7):
        for b in range(7):
            assert poly_deg(P[(a, b)]) <= a + b + 1
            assert poly_deg(R[(a, b)]) <= a + b + 1
            s_min = max(a, b, 1)
            for s in range(s_min, s_min + 5):
                lhs = falling_fact(s, a) * falling_fact(s, b) * M_uv(s - a, s - b)
                rhs = poly_eval(P[(a, b)], s) * M_uv(s, s) + poly_eval(R[(a, b)], s) * M_uv(s - 1, s - 1)
                assert lhs == rhs, f"Lemma 1(1) fail a={a}, b={b}, s={s}"
            fab = sum(
                math.comb(a, j) * math.comb(b, j) * math.factorial(j) * ((-1) ** (a + b - j))
                for j in range(min(a, b) + 1)
            )
            assert poly_eval(P[(a, b)], -1) == fab, f"Lemma 1(2) fail a={a}, b={b}"
            if a <= 3 and b <= 3:
                assert fab == weighted_matching_sum_bipartite_neg1(a, b)

    # Lemma 2 checks
    Pc, Rc = build_clique_probe_polys(10)
    for k in range(11):
        assert poly_deg(Pc[k]) <= k // 2
        assert poly_deg(Rc[k]) <= (k + 1) // 2
        s_min = max(k, 1)
        for s in range(s_min, s_min + 6):
            lhs = falling_fact(s, k) * I_s(s - k)
            rhs = poly_eval(Pc[k], s) * I_s(s) + poly_eval(Rc[k], s) * I_s(s - 1)
            assert lhs == rhs, f"Lemma 2(1) fail k={k}, s={s}"
        gk = sum(
            math.comb(k, 2 * j) * odd_double_fact(j) * ((-1) ** (k - j))
            for j in range(k // 2 + 1)
        )
        assert poly_eval(Pc[k], -1) + poly_eval(Rc[k], -1) == gk
        if k <= 6:
            assert gk == weighted_matching_sum_clique_neg1(k)

    print("[PASS] Check 1: Lemma 1 (0<=a,b<=6) & Lemma 2 (0<=k<=10) + raw matching counts")


def v2(x):
    assert x > 0
    c = 0
    while (x & 1) == 0:
        x >>= 1
        c += 1
    return c


def test_lemma3():
    Ms = [M_uv(s, s) for s in range(62)]
    Is = [I_s(s) for s in range(62)]
    for s in range(1, 61):
        # Bipartite
        assert math.gcd(Ms[s], Ms[s - 1]) == 1
        assert Ms[s - 1] >= math.factorial(s - 1)
        # Check Riccati identity M_{s+1} = 2(s+1) M_s - s^2 M_{s-1}
        assert Ms[s + 1] == 2 * (s + 1) * Ms[s] - (s * s) * Ms[s - 1]

        # Clique
        g = math.gcd(Is[s], Is[s - 1])
        assert (g & (g - 1)) == 0, f"gcd(I_{s}, I_{s-1})={g} not power of 2"
        m, r = divmod(s, 4)
        exp_v2 = m + (0 if r in (0, 1) else (1 if r == 2 else 2))
        assert v2(Is[s]) == exp_v2
        assert 4 * v2(g) <= s + 4
        # Check I_{s-1} / g >= floor((s-1)/2)! / 2^{s/4 + 1} (exact int: (I_{s-1}//g)^4 * 2^{s+4} >= (j!)^4)
        j = (s - 1) // 2
        assert ((Is[s - 1] // g) ** 4) * (1 << (s + 4)) >= (math.factorial(j) ** 4)
        # Check Riccati identity I_{s+1} = I_s + s I_{s-1}
        assert Is[s + 1] == Is[s] + s * Is[s - 1]

    print("[PASS] Check 2: Lemma 3 (coprimality, exact 2-adic valuation, growth, Riccati for s=1..60)")


def test_lemma4_full_rank():
    Ms = [M_uv(s, s) for s in range(120)]
    Is = [I_s(s) for s in range(120)]
    configs = [
        (2, 3, 2),
        (2, 5, 2),
        (3, 4, 2),
        (3, 4, 4),
        (2, 6, 4),
    ]
    for b, D, s0 in configs:
        cols = (b + 1) * (D + 1)
        # Also verify S_max formula value is well-defined and >= s0 + cols
        s_max = s0 + (b + 1) * (D + 2 * (b ** 3) * (D + b) + 1) + D + 2
        assert s_max - s0 + 1 > cols
        for name, seq in (("M", Ms), ("I", Is)):
            # Use a compact prefix of rows (if full rank on prefix, certainly full rank on [s0, S_max]!)
            n_rows = cols + 8
            V = []
            for s in range(s0, s0 + n_rows):
                xs, ys = seq[s], seq[s - 1]
                row = []
                for j in range(b + 1):
                    xy = (xs ** j) * (ys ** (b - j))
                    sp = 1
                    for d in range(D + 1):
                        row.append(sp * xy)
                        sp *= s
                V.append(row)
            rk = exact_matrix_rank_int(V)
            assert rk == cols, f"Lemma 4 rank fail ({name}, b={b}, D={D}, s0={s0}): {rk} < {cols}"
    print(f"[PASS] Check 3: Lemma 4 full column rank verified on {len(configs) * 2} matrices (both M and I)")


# ---------------------------------------------------------------------------
# 3. PairEval oracle (direct permanent matrix multiplication)
# ---------------------------------------------------------------------------

def mat_U(N):
    return [[1 if u <= v else 0 for v in range(N)] for u in range(N)]


def mat_L(N):
    return [[1 if u >= v else 0 for v in range(N)] for u in range(N)]


def mat_V(N, i):
    m = mat_U(N)
    m[i + 1][i] = 1
    return m


def mat_Z(N, i):
    m = mat_U(N)
    m[i][i] = 0
    return m


def mat_T(M):
    n = len(M)
    return [[M[j][i] for j in range(n)] for i in range(n)]


def mat_comp(M):
    return [[1 - val for val in row] for row in M]


def permanent(sub):
    n = len(sub)
    if n == 0:
        return 1
    tot = 0
    for perm in itertools.permutations(range(n)):
        prod = 1
        for i in range(n):
            val = sub[i][perm[i]]
            if val == 0:
                prod = 0
                break
            prod *= val
        tot += prod
    return tot


def pair_eval_exact(p, pairs, S, T):
    """Exact Z = (A_{M_1} A_{H_1} ... A_{M_h} A_{H_h})[S, T]."""
    N = 2 * p
    states = list(itertools.combinations(range(N), p))
    st_idx = {st: i for i, st in enumerate(states)}
    vec = [0] * len(states)
    vec[st_idx[tuple(sorted(S))]] = 1
    for M, H in pairs:
        for mat in (M, H):
            nxt = [0] * len(states)
            for si, s_st in enumerate(states):
                if vec[si] == 0:
                    continue
                for ti, t_st in enumerate(states):
                    t_set = set(t_st)
                    cols = [c for c in range(N) if c not in t_set]
                    sub = [[mat[r][c] for c in cols] for r in s_st]
                    val = permanent(sub)
                    if val:
                        nxt[ti] += vec[si] * val
            vec = nxt
    return vec[st_idx[tuple(sorted(T))]]


def make_pair(N, kind, i=0):
    if kind == "ord":
        return (mat_U(N), mat_L(N))
    if kind == "R":
        return (mat_V(N, i), mat_L(N))
    if kind == "D":
        return (mat_Z(N, i), mat_L(N))
    if kind == "B":
        return (mat_U(N), mat_T(mat_V(N, i)))
    if kind == "E":
        return (mat_U(N), mat_T(mat_Z(N, i)))
    raise ValueError(kind)


# ---------------------------------------------------------------------------
# 4. Theorem 1: Bipartite permutation & interval bigraph end-to-end check
# ---------------------------------------------------------------------------

def build_monotone_Gs(p, pair_specs, S, T, s):
    """Build G_s from exact Upper/Lower permutation orders of PROOF.md §4 & 2609.18132 §9.
    Returns (verts, edges_set, X_order, Y_order, layer_maps, probe_maps).
    """
    N = 2 * p
    h = len(pair_specs)
    upper = []
    lower = []

    def swap_labels(arr, x, y):
        ix = arr.index(x)
        iy = arr.index(y)
        assert abs(ix - iy) == 1, f"Expected adjacent labels {x}, {y} in {arr}"
        arr[ix], arr[iy] = arr[iy], arr[ix]

    # P_0, Q_0
    P0 = [("P", 0, k) for k in range(s)]
    Q0 = [("Q", 0, k) for k in range(s)]
    upper.extend(P0)
    upper.extend(Q0)
    lower.extend(Q0)
    lower.extend([("C", 0, i) for i in range(N - 1, -1, -1)])
    lower.extend(P0)

    for r_idx, (kind, gi) in enumerate(pair_specs, start=1):
        # T_r = (b_{N-1}, a_{N-1}, ..., b_0, a_0)
        Tr = []
        for idx in range(N - 1, -1, -1):
            Tr.append(("C", 2 * r_idx - 1, idx))
            Tr.append(("C", 2 * r_idx - 2, idx))
        if kind == "R":
            swap_labels(Tr, ("C", 2 * r_idx - 2, gi + 1), ("C", 2 * r_idx - 1, gi))
        elif kind == "D":
            swap_labels(Tr, ("C", 2 * r_idx - 1, gi), ("C", 2 * r_idx - 2, gi))

        # D_r = (b_{N-1}, c_{N-1}, ..., b_0, c_0)
        Dr = []
        for idx in range(N - 1, -1, -1):
            Dr.append(("C", 2 * r_idx - 1, idx))
            Dr.append(("C", 2 * r_idx, idx))
        if kind == "B":
            swap_labels(Dr, ("C", 2 * r_idx, gi + 1), ("C", 2 * r_idx - 1, gi))
        elif kind == "E":
            swap_labels(Dr, ("C", 2 * r_idx - 1, gi), ("C", 2 * r_idx, gi))

        Pr = [("P", r_idx, k) for k in range(s)]
        Qr = [("Q", r_idx, k) for k in range(s)]
        upper.extend(Tr)
        upper.extend(Pr)
        upper.extend(Qr)
        lower.extend(Qr)
        lower.extend(Dr)
        lower.extend(Pr)

    upper.extend([("C", 2 * h, i) for i in range(N - 1, -1, -1)])

    # Delete unwanted boundary vertices
    S_set = set(S)
    keep_last = set(range(N)) - set(T)
    def keep(v):
        if v[0] == "C":
            if v[1] == 0 and v[2] not in S_set:
                return False
            if v[1] == 2 * h and v[2] not in keep_last:
                return False
        return True

    upper = [v for v in upper if keep(v)]
    lower = [v for v in lower if keep(v)]
    assert set(upper) == set(lower) and len(upper) == len(set(upper))

    up_pos = {v: i for i, v in enumerate(upper)}
    lo_pos = {v: i for i, v in enumerate(lower)}

    verts = list(upper)
    edges = set()
    for i in range(len(verts)):
        u = verts[i]
        for j in range(i + 1, len(verts)):
            v = verts[j]
            if (up_pos[u] - up_pos[v]) * (lo_pos[u] - lo_pos[v]) < 0:
                edges.add((u, v))
                edges.add((v, u))

    X_order = [v for v in upper if (v[0] == "C" and v[1] % 2 == 0) or v[0] == "Q"]
    Y_order = [v for v in upper if (v[0] == "C" and v[1] % 2 == 1) or v[0] == "P"]

    # 1. Verify bipartition & zero intra-part edges
    X_set, Y_set = set(X_order), set(Y_order)
    for (u, v) in edges:
        assert (u in X_set and v in Y_set) or (u in Y_set and v in X_set)

    # 2. Verify NO two vertices of X cross, and NO two vertices of Y cross (strong ordering!)
    for grp in (X_order, Y_order):
        for i in range(len(grp) - 1):
            assert lo_pos[grp[i]] < lo_pos[grp[i + 1]]

    # 3. Verify explicit interval bigraph representation & properness
    y_idx = {v: j for j, v in enumerate(Y_order)}
    intervals_X = {}
    prev_l, prev_r = -1, -1
    for x in X_order:
        nbrs = sorted(y_idx[y] for y in Y_order if (x, y) in edges)
        if nbrs:
            l, r = nbrs[0], nbrs[-1]
            assert nbrs == list(range(l, r + 1)), "Neighborhood not contiguous interval!"
            intervals_X[x] = (l, r)
            assert l >= prev_l and r >= prev_r, "Not proper interval bigraph ordering!"
            prev_l, prev_r = l, r
        else:
            intervals_X[x] = None
    for x in X_order:
        iv = intervals_X[x]
        for y in Y_order:
            j = y_idx[y]
            inter = (iv is not None and iv[0] <= j <= iv[1])
            assert inter == ((x, y) in edges)

    # 4. Verify exact cut matrices M_r, 1 - H_r, probe neighborhoods, and no extra edges!
    pairs = [make_pair(N, kind, gi) for (kind, gi) in pair_specs]
    expected_edges = set()
    for r_idx, (Mr, Hr) in enumerate(pairs, start=1):
        Hc = mat_comp(Hr)
        for u in range(N):
            if r_idx == 1 and u not in S_set:
                continue
            for v in range(N):
                if Mr[u][v]:
                    a, b = ("C", 2 * r_idx - 2, u), ("C", 2 * r_idx - 1, v)
                    expected_edges.add((a, b))
                    expected_edges.add((b, a))
        for u in range(N):
            for v in range(N):
                if r_idx == h and v not in keep_last:
                    continue
                if Hc[u][v]:
                    a, b = ("C", 2 * r_idx - 1, u), ("C", 2 * r_idx, v)
                    expected_edges.add((a, b))
                    expected_edges.add((b, a))
    # Probes
    for r_idx in range(h + 1):
        Pr = [("P", r_idx, k) for k in range(s)]
        Qr = [("Q", r_idx, k) for k in range(s)]
        for pv in Pr:
            for qv in Qr:
                expected_edges.add((pv, qv))
                expected_edges.add((qv, pv))
        A_layer = 2 * r_idx
        for idx in range(N):
            if A_layer == 0 and idx not in S_set:
                continue
            if A_layer == 2 * h and idx not in keep_last:
                continue
            av = ("C", A_layer, idx)
            for pv in Pr:
                expected_edges.add((pv, av))
                expected_edges.add((av, pv))
        if r_idx >= 1:
            B_layer = 2 * r_idx - 1
            for idx in range(N):
                bv = ("C", B_layer, idx)
                for qv in Qr:
                    expected_edges.add((qv, bv))
                    expected_edges.add((bv, qv))
    assert edges == expected_edges, "Built G_s edges do not match exact cut/probe specification!"
    return verts, edges


def count_mu_Gs_via_layer_dp(p, pairs, S, T, s):
    """Independent exact computation of mu(G_s) by layered transfer DP on B + M_{s-a, s-b}.
    (Does NOT use Lemma 1 polynomials!)
    """
    N = 2 * p
    h = len(pairs)
    layers = [list(S)] + [list(range(N)) for _ in range(2 * h - 1)] + [sorted(set(range(N)) - set(T))]
    # Cut matrices along C_0 -> C_1 -> ... -> C_{2h}
    cuts = []
    for Mr, Hr in pairs:
        cuts.append(Mr)
        cuts.append(mat_comp(Hr))

    # State at boundary between layers L_t and L_{t+1}:
    # Track which vertices of L_t remain unmatched into L_{t-1} (available to match forward or into probe)
    # Wait: even simpler! Every layer C_a belongs to a UNIQUE probe pair r:
    #   C_0 -> P_0 (A_0); for r>=1: C_{2r-1} -> Q_r (B_r), C_{2r} -> P_r (A_r).
    # Process pair by pair: carry a dict {mask_of_C_{2r-2}_available: ways}
    # For r=0: C_0 vertices can match into P_0 (giving a0 vertices matched to P_0) and rest stay available.
    # For r>=1: cut 2r-1 matches avail in C_{2r-2} to C_{2r-1}; remaining unmatched in C_{2r-1} can match into Q_r (yr);
    #           cut 2r matches remaining in C_{2r-1} to C_{2r}; remaining unmatched in C_{2r} can match into P_r (xr);
    #           multiply by (s)_{xr} (s)_{yr} M_{s-xr, s-yr}!
    def matchings_across_cut(mat, left_verts, right_verts):
        """Return dict {(left_used_mask, right_used_mask): count} of matchings across bipartite cut."""
        res = {(0, 0): 1}
        for i, u in enumerate(left_verts):
            nxt = dict(res)
            for j, v in enumerate(right_verts):
                if mat[u][v]:
                    rb = 1 << j
                    lb = 1 << i
                    for (lm, rm), cnt in res.items():
                        if not (rm & rb):
                            nxt[(lm | lb, rm | rb)] = nxt.get((lm | lb, rm | rb), 0) + cnt
            res = nxt
        return res

    # At start, layer 0 has vertices L0, any subset X0 matches into P_0 (B_0 empty -> factor (s)_{|X0|} M_{s-|X0|, s})
    L0 = layers[0]
    state = {}
    for x0_mask in range(1 << len(L0)):
        x0 = x0_mask.bit_count()
        if x0 <= s:
            w0 = falling_fact(s, x0) * M_uv(s - x0, s)
            rem0 = ((1 << len(L0)) - 1) ^ x0_mask
            state[rem0] = w0

    for r in range(1, h + 1):
        La = layers[2 * r - 2]
        Lb = layers[2 * r - 1]
        Lc = layers[2 * r]
        cut1 = matchings_across_cut(cuts[2 * r - 2], La, Lb)
        cut2 = matchings_across_cut(cuts[2 * r - 1], Lb, Lc)
        # Transition La -> Lb: for each left_used_mask subset of avail_a, right_used_mask is matched in Lb
        mid = {}
        # Aggregate state by subsets? Better: state maps avail_a -> ways; for each avail_a, sum cut1[lm, rm] with lm <= avail_a
        for (lm, rm), c1 in cut1.items():
            ways_a = sum(w for avail_a, w in state.items() if (lm & avail_a) == lm)
            if ways_a:
                avail_b = ((1 << len(Lb)) - 1) ^ rm
                mid[avail_b] = mid.get(avail_b, 0) + ways_a * c1
        # Now choose yr <= avail_b to match into Q_r, then cut2 on remaining of Lb -> Lc, then xr <= remaining of Lc to match into P_r!
        # Group by (rem_c, yr)
        after_cut2 = {}
        for avail_b, wb in mid.items():
            # Choose yr_mask <= avail_b (only size matters for probe, and mask removes vertices from Lb)
            sub_y = avail_b
            while True:
                yr = sub_y.bit_count()
                if yr <= s:
                    rem_b = avail_b ^ sub_y
                    for (lm2, rm2), c2 in cut2.items():
                        if (lm2 & rem_b) == lm2:
                            avail_c = ((1 << len(Lc)) - 1) ^ rm2
                            key = (avail_c, yr)
                            after_cut2[key] = after_cut2.get(key, 0) + wb * c2
                if sub_y == 0:
                    break
                sub_y = (sub_y - 1) & avail_b
        # Choose xr <= avail_c and multiply by probe factor
        nxt_state = {}
        for (avail_c, yr), wc in after_cut2.items():
            sub_x = avail_c
            while True:
                xr = sub_x.bit_count()
                if xr <= s:
                    pf = falling_fact(s, xr) * falling_fact(s, yr) * M_uv(s - xr, s - yr)
                    rem_c = avail_c ^ sub_x
                    nxt_state[rem_c] = nxt_state.get(rem_c, 0) + wc * pf
                if sub_x == 0:
                    break
                sub_x = (sub_x - 1) & avail_c
        state = nxt_state
    return sum(state.values())


def test_theorem1_end_to_end():
    Ms = [M_uv(s, s) for s in range(120)]
    tests = [
        (1, [("ord", 0)], [0], [0]),
        (1, [("ord", 0)], [0], [1]),
        (1, [("ord", 0)], [1], [1]),
        (1, [("R", 0)], [1], [0]),
        (1, [("D", 0)], [0], [0]),
        (1, [("B", 0)], [0], [1]),
        (1, [("E", 0)], [0], [0]),
        (1, [("R", 0), ("B", 0)], [0], [0]),
        (1, [("D", 0), ("E", 0)], [1], [0]),
        (1, [("ord", 0), ("R", 0)], [0], [1]),
        (2, [("ord", 0)], [0, 2], [1, 3]),
        (2, [("R", 1)], [0, 2], [0, 3]),
        (2, [("D", 2)], [0, 1], [1, 2]),
        (2, [("B", 1)], [0, 3], [0, 2]),
        (2, [("E", 0)], [1, 2], [0, 3]),
    ]
    raw_graph_checks = 0
    for p, pair_specs, S, T in tests:
        N = 2 * p
        h = len(pair_specs)
        pairs = [make_pair(N, kind, gi) for (kind, gi) in pair_specs]
        Z_exact = pair_eval_exact(p, pairs, S, T)

        # Verify graph representation (bipartite permutation + proper interval bigraph + exact cuts)
        verts, edges = build_monotone_Gs(p, pair_specs, S, T, s=2)

        # Raw matching backtracking check on concrete G_s for p=1, h=1, s in {0, 1, 2}
        if p == 1 and h == 1:
            for s_chk in (0, 1, 2):
                vs, es = build_monotone_Gs(p, pair_specs, S, T, s=s_chk)
                vmap = {v: i for i, v in enumerate(vs)}
                undir = sorted({tuple(sorted((vmap[u], vmap[v]))) for (u, v) in es})
                mu_raw = raw_count_matchings(len(vs), undir)
                mu_dp = count_mu_Gs_via_layer_dp(p, pairs, S, T, s_chk)
                assert mu_raw == mu_dp, f"Raw vs DP mu(G_{s_chk}) mismatch on {pair_specs}: {mu_raw} vs {mu_dp}"
                raw_graph_checks += 1

        # Exact Lemma 4 recovery from mu(G_s) queries!
        b = h + 1
        D = 4 * p * h + h + 1
        s0 = 2 * p
        cols = (b + 1) * (D + 1)
        n_rows = cols + 4
        V = []
        y = []
        for s in range(s0, s0 + n_rows):
            xs, ys = Ms[s], Ms[s - 1]
            row = []
            for j in range(b + 1):
                xy = (xs ** j) * (ys ** (b - j))
                sp = 1
                for d in range(D + 1):
                    row.append(sp * xy)
                    sp *= s
            V.append(row)
            y.append(count_mu_Gs_via_layer_dp(p, pairs, S, T, s))

        _, nums, denom = select_invertible_rows_and_solve(V, y)
        # Extract A_{h'}(s) = coefficient of M_s^b (j = b)
        offset = b * (D + 1)
        A_b_num = 0
        for d in range(D + 1):
            A_b_num += nums[offset + d] * ((-1) ** d)
        assert A_b_num % denom == 0
        A_b_m1 = A_b_num // denom
        Z_rec = ((-1) ** (p * h)) * A_b_m1
        assert Z_rec == Z_exact, f"Theorem 1 mismatch on {pair_specs}, S={S}, T={T}: {Z_rec} != {Z_exact}"

    print(
        f"[PASS] Check 4: Theorem 1 end-to-end ({len(tests)} PairEval instances incl. all 5 gates & p=2, "
        f"{raw_graph_checks} raw G_s backtracking checks, explicit bipartite permutation + interval bigraph verified)"
    )


# ---------------------------------------------------------------------------
# 5. Theorem 2: Proper (unit) interval & interval graph end-to-end check
# ---------------------------------------------------------------------------

def build_unit_interval_Us(p, pair_specs, S, T, s, distinct_endpoints=False):
    """Build U_s from exact integer intervals of PROOF.md §5 & 2609.18132 §10."""
    N = 2 * p
    h = len(pair_specs)
    scale = (s + 4) if distinct_endpoints else 1
    delta = 1000 * (h + 1) * scale
    Lambda = (N + 2) * delta
    cur_a = [(j + 1) * delta for j in range(N)]
    profiles = [list(cur_a)]
    for kind, gi in pair_specs:
        b = [((cur_a[j] + cur_a[j + 1]) // 2) for j in range(N - 1)] + [cur_a[N - 1] + delta // 2]
        c = list(cur_a)
        if kind == "R":
            b[gi] = cur_a[gi + 1] + 1
            c[gi + 1] = cur_a[gi + 1] + 2
        elif kind == "D":
            b[gi] = cur_a[gi] - 1
            c[gi] = cur_a[gi] - 2
        elif kind == "B":
            b[gi] = cur_a[gi + 1] - 1
            c[gi + 1] = cur_a[gi + 1] - 2
        elif kind == "E":
            b[gi] = cur_a[gi] + 1
            c[gi] = cur_a[gi] + 2
        profiles.append(b)
        profiles.append(c)
        cur_a = c

    # Check every profile is strictly increasing and strictly inside (0, Lambda)
    for prof in profiles:
        assert 0 < prof[0] and prof[-1] < Lambda
        for i in range(N - 1):
            assert prof[i] < prof[i + 1]

    S_set = set(S)
    keep_last = set(range(N)) - set(T)
    intervals = {}
    for j in range(2 * h + 1):
        for v in range(N):
            if j == 0 and v not in S_set:
                continue
            if j == 2 * h and v not in keep_last:
                continue
            l = j * Lambda + profiles[j][v]
            intervals[("C", j, v)] = (l, l + Lambda)
    for j in range(h + 1):
        base = (2 * j + 1) * Lambda
        for k in range(s):
            off = k if distinct_endpoints else 0
            intervals[("Q", j, k)] = (base + off, base + off + Lambda)

    # Check all intervals have exact equal length Lambda!
    for v, (l, r) in intervals.items():
        assert r - l == Lambda
    if distinct_endpoints:
        assert len(set(intervals.values())) == len(intervals)

    verts = sorted(intervals.keys())
    edges = set()
    for i in range(len(verts)):
        u = verts[i]
        lu, ru = intervals[u]
        for j in range(i + 1, len(verts)):
            v = verts[j]
            lv, rv = intervals[v]
            # Verify NO strict endpoint tie (closed == open interval graph!)
            assert ru != lv and rv != lu, f"Endpoint tie between {u} and {v}"
            if lu < rv and lv < ru:
                edges.add((u, v))
                edges.add((v, u))

    # Build expected edges: intralayer cliques, first cuts 1-M_r, second cuts H_r, Q_j cliques & A_j edges
    pairs = [make_pair(N, kind, gi) for (kind, gi) in pair_specs]
    expected = set()
    # Intralayer cliques
    for j in range(2 * h + 1):
        layer_vs = [v for v in verts if v[0] == "C" and v[1] == j]
        for a, b in itertools.combinations(layer_vs, 2):
            expected.add((a, b))
            expected.add((b, a))
    # Cuts
    for r_idx, (Mr, Hr) in enumerate(pairs, start=1):
        Mc = mat_comp(Mr)
        for u in range(N):
            if r_idx == 1 and u not in S_set:
                continue
            for v in range(N):
                if Mc[u][v]:
                    a, b = ("C", 2 * r_idx - 2, u), ("C", 2 * r_idx - 1, v)
                    expected.add((a, b))
                    expected.add((b, a))
        for u in range(N):
            for v in range(N):
                if r_idx == h and v not in keep_last:
                    continue
                if Hr[u][v]:
                    a, b = ("C", 2 * r_idx - 1, u), ("C", 2 * r_idx, v)
                    expected.add((a, b))
                    expected.add((b, a))
    # Probes
    for j in range(h + 1):
        qvs = [("Q", j, k) for k in range(s)]
        for a, b in itertools.combinations(qvs, 2):
            expected.add((a, b))
            expected.add((b, a))
        A_layers = {2 * j} if j == h else {2 * j, 2 * j + 1}
        avs = [v for v in verts if v[0] == "C" and v[1] in A_layers]
        for q in qvs:
            for a in avs:
                expected.add((q, a))
                expected.add((a, q))
    assert edges == expected, "Unit interval graph U_s edges do not match specification!"
    return verts, edges


def count_mu_Us_via_layer_dp(p, pairs, S, T, s):
    """Independent exact computation of mu(U_s) by layered subset DP + exact I_{s - |X_j|}."""
    N = 2 * p
    h = len(pairs)
    layers = [list(S)] + [list(range(N)) for _ in range(2 * h - 1)] + [sorted(set(range(N)) - set(T))]
    cuts = []
    for Mr, Hr in pairs:
        cuts.append(mat_comp(Mr))
        cuts.append(Hr)

    def clique_match_counts(k_sz):
        """Return dict {used_mask: count} of matchings inside K_{k_sz}."""
        res = {0: 1}
        edges = list(itertools.combinations(range(k_sz), 2))
        for u, v in edges:
            bit = (1 << u) | (1 << v)
            nxt = dict(res)
            for mask, cnt in res.items():
                if (mask & bit) == 0:
                    nxt[mask | bit] = nxt.get(mask | bit, 0) + cnt
            res = nxt
        return res

    def cut_match_counts(mat, left_v, right_v):
        res = {(0, 0): 1}
        for i, u in enumerate(left_v):
            nxt = dict(res)
            for j, v in enumerate(right_v):
                if mat[u][v]:
                    lb = 1 << i
                    rb = 1 << j
                    for (lm, rm), cnt in res.items():
                        if not (rm & rb):
                            nxt[(lm | lb, rm | rb)] = nxt.get((lm | lb, rm | rb), 0) + cnt
            res = nxt
        return res

    # Process A_j = C_{2j} U C_{2j+1} for j = 0..h-1, then A_h = C_{2h}.
    # state maps avail_mask on C_{2j} (vertices not yet matched from C_{2j-1}) -> ways
    state = {(1 << len(layers[0])) - 1: 1}
    for j in range(h):
        La = layers[2 * j]
        Lb = layers[2 * j + 1]
        clA = clique_match_counts(len(La))
        clB = clique_match_counts(len(Lb))
        c1 = cut_match_counts(cuts[2 * j], La, Lb)
        # Apply intralayer cliques and cut1 inside A_j, then match subset X_j <= rem(A_j) into Q_j!
        # Step 1: intralayer matching in La on subset of avail_a
        st_a = {}
        for avail_a, wa in state.items():
            for ma, ca in clA.items():
                if (ma & avail_a) == ma:
                    rem_a = avail_a ^ ma
                    st_a[rem_a] = st_a.get(rem_a, 0) + wa * ca
        # Step 2: cut1 between rem_a and Lb, then intralayer matching in Lb
        st_ab = {}
        for rem_a, wa in st_a.items():
            for (lm, rm), cc in c1.items():
                if (lm & rem_a) == lm:
                    ra = rem_a ^ lm
                    rb_avail = ((1 << len(Lb)) - 1) ^ rm
                    for mb, cb in clB.items():
                        if (mb & rb_avail) == mb:
                            rb = rb_avail ^ mb
                            key = (ra, rb)
                            st_ab[key] = st_ab.get(key, 0) + wa * cc * cb
        # Step 3: match any subset X_j of (ra U rb) into Q_j! Note ra disappears, only unmatched part of rb survives for cut2
        # Wait: ra has size xa_tot, choosing xa <= ra just sums C(xa_tot, xa) (since ra doesn't touch cut2!)
        st_b_after_probe = {}
        for (ra, rb), wab in st_ab.items():
            xa_tot = ra.bit_count()
            sub_b = rb
            while True:
                xb = sub_b.bit_count()
                rem_b = rb ^ sub_b
                factor = 0
                for xa in range(min(xa_tot, s - xb) + 1):
                    xk = xa + xb
                    factor += math.comb(xa_tot, xa) * falling_fact(s, xk) * I_s(s - xk)
                if factor:
                    st_b_after_probe[rem_b] = st_b_after_probe.get(rem_b, 0) + wab * factor
                if sub_b == 0:
                    break
                sub_b = (sub_b - 1) & rb
        # Step 4: cut2 between rem_b and C_{2j+2}
        Lc = layers[2 * j + 2]
        c2 = cut_match_counts(cuts[2 * j + 1], Lb, Lc)
        nxt_state = {}
        for (lm2, rm2), cc2 in c2.items():
            ways_b = sum(wb for rem_b, wb in st_b_after_probe.items() if (lm2 & rem_b) == lm2)
            if ways_b:
                avail_c = ((1 << len(Lc)) - 1) ^ rm2
                nxt_state[avail_c] = nxt_state.get(avail_c, 0) + ways_b * cc2
        state = nxt_state

    # Final A_h = C_{2h}: intralayer clique + probe Q_h
    Lh = layers[2 * h]
    clH = clique_match_counts(len(Lh))
    total = 0
    for avail_h, wh in state.items():
        for mh, ch in clH.items():
            if (mh & avail_h) == mh:
                xh_tot = (avail_h ^ mh).bit_count()
                factor = 0
                for xh in range(min(xh_tot, s) + 1):
                    factor += math.comb(xh_tot, xh) * falling_fact(s, xh) * I_s(s - xh)
                total += wh * ch * factor
    return total


def test_theorem2_end_to_end():
    Is = [I_s(s) for s in range(120)]
    tests = [
        (1, [("ord", 0)], [0], [0]),
        (1, [("ord", 0)], [0], [1]),
        (1, [("ord", 0)], [1], [1]),
        (1, [("R", 0)], [1], [0]),
        (1, [("D", 0)], [0], [0]),
        (1, [("B", 0)], [0], [1]),
        (1, [("E", 0)], [0], [0]),
        (1, [("R", 0), ("B", 0)], [0], [0]),
        (1, [("D", 0), ("E", 0)], [1], [0]),
        (1, [("ord", 0), ("E", 0)], [0], [1]),
        (2, [("ord", 0)], [0, 2], [1, 3]),
        (2, [("R", 1)], [0, 2], [0, 3]),
        (2, [("D", 2)], [0, 1], [1, 2]),
        (2, [("B", 1)], [0, 3], [0, 2]),
        (2, [("E", 0)], [1, 2], [0, 3]),
    ]
    raw_graph_checks = 0
    for p, pair_specs, S, T in tests:
        N = 2 * p
        h = len(pair_specs)
        pairs = [make_pair(N, kind, gi) for (kind, gi) in pair_specs]
        Z_exact = pair_eval_exact(p, pairs, S, T)

        # Verify unit interval graph representation (both equal endpoints & strictly distinct endpoints!)
        build_unit_interval_Us(p, pair_specs, S, T, s=2, distinct_endpoints=False)
        build_unit_interval_Us(p, pair_specs, S, T, s=3, distinct_endpoints=True)

        # Raw matching backtracking check on concrete U_s for p=1, h=1, s in {0, 1, 2}
        if p == 1 and h == 1:
            for s_chk in (0, 1, 2):
                vs, es = build_unit_interval_Us(p, pair_specs, S, T, s=s_chk)
                vmap = {v: i for i, v in enumerate(vs)}
                undir = sorted({tuple(sorted((vmap[u], vmap[v]))) for (u, v) in es})
                mu_raw = raw_count_matchings(len(vs), undir)
                mu_dp = count_mu_Us_via_layer_dp(p, pairs, S, T, s_chk)
                assert mu_raw == mu_dp, f"Raw vs DP mu(U_{s_chk}) mismatch on {pair_specs}: {mu_raw} vs {mu_dp}"
                raw_graph_checks += 1

        # Exact Lemma 4 recovery from mu(U_s) queries!
        b = h + 1
        D = 2 * p * h + h + 1
        s0 = 4 * p
        cols = (b + 1) * (D + 1)
        n_rows = cols + 4
        V = []
        y = []
        for s in range(s0, s0 + n_rows):
            xs, ys = Is[s], Is[s - 1]
            row = []
            for j in range(b + 1):
                xy = (xs ** j) * (ys ** (b - j))
                sp = 1
                for d in range(D + 1):
                    row.append(sp * xy)
                    sp *= s
            V.append(row)
            y.append(count_mu_Us_via_layer_dp(p, pairs, S, T, s))

        _, nums, denom = select_invertible_rows_and_solve(V, y)
        # Evaluate sum_{j=0}^b A_j(-1)
        sum_num = 0
        for j in range(b + 1):
            offset = j * (D + 1)
            for d in range(D + 1):
                sum_num += nums[offset + d] * ((-1) ** d)
        assert sum_num % denom == 0
        Z_rec = ((-1) ** (p * h)) * (sum_num // denom)
        assert Z_rec == Z_exact, f"Theorem 2 mismatch on {pair_specs}, S={S}, T={T}: {Z_rec} != {Z_exact}"

    print(
        f"[PASS] Check 5: Theorem 2 end-to-end ({len(tests)} PairEval instances incl. all 5 gates & p=2, "
        f"{raw_graph_checks} raw U_s backtracking checks, equal-length & distinct-endpoint unit intervals verified)"
    )


def main():
    t0 = time.monotonic_ns()
    audit_self(__file__)
    print("[PASS] Check 0: Self-AST purity audit (zero float, zero complex, zero ast.Div)")
    test_lemma1_lemma2()
    test_lemma3()
    test_lemma4_full_rank()
    test_theorem1_end_to_end()
    test_theorem2_end_to_end()
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"\nALL INDEPENDENT CHECKS PASSED in {elapsed_ms} ms (pure int, zero float/complex/ast.Div).")


if __name__ == "__main__":
    main()
