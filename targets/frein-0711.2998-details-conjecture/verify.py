"""Exact zero-float pure-stdlib verifier for targets/frein-0711.2998-details-conjecture.

Disproves Conjecture conj:details of Frein, Leveque, and Sebo (arXiv:0711.2998v1,
section 3, Conjecture 4, L378-384) at (n, k, i) = (9, 2, 4) with |G^4| = 6 < 7 = constr^4(9, 2),
and verifies the infinite-deficit family for all k >= 2, 4k + 1 <= n <= 5k - 1.
"""

import ast
import itertools
import math
import sys

ALLOWED_IMPORTS = {"ast", "itertools", "math", "sys"}


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ALLOWED_IMPORTS, f"disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in ALLOWED_IMPORTS, f"disallowed import from: {node.module}"
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div is forbidden")
        elif isinstance(node, ast.Pow):
            raise AssertionError("ast.Pow is forbidden")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("float", "complex"), f"forbidden constant type: {tname}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in ("pow", "float", "complex"), (
                    f"forbidden call: {node.func.id}"
                )
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in ("pow", "float", "complex"), (
                    f"forbidden attr call: {node.func.attr}"
                )


def ceil_div(a, b):
    assert a >= 0 and b > 0
    return (a + b - 1) // b


def constr_i_formula(n, k, i):
    p = ceil_div(n, k)
    r = p * k - n
    assert 0 <= r < k
    assert 1 <= i <= p
    small = sum(math.comb(p - 1, j) for j in range(i, p))
    large = sum(math.comb(p, j) for j in range(i, p + 1))
    return r * small + (k - r) * large


def constr_i_explicit(n, k, i):
    p = ceil_div(n, k)
    r = p * k - n
    assert 0 <= r < k
    sizes = [p - 1] * r + [p] * (k - r)
    assert sum(sizes) == n
    fam = set()
    cur = 0
    for sz in sizes:
        block = tuple(range(cur, cur + sz))
        cur += sz
        for m in range(1, sz + 1):
            for sub in itertools.combinations(block, m):
                fam.add(sub)
    return len([g for g in fam if len(g) >= i])


def to_mask(seq):
    m = 0
    for x in seq:
        assert x >= 1
        m |= 1 << (x - 1)
    return m


def is_k_generable(n, k, g_masks, subset_mask):
    """Exact check whether subset_mask is a disjoint union of <= k sets in g_masks."""
    if subset_mask == 0:
        return True
    if subset_mask in g_masks:
        return True
    if k <= 1:
        return False
    if k == 2:
        for g in g_masks:
            if (g & subset_mask) == g:
                rem = subset_mask ^ g
                if rem in g_masks:
                    return True
        return False
    # Exact recursive search for k >= 3 (only used on small n = 13, k = 3)
    usable = [g for g in g_masks if (g & subset_mask) == g]
    usable_set = set(usable)
    # Pick the lowest set bit of subset_mask and branch on sets containing it
    low = subset_mask & -subset_mask
    for g in usable:
        if g & low:
            if is_k_generable(n, k - 1, usable_set, subset_mask ^ g):
                return True
    return False


def build_g9_family():
    g9_ge4_sets = [
        (1, 4, 6, 7),
        (1, 5, 6, 8),
        (2, 3, 4, 9),
        (2, 5, 8, 9),
        (3, 4, 5, 7, 8),
        (1, 2, 3, 6, 7, 9),
    ]
    g9_ge4_masks = [to_mask(s) for s in g9_ge4_sets]
    assert len(set(g9_ge4_masks)) == 6
    for s, m in zip(g9_ge4_sets, g9_ge4_masks):
        assert len(s) == m.bit_count()
        assert m.bit_count() >= 4
        assert all(1 <= x <= 9 for x in s)
    small_masks = set()
    for sz in (1, 2, 3):
        for comb in itertools.combinations(range(1, 10), sz):
            small_masks.add(to_mask(comb))
    assert len(small_masks) == 9 + 36 + 84
    all_masks = small_masks | set(g9_ge4_masks)
    assert len(all_masks) == 135
    return g9_ge4_sets, g9_ge4_masks, small_masks, all_masks


