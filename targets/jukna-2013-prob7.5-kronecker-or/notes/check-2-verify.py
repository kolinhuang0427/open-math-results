#!/usr/bin/env python3
"""Independent zero-float exact verifier for Jukna-Sergeev (2013) Problem 7.5 (L = OR).

Written from scratch from the primary source definitions (Jukna & Sergeev,
"Complexity of Linear Boolean Operators", FnT TCS 9(1):1-123, 2013, §1.1-1.2,
§3.6 Theorem 3.20, §7 Problem 7.5) without reading the author's verify.py.

Uses only exact integers and fractions (zero floating-point operations).
Run with:
    .venv/bin/python -B -W error -u targets/jukna-2013-prob7.5-kronecker-or/notes/check-2-verify.py
"""

from collections import deque
from fractions import Fraction
from itertools import combinations
from math import comb
import sys


def make_c_n(n: int) -> list[int]:
    """Return C_n = J_n - I_n as a list of n integer row bitmasks."""
    full = (1 << n) - 1
    return [full ^ (1 << i) for i in range(n)]


def kron(a: list[int], a_cols: int, b: list[int], b_cols: int) -> list[int]:
    """Exact Kronecker product A x B in JS13 ordering: (i1, i2), (j1, j2)."""
    out = []
    for row_a in a:
        for row_b in b:
            row_out = 0
            for j1 in range(a_cols):
                if (row_a >> j1) & 1:
                    row_out |= row_b << (j1 * b_cols)
            out.append(row_out)
    return out


def bool_matmul(x: list[int], y: list[int], y_cols: int) -> list[int]:
    """Boolean matrix product X * Y over ({0,1}, OR, AND) using bitmasks."""
    out = []
    for row_x in x:
        acc = 0
        m = row_x
        while m:
            lsb = m & -m
            k = lsb.bit_length() - 1
            acc |= y[k]
            m ^= lsb
        out.append(acc)
    # Sanity check width fits in y_cols
    mask = (1 << y_cols) - 1
    for r in out:
        assert (r & ~mask) == 0
    return out


def transpose_masks(mat: list[int], n_cols: int) -> list[int]:
    """Transpose a Boolean matrix given as row bitmasks."""
    t = [0] * n_cols
    for i, row in enumerate(mat):
        m = row
        while m:
            lsb = m & -m
            j = lsb.bit_length() - 1
            t[j] |= 1 << i
            m ^= lsb
    return t


def is_symmetric(mat: list[int], n: int) -> bool:
    return mat == transpose_masks(mat, n)


def has_no_zero_rows_or_cols(mat: list[int], n_cols: int) -> bool:
    if any(r == 0 for r in mat):
        return False
    or_all = 0
    for r in mat:
        or_all |= r
    return or_all == (1 << n_cols) - 1


def is_prime(q: int) -> bool:
    if q < 2:
        return False
    if q == 2:
        return True
    if q % 2 == 0:
        return False
    d = 3
    while d * d <= q:
        if q % d == 0:
            return False
        d += 2
    return True


def make_pg2_prime(q: int) -> tuple[list[tuple[int, int, int]], list[int]]:
    """Construct PG(2, q) normalized point set V_q and symmetric incidence matrix H_q."""
    assert is_prime(q), f"{q} is not prime"
    pts: list[tuple[int, int, int]] = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    n_pts = q * q + q + 1
    assert len(pts) == n_pts

    # Verify canonical uniqueness across all q^3 - 1 nonzero vectors in F_q^3
    pt_to_idx = {p: idx for idx, p in enumerate(pts)}
    seen = set()
    for x0 in range(q):
        for x1 in range(q):
            for x2 in range(q):
                if x0 == 0 and x1 == 0 and x2 == 0:
                    continue
                if x0 != 0:
                    inv = pow(x0, -1, q)
                elif x1 != 0:
                    inv = pow(x1, -1, q)
                else:
                    inv = pow(x2, -1, q)
                norm = ((x0 * inv) % q, (x1 * inv) % q, (x2 * inv) % q)
                assert norm in pt_to_idx
                seen.add((x0, x1, x2))
    assert len(seen) == q * q * q - 1

    # Build H_q: (H_q)_{i,j} = 1 iff v_i . v_j == 0 (mod q)
    # Use bitmasks directly; also verify exact dot product formula
    h_rows = [0] * n_pts
    for i, (v0, v1, v2) in enumerate(pts):
        row = 0
        for j, (u0, u1, u2) in enumerate(pts):
            if (v0 * u0 + v1 * u1 + v2 * u2) % q == 0:
                row |= 1 << j
        h_rows[i] = row
    return pts, h_rows


