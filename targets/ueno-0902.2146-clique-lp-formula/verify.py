#!/usr/bin/env python3
"""Independent exact zero-float, zero-truediv, pure-stdlib verifier for PROOF.md.

Verifies every finite construction, recurrence, restriction, counterexample,
exact rational SDP Gram certificate, and integrality-gap identity in
targets/ueno-0902.2146-clique-lp-formula/PROOF.md.
"""

import ast
from fractions import Fraction
from functools import lru_cache
import itertools
import pathlib
import random
import sys


ALLOWED_STDLIB = frozenset({
    "ast",
    "fractions",
    "functools",
    "itertools",
    "pathlib",
    "random",
    "sys",
})


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    """Exact rational division a / b without using the `/` (ast.Div) operator."""
    assert b != 0, "Division by zero in frac_div"
    return a * Fraction(b.denominator, b.numerator)


# ============================================================================
# Suite 0: AST Self-Audit (zero floats, zero ast.Div, pure stdlib)
# ============================================================================

def suite0_ast_audit() -> None:
    src_path = pathlib.Path(__file__).resolve()
    source = src_path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(src_path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"float identifier found at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div (`/`) operator found in verify.py")
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                assert top in ALLOWED_STDLIB, f"Non-stdlib import: {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module is not None
            top = node.module.split(".")[0]
            assert top in ALLOWED_STDLIB, f"Non-stdlib import: {node.module}"
    print("[Suite 0] AST_ZERO_FLOAT_AND_TRUEDIV_OK (pure stdlib verified)")


# ============================================================================
# Core Tree-Coherent Construction F(T) (Section 4.1)
# ============================================================================

def balanced_tree(coords):
    """Build balanced rooted full binary tree T_n on coordinate tuple `coords`."""
    coords = tuple(coords)
    if len(coords) == 1:
        return coords[0]
    mid = len(coords) // 2
    return (balanced_tree(coords[:mid]), balanced_tree(coords[mid:]))


def caterpillar_tree(coords):
    """Build unbalanced right-leaning caterpillar tree on `coords`."""
    coords = tuple(coords)
    if len(coords) == 1:
        return coords[0]
    return (coords[0], caterpillar_tree(coords[1:]))


def tree_leaves(tree):
    if isinstance(tree, int):
        return (tree,)
    return tree_leaves(tree[0]) + tree_leaves(tree[1])


def parity(pt, mask: int) -> int:
    """Compute <I, pt> mod 2 where `mask` encodes subset I of coordinates."""
    acc = 0
    m = mask
    while m:
        lsb = m & -m
        idx = lsb.bit_length() - 1
        acc ^= pt[idx]
        m ^= lsb
    return acc


def tree_parity_partition(pts, tree, I_mask: int, eps: int):
    """Return list of (frozenset(X_rect), frozenset(Y_rect)) in P_{I, eps}(T)."""
    X_all = [x for x in pts if parity(x, I_mask) == eps]
    Y_all = [y for y in pts if parity(y, I_mask) == (1 ^ eps)]

    def rec(subtree, J_mask: int, Xs, Ys):
        if not Xs or not Ys:
            return []
        if isinstance(subtree, int):
            assert J_mask == (1 << subtree)
            return [(frozenset(Xs), frozenset(Ys))]
        left_t, right_t = subtree
        left_mask = 0
        for i in tree_leaves(left_t):
            left_mask |= (1 << i)
        J1 = J_mask & left_mask
        J2 = J_mask & ~left_mask
        if J1 == 0:
            return rec(right_t, J2, Xs, Ys)
        if J2 == 0:
            return rec(left_t, J1, Xs, Ys)
        X0 = [x for x in Xs if parity(x, J1) == 0]
        X1 = [x for x in Xs if parity(x, J1) == 1]
        Y0 = [y for y in Ys if parity(y, J1) == 0]
        Y1 = [y for y in Ys if parity(y, J1) == 1]
        return (
            rec(left_t, J1, X0, Y1)
            + rec(left_t, J1, X1, Y0)
            + rec(right_t, J2, X0, Y0)
            + rec(right_t, J2, X1, Y1)
        )

    return rec(tree, I_mask, X_all, Y_all)


def is_monochromatic(n: int, X_rect, Y_rect) -> bool:
    """Verify rectangle X_rect x Y_rect is nonempty and monochromatic in NEQ_n."""
    if not X_rect or not Y_rect:
        return False
    for i in range(n):
        xvals = {x[i] for x in X_rect}
        yvals = {y[i] for y in Y_rect}
        if len(xvals) == 1 and len(yvals) == 1 and xvals != yvals:
            return True
    return False


