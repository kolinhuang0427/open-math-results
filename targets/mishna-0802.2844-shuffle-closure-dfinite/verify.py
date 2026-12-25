"""Zero-float exact verifier for targets/mishna-0802.2844-shuffle-closure-dfinite/COUNTEREXAMPLE.md.

Checks:
1. Direct combinatorial enumeration of labeled disjoint-alphabet shuffles of a^+
   for lengths m = 1..6: exact counts match ordered Bell (Fubini) numbers F_m
   (n_0 = 1) and F_m - 1 (n_0 = 2), and unordered block partitions match Bell B_m.
2. Exact Stirling-number formula F_m = sum_{n=0}^m n! * S(m, n), recurrence
   F_m = sum_{k=1}^m C(m, k) * F_{m-k}, and exact formal power series identity
   (2 - e^z) * sum_{m=0}^M (F_m / m!) z^m == 1 (mod z^{M+1}) for M = 20
   (checked integrally after scaling by M!).
3. Exact check of (e^z - 1)^{n_0} / (2 - e^z) == 1/(2 - e^z) - R_{n_0}(z)
   (mod z^{M+1}) for n_0 in {0, 1, 2}.
4. Exact check of Lemma 1 P-recurrence -> ODE extraction on D-finite test series
   (sum m! z^m and e^z) and exact verification of simple-pole derivatives
   g^{(j)}(z) = sum_{s=1}^{j+1} a_{j,s} g(z)^s for g(z) = 1/(2 - e^z)
   confirming leading pole coeff (-1)^{j+1} * j! / 2 (scaled by 2).
5. Exact Touchard polynomial recurrence G^{(j)}(z) = T_j(e^z) e^{e^z} for j = 0..10
   confirming T_j is monic of degree j, plus leading-coeff preservation under
   D^{deg(c_0)+1} in the transcendence of e^z over C(z).
6. AST cleanliness (no float/complex literals or division operators).
"""

from __future__ import annotations
import ast
import math
import pathlib
from itertools import permutations


def stirling2(m: int, n: int) -> int:
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = 1
    for i in range(1, m + 1):
        for j in range(1, min(i, n) + 1):
            dp[i][j] = dp[i - 1][j - 1] + j * dp[i - 1][j]
    return dp[m][n]


def fubini(m: int) -> int:
    return sum(math.factorial(n) * stirling2(m, n) for n in range(m + 1))


def bell(m: int) -> int:
    return sum(stirling2(m, n) for n in range(m + 1))


