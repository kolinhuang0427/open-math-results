#!/usr/bin/env python3
"""
Zero-float exact verification script for:
  Settlement of Parnas-Shraibman (arXiv:1706.06900v1 / LAA 556 (2018), pp. 70-99)
  Section 6, Open Problem 1 (single-vector augmentation from source bases).

Conventions:
  - A column vector v = (v_1, v_2, ..., v_n)^T in {0,1}^n is represented as an
    exact Python int whose bit string of width n (MSB = row 1, LSB = row n)
    matches PROOF.md: e.g. for n=5, 0b01001 corresponds to (0, 1, 0, 0, 1)^T.
  - Pure exact integer arithmetic and bitmasks ONLY. No float literals, no
    float() calls, no math/numpy/scipy imports (enforced by AST self-audit!).
"""

import ast
from itertools import combinations, permutations
from pathlib import Path


# ---------------------------------------------------------------------------
# Suite 0: Zero-Float AST Self-Audit
# ---------------------------------------------------------------------------
def verify_zero_float_ast() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__)))
    bad = []
    banned_modules = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"Line {node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex"}:
                bad.append(f"Line {node.lineno}: call to {node.func.id}()")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_modules:
                    bad.append(f"Line {node.lineno}: banned import {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_modules:
                bad.append(f"Line {node.lineno}: banned from-import {node.module}")
    assert not bad, f"Zero-float AST audit failed: {bad}"


# ---------------------------------------------------------------------------
# Exact Core Primitives (Binary & Boolean Span, Exact Rank, Bases, Base Graph)
# ---------------------------------------------------------------------------
def fmt(v: int, n: int) -> str:
    return format(v, f"0{n}b")


def vec_from_str(s: str) -> int:
    return int(s, 2)


def bin_span(basis: tuple[int, ...]) -> frozenset[int]:
    """Exact set of nonzero {0,1}-vectors representable as disjoint-support sums of basis."""
    sp = {0}
    for v in basis:
        new_vecs = {s | v for s in sp if (s & v) == 0}
        sp |= new_vecs
    sp.discard(0)
    return frozenset(sp)


def bool_span(basis: tuple[int, ...]) -> frozenset[int]:
    """Exact set of nonzero {0,1}-vectors representable as bitwise ORs of basis."""
    sp = {0}
    for v in basis:
        sp |= {s | v for s in sp}
    sp.discard(0)
    return frozenset(sp)


def candidate_basis_vectors(cols: list[int]) -> list[int]:
    """Every vector in a minimum spanning set (binary or Boolean) must be a nonzero submask of some column."""
    cands: set[int] = set()
    for c in cols:
        sub = c
        while sub > 0:
            cands.add(sub)
            sub = (sub - 1) & c
    return sorted(cands)


def exact_rank_and_all_bases(n: int, cols: list[int], mode: str) -> tuple[int, list[tuple[int, ...]]]:
    """
    Exhaustively compute the exact rank R_{mode}(A) and ALL bases of minimum size d.
    Zero heuristics; exact pruning preserves every minimum basis.
    """
    cols_list = sorted(set(c for c in cols if c != 0))
    if not cols_list:
        return 0, [()]
    cands = candidate_basis_vectors(cols_list)
    cands_set = set(cands)

    for d in range(1, min(len(cols_list), n) + 1):
        bases: list[tuple[int, ...]] = []

        def backtrack(start_idx: int, chosen: list[int], sp: set[int]) -> None:
            rem = d - len(chosen)
            uncov = [c for c in cols_list if c not in sp]
            if not uncov:
                if rem == 0:
                    bases.append(tuple(chosen))
                return
            if rem == 0:
                return
            if rem == 1:
                if mode == "binary":
                    allowed: set[int] | None = None
                    for c in uncov:
                        opts = {c ^ s for s in sp if (s & c) == s}
                        allowed = opts if allowed is None else (allowed & opts)
                        if not allowed:
                            return
                    last_chosen = chosen[-1] if chosen else 0
                    for v in sorted(allowed):
                        if v > last_chosen and v in cands_set:
                            bases.append(tuple(chosen + [v]))
                elif mode == "bool":
                    allowed = None
                    for c in uncov:
                        opts = set()
                        for s in sp:
                            if (s & c) == s:
                                need = c & ~s
                                extra = s
                                sub = extra
                                while True:
                                    v = need | sub
                                    if v > 0:
                                        opts.add(v)
                                    if sub == 0:
                                        break
                                    sub = (sub - 1) & extra
                        allowed = opts if allowed is None else (allowed & opts)
                        if not allowed:
                            return
                    last_chosen = chosen[-1] if chosen else 0
                    for v in sorted(allowed):
                        if v > last_chosen and v in cands_set:
                            bases.append(tuple(chosen + [v]))
                else:
                    raise ValueError(f"Unknown mode {mode}")
                return

            for idx in range(start_idx, len(cands) - rem + 1):
                v = cands[idx]
                if v in sp:
                    continue
                if mode == "binary":
                    new_sp = sp | {s | v for s in sp if (s & v) == 0}
                else:
                    new_sp = sp | {s | v for s in sp}
                backtrack(idx + 1, chosen + [v], new_sp)

        backtrack(0, [], {0})
        if bases:
            return d, bases

    return len(cols_list), [tuple(cols_list)]


def exact_rank_only(n: int, cols: list[int], mode: str) -> int:
    """Direct exact rank computation (no shortcut via base graph of unaugmented matrix)."""
    d, _ = exact_rank_and_all_bases(n, cols, mode)
    return d


def compute_base_graph_and_sources(
    bases: list[tuple[int, ...]], mode: str
) -> tuple[list[frozenset[int]], list[tuple[int, int]], list[int]]:
    """Build exact directed base graph G_A, verify acyclicity & transitivity, and return sources."""
    span_fn = bin_span if mode == "binary" else bool_span
    spans = [span_fn(b) for b in bases]
    nb = len(bases)
    edges: list[tuple[int, int]] = []
    adj: list[set[int]] = [set() for _ in range(nb)]
    in_deg = [0] * nb
    for i in range(nb):
        sp_i = spans[i]
        for j in range(nb):
            if i != j and set(bases[j]).issubset(sp_i):
                edges.append((i, j))
                adj[i].add(j)
                in_deg[j] += 1
    # Verify antisymmetry (no 2-cycles) and transitivity
    for i, j in edges:
        assert i not in adj[j], f"2-cycle detected in G_A between {i} and {j}!"
        for k in adj[j]:
            assert k in adj[i], f"Transitivity violation: {i}->{j}->{k} without {i}->{k}!"
    sources = [i for i in range(nb) if in_deg[i] == 0]
    # Verify every base is reachable from at least one source
    for j in range(nb):
        if j not in sources:
            assert any(j in adj[s] for s in sources), f"Base {j} not spanned by any source!"
    return spans, edges, sources


def exact_det_int(mat: list[list[int]]) -> int:
    """Exact integer determinant via Bareiss algorithm (zero floats, exact integer division)."""
    n = len(mat)
    a = [list(row) for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n):
        pivot_row = None
        for r in range(k, n):
            if a[r][k] != 0:
                pivot_row = r
                break
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pivot - a[i][k] * a[k][j]
                assert num % prev_pivot == 0
                a[i][j] = num // prev_pivot
            a[i][k] = 0
        prev_pivot = pivot
    return sign * a[n - 1][n - 1]


def check_sperner(basis: tuple[int, ...]) -> None:
    for i, u in enumerate(basis):
        for j, v in enumerate(basis):
            if i != j:
                assert (u & v) != u, f"Sperner violation: {u} <= {v} in source {basis}"


# ---------------------------------------------------------------------------
# Suite 1: Theorem 2 — Minimal 5x4 Strong Binary Counterexample A_bin
# ---------------------------------------------------------------------------
def verify_suite_1_a_bin() -> None:
    n = 5
    col_strs = ["01001", "10011", "11101", "11111"]
    cols = [vec_from_str(s) for s in col_strs]

    # 1. Exact determinant of rows 1..4 submatrix M
    M = [[(cols[j] >> (n - 1 - r)) & 1 for j in range(4)] for r in range(4)]
    det_M = exact_det_int(M)
    assert det_M == -1, f"Expected det(M) = -1, got {det_M}"

    # 2. Verify hyperplane W = {v : v1 + v2 == v3 + v5} contains exactly 11 nonzero binary vectors
    W_bin = []
    for v in range(1, 1 << n):
        bits = [(v >> (n - 1 - r)) & 1 for r in range(n)]
        if bits[0] + bits[1] == bits[2] + bits[4]:
            W_bin.append(v)
    assert len(W_bin) == 11, f"Expected |W_bin|=11, got {len(W_bin)}"
    for c in cols:
        assert c in W_bin

    # 3. Exhaustive binary rank, bases, and base graph
    d, bases = exact_rank_and_all_bases(n, cols, "binary")
    assert d == 4, f"Expected R_binary(A_bin)=4, got {d}"
    assert len(bases) == 13, f"Expected 13 binary bases, got {len(bases)}"
    for b in bases:
        for v in b:
            assert v in W_bin, f"Basis vector {fmt(v, n)} outside hyperplane W!"

    spans, _, sources = compute_base_graph_and_sources(bases, "binary")
    assert len(sources) == 3, f"Expected 3 sources, got {len(sources)}"

    expected_sources = {
        tuple(sorted(vec_from_str(s) for s in ["00010", "01001", "01100", "10001"])),
        tuple(sorted(vec_from_str(s) for s in ["00010", "01001", "10001", "10100"])),
        tuple(sorted(vec_from_str(s) for s in ["01001", "01100", "10011", "10100"])),
    }
    actual_sources = {bases[s] for s in sources}
    assert actual_sources == expected_sources, f"Sources mismatch: {actual_sources}"
    for s in sources:
        check_sperner(bases[s])

    # 4. Verify span sizes (9, 9, 6) and union == W_bin
    span_sizes = sorted(len(spans[s]) for s in sources)
    assert span_sizes == [6, 9, 9], f"Unexpected source span sizes: {span_sizes}"
    union_spans = set().union(*(spans[s] for s in sources))
    assert union_spans == set(W_bin)

    # 5. DIRECT verification (without base-graph shortcut!):
    #    For EVERY u in V and EVERY v in V (V = S0 u S1 u S2), R_binary(A_bin | u, v) == 4!
    V = sorted(set().union(*(bases[s] for s in sources)))
    assert len(V) == 6
    for i, u in enumerate(V):
        assert exact_rank_only(n, cols + [u], "binary") == 4
        for v in V[i:]:
            r_uv = exact_rank_only(n, cols + [u, v], "binary")
            assert r_uv == 4, f"Pair ({fmt(u,n)}, {fmt(v,n)}) increased rank to {r_uv}!"

    # 6. Verify 3-vector augmentation witness T = {00010, 01100, 10100} lies in S_i u S_j for all i != j
    #    and increases R_binary to 5!
    T = [vec_from_str(s) for s in ["00010", "01100", "10100"]]
    src_list = [set(bases[s]) for s in sources]
    for i in range(3):
        for j in range(i + 1, 3):
            assert set(T).issubset(src_list[i] | src_list[j])
    assert exact_rank_only(n, cols + T, "binary") == 5

    # 7. Verify non-basis nuance (Section 6): exact 3 pairs in W_bin x W_bin increase R_binary to 5
    nonbasis_conflict = []
    for i, x in enumerate(W_bin):
        for y in W_bin[i + 1:]:
            if not any(x in spans[s] and y in spans[s] for s in sources):
                nonbasis_conflict.append((fmt(x, n), fmt(y, n)))
                assert exact_rank_only(n, cols + [x, y], "binary") == 5
    assert nonbasis_conflict == [("01100", "10110"), ("01110", "10100"), ("01110", "10110")]
    print("[PASS] Suite 1: A_bin (5x4, R_binary=4, 13 bases, 3 sources, ALL 6x6 source pairs keep rank 4, 3-vec -> rank 5)")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 3 — Unique Minimal 4x3 Boolean Counterexample A_bool
# ---------------------------------------------------------------------------
def verify_suite_2_a_bool() -> None:
    n = 4
    cols = [vec_from_str(s) for s in ["0011", "0111", "1111"]]
    d, bases = exact_rank_and_all_bases(n, cols, "bool")
    assert d == 3, f"Expected R_bool(A_bool)=3, got {d}"
    assert len(bases) == 32, f"Expected 32 Boolean bases, got {len(bases)}"

    spans, _, sources = compute_base_graph_and_sources(bases, "bool")
    assert len(sources) == 13, f"Expected 13 Boolean sources, got {len(sources)}"
    for s in sources:
        check_sperner(bases[s])

    U1 = tuple(sorted(vec_from_str(s) for s in ["0011", "0101", "1000"]))
    U2 = tuple(sorted(vec_from_str(s) for s in ["0011", "0101", "1100"]))
    S0 = tuple(sorted(vec_from_str(s) for s in ["0011", "0100", "1000"]))
    src_set = {bases[s] for s in sources}
    assert U1 in src_set and U2 in src_set and S0 in src_set

    # Direct verification: every (u, v) in U1 x U2 keeps R_bool(A_bool | u, v) == 3
    for u in U1:
        for v in U2:
            assert exact_rank_only(n, cols + [u, v], "bool") == 3
    # Verify S0 directly covers (1000, 1100)
    assert vec_from_str("1000") in bool_span(S0) and vec_from_str("1100") in bool_span(S0)

    # Verify full augmentation with U1 u U2 (and 3-vector subset {0101, 1000, 1100}) increases rank to 4
    T = [vec_from_str(s) for s in ["0101", "1000", "1100"]]
    assert exact_rank_only(n, cols + T, "bool") == 4
    assert exact_rank_only(n, cols + sorted(set(U1) | set(U2)), "bool") == 4

    # Count all failing source pairs out of C(13, 2) = 78
    failing_pairs = 0
    for i in range(len(sources)):
        for j in range(i + 1, len(sources)):
            si, sj = sources[i], sources[j]
            if all(any(u in spans[s] and v in spans[s] for s in sources) for u in bases[si] for v in bases[sj]):
                failing_pairs += 1
    assert failing_pairs == 8, f"Expected 8/78 failing source pairs, got {failing_pairs}"
    print("[PASS] Suite 2: A_bool (4x3, R_bool=3, 32 bases, 13 sources, 8/78 failing source pairs, U1 x U2 all rank 3)")


# ---------------------------------------------------------------------------
# Suite 3: Proposition 3b — Simultaneous Dual-Rank 5x4 Witness A_both
# ---------------------------------------------------------------------------
def verify_suite_3_a_both() -> None:
    n = 5
    cols = [vec_from_str(s) for s in ["01001", "10001", "11101", "11111"]]

    # Binary rank
    db, bb = exact_rank_and_all_bases(n, cols, "binary")
    assert db == 4 and len(bb) == 14
    spb, _, sb = compute_base_graph_and_sources(bb, "binary")
    assert len(sb) == 4
    S0_bin = tuple(sorted(vec_from_str(s) for s in ["00010", "01001", "01100", "10001"]))
    S2_bin = tuple(sorted(vec_from_str(s) for s in ["01001", "01100", "10001", "10110"]))
    S1_bin = tuple(sorted(vec_from_str(s) for s in ["00010", "01001", "10001", "10100"]))
    sb_set = {bb[i] for i in sb}
    assert S0_bin in sb_set and S1_bin in sb_set and S2_bin in sb_set
    for u in S0_bin:
        for v in S2_bin:
            assert exact_rank_only(n, cols + [u, v], "binary") == 4
    bin_fail = sum(
        1
        for i in range(len(sb))
        for j in range(i + 1, len(sb))
        if all(any(u in spb[s] and v in spb[s] for s in sb) for u in bb[sb[i]] for v in bb[sb[j]])
    )
    assert bin_fail == 2

    # Boolean rank
    dl, bl = exact_rank_and_all_bases(n, cols, "bool")
    assert dl == 4 and len(bl) == 128
    spl, _, sl = compute_base_graph_and_sources(bl, "bool")
    assert len(sl) == 39
    B1_bool = tuple(sorted(vec_from_str(s) for s in ["00010", "00101", "01001", "10001"]))
    B13_bool = tuple(sorted(vec_from_str(s) for s in ["00101", "00110", "01001", "10001"]))
    B0_bool = tuple(sorted(vec_from_str(s) for s in ["00010", "00100", "01001", "10001"]))
    sl_set = {bl[i] for i in sl}
    assert B0_bool in sl_set and B1_bool in sl_set and B13_bool in sl_set
    for u in B1_bool:
        for v in B13_bool:
            assert exact_rank_only(n, cols + [u, v], "bool") == 4
    bool_fail = sum(
        1
        for i in range(len(sl))
        for j in range(i + 1, len(sl))
        if all(any(u in spl[s] and v in spl[s] for s in sl) for u in bl[sl[i]] for v in bl[sl[j]])
    )
    assert bool_fail == 38
    print("[PASS] Suite 3: A_both (5x4, R_binary=R_bool=4, Binary 2/6 & Boolean 38/741 failing source pairs)")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 2.1 & Theorem 2b — Block-Diagonal Lifting & I_2 (x) A_bin
# ---------------------------------------------------------------------------
def verify_suite_4_block_diagonal() -> None:
    # 1. A_bin (+) I_1: 6x5 matrix, R_binary=5, 3 sources, ALL source pairs keep rank 5
    A_bin = [vec_from_str(s) for s in ["01001", "10011", "11101", "11111"]]
    A_bin_plus_1 = [(c << 1) for c in A_bin] + [1]
    d1, b1 = exact_rank_and_all_bases(6, A_bin_plus_1, "binary")
    assert d1 == 5 and len(b1) == 13
    sp1, _, s1 = compute_base_graph_and_sources(b1, "binary")
    assert len(s1) == 3
    V1 = sorted(set().union(*(b1[i] for i in s1)))
    assert len(V1) == 7
    for i, u in enumerate(V1):
        for v in V1[i:]:
            assert any(u in sp1[s] and v in sp1[s] for s in s1)

    # 2. A_bool (+) I_1: 5x4 matrix, R_bool=4, 32 bases, 13 sources, 8/78 failing pairs
    A_bool = [vec_from_str(s) for s in ["0011", "0111", "1111"]]
    A_bool_plus_1 = [(c << 1) for c in A_bool] + [1]
    d2, b2 = exact_rank_and_all_bases(5, A_bool_plus_1, "bool")
    assert d2 == 4 and len(b2) == 32
    sp2, _, s2 = compute_base_graph_and_sources(b2, "bool")
    assert len(s2) == 13
    fail2 = sum(
        1
        for i in range(len(s2))
        for j in range(i + 1, len(s2))
        if all(any(u in sp2[s] and v in sp2[s] for s in s2) for u in b2[s2[i]] for v in b2[s2[j]])
    )
    assert fail2 == 8

    # 3. I_2 (x) A_bin: 10x8 matrix, verify directly via Lemma 2.1 block decomposition:
    #    Every candidate submask of a column in diag(A_bin, A_bin) lies inside a single 5-bit block!
    M2_cols = [(c << 5) for c in A_bin] + list(A_bin)
    cands_M2 = candidate_basis_vectors(M2_cols)
    for v in cands_M2:
        hi = v >> 5
        lo = v & 0b11111
        assert (hi == 0) != (lo == 0), f"Candidate {fmt(v,10)} crosses blocks!"
    # Construct all 3^2 = 9 product sources of I_2 (x) A_bin and verify every pair in V_M2 x V_M2!
    S_single = [
        tuple(sorted(vec_from_str(s) for s in ["00010", "01001", "01100", "10001"])),
        tuple(sorted(vec_from_str(s) for s in ["00010", "01001", "10001", "10100"])),
        tuple(sorted(vec_from_str(s) for s in ["01001", "01100", "10011", "10100"])),
    ]
    sources_M2 = [tuple(sorted([(u << 5) for u in Sa] + list(Sb))) for Sa in S_single for Sb in S_single]
    spans_M2 = [bin_span(S) for S in sources_M2]
    assert len(sources_M2) == 9
    for S, sp in zip(sources_M2, spans_M2):
        assert len(S) == 8
        assert all(c in sp for c in M2_cols)
    # Pairwise non-spanning among the 9 sources
    for i in range(9):
        for j in range(9):
            if i != j:
                assert not set(sources_M2[j]).issubset(spans_M2[i])
    V_M2 = sorted(set().union(*sources_M2))
    assert len(V_M2) == 12
    for i, u in enumerate(V_M2):
        for v in V_M2[i:]:
            assert any(u in sp and v in sp for sp in spans_M2)
    print("[PASS] Suite 4: Block-diagonal lifting (A_bin(+)I_1, A_bool(+)I_1, and I_2(x)A_bin with 9 sources)")


# ---------------------------------------------------------------------------
# Suite 5: Propositions 2a & 3a — Exhaustive Minimality over ALL n=3, n=4
# ---------------------------------------------------------------------------
def verify_suite_5_minimality() -> None:
    # 1. Exhaustive n=3: all 2^7 - 1 = 127 nonempty column subsets
    bin3_multi = 0
    bool3_multi = 0
    bool3_weak = 0
    for mask in range(1, 1 << 7):
        cols = [v + 1 for v in range(7) if (mask >> v) & 1]
        _, bb = exact_rank_and_all_bases(3, cols, "binary")
        _, _, sb = compute_base_graph_and_sources(bb, "binary")
        if len(sb) >= 2:
            bin3_multi += 1

        _, bl = exact_rank_and_all_bases(3, cols, "bool")
        spl, _, sl = compute_base_graph_and_sources(bl, "bool")
        if len(sl) >= 2:
            bool3_multi += 1
            for i in range(len(sl)):
                for j in range(i + 1, len(sl)):
                    if all(any(u in spl[s] and v in spl[s] for s in sl) for u in bl[sl[i]] for v in bl[sl[j]]):
                        bool3_weak += 1
    assert bin3_multi == 0, f"Expected 0 binary multi-source at n=3, got {bin3_multi}"
    assert bool3_multi == 3, f"Expected 3 Boolean multi-source at n=3, got {bool3_multi}"
    assert bool3_weak == 0, f"Expected 0 Boolean failing source pairs at n=3, got {bool3_weak}"

    # 2. Exhaustive n=4: all 2^15 - 1 = 32,767 nonempty subsets partitioned into S_4 canonical orbits
    perms = list(permutations(range(4)))
    ptables = [[sum(((v >> i) & 1) << p[i] for i in range(4)) for v in range(16)] for p in perms]
    orbits: list[list[int]] = []
    orbit_sizes = 0
    for mask in range(1, 1 << 15):
        cols = [v + 1 for v in range(15) if (mask >> v) & 1]
        is_canon = True
        imgs: set[int] = set()
        for pt in ptables:
            m2 = 0
            for c in cols:
                m2 |= 1 << (pt[c] - 1)
            if m2 < mask:
                is_canon = False
                break
            imgs.add(m2)
        if is_canon:
            orbits.append(cols)
            orbit_sizes += len(imgs)
    assert len(orbits) == 1991, f"Expected 1991 S_4 orbits at n=4, got {len(orbits)}"
    assert orbit_sizes == (1 << 15) - 1, f"Orbit sum mismatch: {orbit_sizes}"

    bin4_multi = []
    bin4_s3 = 0
    bool4_weak = []
    bool4_c1 = 0
    bool4_s2_checked = 0
    for cols in orbits:
        # Binary
        db, bb = exact_rank_and_all_bases(4, cols, "binary")
        spb, _, sb = compute_base_graph_and_sources(bb, "binary")
        if len(sb) >= 2:
            bin4_multi.append((cols, db, len(bb), len(sb)))
        if len(sb) >= 3:
            bin4_s3 += 1
        # Verify Theorem 1 on every 2-source binary matrix at n=4
        if len(sb) == 2:
            assert any(
                not any(u in spb[s] and v in spb[s] for s in sb)
                for u in bb[sb[0]]
                for v in bb[sb[1]]
            )

        # Boolean
        dl, bl = exact_rank_and_all_bases(4, cols, "bool")
        spl, _, sl = compute_base_graph_and_sources(bl, "bool")
        if len(sl) == 2:
            bool4_s2_checked += 1
            assert any(
                not any(u in spl[s] and v in spl[s] for s in sl)
                for u in bl[sl[0]]
                for v in bl[sl[1]]
            )
        if len(sl) >= 2:
            has_weak = any(
                all(any(u in spl[s] and v in spl[s] for s in sl) for u in bl[sl[i]] for v in bl[sl[j]])
                for i in range(len(sl))
                for j in range(i + 1, len(sl))
            )
            if has_weak:
                bool4_weak.append((cols, dl, len(bl), len(sl)))
            V_l = sorted(set().union(*(bl[s] for s in sl)))
            if all(any(u in spl[s] and v in spl[s] for s in sl) for i, u in enumerate(V_l) for v in V_l[i + 1:]):
                bool4_c1 += 1

    assert len(bin4_multi) == 1, f"Expected 1 binary multi-source orbit at n=4, got {bin4_multi}"
    assert bin4_multi[0] == ([0b0011, 0b0101, 0b1111], 3, 3, 2)
    assert bin4_s3 == 0
    assert len(bool4_weak) == 1, f"Expected 1 Boolean weak-CE orbit at n=4, got {bool4_weak}"
    assert bool4_weak[0] == ([0b0011, 0b0111, 0b1111], 3, 32, 13)
    assert bool4_c1 == 0
    assert bool4_s2_checked > 0
    print(
        f"[PASS] Suite 5: Exhaustive minimality n=3 (127/127) & n=4 (1991/1991 S_4 orbits = 32767 matrices; "
        f"Binary unique 2-src=PS Ex.1, 0 with >=3 srcs; Boolean unique weak-CE=A_bool, 0 C1-CE, {bool4_s2_checked} 2-src Thm 1 checks)"
    )


# ---------------------------------------------------------------------------
# Suite 6: Proposition 4c — Boolean Intersection-Shrink Lemma Check on Cand 0
# ---------------------------------------------------------------------------
def verify_suite_6_intersection_shrink() -> None:
    # Cand 0 (5x6, R_bool=4): exhibits an A_bin-type 3-source Boolean C1-triple (S0, S1, S2)
    # where S0 = B u {u}, S1 = B u {v} automatically forces W = B u {u & v} to spawn a 4th source!
    n = 5
    cols = [vec_from_str(s) for s in ["00111", "01101", "01111", "11010", "11011", "11111"]]
    d, bases = exact_rank_and_all_bases(n, cols, "bool")
    assert d == 4
    spans, _, sources = compute_base_graph_and_sources(bases, "bool")
    src_bases = {bases[s] for s in sources}

    B = [vec_from_str(s) for s in ["00011", "00101", "11010"]]
    u = vec_from_str("01001")
    v = vec_from_str("01100")
    S0 = tuple(sorted(B + [u]))
    S1 = tuple(sorted(B + [v]))
    S2 = tuple(sorted([vec_from_str(s) for s in ["00111", "01001", "01100", "11010"]]))
    assert S0 in src_bases and S1 in src_bases and S2 in src_bases

    # Proposition 4c: W = B u {u & v} MUST be a Boolean base of A, spanned by a source outside {S0, S1, S2}!
    w = u & v
    assert w == vec_from_str("01000") and w != 0 and w < u and w < v
    W = tuple(sorted(B + [w]))
    assert W in set(bases), "Intersection-shrink base W not in bases!"
    spanning_srcs = [bases[s] for s in sources if set(W).issubset(spans[s])]
    assert spanning_srcs, "W must lie beneath some source!"
    for sp_src in spanning_srcs:
        assert sp_src not in {S0, S1, S2}, "W cannot be spanned by S0, S1, or S2!"
    assert len(sources) == 10
    print("[PASS] Suite 6: Proposition 4c Boolean Intersection-Shrink Lemma verified on Cand 0 (W = B u {u&v} forces extra source)")


# ---------------------------------------------------------------------------
# Suite 7: Proposition 2a(2) — All Binary Rank-3 Matrices Across ALL Dimensions
# ---------------------------------------------------------------------------
def det3_int(mat: list[list[int]]) -> int:
    return (
        mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
        - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
        + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
    )


def has_invertible_3x3(rows_bits: list[int], m: int) -> bool:
    n = len(rows_bits)
    for r_idx in combinations(range(n), 3):
        for c_idx in combinations(range(m), 3):
            sub = [[(rows_bits[r] >> (m - 1 - c)) & 1 for c in c_idx] for r in r_idx]
            if det3_int(sub) != 0:
                return True
    return False


def verify_suite_7_all_rank3_binary() -> None:
    r"""
    Exhaustively checks ALL deduplicated binary rank-3 matrices across all dimensions.
    By Proposition 2a(2):
      - R_binary(A) = 3 => R_R(A) = 3 => every binary base lies in col_R(A), so deleting
        zero/duplicate rows and zero/duplicate columns yields A' with G_A ~= G_{A'}.
      - In A' = U V (U in {0,1}^{n'x3}, V in {0,1}^{3xm'}), distinct nonzero rows/cols
        force R, C <= {0,1}^3 \ {0} with |R|=n' in [3,7], |C|=m' in [3,7], and
        (r & c).bit_count() <= 1 for all r in R, c in C.
    """
    compat_pairs = 0
    dedup_mats: set[tuple[int, tuple[int, ...]]] = set()

    for r_mask in range(1, 128):
        R = [x for x in range(1, 8) if (r_mask >> (x - 1)) & 1]
        if len(R) < 3:
            continue
        valid_c = [c for c in range(1, 8) if all((r & c).bit_count() <= 1 for r in R)]
        if len(valid_c) < 3:
            continue
        for c_sub in range(1, 1 << len(valid_c)):
            C = [valid_c[j] for j in range(len(valid_c)) if (c_sub >> j) & 1]
            if len(C) < 3:
                continue
            compat_pairs += 1
            n, m = len(R), len(C)
            rows_bits = [
                sum((1 if (r & c) else 0) << (m - 1 - j) for j, c in enumerate(C))
                for r in R
            ]
            if 0 in rows_bits or len(set(rows_bits)) < n:
                continue
            cols_bits = [
                sum((1 if (r & c) else 0) << (n - 1 - i) for i, r in enumerate(R))
                for c in C
            ]
            if 0 in cols_bits or len(set(cols_bits)) < m:
                continue
            if not has_invertible_3x3(rows_bits, m):
                continue
            dedup_mats.add((n, tuple(sorted(cols_bits))))

    assert compat_pairs == 461, f"Expected 461 compatible (R, C) pairs, got {compat_pairs}"
    assert len(dedup_mats) == 184, f"Expected 184 deduplicated rank-3 matrices, got {len(dedup_mats)}"

    src_hist: dict[int, int] = {}
    two_src_orbits: set[tuple[int, int, tuple[int, ...]]] = set()

    for n, cols in sorted(dedup_mats):
        cols_set = set(cols)
        # Unrestricted sound candidate pool: every base vector u must be used in
        # representing at least one column c of A', forcing u <= c coordinatewise.
        cands = [u for u in range(1, 1 << n) if any((u & ~c) == 0 for c in cols)]
        # Directly confirm R_binary(A') >= 3 (no 2-element base exists)
        for b2 in combinations(cands, 2):
            assert not cols_set.issubset(bin_span(b2)), f"Unexpected rank <= 2 for {(n, cols)}"

        bases = [b for b in combinations(cands, 3) if cols_set.issubset(bin_span(b))]
        assert bases, f"No binary rank-3 base found for {(n, cols)}"
        spans, _, sources = compute_base_graph_and_sources(bases, "binary")
        ns = len(sources)
        assert ns <= 2, f"Found binary rank-3 matrix with {ns} >= 3 sources: {(n, cols)}"
        src_hist[ns] = src_hist.get(ns, 0) + 1

        if ns == 2:
            # Verify Theorem 1 directly on every 2-source binary rank-3 matrix
            assert any(
                not any(u in spans[s] and v in spans[s] for s in sources)
                for u in bases[sources[0]]
                for v in bases[sources[1]]
            )
            # Canonicalize under S_n row permutations
            best = None
            for p in permutations(range(n)):
                pc = tuple(
                    sorted(
                        sum(((c >> (n - 1 - p[i])) & 1) << (n - 1 - i) for i in range(n))
                        for c in cols
                    )
                )
                if best is None or pc < best:
                    best = pc
            assert best is not None
            two_src_orbits.add((n, len(cols), best))

    assert src_hist == {1: 181, 2: 3}, f"Unexpected source histogram: {src_hist}"
    assert two_src_orbits == {(4, 3, (0b0011, 0b0101, 0b1111))}, f"Unexpected 2-source orbits: {two_src_orbits}"
    print(
        "[PASS] Suite 7: Proposition 2a(2) all-dimension binary rank-3 exhaustion "
        "(461 compatible pairs -> 184 deduplicated matrices: 181 with 1 source, 3 with 2 sources [unique S_4 orbit = PS Ex.1], 0 with >=3 sources)"
    )


def main() -> None:
    verify_zero_float_ast()
    print("[PASS] Suite 0: Zero-float AST self-audit passed (0 floats, 0 banned imports)")
    verify_suite_1_a_bin()
    verify_suite_2_a_bool()
    verify_suite_3_a_both()
    verify_suite_4_block_diagonal()
    verify_suite_5_minimality()
    verify_suite_6_intersection_shrink()
    verify_suite_7_all_rank3_binary()
    print("\nALL VERIFICATION SUITES PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    main()