def exact_max_weight_clique(adj_masks, int_weights, known_lb: int = 0) -> int:
    """Exact branch-and-bound maximum-weight clique with greedy coloring UB."""
    N = len(adj_masks)
    if N == 0:
        return 0
    order = sorted(
        range(N),
        key=lambda u: (-int_weights[u], -adj_masks[u].bit_count()),
    )
    inv = [0] * N
    for idx, u in enumerate(order):
        inv[u] = idx
    adj2 = [0] * N
    w2 = [int_weights[u] for u in order]
    for i, u in enumerate(order):
        m = adj_masks[u]
        nm = 0
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            nm |= (1 << inv[v])
            m ^= lsb
        adj2[i] = nm

    best = [known_lb]

    def search(cand: int, cur_w: int) -> None:
        if cur_w > best[0]:
            best[0] = cur_w
        if cand == 0:
            return
        # Greedy independent-set (coloring) upper bound
        rem = cand
        ub = 0
        while rem:
            avail = rem
            max_w = 0
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                if w2[v] > max_w:
                    max_w = w2[v]
                rem ^= lsb
                avail &= (~adj2[v]) & (~lsb)
            ub += max_w
        if cur_w + ub <= best[0]:
            return
        while cand:
            lsb = cand & -cand
            v = lsb.bit_length() - 1
            cand ^= lsb
            search(cand & adj2[v], cur_w + w2[v])

    search((1 << N) - 1, 0)
    return best[0]


def f2_consistent(eqs) -> bool:
    """Check whether linear system over F_2 given by (mask, rhs) pairs is consistent."""
    basis = {}
    for mask, rhs in eqs:
        m, r = mask, rhs
        while m:
            lsb = m & -m
            if lsb in basis:
                bm, br = basis[lsb]
                m ^= bm
                r ^= br
            else:
                basis[lsb] = (m, r)
                break
        else:
            if r:
                return False
    return True


def tree_patterns(tree):
    """Enumerate all patterns (leaf, sorted_block_masks) produced by `tree`."""
    leaves = tree_leaves(tree)
    n = len(leaves)

    def gen(subtree, J_mask: int):
        if isinstance(subtree, int):
            assert J_mask == (1 << subtree)
            return [(subtree, ())]
        left_t, right_t = subtree
        left_mask = 0
        for i in tree_leaves(left_t):
            left_mask |= (1 << i)
        J1 = J_mask & left_mask
        J2 = J_mask & ~left_mask
        if J1 == 0:
            return gen(right_t, J2)
        if J2 == 0:
            return gen(left_t, J1)
        res = []
        for leaf, blocks in gen(left_t, J1):
            res.append((leaf, tuple(sorted(blocks + (J2,)))))
        for leaf, blocks in gen(right_t, J2):
            res.append((leaf, tuple(sorted(blocks + (J1,)))))
        return res

    pats = []
    for mask in range(1, 1 << n):
        pats.extend(gen(tree, mask))
    return pats


# ============================================================================
# Suite 1: Tree-Coherent Family F(T) Verification (Lemmas 2 & 3)
# ============================================================================