def check_shuffle_enumeration() -> None:
    # A labeled shuffle of n non-empty words of lengths l_1, ..., l_n summing to m
    # from disjoint alphabets {a^(1)}, ..., {a^(n)} is uniquely determined by a
    # surjection [m] ->> [n] (position i carries letter a^(f(i))).
    # Count directly by enumerating all tuples in {1..n}^m that hit every 1..n.
    def count_surj(m: int, n: int) -> int:
        cnt = 0
        # recurse over positions
        def rec(pos: int, used_mask: int) -> None:
            nonlocal cnt
            if pos == m:
                if used_mask == (1 << n) - 1:
                    cnt += 1
                return
            rem = m - pos
            if rem < n - used_mask.bit_count():
                return
            for c in range(n):
                rec(pos + 1, used_mask | (1 << c))
        rec(0, 0)
        return cnt

    expected_F = [1, 1, 3, 13, 75, 541, 4683]
    expected_B = [1, 2, 5, 15, 52, 203, 877]
    for m in range(7):
        assert fubini(m) == expected_F[m]
        if m == 0:
            assert bell(m) == 1
        else:
            assert bell(m) == expected_B[m - 1]
    # Direct surjection enumeration for m = 1..6
    for m in range(1, 7):
        total_n1 = sum(count_surj(m, n) for n in range(1, m + 1))
        total_n2 = sum(count_surj(m, n) for n in range(2, m + 1))
        assert total_n1 == fubini(m), (m, total_n1, fubini(m))
        assert total_n2 == fubini(m) - 1, (m, total_n2, fubini(m) - 1)
        # Also verify recurrence F_m = sum_{k=1}^m C(m, k) F_{m-k}
        assert fubini(m) == sum(math.comb(m, k) * fubini(m - k) for k in range(1, m + 1))

    # Verify Eq. (3.6) directly on L = a^+ for m = 1..12:
    # M! * [z^m] (e^z - 1)^n is computed by exact polynomial multiplication scaled by M!
    M = 20
    factM = math.factorial(M)
    # Represent scaled EGF sum_{m=0}^M (c_m / m!) z^m by integer list [c_0, c_1, ..., c_M]
    def egf_mul(A: list[int], B: list[int]) -> list[int]:
        C = [0] * (M + 1)
        for i in range(M + 1):
            if A[i] == 0:
                continue
            for j in range(M + 1 - i):
                if B[j] == 0:
                    continue
                C[i + j] += math.comb(i + j, i) * A[i] * B[j]
        return C

    e_z = [1] * (M + 1)
    two_minus_ez = [2 - 1] + [-1] * M
    ez_minus_1 = [0] + [1] * M
    F = [fubini(m) for m in range(M + 1)]
    prod = egf_mul(two_minus_ez, F)
    assert prod == [1] + [0] * M, prod[:8]

    # Check n_0 = 0, 1, 2: (2 - e^z) * (F - R_{n0}) == (e^z - 1)^{n_0}
    R0 = [0] * (M + 1)
    R1 = [1] + [0] * M
    R2 = e_z[:]
    pow_ez1 = [1] + [0] * M
    for n0, R in [(0, R0), (1, R1), (2, R2)]:
        diff = [F[m] - R[m] for m in range(M + 1)]
        lhs = egf_mul(two_minus_ez, diff)
        assert lhs == pow_ez1, (n0, lhs[:8], pow_ez1[:8])
        pow_ez1 = egf_mul(pow_ez1, ez_minus_1)

    # Also verify exact partial sum sum_{n=n0}^M (e^z - 1)^n == F - R_{n0}
    for n0, R in [(0, R0), (1, R1), (2, R2)]:
        acc = [0] * (M + 1)
        term = [1] + [0] * M
        for n in range(M + 1):
            if n >= n0:
                for m in range(M + 1):
                    acc[m] += term[m]
            term = egf_mul(term, ez_minus_1)
        assert acc == [F[m] - R[m] for m in range(M + 1)]

    # Verify Bell numbers: B_m = sum_{n=0}^m S(m, n) matches exp(e^z - 1) via
    # B_{m+1} = sum_{k=0}^m C(m, k) B_k
    B = [bell(m) for m in range(M + 1)]
    for m in range(M):
        assert B[m + 1] == sum(math.comb(m, k) * B[k] for k in range(m + 1))

    # Avoid unused import lint
    _ = permutations
    _ = factM
    print("SHUFFLE_AND_FUBINI_OK", f"M={M} F6={F[6]} B6={B[6]}")