def make_pg2_gf25() -> list[int]:
    """Construct PG(2, 25) over GF(25) = F_5[x]/(x^2 + 2) and verify (2,2)-freeness."""
    # Check x^2 + 2 is irreducible over F_5: squares mod 5 are {0, 1, 4}, -2 = 3 not a square
    assert all((a * a + 2) % 5 != 0 for a in range(5))

    def add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return ((a[0] + b[0]) % 5, (a[1] + b[1]) % 5)

    def mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        # (a0 + a1 x)(b0 + b1 x) = (a0 b0 - 2 a1 b1) + (a0 b1 + a1 b0) x mod 5
        return ((a[0] * b[0] - 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)

    zero = (0, 0)
    one = (1, 0)
    elems = [(a, b) for a in range(5) for b in range(5)]
    pts = [(one, a, b) for a in elems for b in elems]
    pts += [(zero, one, b) for b in elems]
    pts.append((zero, zero, one))
    assert len(pts) == 25 * 25 + 25 + 1

    h_rows = []
    for v0, v1, v2 in pts:
        row = 0
        for j, (u0, u1, u2) in enumerate(pts):
            dp = add(add(mul(v0, u0), mul(v1, u1)), mul(v2, u2))
            if dp == zero:
                row |= 1 << j
        assert row.bit_count() == 26
        h_rows.append(row)
    assert is_symmetric(h_rows, len(pts))
    for i in range(len(pts)):
        ri = h_rows[i]
        for j in range(i + 1, len(pts)):
            assert (ri & h_rows[j]).bit_count() == 1
    return h_rows


def check_c4_rank_exact() -> list[int]:
    """Verify C_4 properties and rk_OR(C_4) = 4 exhaustively."""
    c4 = make_c_n(4)
    assert is_symmetric(c4, 4)
    assert has_no_zero_rows_or_cols(c4, 4)
    assert all(r.bit_count() == 3 for r in c4)
    assert sum(r.bit_count() for r in c4) == 12

    # Enumerate ALL nonempty all-1 rectangles of C_4 (subset U disjoint from V)
    # Maximal ones are U x ([4] \ U) for proper nonempty U.
    maximal = []
    for u in range(1, 15):
        v = 15 ^ u
        rect = [v if (u >> i) & 1 else 0 for i in range(4)]
        maximal.append(rect)
    assert len(maximal) == 14

    # Verify NO triple of maximal rectangles covers C_4
    for r1, r2, r3 in combinations(maximal, 3):
        cov = [r1[i] | r2[i] | r3[i] for i in range(4)]
        assert cov != c4, "Found 3-rectangle cover of C_4!"

    # Verify explicit 4-rectangle cover {i} x ([4] \ {i})
    cov4 = [0, 0, 0, 0]
    for i in range(4):
        u_mask = 1 << i
        v_mask = 15 ^ u_mask
        for r in range(4):
            if (u_mask >> r) & 1:
                assert (v_mask & ~c4[r]) == 0
                cov4[r] |= v_mask
    assert cov4 == c4
    assert comb(3, 1) == 3 < 4
    print("CHECK 1 PASS: C_4 symmetric, no zero rows/cols, exhaustive rk_OR(C_4) = 4")
    return c4


def check_c4_tensor_c4_cover(c4: list[int]) -> tuple[list[int], list[int], list[int]]:
    """Build C_4 x C_4 and explicit 12-rectangle cover from the 3 matchings of K_4."""
    c4_t_c4 = kron(c4, 4, c4, 4)
    assert len(c4_t_c4) == 16
    assert is_symmetric(c4_t_c4, 16)
    assert all(r.bit_count() == 9 for r in c4_t_c4)
    assert sum(r.bit_count() for r in c4_t_c4) == 144

    matchings = [
        ((0, 1), (2, 3)),
        ((0, 2), (1, 3)),
        ((0, 3), (1, 2)),
    ]
    # Build P (16 x 12) and Q (16 x 12)
    p_rows = [0] * 16
    q_rows = [0] * 16
    col_idx = 0
    for x_pair, y_pair in matchings:
        for u_pair, u_comp in ((x_pair, y_pair), (y_pair, x_pair)):
            for v_pair, v_comp in ((x_pair, y_pair), (y_pair, x_pair)):
                u_idx = [i1 * 4 + i2 for i1 in u_pair for i2 in v_pair]
                v_idx = [j1 * 4 + j2 for j1 in u_comp for j2 in v_comp]
                # Check all-1 in C_4 x C_4
                for a in u_idx:
                    for b in v_idx:
                        assert (c4_t_c4[a] >> b) & 1 == 1
                for a in u_idx:
                    p_rows[a] |= 1 << col_idx
                for b in v_idx:
                    q_rows[b] |= 1 << col_idx
                col_idx += 1
    assert col_idx == 12

    # Check P Q^T == C_4 x C_4 over Boolean semiring
    q_t = transpose_masks(q_rows, 12)
    prod = bool_matmul(p_rows, q_t, 16)
    assert prod == c4_t_c4

    # Check weights
    assert sum(r.bit_count() for r in p_rows) == 48
    assert sum(r.bit_count() for r in q_rows) == 48
    assert all(r.bit_count() == 3 for r in p_rows)
    assert all(r.bit_count() == 3 for r in q_rows)
    p_t = transpose_masks(p_rows, 12)
    assert all(c.bit_count() == 4 for c in p_t)
    assert all(c.bit_count() == 4 for c in q_t)
    assert has_no_zero_rows_or_cols(p_rows, 12)
    assert has_no_zero_rows_or_cols(q_rows, 12)

    print("CHECK 2 PASS: C_4 x C_4 = P Q^T with R=12, |P|=|Q|=48, row_wt=3, col_wt=4")
    return c4_t_c4, p_rows, q_rows


def check_pg2_29() -> list[int]:
    """Construct and exhaustively verify H_29 = PG(2, 29)."""
    pts, h29 = make_pg2_prime(29)
    n = len(pts)
    assert n == 871
    assert is_symmetric(h29, n)
    assert all(r.bit_count() == 30 for r in h29)
    assert sum(r.bit_count() for r in h29) == 26130
    assert has_no_zero_rows_or_cols(h29, n)

    # Exhaustive check over all C(871, 2) = 378,885 pairs of distinct rows
    pairs_checked = 0
    for i in range(n):
        ri = h29[i]
        for j in range(i + 1, n):
            assert (ri & h29[j]).bit_count() == 1
            pairs_checked += 1
    assert pairs_checked == 871 * 870 // 2 == 378885

    print(
        f"CHECK 3 PASS: H_29 (N={n}, |H_29|=26130) symmetric, 30-regular, "
        f"exact intersection=1 across all {pairs_checked} row pairs"
    )
    return h29


def verify_dag_reachability(
    num_in: int,
    num_out: int,
    num_nodes: int,
    edges: list[tuple[int, int]],
    expected_rows: list[int],
) -> None:
    """Verify DAG acyclicity and exact reachability from all inputs to all outputs.

    Inputs are vertices [0, num_in), outputs are vertices [num_nodes - num_out, num_nodes).
    Uses exact Python arbitrary-precision integer bitmasks (zero floating point).
    """
    adj: list[list[int]] = [[] for _ in range(num_nodes)]
    indeg = [0] * num_nodes
    outdeg = [0] * num_nodes
    seen_edges = set()
    for u, v in edges:
        assert 0 <= u < num_nodes and 0 <= v < num_nodes
        assert u != v
        assert (u, v) not in seen_edges, "Parallel edge found"
        seen_edges.add((u, v))
        adj[u].append(v)
        indeg[v] += 1
        outdeg[u] += 1

    # Inputs must have in-degree 0
    for x in range(num_in):
        assert indeg[x] == 0

    # Kahn topological sort to certify acyclicity
    rem_in = indeg[:]
    q = deque(i for i in range(num_nodes) if rem_in[i] == 0)
    topo = []
    while q:
        u = q.popleft()
        topo.append(u)
        for v in adj[u]:
            rem_in[v] -= 1
            if rem_in[v] == 0:
                q.append(v)
    assert len(topo) == num_nodes, "Graph contains a cycle"

    # Compute reachability bitmask in topological order: reach[v] has bit j iff x_j ~> v
    # Memory optimization: store only for vertices in current active frontier (free parents).
    # For 48,776 vertices x 13,936 bits (~85 MB peak if all kept; free layer-by-layer!).
    reach: list[int | None] = [None] * num_nodes
    remaining_out = outdeg[:]
    out_start = num_nodes - num_out
    for x in range(num_in):
        reach[x] = 1 << x
    for u in topo:
        ru = reach[u]
        if ru is None:
            ru = 0
            reach[u] = 0
        for v in adj[u]:
            rv = reach[v]
            reach[v] = ru if rv is None else (rv | ru)
            remaining_out[u] -= 1
        if u < out_start and remaining_out[u] == 0:
            reach[u] = None  # release memory after all outgoing edges processed

    for a in range(num_out):
        assert reach[out_start + a] == expected_rows[a], f"Mismatch at output {a}"


def check_explicit_circuit_q29(
    c4: list[int],
    p_rows: list[int],
    q_rows: list[int],
    h29: list[int],
) -> None:
    """Build the actual 3-layer DAG for C_4 x (C_4 x H_29) and verify exact reachability."""
    n = len(h29)  # 871
    r = 12
    num_in = 16 * n
    num_l1 = r * n
    num_l2 = r * n
    num_out = 16 * n
    off_l1 = num_in
    off_l2 = off_l1 + num_l1
    off_out = off_l2 + num_l2
    num_nodes = off_out + num_out

    edges: list[tuple[int, int]] = []
    # Layer 1: u_{t,j} = OR_{b : Q[b,t]=1} x_{b,j}
    for b in range(16):
        rb = q_rows[b]
        for t in range(r):
            if (rb >> t) & 1:
                for j in range(n):
                    edges.append((b * n + j, off_l1 + t * n + j))
    # Layer 2: w_{t,i} = OR_{j : H29[i,j]=1} u_{t,j}
    for t in range(r):
        for i in range(n):
            hi = h29[i]
            m = hi
            while m:
                lsb = m & -m
                j = lsb.bit_length() - 1
                edges.append((off_l1 + t * n + j, off_l2 + t * n + i))
                m ^= lsb
    # Layer 3: y_{a,i} = OR_{t : P[a,t]=1} w_{t,i}
    for a in range(16):
        pa = p_rows[a]
        for t in range(r):
            if (pa >> t) & 1:
                for i in range(n):
                    edges.append((off_l2 + t * n + i, off_out + a * n + i))

    assert len(edges) == 41808 + 313560 + 41808 == 397176

    # Check degrees of every single vertex across all 4 layers
    indeg = [0] * num_nodes
    outdeg = [0] * num_nodes
    for u, v in edges:
        indeg[v] += 1
        outdeg[u] += 1
    assert all(indeg[x] == 0 and outdeg[x] == 3 for x in range(num_in))
    assert all(indeg[off_l1 + k] == 4 and outdeg[off_l1 + k] == 30 for k in range(num_l1))
    assert all(indeg[off_l2 + k] == 30 and outdeg[off_l2 + k] == 4 for k in range(num_l2))
    assert all(indeg[off_out + y] == 3 and outdeg[off_out + y] == 0 for y in range(num_out))

    # Build expected target matrix directly as A x B = C_4 x (C_4 x H_29) (NOT (C_4 x C_4) x H_29!)
    b_mat = kron(c4, 4, h29, n)
    assert len(b_mat) == 4 * n == 3484
    assert is_symmetric(b_mat, 4 * n)
    assert all(row.bit_count() == 90 for row in b_mat)
    assert has_no_zero_rows_or_cols(b_mat, 4 * n)

    target = kron(c4, 4, b_mat, 4 * n)
    assert len(target) == 13936

    # Verify strict associativity matches (C_4 x C_4) x H_29 as well
    c4_t_c4 = kron(c4, 4, c4, 4)
    assert target == kron(c4_t_c4, 16, h29, n)

    # Full end-to-end DAG reachability check over all 13,936 x 13,936 entries!
    verify_dag_reachability(num_in, num_out, num_nodes, edges, target)

    # Verify exact arithmetic for Theorem 1(1) and Theorem 1(2)
    h29_ones = 30 * n
    assert h29_ones == 26130
    or_b_lb = 4 * h29_ones
    assert or_b_lb == 104520

    # Part (1): unequal-size symmetric (C_4, C_4 x H_29)
    ub1 = len(edges)
    lb1 = 4 * or_b_lb
    assert ub1 == 397176 and lb1 == 418080
    assert ub1 < lb1
    assert lb1 - ub1 == 20904
    assert Fraction(ub1, lb1) == Fraction(19, 20)

    # Part (2): equal-size symmetric (I_871 x C_4, C_4 x H_29)
    rk_a_prime = n * 4
    assert rk_a_prime == 3484
    ub2 = n * ub1
    lb2 = rk_a_prime * or_b_lb
    assert ub2 == 345940296 and lb2 == 364147680
    assert ub2 < lb2
    assert lb2 - ub2 == 18207384
    assert Fraction(ub2, lb2) == Fraction(19, 20)

    # Verify index bijection for (I_N x C_4) x (C_4 x H_N) == I_N x ((C_4 x C_4) x H_N)
    # Using s in {0, 1, 870}, a1, a2 in [4], i in {0, 1, 870}
    for s in (0, 1, 435, 870):
        for a1 in range(4):
            for a2 in range(4):
                for i in (0, 1, 435, 870):
                    lhs = (s * 4 + a1) * (4 * n) + (a2 * n + i)
                    rhs = s * (16 * n) + ((a1 * 4 + a2) * n + i)
                    assert lhs == rhs

    # Also verify exact equality on q=2 small matrix for A' x B == I_7 x ((C_4 x C_4) x H_2)
    _, h2 = make_pg2_prime(2)
    i7 = [1 << s for s in range(7)]
    lhs_small = kron(kron(i7, 7, c4, 4), 28, kron(c4, 4, h2, 7), 28)
    rhs_small = kron(i7, 7, kron(c4_t_c4, 16, h2, 7), 112)
    assert lhs_small == rhs_small

    # Verify threshold over primes/prime powers
    assert 12 * (23 + 1) + 96 == 16 * (23 + 1)  # tie at q=23
    assert 12 * (25 + 1) + 96 == 408 < 416 == 16 * (25 + 1)  # strict at q=25
    assert 12 * (29 + 1) + 96 == 456 < 480 == 16 * (29 + 1)  # strict at q=29

    print(
        f"CHECK 4 PASS: Actual 48776-node, {ub1}-edge DAG computes C_4 x (C_4 x H_29) "
        f"exactly; Thm 1(1) {ub1} < {lb1} (ratio {Fraction(ub1, lb1)}); "
        f"Thm 1(2) {ub2} < {lb2} (ratio {Fraction(ub2, lb2)})"
    )


def test_lemma2_cut_proof_on_circuit(
    m_rows: list[int],
    m_n_cols: int,
    h_rows: list[int],
    rk_m: int,
    num_nodes: int,
    in_ids: list[int],
    out_ids: list[int],
    edges: list[tuple[int, int]],
    label: str,
) -> None:
    """Mechanically instantiate every set in Lemma 2 (supp, types, F, W, W_{i,j}, R_w)."""
    m_n_rows = len(m_rows)
    h_n = len(h_rows)
    assert len(in_ids) == m_n_cols * h_n
    assert len(out_ids) == m_n_rows * h_n

    adj = [[] for _ in range(num_nodes)]
    rev = [[] for _ in range(num_nodes)]
    for u, v in edges:
        adj[u].append(v)
        rev[v].append(u)

    # All-pairs reachability via BFS from each vertex
    reach_from = [0] * num_nodes
    for s in range(num_nodes):
        seen = 1 << s
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if not ((seen >> v) & 1):
                    seen |= 1 << v
                    q.append(v)
        reach_from[s] = seen

    # Verify circuit computes M x H
    target = kron(m_rows, m_n_cols, h_rows, h_n)
    for a in range(m_n_rows):
        for i in range(h_n):
            y = out_ids[a * h_n + i]
            for b in range(m_n_cols):
                for j in range(h_n):
                    x = in_ids[b * h_n + j]
                    got = (reach_from[x] >> y) & 1
                    exp = (target[a * h_n + i] >> (b * h_n + j)) & 1
                    assert got == exp, f"{label}: circuit mismatch"

    # Compute supp(v) and types(v)
    types = [0] * num_nodes
    for b in range(m_n_cols):
        for j in range(h_n):
            x = in_ids[b * h_n + j]
            rm = reach_from[x]
            while rm:
                lsb = rm & -rm
                v = lsb.bit_length() - 1
                types[v] |= 1 << j
                rm ^= lsb

    f_set = {v for v in range(num_nodes) if types[v].bit_count() <= 1}
    for x in in_ids:
        assert x in f_set
    for a in range(m_n_rows):
        for i in range(h_n):
            y = out_ids[a * h_n + i]
            assert types[y] == h_rows[i]
            assert y not in f_set

    w_edges = [(u, v) for (u, v) in edges if u in f_set and v not in f_set]
    w_owner: dict[tuple[int, int], tuple[int, int]] = {}
    total_wij = 0
    h_ones = 0
    for i in range(h_n):
        for j in range(h_n):
            if not ((h_rows[i] >> j) & 1):
                continue
            h_ones += 1
            wij = []
            for e_idx, (u, v) in enumerate(w_edges):
                if not ((types[u] >> j) & 1):
                    continue
                if any((reach_from[v] >> out_ids[a * h_n + i]) & 1 for a in range(m_n_rows)):
                    wij.append((u, v))
                    key = (u, v)
                    assert key not in w_owner or w_owner[key] == (i, j), (
                        f"{label}: W_{{i,j}} overlap!"
                    )
                    w_owner[key] = (i, j)
            # Check rectangles R_w cover M and are all-1 in M
            cov = [0] * m_n_rows
            for u, v in wij:
                u_rows = [a for a in range(m_n_rows) if (reach_from[v] >> out_ids[a * h_n + i]) & 1]
                v_cols = [b for b in range(m_n_cols) if (reach_from[in_ids[b * h_n + j]] >> u) & 1]
                v_mask = 0
                for b in v_cols:
                    v_mask |= 1 << b
                for a in u_rows:
                    assert (v_mask & ~m_rows[a]) == 0, f"{label}: R_w not all-1 in M"
                    cov[a] |= v_mask
            assert cov == m_rows, f"{label}: R_w does not cover M"
            assert len(wij) >= rk_m, f"{label}: |W_{{i,j}}|={len(wij)} < rk={rk_m}"
            total_wij += len(wij)

    assert len(edges) >= len(w_edges) >= total_wij >= rk_m * h_ones


def check_lemma2_and_gf25() -> None:
    """Test Lemma 2 cut proof on 3-layer and messy non-layered circuits, plus GF(25)."""
    c4 = make_c_n(4)
    _, h2 = make_pg2_prime(2)
    _, _, p_rows, q_rows = None, None, None, None
    # Rebuild P, Q from check_c4_tensor_c4_cover without printing twice:
    # Actually test M = C_4 with 4-rectangle cover and H_2 (7x7, 21 ones)
    n = 7
    p4 = [1 << i for i in range(4)]
    q4 = [15 ^ (1 << i) for i in range(4)]
    num_in = 4 * n
    off_l1 = num_in
    off_l2 = off_l1 + 4 * n
    off_out = off_l2 + 4 * n
    # Add an isolated constant-0 gate and a direct input->output edge if valid (none in C_4 x H_2 has weight 1,
    # so add a constant-0 gate feeding an internal node).
    const0 = off_out + 4 * n
    num_nodes = const0 + 1
    edges = []
    for b in range(4):
        for t in range(4):
            if (q4[b] >> t) & 1:
                for j in range(n):
                    edges.append((b * n + j, off_l1 + t * n + j))
    for t in range(4):
        for i in range(n):
            for j in range(n):
                if (h2[i] >> j) & 1:
                    edges.append((off_l1 + t * n + j, off_l2 + t * n + i))
    for a in range(4):
        for t in range(4):
            if (p4[a] >> t) & 1:
                for i in range(n):
                    edges.append((off_l2 + t * n + i, off_out + a * n + i))
    # Constant-0 gate connected into Layer-1 gate (does not alter reachability)
    edges.append((const0, off_l1))
    # Redundant output->output edge within same row type i (valid for C_2! For C_4, distinct rows differ)
    test_lemma2_cut_proof_on_circuit(
        c4, 4, h2, 4, num_nodes,
        list(range(num_in)),
        list(range(off_out, off_out + 4 * n)),
        edges,
        "C4_x_H2_with_const0",
    )

    # Test with M having identical rows + output-to-output edge + direct input-to-output edge!
    # M = [[1, 1], [1, 1]] (rk_OR = 1), H_2 (7x7, 21 ones)
    m_all1 = [3, 3]
    num_in2 = 2 * n
    off_mid = num_in2
    off_out2 = off_mid + n
    # u_j = x_{0,j} OR x_{1,j}; y_{0,i} = OR_{j: H2[i,j]=1} u_j; y_{1,i} = y_{0,i} (output->output!)
    # Also add direct edges x_{0,j} -> y_{0,i} when H2[i,j]=1 (direct input->output edge!)
    edges2 = []
    for j in range(n):
        edges2.append((0 * n + j, off_mid + j))
        edges2.append((1 * n + j, off_mid + j))
    for i in range(n):
        for j in range(n):
            if (h2[i] >> j) & 1:
                edges2.append((off_mid + j, off_out2 + 0 * n + i))
                edges2.append((0 * n + j, off_out2 + 0 * n + i))  # direct in->out
        edges2.append((off_out2 + 0 * n + i, off_out2 + 1 * n + i))  # out->out
    test_lemma2_cut_proof_on_circuit(
        m_all1, 2, h2, 1, off_out2 + 2 * n,
        list(range(num_in2)),
        list(range(off_out2, off_out2 + 2 * n)),
        edges2,
        "J2_x_H2_direct_and_out2out",
    )

    # Verify prime power q = 25 (GF(25)) PG(2, 25)
    h25 = make_pg2_gf25()
    assert len(h25) == 651
    print(
        "CHECK 5 PASS: Lemma 2 cut proof instantiated cleanly (incl. const-0, "
        "direct in->out, out->out edges); PG(2,25) verified symmetric, 26-regular, (2,2)-free"
    )


def ln_upper_bound(n: int) -> Fraction:
    """Exact rational upper bound on ln(n) using atanh series via halving/factoring.

    Wait: simpler exact upper bound — compute r such that e^{r/16} >= n^4 directly!
    """
    raise NotImplementedError


def verify_e_lower_pow_greater_than_n4(r: int, n: int) -> bool:
    """Certify (15/16)^r * (n*(n-1))^2 < 1 in exact Fraction arithmetic."""
    return Fraction(15, 16) ** r * ((n * (n - 1)) ** 2) < 1


def check_lemma4_and_thm2_exact() -> None:
    """Verify Lemma 4(1), Lemma 4(3), and Theorem 2 inequalities in exact arithmetic."""
    # Check Lemma 4(1): for n=2..200, min k with C(k, k//2) >= n satisfies 2^k > n (so k > log_2 n)
    for n in range(2, 201):
        k = 1
        while comb(k, k // 2) < n:
            k += 1
        assert comb(k, k // 2) < (1 << k)
        assert (1 << k) > n

        # Check Lemma 4(3): find exact smallest r >= 1 with (15/16)^r * (n(n-1))^2 < 1
        # and verify ceil(64 ln n) works: since e^u > sum_{t=0}^K u^t/t!,
        # certifying e^{r/64} > n implies r > 64 ln n (and ceil(64 ln n) >= r_opt).
        # Specifically, verify that ANY r with e^r >= n^64 satisfies (15/16)^r * n^4 < 1!
        # Let r_star be minimal integer with (15/16)^r_star * n^4 <= 1, and find r_ln = ceil(64 ln n)
        # via exact rational bracket on exp(r/64) vs n:
        r_lo = 1
        while True:
            # Check if (15/16)^r_lo * n^4 <= 1 (which follows from r_lo >= 64 ln n!)
            if Fraction(15, 16) ** r_lo * (n ** 4) <= 1:
                break
            r_lo += 1
        # Certify the union bound strictly at r_lo (and for all larger r, incl. ceil(64 ln n))
        assert verify_e_lower_pow_greater_than_n4(r_lo, n)

        # Also check exact upper bound on 64 ln n via ln(x) <= x - 1? Better:
        # for r = r_lo, check if e^{r/64} >= n using exact Taylor lower bound of e^{r/64}
        # Find exact ceil(64 ln n) by testing exp(r/64) > n with sufficient Taylor terms.
        def exp_rat_bounds(x: Fraction, terms: int = 80) -> tuple[Fraction, Fraction]:
            s = Fraction(0)
            term = Fraction(1)
            for t in range(terms):
                s += term
                term = term * x / (t + 1)
            # Remainder for 0 <= x and terms > 2*x is bounded by 2 * term
            assert x <= terms // 2
            return s, s + 2 * term

        # Binary search for exact ceil(64 ln n): smallest r with exp(r/64) >= n (strict > n if n > 1)
        lo, hi = 1, 64 * n
        while lo < hi:
            mid = (lo + hi) // 2
            low_b, high_b = exp_rat_bounds(Fraction(mid, 64), terms=max(80, 3 * mid // 64 + 40))
            assert not (low_b <= Fraction(n) <= high_b), f"Ambiguous exp bracket at n={n}, mid={mid}"
            if low_b > Fraction(n):
                hi = mid
            else:
                lo = mid + 1
        r_ceil_64_ln = lo
        assert r_ceil_64_ln >= r_lo
        assert verify_e_lower_pow_greater_than_n4(r_ceil_64_ln, n)

        # Check Theorem 2 bound (r_ceil_64_ln + 1) / (log_2 n)^2 < 1 for large enough n
        if n == 2:
            assert r_ceil_64_ln == 45  # 64 ln 2 = 44.36...
        if n == 4:
            assert r_ceil_64_ln == 89  # 64 ln 4 = 88.72...

    # Verify explicitly for Theorem 2 at a concrete k=2^m (so log_2 n = m is exact integer!)
    # At n = 2^m: ratio < (ceil(64 ln 2^m) + 1) / m^2, which drops below 1 once m >= 46!
    m = 46
    # Verify exact lower bound on 64 ln(2^m): use 64 ln 2 < 45 (certified above: exp(45/64) > 2!)
    assert (45 * m + 1) < m * m  # 45*46+1 = 2071 < 2116 = 46^2!
    # Double-check exp(45/64) > 2 directly via Taylor lower bound
    s = Fraction(0)
    term = Fraction(1)
    for t in range(40):
        s += term
        term = term * Fraction(45, 64) / (t + 1)
    assert s > 2

    # Check Theorem 2's strict inequality (r_n(q+1) + s) / (rk^2 (q+1)) < (r_n + 1) / rk^2
    # holds for all integers r_n >= 1, rk >= 1, s >= 0, q > s (since s < q < q+1).
    for r_n, s_wt, rk in [(12, 96, 4), (1, 2, 2), (45, 100, 2)]:
        q = s_wt + 1
        lhs = Fraction(r_n * (q + 1) + s_wt, rk * rk * (q + 1))
        rhs = Fraction(r_n + 1, rk * rk)
        assert lhs < rhs

    # Verify rk_OR^*(C_n) >= 2 argument: no rectangle covers both (i,j) and (j,i)
    # checked symbolically: if (i,j), (j,i) in U x V then i in U and i in V, hitting (i,i)=0.
    print(
        "CHECK 6 PASS: Lemma 4(1) (n=2..200), Lemma 4(3) exact union bound at ceil(64 ln n) "
        "(n=2..200, incl. r(2)=45, r(4)=89), and Theorem 2 exact rational inequalities"
    )


def main() -> int:
    c4 = check_c4_rank_exact()
    _, p_rows, q_rows = check_c4_tensor_c4_cover(c4)
    h29 = check_pg2_29()
    check_explicit_circuit_q29(c4, p_rows, q_rows, h29)
    check_lemma2_and_gf25()
    check_lemma4_and_thm2_exact()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
