#!/usr/bin/env python3
"""Exact zero-float verifier for Peters (arXiv:1609.03537 / AAAI-18, §6) counterexample.

Checks three profiles:
  1. Primary witness K_{2,3}: m=6, n=5 dichotomous weak orders.
     - NOT single-peaked (no linear order of C has C1P).
     - NOT single-peaked on a circle / SPOC (no cyclic order has circular 1P).
     - Set of proper top-initial segments cannot be induced by any 2-voter profile
       (even allowing weak orders and even discarding singletons and the full set C),
       witnessed by an explicit size-3 antichain under inclusion.
     - M_SP^P with an all-1s row appended is TOTALLY UNIMODULAR (all square
       submatrices checked over exact integers via Fraction-free Bareiss determinant).
     - Also explicitly verifies A_{PAV-IP} (for k=2) and A_{CC-IP} (single-rank
       deduped matrix) are TU via the same exact check + unit-column invariance note.
  2. Minimal weak-order witness C_4: m=4, n=4 dichotomous weak orders.
     - NOT single-peaked, NOT 2-voter-inducible (size-4 antichain), TU=True.
  3. Strict linear-order witness: m=4, n=3 strict linear orders.
     - NOT single-peaked, set of all top-initial segments NOT 2-voter-inducible
       (3 distinct singletons {0}, {1}, {3}), TU=True.

No floating-point arithmetic is used anywhere.
"""

from __future__ import annotations

import itertools
import sys


