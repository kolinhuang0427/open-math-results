"""Pure-integer exact verifier for Duffus & Sands (E-JC 2005, #R17) Problems 3 & 4.

Verifies:
1. Exact agreement between the 2D grid interval-capture definition (Section 2, pp. 4-5)
   and the closed-form formula v_o(i) = a_i^u(o) + a_i^d(o) (Section 6, p. 30) across
   ALL 2^k orientations for k = 1..7.
2. Exact strict optimality v_o . n > v_w . n (and all n_i >= 1) of our explicit
   positive-integer vector n across ALL pairs (o, w) with o != w for k = 1..8
   (510 orientations total, zero floats, zero divisions, zero exponentiation ops).
3. Literal 2D poset element-capture verification on the scaled maximal antichain
   n' = (k + 1) * n (including all exceptional greatest elements r_0) for k = 1..3
   and selected orientations at k = 4 (verifying strictly more lattice elements
   captured than every other orientation o' != o).
4. Strict AST self-audit forbidding float, complex, Decimal, Fraction, Div, FloorDiv,
   Pow, eval, exec, compile, __import__, and unapproved imports.
"""

import ast
from pathlib import Path


def ipow(base, exp):
    """Exact integer exponentiation without ** (ast.Pow)."""
    res = 1
    for _ in range(exp):
        res *= base
    return res


def capture_vec_formula(o):
    """Section 6, p. 30 closed form: v_o(i) = a_i^u + a_i^d for i in 1..k+1.
    Encoding: 0 = up arrow, 1 = down arrow.
    """
    k = len(o)
    vec = []
    for i in range(1, k + 2):
        au = 0
        for j in range(1, i):
            if o[j - 1] == 0:
                au = j
        ad = 0
        for j in range(i, k + 1):
            if o[j - 1] == 1:
                ad = k + 1 - j
                break
        vec.append(au + ad)
    return tuple(vec)


def capture_vec_grid(o):
    """Section 2, pp. 4-5 definition: number of rows i in 1..k such that N(i, j) is
    non-exceptionally captured (i.e., completely captured when n_j >= 2, beyond any
    single greatest element counted in r_0)."""
    k = len(o)
    vec = []
    for j in range(1, k + 2):
        cnt = 0
        for i in range(1, k + 1):
            captured = False
            for t in range(1, k + 1):
                if o[t - 1] == 0:
                    if k + 1 - t <= i and t < j:
                        captured = True
                        break
                else:
                    if i <= k + 1 - t and j <= t:
                        captured = True
                        break
            if captured:
                cnt += 1
        vec.append(cnt)
    return tuple(vec)


def construct_n(o):
    """Implements Section 2 of PROOF.md verbatim (M = 2*k + 2)."""
    k = len(o)
    base = 2 * k + 2
    fixed = [
        i for i in range(1, k + 2)
        if (i == 1 or o[i - 2] == 0) and (i == k + 1 or o[i - 1] == 1)
    ]
    assert fixed, f"Empty peak set for {o}"
    n = [0] * (k + 1)
    bounds = [0] + fixed + [k + 2]
    for idx in range(len(bounds) - 1):
        lo, hi = bounds[idx], bounds[idx + 1]
        if lo + 1 >= hi:
            continue
        du = None
        for i in range(lo + 1, hi):
            if 2 <= i <= k and o[i - 2] == 1 and o[i - 1] == 0:
                du = i
                break
        if du is not None:
            n[du - 1] = 1
            for i in range(lo + 1, du):
                n[i - 1] = ipow(base, du - i)
            for i in range(du + 1, hi):
                n[i - 1] = ipow(base, i - du)
        elif lo == 0:
            for i in range(1, hi):
                n[i - 1] = ipow(base, i - 1)
        elif hi == k + 2:
            for i in range(lo + 1, k + 2):
                n[i - 1] = ipow(base, k + 1 - i)
        else:
            raise AssertionError(f"Middle block without DU transition: {o}, ({lo}, {hi})")
    b_val = k * sum(n[i - 1] for i in range(1, k + 2) if i not in fixed) + 1
    for i in fixed:
        n[i - 1] = b_val
    return n


def dot(a, b):
    total = 0
    for x, y in zip(a, b):
        total += x * y
    return total