def verify_tree_instance(n: int, tree, label: str, check_full_clique: bool) -> None:
    pts = list(itertools.product((0, 1), repeat=n))
    all_rects = []
    seen = set()
    for I_mask in range(1, 1 << n):
        p_I_cells = set()
        for eps in (0, 1):
            part = tree_parity_partition(pts, tree, I_mask, eps)
            part_cells = set()
            for X_r, Y_r in part:
                assert is_monochromatic(n, X_r, Y_r), f"Non-monochromatic rect in {label}"
                rect_key = (X_r, Y_r)
                assert rect_key not in seen, f"Duplicate rectangle in {label}!"
                seen.add(rect_key)
                all_rects.append(rect_key)
                for x in X_r:
                    for y in Y_r:
                        assert (x, y) not in part_cells, f"Overlapping rects in P_{{I,eps}} ({label})"
                        part_cells.add((x, y))
            expected_eps = {
                (x, y) for x in pts for y in pts
                if parity(x, I_mask) == eps and parity(y, I_mask) == (1 ^ eps)
            }
            assert part_cells == expected_eps, f"Partition mismatch for I={I_mask}, eps={eps}"
            assert p_I_cells.isdisjoint(part_cells)
            p_I_cells |= part_cells

    # Check exact cell cover of NEQ_n: every (x, y) with x != y covered exactly 2^{n-1} times
    target = 1 << (n - 1)
    counts = {}
    for X_r, Y_r in all_rects:
        for x in X_r:
            for y in Y_r:
                counts[(x, y)] = counts.get((x, y), 0) + 1
    assert len(counts) == (1 << n) * ((1 << n) - 1)
    for (x, y), cnt in counts.items():
        assert x != y, "Diagonal cell covered!"
        assert cnt == target, f"Cell {(x, y)} covered {cnt} times, expected {target}"

    # Check exact cardinality recurrence
    def expected_count(subtree):
        if isinstance(subtree, int):
            return 2
        nL = len(tree_leaves(subtree[0]))
        nR = len(tree_leaves(subtree[1]))
        return ((1 << (nR + 1)) - 1) * expected_count(subtree[0]) + (
            (1 << (nL + 1)) - 1
        ) * expected_count(subtree[1])

    assert len(all_rects) == expected_count(tree)
    total_w = Fraction(len(all_rects), target)

    if check_full_clique:
        N = len(all_rects)
        adj = [0] * N
        for i in range(N):
            X1, Y1 = all_rects[i]
            for j in range(i + 1, N):
                X2, Y2 = all_rects[j]
                if (X1 & X2) and (Y1 & Y2):
                    adj[i] |= (1 << j)
                    adj[j] |= (1 << i)
        omega = exact_max_weight_clique(adj, [1] * N)
        assert omega == target, f"{label}: omega={omega}, expected {target}"
        clique_note = f"exact full-graph omega={omega}={target} (max clique weight=1)"
    else:
        # Check pattern-level clique bound (which upper-bounds full-graph omega since
        # same-pattern rectangles are pairwise disjoint and different patterns intersect
        # iff their difference subspaces intersect!)
        pats = tree_patterns(tree)
        assert len(pats) == len(set(pats))
        P = len(pats)
        adj_p = [0] * P
        for a in range(P):
            i1, b1 = pats[a]
            eq1 = [(1 << i1, 1)] + [(m, 0) for m in b1]
            for b in range(a + 1, P):
                i2, b2 = pats[b]
                eq2 = [(1 << i2, 1)] + [(m, 0) for m in b2]
                if f2_consistent(eq1 + eq2):
                    adj_p[a] |= (1 << b)
                    adj_p[b] |= (1 << a)
        omega_p = exact_max_weight_clique(adj_p, [1] * P)
        assert omega_p == target, f"{label}: pattern omega={omega_p}, expected {target}"
        clique_note = f"exact pattern-graph omega={omega_p}={target} (upper-bounds full omega)"

    print(f"  {label}: |F|={len(all_rects)}, W={total_w}, {clique_note}")


def suite1_tree_coherent() -> None:
    print("[Suite 1] Verifying tree-coherent family F(T) on NEQ_n (n=1..5)...")
    for n in (1, 2, 3, 4):
        verify_tree_instance(n, balanced_tree(range(n)), f"balanced T_{n}", check_full_clique=True)
    verify_tree_instance(4, caterpillar_tree(range(4)), "caterpillar T_4^cat", check_full_clique=True)
    verify_tree_instance(5, balanced_tree(range(5)), "balanced T_5", check_full_clique=False)
    print("[Suite 1] PASS")


# ============================================================================
# Suite 2: Universal Restriction Lemma 1 on Explicit & Exhaustive Functions f
# ============================================================================

def verify_restriction_for_functions(n: int, truth_tables, label: str) -> None:
    pts = list(itertools.product((0, 1), repeat=n))
    T = balanced_tree(range(n))
    base_rects = []
    for I_mask in range(1, 1 << n):
        for eps in (0, 1):
            base_rects.extend(tree_parity_partition(pts, T, I_mask, eps))
    denom = 1 << (n - 1)
    max_total_w = Fraction(len(base_rects), denom)

    checked = 0
    for tt in truth_tables:
        X = frozenset(pts[i] for i in range(1 << n) if (tt >> i) & 1)
        Y = frozenset(pts[i] for i in range(1 << n) if not ((tt >> i) & 1))
        if not X or not Y:
            continue
        # Merge fibers R -> R \cap (X x Y)
        merged = {}
        for X_r, Y_r in base_rects:
            Xr_f = X_r & X
            Yr_f = Y_r & Y
            if Xr_f and Yr_f:
                key = (Xr_f, Yr_f)
                merged[key] = merged.get(key, 0) + 1
        # Check every restricted rect is monochromatic in M_f
        rects_f = list(merged.keys())
        w_int = [merged[r] for r in rects_f]
        for Xr_f, Yr_f in rects_f:
            assert is_monochromatic(n, Xr_f, Yr_f)
        # Check exact cell cover = 1 on X x Y
        cell_sum = {}
        for (Xr_f, Yr_f), wi in merged.items():
            for x in Xr_f:
                for y in Yr_f:
                    cell_sum[(x, y)] = cell_sum.get((x, y), 0) + wi
        assert len(cell_sum) == len(X) * len(Y)
        for v in cell_sum.values():
            assert v == denom
        # Check total weight <= W(T_n)
        tot = Fraction(sum(w_int), denom)
        assert tot <= max_total_w
        # Check exact max clique weight <= 1 on G(supp(x^{(f)}))
        M = len(rects_f)
        adj = [0] * M
        for i in range(M):
            X1, Y1 = rects_f[i]
            for j in range(i + 1, M):
                X2, Y2 = rects_f[j]
                if (X1 & X2) and (Y1 & Y2):
                    adj[i] |= (1 << j)
                    adj[j] |= (1 << i)
        mc = exact_max_weight_clique(adj, w_int)
        assert mc <= denom, f"Clique violated on n={n} tt={tt}: {mc}/{denom}"
        checked += 1
    print(f"  {label}: verified {checked} non-constant functions (exact cover=1, max clique<=1, sum<={max_total_w})")