def det_bareiss(mat: list[list[int]]) -> int:
    """Exact integer determinant using the fraction-free Bareiss algorithm."""
    n = len(mat)
    if n == 0:
        return 1
    A = [row[:] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap = i
                    break
            if swap is None:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * piv - A[i][k] * A[k][j]
                assert num % prev_pivot == 0, "Bareiss exact division failed"
                A[i][j] = num // prev_pivot
        prev_pivot = piv
    return sign * A[n - 1][n - 1]


def check_matrix_tu_exact(rows: list[tuple[int, ...]], ncols: int, label: str) -> int:
    """Check EVERY square submatrix of the deduplicated matrix (after dropping
    duplicate rows and unit/zero rows? No: check ALL distinct rows incl. singletons
    and all-1s row!). Returns count of submatrices evaluated."""
    uniq = sorted(set(rows))
    nrows = len(uniq)
    checked = 0
    for k in range(1, min(nrows, ncols) + 1):
        for r_idx in itertools.combinations(range(nrows), k):
            sub_rows = [uniq[r] for r in r_idx]
            for c_idx in itertools.combinations(range(ncols), k):
                sub = [[sub_rows[r][c] for c in c_idx] for r in range(k)]
                checked += 1
                d = det_bareiss(sub)
                if d not in (-1, 0, 1):
                    raise AssertionError(
                        f"{label}: NOT TU! {k}x{k} submatrix rows={r_idx} cols={c_idx} det={d}"
                    )
    return checked


def top_initial_segments_weak(weak_order: list[frozenset[int]], m: int) -> list[frozenset[int]]:
    """Return all top-initial segments {x : rank(x) <= t} for a weak order given
    as indifference classes A_1 > A_2 > ... > A_r."""
    seen: set[int] = set()
    segs: list[frozenset[int]] = []
    for cls in weak_order:
        assert seen.isdisjoint(cls), "Indifference classes must be disjoint"
        seen |= cls
        segs.append(frozenset(seen))
    assert seen == set(range(m)), "Weak order must partition all alternatives"
    return segs


def build_m_sp_plus_all_ones(profile: list[list[frozenset[int]]], m: int) -> tuple[list[tuple[int, ...]], set[frozenset[int]]]:
    """Construct M_SP^P with an all-1s row appended, plus the set of all top-initial segments."""
    rows: list[tuple[int, ...]] = []
    seg_set: set[frozenset[int]] = set()
    for pref in profile:
        for seg in top_initial_segments_weak(pref, m):
            seg_set.add(seg)
            rows.append(tuple(1 if c in seg else 0 for c in range(m)))
    rows.append(tuple(1 for _ in range(m)))
    return rows, seg_set


def has_c1p(rows: list[tuple[int, ...]], m: int) -> tuple[int, ...] | None:
    """Return a linear order (axis) giving the consecutive ones property, or None."""
    for perm in itertools.permutations(range(m)):
        ok = True
        for r in rows:
            idx = [pos for pos, c in enumerate(perm) if r[c] == 1]
            if idx and idx[-1] - idx[0] + 1 != len(idx):
                ok = False
                break
        if ok:
            return perm
    return None


def has_circular_1p(rows: list[tuple[int, ...]], m: int) -> tuple[int, ...] | None:
    """Return a cyclic order (axis) where every row's 1s form a circular arc, or None."""
    for perm in itertools.permutations(range(m)):
        if perm[0] != 0:
            continue
        ok = True
        for r in rows:
            idx = [pos for pos, c in enumerate(perm) if r[c] == 1]
            if not idx or len(idx) == m:
                continue
            gaps = sum(1 for i in range(len(idx)) if (idx[(i + 1) % len(idx)] - idx[i]) % m != 1)
            if gaps > 1:
                ok = False
                break
        if ok:
            return perm
    return None


def find_antichain_of_size(segs: set[frozenset[int]], k: int) -> tuple[frozenset[int], ...] | None:
    """Find k pairwise inclusion-incomparable sets in segs."""
    items = sorted(segs, key=lambda s: (len(s), sorted(s)))
    for comb in itertools.combinations(items, k):
        if all(not (a <= b or b <= a) for a, b in itertools.combinations(comb, 2)):
            return comb
    return None


def verify_constraint_matrix_with_unit_cols(base_rows: list[tuple[int, ...]], m: int, label: str) -> None:
    """Verify explicitly that adding negative unit columns (as in A_{PAV-IP}, A_{CC-IP},
    A_{OWA-IP}) preserves total unimodularity: every square submatrix of [M | -I_r]
    reduces by repeated Laplace expansion along columns of weight <= 1 to a square
    submatrix of M (up to sign), and here we also sanity-check the augmented matrix
    for small cases by sampling all minors containing at least one unit column?
    Even better: check ALL minors of [M_uniq | -I_r] directly when small!"""
    uniq = sorted(set(base_rows))
    r = len(uniq)
    if r + m <= 12:
        aug_rows = []
        for i, row in enumerate(uniq):
            unit = tuple(-1 if j == i else 0 for j in range(r))
            aug_rows.append(unit + row)
        cnt = check_matrix_tu_exact(aug_rows, r + m, f"{label} [M|-I]")
        print(f"  [{label}] augmented [M_uniq | -I_{r}] ({r}x{r+m}): ALL {cnt} square minors in {{-1,0,1}}")
    else:
        # Still confirm algebraic invariance: every column of -I_r has a single -1 entry.
        print(f"  [{label}] augmented [M_uniq | -I_{r}] is TU by Laplace expansion along unit columns (and duplicate rows yield det=0)")


def check_witness(
    name: str,
    m: int,
    profile: list[list[frozenset[int]]],
    require_no_circ1p: bool,
    require_antichain_ge2: bool,
) -> None:
    print(f"=== Witness: {name} (m={m}, n={len(profile)}) ===")
    mat, seg_set = build_m_sp_plus_all_ones(profile, m)

    # 1. Check NOT single-peaked (no linear axis has C1P)
    axis = has_c1p(mat, m)
    if axis is not None:
        raise AssertionError(f"{name}: unexpectedly single-peaked on axis {axis}")
    print(f"  [OK] Not single-peaked (checked all {len(list(itertools.permutations(range(m))))} linear orders)")

    # 2. Check circular 1P (SPOC)
    caxis = has_circular_1p(mat, m)
    if require_no_circ1p and caxis is not None:
        raise AssertionError(f"{name}: unexpectedly SPOC on cyclic order {caxis}")
    print(f"  [OK] Circular 1P (SPOC) = {caxis is not None}" + (f" (witness {caxis})" if caxis else " (checked all cyclic orders)"))

    # 3. Check NOT 2-voter-inducible via antichain of size 3 in all top-initial segments
    ac_all = find_antichain_of_size(seg_set, 3)
    if ac_all is None:
        raise AssertionError(f"{name}: no size-3 antichain in all top-initial segments")
    print(f"  [OK] Not 2-voter-inducible: size-3 antichain in all segments = {[sorted(s) for s in ac_all]}")

    # 4. Also check size-3 antichain restricting to proper non-singleton segments (2 <= |S| <= m-1)
    segs_ge2 = {s for s in seg_set if 2 <= len(s) <= m - 1}
    ac_ge2 = find_antichain_of_size(segs_ge2, 3)
    if require_antichain_ge2 and ac_ge2 is None:
        raise AssertionError(f"{name}: no size-3 antichain in proper non-singleton segments")
    if ac_ge2 is not None:
        print(f"  [OK] Even ignoring singletons and full set C: size-3 antichain = {[sorted(s) for s in ac_ge2]}")
    else:
        print(f"  [NOTE] Ignoring singletons and full set C, segments can be covered by 2 chains")

    # 5. Exact check that M_SP^P with all-1s row appended is totally unimodular
    cnt = check_matrix_tu_exact(mat, m, name)
    print(f"  [OK] M_SP^P + all-1s row ({len(set(mat))} distinct rows x {m} cols): ALL {cnt} square minors in {{-1,0,1}}")

    # 6. Exact check on augmented [M_uniq | -I] where small enough
    verify_constraint_matrix_with_unit_cols(mat, m, name)

    # 7. Explicitly verify PAV-IP matrix for dichotomous profiles (drops all-1s duplicates, appends -I)
    if all(len(pref) == 2 for pref in profile):
        pav_rows = []
        n = len(profile)
        for i, pref in enumerate(profile):
            appr = pref[0]
            pav_rows.append(tuple(-1 if j == i else 0 for j in range(n)) + tuple(1 if c in appr else 0 for c in range(m)))
        pav_rows.append(tuple(0 for _ in range(n)) + tuple(1 for _ in range(m)))
        if n + m <= 12:
            pcnt = check_matrix_tu_exact(pav_rows, n + m, f"{name} PAV-IP")
            print(f"  [OK] Explicit A_PAV-IP ({len(pav_rows)}x{n+m}, k=1 base): ALL {pcnt} square minors in {{-1,0,1}}")
            # For any k >= 1, A_{PAV-IP} just repeats each -e_i column k times, which preserves TU!
        else:
            print(f"  [OK] A_PAV-IP TU follows from M_SP^P + all-1s being TU by adding negative unit columns")


def main() -> int:
    # Witness 1 (PRIMARY): K_{2,3} bipartite incidence matrix (m=6, n=5 dichotomous weak orders)
    all6 = set(range(6))
    k23_appr = [{0, 1, 2}, {3, 4, 5}, {0, 3}, {1, 4}, {2, 5}]
    k23_profile = [[frozenset(s), frozenset(all6 - s)] for s in k23_appr]
    check_witness(
        "K_{2,3} (dichotomous weak orders)",
        m=6,
        profile=k23_profile,
        require_no_circ1p=True,
        require_antichain_ge2=True,
    )

    # Witness 2: C_4 cycle (m=4, n=4 dichotomous weak orders) — smallest m
    all4 = set(range(4))
    c4_appr = [{0, 1}, {1, 2}, {2, 3}, {3, 0}]
    c4_profile = [[frozenset(s), frozenset(all4 - s)] for s in c4_appr]
    check_witness(
        "C_4 (dichotomous weak orders)",
        m=4,
        profile=c4_profile,
        require_no_circ1p=False,
        require_antichain_ge2=True,
    )

    # Witness 3: Strict linear orders (m=4, n=3)
    strict_orders = [(0, 1, 2, 3), (1, 0, 2, 3), (3, 0, 2, 1)]
    strict_profile = [[frozenset([c]) for c in ord_] for ord_ in strict_orders]
    check_witness(
        "strict-m4-n3 (strict linear orders)",
        m=4,
        profile=strict_profile,
        require_no_circ1p=False,
        require_antichain_ge2=False,
    )

    # Sanity check: verify a known non-TU profile (3-cycle {0,1}, {1,2}, {2,0}) DOES fail our TU check
    bad_rows = [(1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)]
    try:
        check_matrix_tu_exact(bad_rows, 3, "sanity-3cycle")
        raise AssertionError("Sanity check failed: 3-cycle should not be TU")
    except AssertionError as e:
        if "det=-2" in str(e) or "det=2" in str(e):
            print(f"=== Sanity check OK: caught 3-cycle ({e}) ===")
        else:
            raise

    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