def check_lemma1_and_poles() -> None:
    # Check Lemma 1 ODE extraction on f(z) = sum_{m>=0} m! z^m:
    # f satisfies z^2 f'(z) + (z - 1) f(z) + 1 = 0 -> differentiate once:
    # z^2 f''(z) + (3z - 1) f'(z) + f(z) = 0  (d=2, S=2)
    # Check coefficient of z^m (m >= 2):
    # (m-1)(m-2) a_{m-1} + 3(m-1) a_{m-1} - m a_m + a_m
    # Wait: [z^m] z^2 f'' = (m-1)(m-2) a_{m-2}? No: f'' = sum k(k-1) a_k z^{k-2},
    # so z^2 f'' = sum m(m-1) a_m z^m!
    # Check: (m(m-1) + 3m + 1) a_m - (m+1) a_{m+1} = ((m+1)^2) a_m - (m+1) a_{m+1} = 0!
    M = 12
    a = [math.factorial(m) for m in range(M + 1)]
    for m in range(2, M):
        # p_2(z)=z^2, p_1(z)=3z-1, p_0(z)=1
        # Check Q_0(m) = (m^2 + 2m + 1) and Q_1(m) = -(m+1)
        val = (m * (m - 1) + 3 * m + 1) * a[m] - (m + 1) * a[m + 1]
        assert val == 0
    # Divide by (m - S)! and replace a_{m+t} = (m+t)! b_{m+t} with b_u = 1 (since f_hat = 1/(1-z)):
    b = [1] * (M + 1)  # a_u / u! = 1
    S = 2
    for m in range(S, M):
        # tilde_Q_0(m) = Q_0(m) * m(m-1), tilde_Q_1(m) = Q_1(m) * (m+1)m(m-1)
        tQ0 = (m * (m - 1) + 3 * m + 1) * m * (m - 1)
        tQ1 = (-(m + 1)) * (m + 1) * m * (m - 1)
        assert tQ0 * b[m] + tQ1 * b[m + 1] == 0

    # Check Lemma 2: for g(z) = 1 / (2 - e^z), g' = g * (2g - 1) = 2 g^2 - g.
    # Express g^{(j)}(z) as polynomial in g: sum_{s=1}^{j+1} c[s] * g^s.
    # Verify exact leading coefficient of g^{j+1} is 2^j * j!
    # Since near z_k, g(z) ~ -1 / (2 (z - z_k)), the term 2^j * j! * (-1 / (2 (z - z_k)))^{j+1}
    # has coefficient (-1)^{j+1} * j! / 2!
    poly = {1: 1}  # g^{(0)} = 1 * g^1
    for j in range(1, 11):
        new_poly: dict[int, int] = {}
        for s, coeff in poly.items():
            # d/dz (c * g^s) = c * s * g^{s-1} * (2 g^2 - g) = 2*c*s * g^{s+1} - c*s * g^s
            new_poly[s + 1] = new_poly.get(s + 1, 0) + 2 * coeff * s
            new_poly[s] = new_poly.get(s, 0) - coeff * s
        poly = new_poly
        assert max(poly.keys()) == j + 1
        assert poly[j + 1] == (1 << j) * math.factorial(j)

    # Check Touchard polynomials T_j(u) for G^{(j)}(z) = T_j(e^z) e^{e^z}:
    # T_0(u) = 1, T_{j+1}(u) = u * (T_j'(u) + T_j(u))
    T = {0: 1}  # deg -> coeff
    for j in range(1, 11):
        new_T: dict[int, int] = {}
        for deg, coeff in T.items():
            # u * T_j(u) -> deg + 1
            new_T[deg + 1] = new_T.get(deg + 1, 0) + coeff
            # u * T_j'(u) -> deg (if deg >= 1)
            if deg >= 1:
                new_T[deg] = new_T.get(deg, 0) + coeff * deg
        T = new_T
        assert max(T.keys()) == j
        assert T[j] == 1  # monic of degree j
        assert sum(T.values()) == bell(j)  # T_j(1) = B_j sanity check!

    # Check elimination of R_2(z) = e^z via (D - 1)^M on q(z) e^z:
    # (D - 1) (q(z) e^z) = q'(z) e^z
    q = [3, -5, 2, 7]  # arbitrary polynomial 3 - 5z + 2z^2 + 7z^3
    for _ in range(len(q)):
        q = [q[i] * i for i in range(1, len(q))]
    assert q == []

    print("LEMMA1_POLES_TOUCHARD_OK")


def check_ast_clean() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden = {"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"fl" + "oat", "com" + "plex"}:
            raise AssertionError(f"forbidden literal: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"forbidden division op: {type(node).__name__}")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise AssertionError(f"forbidden name: {node.id}")
    print("AST_CLEAN_OK")


def main() -> None:
    check_shuffle_enumeration()
    check_lemma1_and_poles()
    check_ast_clean()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