def suite2_universal_restriction() -> None:
    print("[Suite 2] Verifying Universal Restriction Lemma 1...")
    # Exhaustive on n=2 (all 14 non-constant functions) and n=3 (all 254 non-constant functions)
    verify_restriction_for_functions(2, range(1, (1 << 4) - 1), "ALL n=2 Boolean functions")
    verify_restriction_for_functions(3, range(1, (1 << 8) - 1), "ALL n=3 Boolean functions")
    # Explicit + deterministic pseudorandom n=4 functions
    pts4 = list(itertools.product((0, 1), repeat=4))
    tt_parity4 = sum((1 << i) for i, x in enumerate(pts4) if sum(x) % 2 == 1)
    tt_and4 = sum((1 << i) for i, x in enumerate(pts4) if sum(x) == 4)
    tt_th2_4 = sum((1 << i) for i, x in enumerate(pts4) if sum(x) >= 2)
    tt_maj4 = sum((1 << i) for i, x in enumerate(pts4) if sum(x) >= 3)
    rng = random.Random(20090212)
    rand4 = [rng.randrange(1, (1 << 16) - 1) for _ in range(16)]
    verify_restriction_for_functions(
        4, [tt_parity4, tt_and4, tt_th2_4, tt_maj4] + rand4, "20 explicit & random n=4 functions"
    )
    print("[Suite 2] PASS")


# ============================================================================
# Suite 3: Exact Weight Recurrence and Quadratic Upper Bound (Lemma 4)
# ============================================================================

def suite3_recurrence_and_bounds() -> None:
    print("[Suite 3] Verifying Lemma 4 exact recurrence and W(T_n) <= (3/2) n^2...")

    @lru_cache(None)
    def W(n: int) -> Fraction:
        if n == 1:
            return Fraction(2, 1)
        n1 = n // 2
        n2 = n - n1
        return (Fraction(2, 1) - Fraction(1, 1 << n2)) * W(n1) + (
            Fraction(2, 1) - Fraction(1, 1 << n1)
        ) * W(n2)

    expected_small = {
        1: Fraction(2, 1),
        2: Fraction(6, 1),
        3: Fraction(25, 2),
        4: Fraction(21, 1),
        5: Fraction(265, 8),
        6: Fraction(375, 8),
        7: Fraction(2035, 32),
    }
    for n, exp_val in expected_small.items():
        assert W(n) == exp_val, f"W({n})={W(n)}, expected {exp_val}"

    for n in range(2, 201):
        wn = W(n)
        assert wn <= Fraction(3, 2) * n * n, f"Failed (3/2)n^2 at n={n}"
        assert wn < 4 * n * n, f"Failed 4n^2 at n={n}"
        if n >= 4:
            assert wn <= Fraction(3, 2) * n * n - Fraction(1, 2), f"Failed (3/2)n^2 - 1/2 at n={n}"

    # Verify exact power-of-two product formula for k=0..8
    prod = Fraction(2, 1)
    for k in range(0, 9):
        n = 1 << k
        assert W(n) == prod * n * n, f"Product mismatch at n={n}"
        prod *= Fraction(1, 1) - Fraction(1, 1 << (n + 1))

    print(
        f"  Exact small values n=1..7 matched; W(T_n) <= (3/2)n^2 - 1/2 verified for n=4..200; "
        f"power-of-two product verified for k=0..8."
    )
    print("[Suite 3] PASS")


# ============================================================================
# Suite 4: Necessity of Tree Coherence (Explicit n=4 Counterexample, Sec 5.1)
# ============================================================================

