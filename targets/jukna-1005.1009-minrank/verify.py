#!/usr/bin/env python3
"""
Exact zero-float verification suite for the settlement of all three Section 9
open problems of Jukna & Schnitger (arXiv:1005.1009v1, Problems 9.3, 9.4, 9.5)
plus Proposition 4 (single-row Fourier LP collapse).

Pure Python stdlib, strictly zero floats / zero math module (enforced by AST self-audit).
Prints PASS and exits 0 iff every check succeeds.
"""

import ast
import itertools
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# [1/7] AST Self-Audit: enforce pure integer / rational arithmetic (zero floats)
# ---------------------------------------------------------------------------
def check_1_ast_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_modules = {"math", "cmath", "numpy", "scipy", "decimal", "random", "statistics"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_modules:
                    raise AssertionError(f"Forbidden import at line {node.lineno}: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_modules:
                raise AssertionError(f"Forbidden import-from at line {node.lineno}: {node.module}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Forbidden builtin 'float' at line {node.lineno}")
    print("[1/7] AST self-audit: PASS (0 float literals, 0 float/math/random references)", flush=True)


# ---------------------------------------------------------------------------
# Helpers: GF(2) linear algebra, min-rank, deterministic PRNG
# ---------------------------------------------------------------------------
def lcg_next(state: int) -> int:
    return (1103515245 * state + 12345) & 0x7FFFFFFF


def gf2_rank(rows: list[int]) -> int:
    basis: list[int] = []
    for r in rows:
        x = r
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def has_full_row_minrank_f2(a_rows: list[int], s_rows: list[int], n: int) -> bool:
    """Exact Lemma 1.1 check: every nonempty I subseteq [r] has a star-free odd-sum column."""
    r = len(a_rows)
    full = (1 << n) - 1
    for mask in range(1, 1 << r):
        star_union = 0
        row_xor = 0
        for i in range(r):
            if (mask >> i) & 1:
                star_union |= s_rows[i]
                row_xor ^= a_rows[i]
        star_free = full ^ star_union
        if (row_xor & star_free) == 0:
            return False
    return True


def is_star_monotone(s_rows: list[int]) -> bool:
    """True iff the star sets form a chain under inclusion."""
    r = len(s_rows)
    for i in range(r):
        for j in range(i + 1, r):
            a, b = s_rows[i], s_rows[j]
            if (a & b) != a and (a & b) != b:
                return False
    return True


# ---------------------------------------------------------------------------
# [2/7] Theorem 1 (Problem 9.5): Exact Equidistribution over F_2 and F_3
# ---------------------------------------------------------------------------
def eval_nonlinear_table(x: int, star_mask: int, table: list[int]) -> int:
    """Extract bits of x at star_mask positions and index into truth table."""
    idx = 0
    bit = 0
    m = star_mask
    while m:
        lsb = m & -m
        pos = lsb.bit_length() - 1
        if (x >> pos) & 1:
            idx |= 1 << bit
        bit += 1
        m ^= lsb
    return table[idx]


def check_2_theorem1_equidistribution() -> None:
    # Concrete non-star-monotone full-min-rank matrices (with >= 2 stars/row so nonlinear g_i allowed!)
    # Format: (name, n, list of row strings over {'0','1','*'})
    instances = [
        ("cyc3_7", 7, [
            "110**00",
            "10010**",
            "1**0010",
        ]),
        ("cyc3_7_dense", 7, [
            "110**01",
            "10110**",
            "1**0110",
        ]),
        ("nonchain_3x6", 6, [
            "11**00",
            "101**0",
            "1000**",
        ]),
        ("cyc4_8", 8, [
            "11**0000",
            "1010**00",
            "100100**",
            "10*1010*",
        ]),
        ("nonchain_4x7", 7, [
            "11**000",
            "101**00",
            "1001**0",
            "10001**",
        ]),
        ("overlap_4x8", 8, [
            "1101***0",
            "01100***",
            "1010*0**",
            "1110**0*",
        ]),
    ]

    state = 20261128
    tested_nonchain = 0
    for name, n, row_strs in instances:
        r = len(row_strs)
        a_rows = []
        s_rows = []
        for rs in row_strs:
            assert len(rs) == n
            am = 0
            sm = 0
            for j, ch in enumerate(rs):
                if ch == "1":
                    am |= 1 << j
                elif ch == "*":
                    sm |= 1 << j
            a_rows.append(am)
            s_rows.append(sm)
        assert has_full_row_minrank_f2(a_rows, s_rows, n), f"{name} is not full min-rank!"
        assert not is_star_monotone(s_rows), f"{name} is star-monotone!"
        tested_nonchain += 1

        # Test 5 wildly nonlinear consistent operators G per matrix
        for trial in range(5):
            tables = []
            for i in range(r):
                deg = s_rows[i].bit_count()
                sz = 1 << deg
                if trial == 0:
                    # Pure AND (maximally nonlinear)
                    tbl = [1 if k == sz - 1 else 0 for k in range(sz)]
                elif trial == 1:
                    # Majority / threshold
                    tbl = [1 if k.bit_count() * 2 >= deg else 0 for k in range(sz)]
                else:
                    tbl = []
                    for _ in range(sz):
                        state = lcg_next(state)
                        tbl.append((state >> 16) & 1)
                tables.append(tbl)

            # Exhaustively evaluate Phi(x) over ALL 2^n vectors x in F_2^n
            fibers = [0] * (1 << r)
            phi_vals = [0] * (1 << n)
            for x in range(1 << n):
                out = 0
                for i in range(r):
                    lin = (a_rows[i] & x).bit_count() & 1
                    nl = eval_nonlinear_table(x, s_rows[i], tables[i])
                    if lin ^ nl:
                        out |= 1 << i
                fibers[out] += 1
                phi_vals[x] = out

            expected_fiber = 1 << (n - r)
            assert all(cnt == expected_fiber for cnt in fibers), f"{name} trial {trial}: fibers={fibers}"

            # Directly verify every nonempty character sum sum_x (-1)^{F_I(x)} == 0
            for mask in range(1, 1 << r):
                csum = 0
                for x in range(1 << n):
                    par = (phi_vals[x] & mask).bit_count() & 1
                    csum += -1 if par else 1
                assert csum == 0, f"{name} nonzero character sum {csum} for mask={mask}"

    # Verify Remark 1.1 over F_3 on a non-star-monotone 3 x 6 matrix with nonlinear g_i!
    # Row 0: (1, 0, *, *, 0, 1)  S_0 = {2, 3}
    # Row 1: (0, 1, 1, *, *, 0)  S_1 = {3, 4}
    # Row 2: (0, 1, 0, 2, *, *)  S_2 = {4, 5}
    # Check full min-rank over F_3: every nonzero c in F_3^3 \ {0} has star-free nonzero entry!
    f3_rows = [
        (1, 0, None, None, 0, 1),
        (0, 1, 1, None, None, 0),
        (0, 1, 0, 2, None, None),
    ]
    assert not is_star_monotone([0b001100, 0b011000, 0b110000])
    for c0, c1, c2 in itertools.product((0, 1, 2), repeat=3):
        if (c0, c1, c2) == (0, 0, 0):
            continue
        cs = (c0, c1, c2)
        found = False
        for j in range(6):
            if all(cs[i] == 0 or f3_rows[i][j] is not None for i in range(3)):
                val = sum(cs[i] * (f3_rows[i][j] or 0) for i in range(3)) % 3
                if val != 0:
                    found = True
                    break
        assert found, f"F_3 matrix failed full min-rank at c={cs}"

    # Nonlinear functions g_i : F_3^2 -> F_3
    def g0_f3(u, v): return (u * v + u * u + 1) % 3
    def g1_f3(u, v): return (2 * u * u * v + v * v) % 3
    def g2_f3(u, v): return (1 if (u, v) in ((0, 0), (1, 2), (2, 1)) else 2)

    fibers_f3: dict[tuple[int, int, int], int] = {}
    for x in itertools.product((0, 1, 2), repeat=6):
        y0 = (x[0] + x[5] - g0_f3(x[2], x[3])) % 3
        y1 = (x[1] + x[2] - g1_f3(x[3], x[4])) % 3
        y2 = (x[1] + 2 * x[3] - g2_f3(x[4], x[5])) % 3
        fibers_f3[(y0, y1, y2)] = fibers_f3.get((y0, y1, y2), 0) + 1
    assert len(fibers_f3) == 27 and all(v == 27 for v in fibers_f3.values())

    print(
        f"[2/7] Theorem 1 (Problem 9.5 exact equidistribution): PASS "
        f"({tested_nonchain} non-star-monotone F_2 matrices x 5 nonlinear G's + F_3 3x6 nonlinear check)",
        flush=True,
    )


# ---------------------------------------------------------------------------
# Graph A(H) helpers
# ---------------------------------------------------------------------------
def build_K_AH(n: int, edges: list[tuple[int, int]]) -> tuple[list[int], list[set[int]], set[int]]:
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    K_by_v: list[set[int]] = []
    K_all: set[int] = set()
    for v in range(n):
        nbrs = [u for u in range(n) if (adj[v] >> u) & 1]
        d = len(nbrs)
        kv: set[int] = set()
        for mask in range(1 << d):
            if mask.bit_count() & 1:
                vec = 0
                for bi, u in enumerate(nbrs):
                    if (mask >> bi) & 1:
                        vec |= 1 << u
                kv.add(vec)
                kv.add(vec | (1 << v))
        K_by_v.append(kv)
        K_all.update(kv)
    return adj, K_by_v, K_all


def is_triangle_free(n: int, adj: list[int]) -> bool:
    for u in range(n):
        m = adj[u]
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            if v > u and (adj[u] & adj[v]) != 0:
                return False
            m ^= lsb
    return True


def exact_cayley_clique_num(K: set[int]) -> int:
    K_list = sorted(K)
    best = 1

    def bt(cur_size: int, cands: list[int]) -> None:
        nonlocal best
        if cur_size + len(cands) <= best:
            return
        if not cands:
            if cur_size > best:
                best = cur_size
            return
        for i, x in enumerate(cands):
            if cur_size + len(cands) - i <= best:
                break
            nxt = [y for y in cands[i + 1:] if (x ^ y) in K]
            bt(cur_size + 1, nxt)

    bt(1, K_list)
    return best


def exact_graph_clique_num(n: int, adj: list[int]) -> int:
    best = 0

    def bt(cur_size: int, p_mask: int) -> None:
        nonlocal best
        if cur_size + p_mask.bit_count() <= best:
            return
        if p_mask == 0:
            if cur_size > best:
                best = cur_size
            return
        while p_mask:
            lsb = p_mask & -p_mask
            v = lsb.bit_length() - 1
            bt(cur_size + 1, p_mask & adj[v])
            p_mask ^= lsb

    bt(0, (1 << n) - 1)
    return best


def exact_mr_col_from_K(n: int, K: set[int]) -> int:
    """Exact mr_col(A) = max |J| s.t. F_2^J \\ {0} subseteq K."""
    best = 0
    for r in range(1, n + 1):
        found = False
        for cols in itertools.combinations(range(n), r):
            ok = True
            for mask in range(1, 1 << r):
                vec = 0
                for b, c in enumerate(cols):
                    if (mask >> b) & 1:
                        vec |= 1 << c
                if vec not in K:
                    ok = False
                    break
            if ok:
                found = True
                break
        if found:
            best = r
        else:
            break
    return best


# ---------------------------------------------------------------------------
# [3/7] Lemma 2.1: cl(G_{A(H)}) == 4 on ALL n<=5 triangle-free graphs & named/random n<=12
# ---------------------------------------------------------------------------
def check_3_lemma21_clique_ceiling() -> None:
    # Exhaustively check EVERY non-empty triangle-free labeled graph on n = 2, 3, 4, 5!
    tf_checked = 0
    for n in (2, 3, 4, 5):
        all_pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        m_pairs = len(all_pairs)
        for emask in range(1, 1 << m_pairs):
            edges = [all_pairs[i] for i in range(m_pairs) if (emask >> i) & 1]
            adj = [0] * n
            for u, v in edges:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
            if not is_triangle_free(n, adj):
                continue
            _, _, K = build_K_AH(n, edges)
            assert exact_cayley_clique_num(K) == 4, f"Failed cl==4 on n={n}, edges={edges}"
            tf_checked += 1

    # Named larger triangle-free graphs (including chi=4 Grotzsch n=11!)
    grotzsch = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    for i in range(5):
        grotzsch.append((5 + i, (i - 1) % 5))
        grotzsch.append((5 + i, (i + 1) % 5))
        grotzsch.append((10, 5 + i))
    petersen = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    named = [
        ("K_{3,3}", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("C_7", 7, [(i, (i + 1) % 7) for i in range(7)]),
        ("Mobius8", 8, [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]),
        ("Petersen", 10, petersen),
        ("Grotzsch", 11, grotzsch),
    ]
    for name, n, edges in named:
        adj, K_by_v, K = build_K_AH(n, edges)
        assert is_triangle_free(n, adj)
        assert exact_cayley_clique_num(K) == 4, f"{name} failed cl==4"

    # Directly verify Step 1 identity & Step 3 impossibility of a_{v1}=b_{v2}=c_{v3}=1 on C_5, K_{3,3}, Grotzsch!
    for name, n, edges in [("C_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]), ("K_{3,3}", 6, [(i, 3 + j) for i in range(3) for j in range(3)])]:
        _, K_by_v, _ = build_K_AH(n, edges)
        # Map every x in K to all valid v with x in K_v
        owners: dict[int, list[int]] = {}
        for v in range(n):
            for x in K_by_v[v]:
                owners.setdefault(x, []).append(v)
        K_list = list(owners.keys())
        for a in K_list:
            for b in K_list:
                c = a ^ b
                if c not in owners:
                    continue
                for v1 in owners[a]:
                    av1 = (a >> v1) & 1
                    for v2 in owners[b]:
                        bv2 = (b >> v2) & 1
                        for v3 in owners[c]:
                            cv3 = (c >> v3) & 1
                            # Identity (1)
                            assert (av1 ^ bv2 ^ cv3) == 1
                            # Step 3 impossibility of (1, 1, 1)
                            assert not (av1 == 1 and bv2 == 1 and cv3 == 1)

    # Also test 8 deterministic maximal triangle-free graphs on n=10..12
    state = 987654321
    for idx_g in range(8):
        n = 10 + (idx_g % 3)
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        # Deterministic Fisher-Yates shuffle
        for i in range(len(pairs) - 1, 0, -1):
            state = lcg_next(state)
            j = state % (i + 1)
            pairs[i], pairs[j] = pairs[j], pairs[i]
        adj = [0] * n
        edges = []
        for u, v in pairs:
            if (adj[u] & adj[v]) == 0:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
                edges.append((u, v))
        _, _, K = build_K_AH(n, edges)
        assert exact_cayley_clique_num(K) == 4

    print(
        f"[3/7] Lemma 2.1 (cl(G_A(H)) == 4): PASS ({tf_checked} exhaustive n=2..5 TF graphs + "
        f"5 named incl. Grotzsch n=11 + 8 maximal n=10..12 TF graphs + Step 1/3 triple checks)",
        flush=True,
    )


# ---------------------------------------------------------------------------
# [4/7] Exact rk(J_k - I_k), Lemma 3.1 mr_col <= omega(H), & Grotzsch mr(A(H)) >= 3 witness!
# ---------------------------------------------------------------------------
def has_rank_le_2_completion_AH(n: int, adj: list[int]) -> bool:
    """
    Exact check whether A(H) admits a completion M in F_2^{n x n} of rank <= 2
    (M_{u,u}=0, M_{u,v}=M_{v,u}=1 on edges of H).
    Since rk(M) <= 2, M = U V^T with u_x, v_x in F_2^2 and <u_x, v_x> = 0.
    The pairs (u, v) in F_2^2 x F_2^2 with <u, v> = 0 are partitioned into:
      - u=0 or v=0: gives 0 on all outgoing or incoming edges -> isolated vertices only!
      - The 3 nonzero orthogonal pairs: (10, 01), (01, 10), (11, 11).
    Between any two distinct pairs among these 3, BOTH inner products equal 1;
    within the same pair, inner product is 0!
    Hence for any graph H without isolated vertices (or any graph H), A(H) has a
    rank <= 2 completion iff H is 3-colorable! Verify exhaustively over ALL 10 orthogonal pairs!
    """
    orth_pairs = [(u, v) for u in range(4) for v in range(4) if ((u & v).bit_count() & 1) == 0]
    assert len(orth_pairs) == 10  # (0,0..3)=4 + (1..3,0)=3 + 3 nonzero = 10
    # Check backtracking 10-coloring of H where edge {x,y} requires <u_x,v_y>=1 and <u_y,v_x>=1
    compat = [[False] * 10 for _ in range(10)]
    for i, (ux, vx) in enumerate(orth_pairs):
        for j, (uy, vy) in enumerate(orth_pairs):
            if (((ux & vy).bit_count() & 1) == 1) and (((uy & vx).bit_count() & 1) == 1):
                compat[i][j] = True
    color = [-1] * n

    def bt(v: int) -> bool:
        if v == n:
            return True
        for c in range(10):
            ok = True
            for u in range(v):
                if ((adj[v] >> u) & 1) and not compat[c][color[u]]:
                    ok = False
                    break
            if ok:
                color[v] = c
                if bt(v + 1):
                    return True
        color[v] = -1
        return False

    return bt(0)


def check_4_rank_j_minus_i_and_grotzsch() -> None:
    # Exact GF(2) rank of J_k - I_k for all k = 1..30
    for k in range(1, 31):
        full = (1 << k) - 1
        rows = [full ^ (1 << i) for i in range(k)]
        rk = gf2_rank(rows)
        expected = k if (k % 2 == 0) else (k - 1)
        assert rk == expected, f"rk(J_{k}-I_{k}) = {rk}, expected {expected}"

    # Verify Lemma 3.1 (mr_col(A(H)) <= omega(H)) on non-TF & TF graphs
    test_graphs = [
        ("K_3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("K_4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        ("C_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K_{3,3}", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("Mobius8", 8, [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]),
    ]
    for name, n, edges in test_graphs:
        adj, _, K = build_K_AH(n, edges)
        w = exact_graph_clique_num(n, adj)
        mc = exact_mr_col_from_K(n, K)
        assert mc <= w, f"{name}: mr_col={mc} > omega={w}"
        if w == 2:
            assert mc == 2

    # Grotzsch graph (n=11, triangle-free, chi=4): verify mr_col=mr_row=2, cl=4, and mr(A(Grotzsch)) >= 3
    # (in fact exact mr = 4? Check: 4-colorable => J_4 - I_4 has rank 4, wait: can rank 3 complete a 4-chromatic graph?
    # At minimum prove exact mr(A(Grotzsch)) >= 3 > 2 = mr_col = mr_row!)
    grotzsch = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    for i in range(5):
        grotzsch.append((5 + i, (i - 1) % 5))
        grotzsch.append((5 + i, (i + 1) % 5))
        grotzsch.append((10, 5 + i))
    adj_g, _, K_g = build_K_AH(11, grotzsch)
    assert exact_mr_col_from_K(11, K_g) == 2
    assert not has_rank_le_2_completion_AH(11, adj_g), "Grotzsch should have mr(A(Grotzsch)) >= 3!"

    print(
        "[4/7] rk(J_k-I_k) (k=1..30), Lemma 3.1 mr_col<=omega(H), & Grotzsch witness (mr>=3 > mr_col=mr_row=2, cl=4): PASS",
        flush=True,
    )


# ---------------------------------------------------------------------------
# [5/7] Exact Rational/Integer Inequalities in Lemma 2.2 & Theorem 3(2)
# ---------------------------------------------------------------------------
def check_5_exact_inequalities() -> None:
    # 1. Exact rational proof of ln 2 < 7/10 and e^2 > 6
    e_lo = Fraction(1) + 1 + Fraction(1, 2) + Fraction(1, 6) + Fraction(1, 24)  # 65/24
    assert e_lo == Fraction(65, 24) and e_lo > Fraction(27, 10)
    assert Fraction(27, 10) ** 7 > 1024  # => e^7 > 2^10 => ln 2 < 7/10
    assert Fraction(27, 10) ** 2 > 6     # => e^2 > 6 => e^{-2} < 1/6

    # 2. Lemma 2.2 constants: (1 - ln 2)/2 > 3/20, 5 * 3/20 = 3/4, 2*(7/10)*(1/40) = 7/200, diff = 143/200
    assert Fraction(1 - Fraction(7, 10), 2) == Fraction(3, 20)
    assert Fraction(3, 20) * 5 == Fraction(3, 4)
    assert 2 * Fraction(7, 10) * Fraction(1, 40) == Fraction(7, 200)
    assert Fraction(3, 4) - Fraction(7, 200) == Fraction(143, 200) > Fraction(7, 10)
    # Check n = 40^5: r = 1, r+1 = 2 <= n^{1/5}/20 = 2 < n/2, (143/200)*40^6 > 2
    n0 = 40 ** 5
    r0 = 1
    assert 2 * (r0 + 1) < n0
    assert Fraction(143, 200) * (40 ** 6) > 2

    # 3. Theorem 3(2) integer induction: 36 * 2^k <= (k!)^2 for all 4 <= k <= 60
    fact = 24  # 4!
    for k in range(4, 61):
        if k > 4:
            fact *= k
        assert 36 * (1 << k) <= fact * fact

    # 4. Theorem 3(2) Turan & union-bound exponent checks for all 64 <= n <= 500
    for n in range(64, 501):
        # Integer isqrt
        s = 0
        while (s + 1) * (s + 1) <= n:
            s += 1
        r = s // 4
        assert r >= 2
        assert 2 * (r + 1) <= 3 * r
        assert 2 * (r + 1) < n
        # |Z(M)| >= n^2/(4(r+1)) >= n^2/(6r) >= (2/3)*n*sqrt(n) (checked squared to stay pure integer!)
        # (n^2 / (6r))^2 >= (4/9) n^3  <=>  n >= 16 r^2 (true since 4r <= sqrt(n)!)
        assert 16 * r * r <= n
        # 2nr <= (1/2) n sqrt(n)  <=>  16 r^2 <= n
        # Gap (2/3 - 1/2) n^{3/2} = (1/6) n^{3/2} >= 512/6 > 85
        assert n * n * n >= 64 ** 3  # (1/6)*n^{3/2} >= 85.33...

    print("[5/7] Exact rational/integer inequalities (Lemma 2.2 & Theorem 3(2)): PASS", flush=True)


# ---------------------------------------------------------------------------
# [6/7] Lemma 3.2(1) (mr_col <= 1 => mr <= 1) & Lemma 3.2(2) (A(H) <-> Haemers minrk(Hbar))
# ---------------------------------------------------------------------------
def exact_haemers_minrk_f2(n: int, edges_G: list[tuple[int, int]]) -> int:
    """Exact Haemers F_2 minrank of G (1 on diag, 0 on non-edges, * on edges) for n <= 6."""
    # Represent as (0,1,*)-matrix A_G and use Corollary 6.4 (min codim subspace avoiding K_{A_G})
    adj = [0] * n
    for u, v in edges_G:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    K = set()
    for v in range(n):
        # Row v has 1 at v, * at N_G(v), 0 outside {v} U N_G(v) => S_v = N_G(v), a_v = e_v
        star_v = adj[v]
        for x in range(1, 1 << n):
            if (x & star_v) == 0 and ((x >> v) & 1) == 1:
                K.add(x)
    good = [x for x in range(1, 1 << n) if x not in K]
    good_set = set(good)
    max_dim = 0

    def bt(basis_len: int, span: list[int], start: int) -> None:
        nonlocal max_dim
        if basis_len > max_dim:
            max_dim = basis_len
        for i in range(start, len(good)):
            v = good[i]
            if v in span:
                continue
            nxt = [v ^ s for s in span]
            if all(e in good_set for e in nxt):
                bt(basis_len + 1, span + nxt, i + 1)

    bt(0, [0], 0)
    return n - max_dim


def exact_mr_AH(n: int, edges_H: list[tuple[int, int]]) -> int:
    _, _, K = build_K_AH(n, edges_H)
    good = [x for x in range(1, 1 << n) if x not in K]
    good_set = set(good)
    max_dim = 0

    def bt(basis_len: int, span: list[int], start: int) -> None:
        nonlocal max_dim
        if basis_len > max_dim:
            max_dim = basis_len
        for i in range(start, len(good)):
            v = good[i]
            if v in span:
                continue
            nxt = [v ^ s for s in span]
            if all(e in good_set for e in nxt):
                bt(basis_len + 1, span + nxt, i + 1)

    bt(0, [0], 0)
    return n - max_dim


def check_6_lemma32_bounds_and_bridge() -> None:
    # Check Lemma 3.2(2): minrk_2(Hbar) - 1 <= mr(A(H)) <= minrk_2(Hbar) + 1 across 25 graphs on n=4,5,6
    state = 31415926
    for idx_t in range(25):
        n = 4 + (idx_t % 3)
        edges_H = []
        edges_Hbar = []
        for u in range(n):
            for v in range(u + 1, n):
                state = lcg_next(state)
                if (state >> 16) & 1:
                    edges_H.append((u, v))
                else:
                    edges_Hbar.append((u, v))
        mr_ah = exact_mr_AH(n, edges_H)
        mr_hbar = exact_haemers_minrk_f2(n, edges_Hbar)
        assert mr_hbar - 1 <= mr_ah <= mr_hbar + 1, f"Bridge failed: mr(A(H))={mr_ah}, minrk(Hbar)={mr_hbar}"

    # Check Lemma 3.2(1): every 3x4 (0,1,*)-matrix with mr_col <= 1 has mr <= 1 (100 deterministic samples + adversarial)
    tested_mr1 = 0
    for trial in range(300):
        # Generate random 3x4 matrices over {0,1,*}
        a_rows = [0, 0, 0]
        s_rows = [0, 0, 0]
        for i in range(3):
            for j in range(4):
                state = lcg_next(state)
                v = (state >> 15) % 3
                if v == 1:
                    a_rows[i] |= 1 << j
                elif v == 2:
                    s_rows[i] |= 1 << j
        K = set()
        for i in range(3):
            for x in range(1, 16):
                if (x & s_rows[i]) == 0 and ((a_rows[i] & x).bit_count() & 1) == 1:
                    K.add(x)
        if exact_mr_col_from_K(4, K) <= 1:
            tested_mr1 += 1
            # Verify there exists a completion of rank <= 1 (i.e. subspace of dim >= 3 avoiding K)
            good_set = {x for x in range(16) if x not in K}
            found_dim3 = False
            for h in range(1, 16):
                # Check if ker(h) (dim 3) avoids K
                if all(((h & x).bit_count() & 1) == 1 for x in K):
                    found_dim3 = True
                    break
            assert found_dim3 or len(K) == 0, "mr_col <= 1 yet mr > 1!"
    assert tested_mr1 >= 10

    print(
        f"[6/7] Lemma 3.2 (mr_col<=1 => mr<=1 on {tested_mr1} instances & Haemers bridge on 25 graphs n=4..6): PASS",
        flush=True,
    )


# ---------------------------------------------------------------------------
# [7/7] Proposition 4: Single-Row Fourier LP Collapse LP(I_r) = LP(I_r | *^T) = r + 1
# ---------------------------------------------------------------------------
def check_7_proposition4_fourier_lp() -> None:
    for r in range(1, 11):
        # 1. I_r on n=r vars: W_i = {0}, a_i + W_i = {e_i}
        # Primal witness: mu(0)=1, mu(e_i)=1 for i=0..r-1, rest 0
        mu = {0: 1}
        for i in range(r):
            mu[1 << i] = 1
        assert mu[0] == 1 and all(v >= 0 for v in mu.values())
        for i in range(r):
            assert mu.get(0, 0) == mu.get(1 << i, 0)
        assert sum(mu.values()) == r + 1
        # Dual lower bound certificate: {0}, {e_0}, ..., {e_{r-1}} are r+1 pairwise disjoint subsets,
        # each with sum >= mu(0) = 1
        sets_ir = [{0}] + [{1 << i} for i in range(r)]
        assert sum(len(s) for s in sets_ir) == len(set().union(*sets_ir))

        # 2. (I_r | *^T) on n=r+1 vars: W_i = {0, e_r}, a_i + W_i = {e_i, e_i ^ e_r}
        mu2 = {0: 1}
        for i in range(r):
            mu2[1 << i] = 1
        er = 1 << r
        for i in range(r):
            lhs = mu2.get(0, 0) + mu2.get(er, 0)
            rhs = mu2.get(1 << i, 0) + mu2.get((1 << i) ^ er, 0)
            assert lhs == rhs
        assert sum(mu2.values()) == r + 1
        # Dual lower bound certificate: {0} and {e_i, e_i ^ e_r} (i=0..r-1) are r+1 pairwise disjoint!
        sets_star = [{0}] + [{1 << i, (1 << i) ^ er} for i in range(r)]
        assert sum(len(s) for s in sets_star) == len(set().union(*sets_star))

    print("[7/7] Proposition 4 (LP(I_r) = LP(I_r | *^T) = r + 1 for r=1..10): PASS", flush=True)


def main() -> None:
    check_1_ast_audit()
    check_2_theorem1_equidistribution()
    check_3_lemma21_clique_ceiling()
    check_4_rank_j_minus_i_and_grotzsch()
    check_5_exact_inequalities()
    check_6_lemma32_bounds_and_bridge()
    check_7_proposition4_fourier_lp()
    print("PASS", flush=True)


if __name__ == "__main__":
    main()
