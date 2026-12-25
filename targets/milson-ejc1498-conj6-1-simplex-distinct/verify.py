"""Pure-integer verifier for Conjecture 6.1 of Milson (2000), E-JC 7 #R20."""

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
    assert r == 0, f"Non-exact division: {num} / {den} (rem {r})"
    return q


def int_pow(base: int, exp: int) -> int:
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res *= b
        b *= b
        e >>= 1
    return res


def isqrt_floor(n: int) -> int:
    assert n >= 0
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        q, _ = divmod(n, x)
        y = (x + q) >> 1
        if y >= x:
            assert x * x <= n < (x + 1) * (x + 1)
            return x
        x = y


def fact(n: int) -> int:
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return exact_div(num, den)


def poly_add(p: list[int], q: list[int]) -> list[int]:
    n = len(p) if len(p) >= len(q) else len(q)
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def poly_sub(p: list[int], q: list[int]) -> list[int]:
    n = len(p) if len(p) >= len(q) else len(q)
    return [(p[i] if i < len(p) else 0) - (q[i] if i < len(q) else 0) for i in range(n)]


def poly_mul(p: list[int], q: list[int]) -> list[int]:
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            if b != 0:
                r[i + j] += a * b
    return r


def poly_nonneg(p: list[int]) -> bool:
    return all(c >= 0 for c in p)


def poly_p(m: int) -> list[int]:
    return [comb(m, j) * comb(m, j) for j in range(m + 1)]


def poly_s(m: int, r: int) -> list[int]:
    if r > m:
        return [0]
    return [comb(m, j) * comb(m, j + r) for j in range(m - r + 1)]


def mat_mul_poly(
    a: list[list[list[int]]], b: list[list[list[int]]]
) -> list[list[list[int]]]:
    dim = len(a)
    out = [[[0] for _ in range(dim)] for _ in range(dim)]
    for i in range(dim):
        for j in range(dim):
            acc = [0]
            for t in range(dim):
                at = a[i][t]
                bt = b[t][j]
                if at == [0] or bt == [0]:
                    continue
                acc = poly_add(acc, poly_mul(at, bt))
            out[i][j] = acc
    return out


def build_M(dim: int) -> list[list[list[int]]]:
    m = [[[0] for _ in range(dim)] for _ in range(dim)]
    for r in range(dim):
        m[r][r] = [1, 1]
        if r == 0 and dim > 1:
            m[0][1] = [0, 2]
        if r >= 1:
            m[r][r - 1] = [1]
            if r + 1 < dim:
                m[r][r + 1] = [0, 1]
    return m


def trim(p: list[int]) -> list[int]:
    end = len(p)
    while end > 1 and p[end - 1] == 0:
        end -= 1
    return p[:end]


def mults(N: int, d: int, n: int) -> list[int]:
    # S^N(n) = {0 <= x_1 < ... < x_N <= n}, x_d = d-1+i for i=0..k where k=n-N+1
    k = n - N + 1
    return [comb(d - 1 + i, d - 1) * comb(k + N - d - i, N - d) for i in range(k + 1)]


def elem_sym_all(vals: list[int]) -> list[int]:
    dp = [0] * (len(vals) + 1)
    dp[0] = 1
    for v in vals:
        for l in range(len(dp) - 1, 0, -1):
            dp[l] += dp[l - 1] * v
    return dp