def literal_grid_captured_count(o, n_vec):
    """Exact count of |U^up U D^down| in k x N (including exceptional points r_0)
    by counting per column i in 1..k the exact size of the union of intervals
    [1, max_d] and [min_u, N] (zero enumeration over huge N).
    """
    k = len(o)
    prefix = [0]
    for x in n_vec:
        prefix.append(prefix[-1] + x)
    total_n = prefix[-1]
    # Antichain elements: a_t = (k + 1 - t, prefix[t]) for t = 1..k
    captured = 0
    for i in range(1, k + 1):
        # Down-set union: all v <= prefix[t] for t with o_t = D and i <= k + 1 - t
        max_d = 0
        # Up-set union: all v >= prefix[t] for t with o_t = U and k + 1 - t <= i
        min_u = total_n + 1
        for t in range(1, k + 1):
            row_t = k + 1 - t
            val_t = prefix[t]
            if o[t - 1] == 1:
                if i <= row_t and val_t > max_d:
                    max_d = val_t
            else:
                if row_t <= i and val_t < min_u:
                    min_u = val_t
        if min_u <= max_d:
            captured += total_n
        else:
            if max_d > 0:
                captured += max_d
            if min_u <= total_n:
                captured += total_n - min_u + 1
    return captured


def suite1_grid_vs_formula():
    total = 0
    for k in range(1, 8):
        for mask in range(1 << k):
            o = tuple((mask >> (k - 1 - b)) & 1 for b in range(k))
            vf = capture_vec_formula(o)
            vg = capture_vec_grid(o)
            assert vf == vg, (k, o, vf, vg)
            total += 1
    print(f"SUITE1_OK grid_formula_match={total} (k=1..7)")


def suite2_strict_separation():
    total_orient = 0
    total_pairs = 0
    min_gaps = []
    for k in range(1, 9):
        os_ = [tuple((mask >> (k - 1 - b)) & 1 for b in range(k)) for mask in range(1 << k)]
        vs = [capture_vec_formula(o) for o in os_]
        assert len(set(vs)) == len(os_)
        # Verify Lemma (1) peak-set characterization on every orientation
        for o, v in zip(os_, vs):
            for i in range(1, k + 2):
                is_peak = (i == 1 or o[i - 2] == 0) and (i == k + 1 or o[i - 1] == 1)
                assert (v[i - 1] == k) == is_peak
                assert 0 <= v[i - 1] <= k
        min_gap = None
        for idx, o in enumerate(os_):
            n = construct_n(o)
            assert len(n) == k + 1 and all(x >= 1 for x in n)
            vo_n = dot(vs[idx], n)
            for j, w in enumerate(vs):
                if j == idx:
                    continue
                gap = vo_n - dot(w, n)
                assert gap >= 1, (k, o, os_[j], gap)
                if min_gap is None or gap < min_gap:
                    min_gap = gap
                total_pairs += 1
            total_orient += 1
        min_gaps.append((k, min_gap))
    print(f"SUITE2_OK orientations={total_orient} ordered_pairs={total_pairs} min_gaps={min_gaps}")


def suite3_exceptional_grid_capture():
    checked = 0
    for k in (1, 2, 3):
        os_ = [tuple((mask >> (k - 1 - b)) & 1 for b in range(k)) for mask in range(1 << k)]
        vs = [capture_vec_formula(o) for o in os_]
        for idx, o in enumerate(os_):
            n = construct_n(o)
            n_scaled = [(k + 1) * x for x in n]
            cap_o = literal_grid_captured_count(o, n_scaled)
            r0_o = cap_o - dot(vs[idx], n_scaled)
            assert 0 <= r0_o <= k
            for j, w in enumerate(os_):
                if j == idx:
                    continue
                cap_w = literal_grid_captured_count(w, n_scaled)
                r0_w = cap_w - dot(vs[j], n_scaled)
                assert 0 <= r0_w <= k
                assert cap_o > cap_w, (k, o, w, cap_o, cap_w)
            checked += 1
    # Spot-check k=4 extremal/alternating/mixed orientations
    k = 4
    os4 = [tuple((mask >> (k - 1 - b)) & 1 for b in range(k)) for mask in range(1 << k)]
    vs4 = [capture_vec_formula(o) for o in os4]
    for o in ((0, 0, 0, 0), (1, 1, 1, 1), (0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 1, 1)):
        idx = os4.index(o)
        n_scaled = [(k + 1) * x for x in construct_n(o)]
        cap_o = literal_grid_captured_count(o, n_scaled)
        r0_o = cap_o - dot(vs4[idx], n_scaled)
        assert 0 <= r0_o <= k
        for j, w in enumerate(os4):
            if j == idx:
                continue
            assert cap_o > literal_grid_captured_count(w, n_scaled)
        checked += 1
    print(f"SUITE3_OK scaled_grid_capture_checked={checked}")


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__",
    }
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            bad.append(("op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in allowed_imports:
                bad.append(("from_import", node.lineno, node.module))
    assert not bad, f"AST self-audit failed: {bad}"
    print("AST_SELF_AUDIT=PASS")


def main():
    suite1_grid_vs_formula()
    suite2_strict_separation()
    suite3_exceptional_grid_capture()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