def suite4_noncoherent_counterexample() -> None:
    print("[Suite 4] Verifying explicit non-coherent n=4 counterexample (weight 9/8 clique)...")
    pts = list(itertools.product((0, 1), repeat=4))

    # Fixed binary split tree per nonempty subset I (same for eps=0 and eps=1)
    # Encoded as split_map[I_tuple] = (J1_tuple, J2_tuple)
    custom_splits = {
        (0, 1, 2): ((0,), (1, 2)),
        (0, 1, 3): ((0, 1), (3,)),
        (0, 2, 3): ((2,), (0, 3)),
        (1, 2, 3): ((3,), (1, 2)),
        (0, 1, 2, 3): ((1,), (0, 2, 3)),
    }
    # Note: for (0,1,2,3), the child (0,2,3) splits as (0,) and (2,3)!
    # We specify the split tree explicitly per I!
    per_I_split = {}
    for mask in range(1, 16):
        I = tuple(i for i in range(4) if (mask >> i) & 1)
        if len(I) == 2:
            per_I_split[I] = {I: ((I[0],), (I[1],))}
        elif len(I) == 3:
            J1, J2 = custom_splits[I]
            sm = {I: (J1, J2)}
            pair = J1 if len(J1) == 2 else J2
            sm[pair] = ((pair[0],), (pair[1],))
            per_I_split[I] = sm
        elif len(I) == 4:
            per_I_split[I] = {
                (0, 1, 2, 3): ((1,), (0, 2, 3)),
                (0, 2, 3): ((0,), (2, 3)),
                (2, 3): ((2,), (3,)),
            }

    def part_I_eps(I, eps):
        I_mask = sum(1 << i for i in I)
        X = [x for x in pts if parity(x, I_mask) == eps]
        Y = [y for y in pts if parity(y, I_mask) == (1 ^ eps)]
        if len(I) == 1:
            return [(frozenset(X), frozenset(Y))]
        sm = per_I_split[I]

        def rec(J, Xs, Ys):
            if not Xs or not Ys:
                return []
            if len(J) == 1:
                return [(frozenset(Xs), frozenset(Ys))]
            J1, J2 = sm[J]
            m1 = sum(1 << i for i in J1)
            X0 = [x for x in Xs if parity(x, m1) == 0]
            X1 = [x for x in Xs if parity(x, m1) == 1]
            Y0 = [y for y in Ys if parity(y, m1) == 0]
            Y1 = [y for y in Ys if parity(y, m1) == 1]
            return rec(J1, X0, Y1) + rec(J1, X1, Y0) + rec(J2, X0, Y0) + rec(J2, X1, Y1)

        return rec(I, X, Y)

    weights_num = {}
    for mask in range(1, 16):
        I = tuple(i for i in range(4) if (mask >> i) & 1)
        for eps in (0, 1):
            for r in part_I_eps(I, eps):
                assert is_monochromatic(4, r[0], r[1])
                weights_num[r] = weights_num.get(r, 0) + 1

    # Verify exact cell cover = 1 on all 240 cells of NEQ_4 (denom = 8)
    cell_cov = {}
    for (X_r, Y_r), wn in weights_num.items():
        for x in X_r:
            for y in Y_r:
                cell_cov[(x, y)] = cell_cov.get((x, y), 0) + wn
    assert len(cell_cov) == 16 * 15
    assert all(v == 8 for v in cell_cov.values())

    # Find exact maximum weight clique and verify it is strictly > 1 (== 9/8)
    supp = list(weights_num.keys())
    N = len(supp)
    adj = [0] * N
    for i in range(N):
        X1, Y1 = supp[i]
        for j in range(i + 1, N):
            X2, Y2 = supp[j]
            if (X1 & X2) and (Y1 & Y2):
                adj[i] |= (1 << j)
                adj[j] |= (1 << i)
    w_int = [weights_num[r] for r in supp]
    mc = exact_max_weight_clique(adj, w_int)
    assert mc == 9, f"Expected max clique numerator 9 (9/8), got {mc}"
    print(f"  Non-coherent n=4 exact cover verified (240 cells), exact max clique weight = {Fraction(mc, 8)} > 1")
    print("[Suite 4] PASS")


# ============================================================================
# Suite 5: Exact Rational TH(G(NEQ_3)) Gram Matrix & Rank-3 Separations (Thm 2)
# ============================================================================