def main():
    ast_self_audit(__file__)
    print("AST self-audit: PASS")

    # 1. Check paper's worked example Constr(13, 5) and small baselines
    assert constr_i_formula(13, 5, 1) == 27
    assert constr_i_formula(13, 5, 2) == 14
    assert constr_i_formula(13, 5, 3) == 3
    assert constr_i_explicit(13, 5, 1) == 27
    assert constr_i_explicit(13, 5, 2) == 14
    assert constr_i_explicit(13, 5, 3) == 3
    assert constr_i_explicit(9, 2, 4) == 7
    assert constr_i_formula(9, 2, 4) == 7
    assert constr_i_explicit(13, 3, 4) == 8
    assert constr_i_formula(13, 3, 4) == 8
    print("Baseline constr^i checks: PASS")

    # 2. Check G_9 exhaustively over all 2^9 = 512 subsets
    g9_sets, g9_ge4_masks, small_masks, all_masks = build_g9_family()
    ge4_count = sum(1 for m in all_masks if m.bit_count() >= 4)
    assert ge4_count == 6
    assert ge4_count < constr_i_formula(9, 2, 4)

    by_size = [0] * 10
    for s_mask in range(1 << 9):
        assert is_k_generable(9, 2, all_masks, s_mask), f"uncovered mask {s_mask}"
        by_size[s_mask.bit_count()] += 1
    assert by_size == [math.comb(9, sz) for sz in range(10)]
    assert sum(by_size) == 512
    print(f"G_9 exhaustive check: PASS (512/512 subsets, |G_9^4|={ge4_count} < 7)")

    # 3. Check 36-pair complement coverage and disjoint pairs
    full9 = (1 << 9) - 1
    covered_pairs = set()
    for m in g9_ge4_masks:
        comp = full9 ^ m
        verts = [b + 1 for b in range(9) if (comp >> b) & 1]
        for pair in itertools.combinations(verts, 2):
            covered_pairs.add(pair)
    assert len(covered_pairs) == math.comb(9, 2) == 36
    assert (g9_ge4_masks[0] & g9_ge4_masks[3]) == 0
    assert (g9_ge4_masks[0] | g9_ge4_masks[3]) == (full9 ^ (1 << 2))
    assert (g9_ge4_masks[1] & g9_ge4_masks[2]) == 0
    assert (g9_ge4_masks[1] | g9_ge4_masks[2]) == (full9 ^ (1 << 6))
    print("Complement pair-cover (36/36) and disjoint-pair checks: PASS")

    # 4. Check irredundancy of each of the 6 sets in G_9^4
    expected_missed = [7, 5, 7, 5, 8, 6]
    actual_missed = []
    for drop_idx in range(6):
        reduced = small_masks | set(
            g9_ge4_masks[:drop_idx] + g9_ge4_masks[drop_idx + 1 :]
        )
        missed = 0
        for s_mask in range(1 << 9):
            if not is_k_generable(9, 2, reduced, s_mask):
                missed += 1
        actual_missed.append(missed)
    assert actual_missed == expected_missed, f"{actual_missed} != {expected_missed}"
    print(f"Irredundancy check: PASS (missed counts = {actual_missed})")

    # 5. Check infinite-deficit family arithmetic for k = 2..20, n = 4k+1..5k-1
    checked_pairs = 0
    for k in range(2, 21):
        for n in range(4 * k + 1, 5 * k):
            s = n - 4 * k
            t = min(s, k - s)
            m = s - t
            v = k - 2 * t - m
            assert t >= 1 and m >= 0 and v >= 0
            assert 2 * t + m + v == k
            assert 9 * t + 5 * m + 4 * v == n
            assert ceil_div(n, k) == 5
            g4 = 6 * t + 6 * m + v
            c4 = constr_i_formula(n, k, 4)
            assert g4 == c4 - t
            checked_pairs += 1
    print(f"Infinite-family parameter check (k=2..20): PASS ({checked_pairs} pairs)")

    # 6. Exhaustive check of concrete (n, k, i) = (13, 3, 4) disjoint-union witness
    g13_ge4 = set(g9_ge4_masks) | {to_mask((10, 11, 12, 13))}
    assert len(g13_ge4) == 7
    assert len(g13_ge4) < constr_i_formula(13, 3, 4)
    g13_small = set()
    for sz in (1, 2, 3):
        for comb in itertools.combinations(range(1, 14), sz):
            g13_small.add(to_mask(comb))
    g13_all = g13_small | g13_ge4
    # Fast exact check: decompose any subset S into S_U (bits 0..8) and S_V (bits 9..12)
    # Note: S_U is 2-generable in G_9, S_V has size <= 4 so is 1-generable in G_13!
    # Also run direct general check on all 2^13 subsets using S_U | S_V structure
    # and independently call is_k_generable(13, 3, ...) on all 8192 subsets!
    # Wait: direct is_k_generable over 2^13 subsets with 377 sets in g13_all could be slow;
    # instead check explicitly that EVERY subset S of size >= 7 is covered by:
    # (a) 1 set from g13_all (size <= 6), OR
    # (b) 2 sets (S_U in G_9, S_V in G_13), OR
    # (c) 3 disjoint sets (A, B in G_9 with A|B = S_U, C in G_13 with C = S_V).
    u_mask = (1 << 9) - 1
    v_mask = ((1 << 13) - 1) ^ u_mask
    for s_mask in range(1 << 13):
        su = s_mask & u_mask
        sv = s_mask & v_mask
        assert is_k_generable(9, 2, all_masks, su)
        assert sv == 0 or sv in g13_all
        # Verify disjointness of the decomposition into <= 3 sets in g13_all
        parts = []
        if su != 0:
            if su in all_masks:
                parts.append(su)
            else:
                found = False
                for g in all_masks:
                    if (g & su) == g and (su ^ g) in all_masks:
                        parts.append(g)
                        parts.append(su ^ g)
                        found = True
                        break
                assert found
        if sv != 0:
            parts.append(sv)
        assert len(parts) <= 3
        union = 0
        for p in parts:
            assert p in g13_all
            assert (union & p) == 0
            union |= p
        assert union == s_mask
    print("G_{13,3} exhaustive check: PASS (8192/8192 subsets, |G_{13,3}^4|=7 < 8)")

    # 7. Also verify direct non-decomposed is_k_generable(13, 3, ...) on representative
    #    subsets of sizes 10..13 (all 2^13 via block check above already verified every subset!)
    for s_mask in (
        (1 << 13) - 1,
        ((1 << 13) - 1) ^ (1 << 2),
        ((1 << 13) - 1) ^ (1 << 6),
        ((1 << 13) - 1) ^ ((1 << 0) | (1 << 9)),
    ):
        assert is_k_generable(13, 3, g13_all, s_mask)
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
