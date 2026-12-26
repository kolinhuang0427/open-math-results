"""Pure-integer verifier for equality in Eq. (10) of Quistorff (2003), E-JC 10 #N6."""

import ast
from pathlib import Path


def ast_self_audit(script_path: Path) -> None:
    tree = ast.parse(script_path.read_text(encoding="utf-8"), filename=str(script_path))
    allowed_imports = {"ast", "pathlib"}
    banned_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "math",
        "cmath",
        "decimal",
        "fractions",
        "eval",
        "exec",
        "compile",
        "__import__",
        "pow",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in allowed_imports:
                raise AssertionError(f"Disallowed import-from: {node.module}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Disallowed name: {node.id}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in (
            "float",
            "complex",
        ):
            raise AssertionError(f"Disallowed numeric literal: {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if type(node.op).__name__ in ("Div", "FloorDiv", "Pow"):
                raise AssertionError(f"Disallowed operator: {type(node.op).__name__}")
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(f"Disallowed attribute: {node.attr}")


def exact_div(num: int, den: int) -> int:
    q, r = divmod(num, den)
    assert r == 0, f"Non-exact division: {num} by {den} (rem {r})"
    return q


def neg1_sign(t: int) -> int:
    return 1 if (t & 1) == 0 else -1


def lee_dist(r: int, s: int, q: int) -> int:
    d = r - s if r >= s else s - r
    return d if d <= q - d else q - d


def pairwise_lee_sum_from_counts(counts: list[int], q: int) -> int:
    total = 0
    for r in range(q):
        cr = counts[r]
        if cr == 0:
            continue
        for s in range(r + 1, q):
            cs = counts[s]
            if cs != 0:
                total += cr * cs * lee_dist(r, s, q)
    return total


def transform_z(counts: list[int], q: int) -> list[int]:
    m = exact_div(q - 1, 2)
    z_vals = []
    for j in range(q):
        acc = 0
        idx = j
        for t in range(q):
            acc += neg1_sign(t) * counts[idx]
            idx += m
            if idx >= q:
                idx -= q
        z_vals.append(acc)
    return z_vals


def n_lee(q: int, u: int) -> int:
    if u == 0 or u == 1:
        return 0
    if (u & 1) == 1:
        return exact_div(u * u - 1, 8) * q
    return exact_div(u * (u - 2), 8) * q + exact_div(u, 2) * (q >> 1)


def eq10_rhs(q: int, u: int) -> int:
    a, b = divmod(u, q)
    pb = n_lee(q, b)
    return a * (u + b) * exact_div(q * q - 1, 8) + pb


def closed_form_rhs(q: int, u: int) -> int:
    a, b = divmod(u, q)
    if (b & 1) == 0:
        min_z2 = q * a * a + 2 * a * b + 2 * b
    else:
        min_z2 = q * (a * a + 1) + 2 * a * b
    return exact_div(q * u * u - min_z2, 8)


def claim3_bound(q: int, u: int) -> int:
    p = u & 1
    s = exact_div(u - q * p, 2)
    x0, r0 = divmod(s, q)
    lo = p + 2 * x0
    hi = lo + 2
    return (q - r0) * lo * lo + r0 * hi * hi


def thm6_witness_counts(q: int, u: int) -> list[int]:
    a, b = divmod(u, q)
    counts = [a] * q
    for j in range(b):
        pos, _ = divmod(j * q, b)
        counts[pos] += 1
    return counts


def floor_wyner_graham(q: int, u: int) -> int:
    assert (q & 1) == 1
    res, _ = divmod(u * u * (q * q - 1), 8 * q)
    return res


def brute_force_max(q: int, u: int) -> tuple[int, int]:
    """Enumerate every multiplicity vector c in Z>=0^q summing to u."""
    best = -1
    seen = 0
    counts = [0] * q

    def rec(idx: int, rem: int) -> None:
        nonlocal best, seen
        if idx == q - 1:
            counts[idx] = rem
            seen += 1
            val = pairwise_lee_sum_from_counts(counts, q)
            z_vals = transform_z(counts, q)
            assert sum(z_vals) == u
            for z in z_vals:
                assert ((z - u) & 1) == 0
            z2 = sum(z * z for z in z_vals)
            assert z2 == q * u * u - 8 * val
            assert z2 >= claim3_bound(q, u)
            if val > best:
                best = val
            return
        for c in range(rem + 1):
            counts[idx] = c
            rec(idx + 1, rem - c)

    rec(0, u)
    return best, seen


def check_alpha_identity(q: int) -> None:
    m = exact_div(q - 1, 2)
    alphas = [0] * q
    for h in range(q):
        acc = 0
        for t in range(q):
            tp = t + h
            if tp >= q:
                tp -= q
            acc += neg1_sign(t + tp)
        expected = neg1_sign(h) * (q - 2 * h)
        assert acc == expected, f"alpha mismatch q={q}, h={h}: {acc} != {expected}"
        alphas[h] = acc
    for r in range(q):
        for s in range(q):
            diff = (s - r) % q
            found_h = -1
            for h in range(q):
                if (m * h) % q == diff:
                    assert found_h == -1
                    found_h = h
            assert found_h != -1
            d = lee_dist(r, s, q)
            assert alphas[found_h] == q - 4 * d, (
                f"coeff mismatch q={q}, r={r}, s={s}: {alphas[found_h]} != {q - 4 * d}"
            )


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    print("AST_SELF_AUDIT=PASS")

    # 1. Exhaustive verification of alpha_h and coeff(c_r c_s) = q - 4 d_L(r, s)
    for q in range(3, 26, 2):
        check_alpha_identity(q)
    print("ALPHA_IDENTITY_OK: odd q in [3..25]")

    # 2. Algebraic agreement: Claim 3 bound == closed form == Eq. (10) RHS, and
    #    Theorem 6 explicit witness achieves equality for all tested (q, u).
    checked_pairs = 0
    for q in range(3, 52, 2):
        for u in range(0, 4 * q + 6):
            rhs = eq10_rhs(q, u)
            cf = closed_form_rhs(q, u)
            c3 = claim3_bound(q, u)
            assert rhs == cf, f"rhs != cf at q={q}, u={u}: {rhs} vs {cf}"
            assert c3 == q * u * u - 8 * rhs, f"c3 mismatch at q={q}, u={u}"
            w = thm6_witness_counts(q, u)
            assert sum(w) == u
            assert pairwise_lee_sum_from_counts(w, q) == rhs
            z_w = transform_z(w, q)
            assert sum(z_w) == u
            assert sum(z * z for z in z_w) == c3
            checked_pairs += 1
    print(f"ALGEBRAIC_AND_WITNESS_OK: {checked_pairs} pairs (odd q=3..51, u=0..4q+5)")

    # 3. Exhaustive brute-force maximization over ALL multiplicity vectors
    #    (plus Claims 1, 2, 3 checked on every single vector!)
    ranges = [
        (3, range(0, 16)),
        (5, range(0, 13)),
        (7, range(0, 11)),
        (9, range(0, 7)),
    ]
    total_vectors = 0
    for q, u_range in ranges:
        for u in u_range:
            best, seen = brute_force_max(q, u)
            rhs = eq10_rhs(q, u)
            assert best == rhs, f"BRUTE FAIL q={q}, u={u}: {best} != {rhs}"
            total_vectors += seen
    print(f"BRUTE_FORCE_OK: {total_vectors} multiplicity vectors across q=3,5,7,9")

    # 4. Paper explicit examples (p. 7) & strict improvement over floor(Q_q^L(u)) for u > q
    assert eq10_rhs(3, 5) == 8
    assert floor_wyner_graham(3, 5) == 8
    assert n_lee(3, 5) == 9
    assert eq10_rhs(3, 8) == 21
    assert floor_wyner_graham(3, 8) == 21
    assert n_lee(3, 8) == 22

    # q = 11, u = 16 (a = 1, b = 5): P_11^L(16) = 348 < 349 = floor(Q_11^L(16))
    p_11_16 = eq10_rhs(11, 16)
    wg_11_16 = floor_wyner_graham(11, 16)
    assert p_11_16 == 348
    assert wg_11_16 == 349
    assert p_11_16 < wg_11_16
    w_11_16 = thm6_witness_counts(11, 16)
    assert pairwise_lee_sum_from_counts(w_11_16, 11) == 348
    print(f"EXAMPLES_OK: P_3^L(5)=8<9, P_3^L(8)=21<22, P_11^L(16)={p_11_16}<{wg_11_16}=floor(Q_11^L(16))")


if __name__ == "__main__":
    main()