def exact_rational_psd_ldlt(M_frac):
    """Exact complete-pivoting LDL^T check over Q. Returns list of strictly positive pivots."""
    dim = len(M_frac)
    A = [[M_frac[i][j] for j in range(dim)] for i in range(dim)]
    # Verify symmetry
    for i in range(dim):
        for j in range(i + 1, dim):
            assert A[i][j] == A[j][i], f"Asymmetry at ({i},{j})"
    pivots = []
    for k in range(dim):
        best_idx = max(range(k, dim), key=lambda r: A[r][r])
        if A[best_idx][best_idx] < 0:
            raise AssertionError(f"Negative diagonal pivot at step {k}: {A[best_idx][best_idx]}")
        if A[best_idx][best_idx] == 0:
            for r in range(k, dim):
                for c in range(k, dim):
                    assert A[r][c] == 0, f"Nonzero off-diagonal with zero diagonal at ({r},{c})"
            break
        if best_idx != k:
            A[k], A[best_idx] = A[best_idx], A[k]
            for r in range(dim):
                A[r][k], A[r][best_idx] = A[r][best_idx], A[r][k]
        piv = A[k][k]
        assert piv > 0
        pivots.append(piv)
        for r in range(k + 1, dim):
            factor = frac_div(A[r][k], piv)
            if factor != 0:
                for c in range(k, dim):
                    A[r][c] -= factor * A[k][c]
    return pivots


def exact_alpha_exhaustive(rects) -> int:
    """Exhaustive stability number verification for small induced subgraphs (|V| <= 15)."""
    m = len(rects)
    adj = [0] * m
    for i in range(m):
        X1, Y1 = rects[i]
        for j in range(i + 1, m):
            X2, Y2 = rects[j]
            if (X1 & X2) and (Y1 & Y2):
                adj[i] |= (1 << j)
                adj[j] |= (1 << i)
    best = 0
    for k in range(1, m + 1):
        found_k = False
        for comb in itertools.combinations(range(m), k):
            ok = True
            for idx_a in range(k):
                u = comb[idx_a]
                for idx_b in range(idx_a + 1, k):
                    if (adj[u] >> comb[idx_b]) & 1:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                found_k = True
                break
        if found_k:
            best = k
        else:
            break
    return best