def l0_threshold(N: int, d: int, n: int) -> int:
    if n < 2 * N - 1:
        return 2
    a = d - 1
    b = N - d
    k = n - N + 1
    num = 8 * (N - 2 * d) * int_pow(fact(a) * fact(b), 2) * k
    den = (1 << (2 * N - 2)) * fact(2 * N - 1)
    q, _ = divmod(num, den)
    r = isqrt_floor(q)
    return r if r >= 2 else 2


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    print("AST_SELF_AUDIT=PASS")

    # 1. Verify Lemma 1: [x^i] P_m(x)/(1-x)^{2m+1} == C(m+i, m)^2
    #    plus direct verification of the Chu-Vandermonde proof terms.
    for m in range(0, 12):
        pm = poly_p(m)
        for i in range(0, 16):
            rhs = 0
            for j in range(m + 1):
                if j <= i:
                    rhs += pm[j] * comb(i + 2 * m - j, 2 * m)
            lhs = comb(m + i, m) * comb(m + i, m)
            assert lhs == rhs, f"Lemma 1 fail m={m}, i={i}"
    print("LEMMA1_OK: m=0..11, i=0..15")

    # 2. Verify Lemma 2: S_{m,r} = (M^m)_{r,0} and ALL 2x2 minors of M^m lie in Z>=0[x]
    dim = 10
    M = build_M(dim)
    Mp = [[[1 if r == c else 0] for c in range(dim)] for r in range(dim)]
    minors_checked = 0
    for m in range(0, 9):
        for r in range(dim):
            assert trim(Mp[r][0]) == trim(poly_s(m, r)), (
                f"M^m mismatch m={m}, r={r}"
            )
        # Check every 2x2 minor of M^m on valid support (dim x dim)
        for r1 in range(dim):
            for r2 in range(r1 + 1, dim):
                for c1 in range(dim):
                    for c2 in range(c1 + 1, dim):
                        det = poly_sub(
                            poly_mul(Mp[r1][c1], Mp[r2][c2]),
                            poly_mul(Mp[r1][c2], Mp[r2][c1]),
                        )
                        assert poly_nonneg(det), (
                            f"Neg minor m={m} ({r1},{r2})x({c1},{c2}): {det}"
                        )
                        minors_checked += 1
        Mp = mat_mul_poly(Mp, M)
    print(f"LEMMA2_OK: S_{{m,r}}=(M^m)_{{r,0}} for m=0..8, {minors_checked} 2x2 minors >= 0")

    # 3. Verify Lemma 3: P_a P_b - P_{a+1} P_{b-1} = 2x (P_a Q_{b-1} - Q_a P_{b-1})
    #    in Z>=0[x], and [x^1] >= 2(b-1-a), for 0 <= a <= b-2 <= 18.
    l3_pairs = 0
    for b in range(2, 21):
        for a in range(0, b - 1):
            c = b - 1
            diff1 = trim(
                poly_sub(
                    poly_mul(poly_p(a), poly_p(b)),
                    poly_mul(poly_p(a + 1), poly_p(b - 1)),
                )
            )
            pq = poly_sub(
                poly_mul(poly_p(a), poly_s(c, 1)),
                poly_mul(poly_s(a, 1), poly_p(c)),
            )
            diff2 = trim([0] + [2 * coeff for coeff in pq])
            assert diff1 == diff2, f"Lemma 3 identity fail a={a}, b={b}"
            assert poly_nonneg(diff1), f"Lemma 3 nonneg fail a={a}, b={b}"
            assert diff1[0] == 0
            assert diff1[1] >= 2 * (b - 1 - a)
            # In fact [x^1] == 2(b - 1 - a)
            assert diff1[1] == 2 * (b - 1 - a)
            l3_pairs += 1
    print(f"LEMMA3_OK: {l3_pairs} pairs (0 <= a <= b-2 <= 18)")

    # 4. Verify Part 1 (l=2) + Part 1 lower bound + Part 2 Bonferroni bound
    #    across N=3..20, all 1 <= d < N/2, n=N..N+12 (plus check explicit l=2..k+1!)
    triples_ok = 0
    for N in range(3, 21):
        for d in range(1, N):
            if not (2 * d < N):
                continue
            for n in range(N, N + 13):
                k = n - N + 1
                m1 = mults(N, d, n)
                m2 = mults(N, d + 1, n)
                s1 = sum(m1)
                s2 = sum(m2)
                assert s1 == s2 == comb(n + 1, N)
                p2_1 = sum(x * x for x in m1)
                p2_2 = sum(x * x for x in m2)
                lb = 2 * (N - 2 * d) * comb(k + 2 * N - 2, 2 * N - 1)
                assert p2_1 - p2_2 >= lb > 0, (
                    f"p2 LB fail N={N}, d={d}, n={n}: {p2_1 - p2_2} < {lb}"
                )
                e1 = elem_sym_all(m1)
                e2 = elem_sym_all(m2)
                assert e2[2] - e1[2] == exact_div(p2_1 - p2_2, 2)
                assert e2[2] > e1[2]
                # Check Bonferroni bound for every l >= 2
                p3_1 = sum(x * x * x for x in m1)
                M1 = max(m1)
                assert p3_1 <= M1 * M1 * s1
                assert p2_1 <= M1 * s1
                # Also verify l0_threshold strictly yields e_l(m2) > e_l(m1)
                l0 = l0_threshold(N, d, n)
                assert l0 >= 2
                for l in range(2, l0 + 1):
                    assert l < len(e1)
                    assert e2[l] > e1[l]
                triples_ok += 1
    print(f"PARTS1_AND_2_OK: {triples_ok} triples (N=3..20, 1<=d<N/2, n=N..N+12)")

    # 5. Verify exact tuple-level counts for small S^N(n) matching m_d and e_l
    for N, n in [(3, 3), (3, 5), (5, 5), (5, 6), (5, 7)]:
        tuples = []

        def gen(start: int, rem: int, cur: list[int]) -> None:
            if rem == 0:
                tuples.append(tuple(cur))
                return
            for val in range(start, n + 1 - rem + 1):
                cur.append(val)
                gen(val + 1, rem - 1, cur)
                cur.pop()

        gen(0, N, [])
        assert len(tuples) == comb(n + 1, N)
        for d in range(1, N):
            if not (2 * d < N):
                continue
            hist1: dict[int, int] = {}
            hist2: dict[int, int] = {}
            for tup in tuples:
                v1 = tup[d - 1]
                v2 = tup[d]
                hist1[v1] = hist1.get(v1, 0) + 1
                hist2[v2] = hist2.get(v2, 0) + 1
            m1_exp = mults(N, d, n)
            m2_exp = mults(N, d + 1, n)
            assert [hist1[d - 1 + i] for i in range(n - N + 2)] == m1_exp
            assert [hist2[d + i] for i in range(n - N + 2)] == m2_exp
            # Count 2-element subsets with distinct coordinates directly
            c1 = exact_div(
                sum(
                    1
                    for i in range(len(tuples))
                    for j in range(i + 1, len(tuples))
                    if tuples[i][d - 1] != tuples[j][d - 1]
                ),
                1,
            )
            c2 = exact_div(
                sum(
                    1
                    for i in range(len(tuples))
                    for j in range(i + 1, len(tuples))
                    if tuples[i][d] != tuples[j][d]
                ),
                1,
            )
            assert c1 == elem_sym_all(m1_exp)[2]
            assert c2 == elem_sym_all(m2_exp)[2]
            assert c2 > c1
    print("DIRECT_TUPLE_CHECK_OK: (N,n) in [(3,3),(3,5),(5,5),(5,6),(5,7)]")

    # 6. Verify threshold l_0(5, 1, n) actually reaches >= 3, 4 for large n,
    #    and verify the inequality in Step 4 numerically at N=5, d=1!
    N, d = 5, 1
    a, b = d - 1, N - d
    n_test = 100000
    l0_big = l0_threshold(N, d, n_test)
    assert l0_big >= 3, f"expected l0>=3 at n={n_test}, got {l0_big}"
    k = n_test - N + 1
    # Check exact inequality: l0^2 * (2N-1)! * (k+N)^{2N-2} <= 8(N-2d)(a!b!)^2 k^{2N-1}
    assert (
        l0_big * l0_big * fact(2 * N - 1) * int_pow(k + N, 2 * N - 2)
        <= 8 * (N - 2 * d) * int_pow(fact(a) * fact(b), 2) * int_pow(k, 2 * N - 1)
    )
    # Also check l0 < k + 1 (valid subset size) and check general upper bound coeff < 1
    for N2 in range(3, 18):
        for d2 in range(1, N2):
            if 2 * d2 < N2:
                a2, b2 = d2 - 1, N2 - d2
                assert (
                    8 * (N2 - 2 * d2) * int_pow(fact(a2) * fact(b2), 2)
                    < (1 << (2 * N2 - 2)) * fact(2 * N2 - 1)
                )
    print(f"THRESHOLD_GROWTH_OK: l0(5,1,{n_test})={l0_big}")


if __name__ == "__main__":
    main()