def suite5_th_certificate_and_rank3() -> None:
    print("[Suite 5] Verifying exact rational TH(G(NEQ_3)) Gram matrix and Rank-3 separations...")
    pts = list(itertools.product((0, 1), repeat=3))
    trees = [
        (0, (1, 2)),
        (1, (0, 2)),
        (2, (0, 1)),
    ]

    # Build single-tree F(T_3) (tree 0) and symmetrized 3-tree cover x^sym
    t0_rects = []
    for I_mask in range(1, 8):
        for eps in (0, 1):
            t0_rects.extend(tree_parity_partition(pts, trees[0], I_mask, eps))
    assert len(t0_rects) == 50

    # Part 1: Verify g_13 in F(T_3): all six 4x4 rects + seven 2x2 rects with (0,0,0) in X
    g13 = [r for r in t0_rects if len(r[0]) == 4 or (len(r[0]) == 2 and (0, 0, 0) in r[0])]
    assert len(g13) == 13
    a13 = exact_alpha_exhaustive(g13)
    assert a13 == 3, f"Expected alpha(g_13)=3, got {a13}"
    w13 = Fraction(len(g13), 4)
    assert w13 == Fraction(13, 4) and w13 > a13

    # Part 2: Build symmetrized 3-tree cover x^sym
    sym_weights = {}
    for tr in trees:
        for I_mask in range(1, 8):
            for eps in (0, 1):
                for r in tree_parity_partition(pts, tr, I_mask, eps):
                    sym_weights[r] = sym_weights.get(r, Fraction(0, 1)) + Fraction(1, 12)
    sym_rects = list(sym_weights.keys())
    assert len(sym_rects) == 66
    assert sum(sym_weights.values()) == Fraction(25, 2)

    # Verify exact cell cover = 1 on all 56 cells of NEQ_3
    cell_sum = {}
    for (X_r, Y_r), w in sym_weights.items():
        for x in X_r:
            for y in Y_r:
                cell_sum[(x, y)] = cell_sum.get((x, y), Fraction(0, 1)) + w
    assert len(cell_sum) == 56
    assert all(v == Fraction(1, 1) for v in cell_sum.values())

    # Identify the 15 pattern classes P_0..P_14 listed in PROOF.md Section 5.2
    patterns_spec = [
        (0, ()), (0, (2,)), (0, (2, 4)), (0, (4,)), (0, (6,)),
        (1, ()), (1, (1,)), (1, (1, 4)), (1, (4,)), (1, (5,)),
        (2, ()), (2, (1,)), (2, (1, 2)), (2, (2,)), (2, (3,)),
    ]
    pat_D = []
    for leaf, blocks in patterns_spec:
        D = frozenset(
            d for d in range(1, 8)
            if ((d >> leaf) & 1) == 1 and all(((d & m).bit_count() % 2) == 0 for m in blocks)
        )
        pat_D.append(D)
    assert len(set(pat_D)) == 15

    # Map each of the 66 rectangles to its unique pattern via its exact difference set {x ^ y}
    D_to_idx = {D: idx for idx, D in enumerate(pat_D)}
    rect_to_pat = {}
    pat_weight = {}
    for r in sym_rects:
        X_r, Y_r = r
        ds = frozenset(
            ((x[0] ^ y[0]) | ((x[1] ^ y[1]) << 1) | ((x[2] ^ y[2]) << 2))
            for x in X_r for y in Y_r
        )
        assert ds in D_to_idx, f"Unexpected difference set {ds}"
        pidx = D_to_idx[ds]
        rect_to_pat[r] = pidx
        if pidx in pat_weight:
            assert pat_weight[pidx] == sym_weights[r]
        else:
            pat_weight[pidx] = sym_weights[r]

    # Verify same-pattern rectangles are pairwise disjoint
    for i in range(len(sym_rects)):
        for j in range(i + 1, len(sym_rects)):
            r1, r2 = sym_rects[i], sym_rects[j]
            if rect_to_pat[r1] == rect_to_pat[r2]:
                assert not ((r1[0] & r2[0]) and (r1[1] & r2[1])), "Same-pattern rects intersect!"

    # Explicit 16x16 integer matrix M = 24 * Y from PROOF.md
    M_int = [
        [24, 6, 6, 4, 6, 2, 6, 6, 4, 6, 2, 6, 6, 4, 6, 2],
        [6, 6, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 3, 3, 0, 0],
        [6, 0, 6, 0, 0, 0, 3, 0, -1, 3, 1, 0, 3, 1, 0, 2],
        [4, 0, 0, 4, 0, 0, 3, -1, 2, 1, -1, 3, -1, 2, 1, -1],
        [6, 0, 0, 0, 6, 0, 0, 3, 1, 0, 2, 3, 0, -1, 3, 1],
        [2, 0, 0, 0, 0, 2, 0, 1, -1, 2, 0, 0, 1, -1, 2, 0],
        [6, 0, 3, 3, 0, 0, 6, 0, 0, 0, 0, 0, 0, 3, 3, 0],
        [6, 3, 0, -1, 3, 1, 0, 6, 0, 0, 0, 0, 0, 1, 3, 2],
        [4, 3, -1, 2, 1, -1, 0, 0, 4, 0, 0, 3, 1, 2, -1, -1],
        [6, 0, 3, 1, 0, 2, 0, 0, 0, 6, 0, 3, 3, -1, 0, 1],
        [2, 0, 1, -1, 2, 0, 0, 0, 0, 0, 2, 0, 2, -1, 1, 0],
        [6, 0, 0, 3, 3, 0, 0, 0, 3, 3, 0, 6, 0, 0, 0, 0],
        [6, 3, 3, -1, 0, 1, 0, 0, 1, 3, 2, 0, 6, 0, 0, 0],
        [4, 3, 1, 2, -1, -1, 3, 1, 2, -1, -1, 0, 0, 4, 0, 0],
        [6, 0, 0, 1, 3, 2, 3, 3, -1, 0, 1, 0, 0, 0, 6, 0],
        [2, 0, 2, -1, 1, 0, 0, 2, -1, 1, 0, 0, 0, 0, 0, 2],
    ]
    Y = [[Fraction(val, 24) for val in row] for row in M_int]

    # Check normalization Y[0,0]=1 and Y[0,a+1]=Y[a+1,a+1]=w_a
    assert Y[0][0] == Fraction(1, 1)
    for a in range(15):
        assert Y[0][a + 1] == pat_weight[a]
        assert Y[a + 1][0] == pat_weight[a]
        assert Y[a + 1][a + 1] == pat_weight[a]

    # Check orthogonality directly against ALL 66 x 66 rectangle pairs!
    for i in range(len(sym_rects)):
        r1 = sym_rects[i]
        p1 = rect_to_pat[r1]
        for j in range(i + 1, len(sym_rects)):
            r2 = sym_rects[j]
            if (r1[0] & r2[0]) and (r1[1] & r2[1]):
                p2 = rect_to_pat[r2]
                assert p1 != p2
                assert Y[p1 + 1][p2 + 1] == 0, f"Intersecting rects have nonzero Gram entry ({p1},{p2})"

    # Exact rational PSD check via complete-pivoting LDL^T
    pivots = exact_rational_psd_ldlt(Y)
    expected_pivots = [
        Fraction(1, 1),
        Fraction(3, 16),
        Fraction(1, 6),
        Fraction(5, 32),
        Fraction(3, 20),
        Fraction(1, 12),
        Fraction(1, 16),
    ]
    assert pivots == expected_pivots, f"Unexpected pivots: {pivots}"

    # Verify g_15 in supp(x^sym): all six 4x4 rects + nine 2x2 rects with (0,0,0) in X
    g15 = [r for r in sym_rects if len(r[0]) == 4 or (len(r[0]) == 2 and (0, 0, 0) in r[0])]
    assert len(g15) == 15
    a15 = exact_alpha_exhaustive(g15)
    assert a15 == 3, f"Expected alpha(g_15)=3, got {a15}"
    w15 = sum(sym_weights[r] for r in g15)
    assert w15 == Fraction(13, 4) and w15 > a15

    print(
        f"  Exact 16x16 rational Gram matrix Y >= 0 verified (rank=7, pivots={pivots}); "
        f"alpha(g_13)={a13} < {w13}; alpha(g_15)={a15} < {w15}."
    )
    print("[Suite 5] PASS")


# ============================================================================
# Suite 6: Exponential Integrality Gap & Lower-Bound Identities (Corollary 1)
# ============================================================================

def suite6_integrality_gap_checks() -> None:
    print("[Suite 6] Verifying Corollary 1 exact matrix inverse, PARITY_n dual, and AUY halving...")
    # 1. Exact inverse of J_N - I_N for N = 2^n (n = 1..5)
    for n in range(1, 6):
        N = 1 << n
        inv_diag = Fraction(1, N - 1) - Fraction(1, 1)
        inv_off = Fraction(1, N - 1)
        for i in range(N):
            for j in range(N):
                # Entry (i, j) of (J - I) * ((1/(N-1)) J - I)
                s = Fraction(0, 1)
                for k in range(N):
                    a_ik = 0 if i == k else 1
                    b_kj = inv_diag if k == j else inv_off
                    s += a_ik * b_kj
                assert s == (1 if i == j else 0)

    # 2. Exact KKN95 dual of value n^2 for PARITY_n (n = 1..5)
    for n in range(1, 6):
        pts = list(itertools.product((0, 1), repeat=n))
        X = [x for x in pts if sum(x) % 2 == 1]
        Y = [y for y in pts if sum(y) % 2 == 0]
        half = 1 << (n - 1)
        alpha = Fraction(2 * n, half)
        beta = Fraction(n * n, half * half)
        total = Fraction(0, 1)
        for x in X:
            for y in Y:
                d = sum(x[k] ^ y[k] for k in range(n))
                total += (alpha - beta) if d == 1 else (-beta)
        assert total == Fraction(n * n, 1)
        # Check the algebraic bound m1 * alpha - m1^2 * beta <= 1 for all integer m1 in 0..half
        for m1 in range(0, half + 1):
            lhs = m1 * alpha - m1 * m1 * beta
            diff = Fraction(1, 1) - Fraction(m1 * n, half)
            assert lhs == Fraction(1, 1) - diff * diff
            assert lhs <= Fraction(1, 1)

    # 3. Exact Aho-Ullman-Yannakakis round bound: m -> floor((m+1)/2) reaches 1 in <= ceil(log2 m) steps
    for m in range(1, 1001):
        ceil_log2 = (m - 1).bit_length()
        cur = m
        steps = 0
        while cur > 1:
            cur = (cur + 1) // 2
            steps += 1
        assert steps <= ceil_log2, f"AUY halving failed at m={m}: {steps} > {ceil_log2}"

    # 4. Verify Catalan formula counting bound: 2 + sum_{l=1}^L (1/8)(16n)^l <= (16n)^L for n=1..10, L=1..6
    for n in range(1, 11):
        for L in range(1, 7):
            lhs = Fraction(2, 1) + sum(Fraction((16 * n) ** l, 8) for l in range(1, L + 1))
            assert lhs <= Fraction((16 * n) ** L, 1)

    print("  Verified (J_N-I_N)^{-1} (n=1..5), PARITY_n KKN95 dual=n^2 (n=1..5), AUY halving (m=1..1000), and counting bound.")
    print("[Suite 6] PASS")


def main() -> None:
    suite0_ast_audit()
    suite1_tree_coherent()
    suite2_universal_restriction()
    suite3_recurrence_and_bounds()
    suite4_noncoherent_counterexample()
    suite5_th_certificate_and_rank3()
    suite6_integrality_gap_checks()
    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    main()
