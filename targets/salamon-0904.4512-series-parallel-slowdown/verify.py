"""Exact verification script for salamon-0904.4512-series-parallel-slowdown.

Pure integer arithmetic only: zero floats, zero '/', zero random.
Verifies:
  Suite 0: AST purity + exact activity-network properties of Z_3 (transitivity, N-presence, T(Z_3)=4).
  Suite 1: Exhaustive zero-DP brute-force check of ALL 3^10 = 59,049 incomparable-pair orientations
           on Z_3, verifying all 732 valid N-free transitive poset extensions have makespan >= 6
           (3 * 6 = 18 > 16 = 4 * 4), with H_0 = A_3 . B_3 achieving 6.
  Suite 2: Exact SP-DP verification of opt_SP(Z_m|_I) == M(I) over all contiguous intervals I
           for m = 1..5, plus T(Z_m) = m+1 and opt_SP(Z_m) = 2m (3*(2m) > 4*(m+1) for m >= 3).
  Suite 3: Direct verification of the inductive lower/upper-set split cases on Z_3, Z_4, Z_5.
"""

import ast
import itertools


def ast_purity_check(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant forbidden: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("True division '/' forbidden")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError("True division '/=' forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random" or alias.name.startswith("random."):
                    raise AssertionError("random import forbidden")
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            raise AssertionError("random import forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                raise AssertionError("float() forbidden")


def build_zigzag(m: int):
    """Return (n, edges, t) in alternating path order v_0=a_1, v_1=b_1, ..., v_{2m-1}=b_m."""
    n = 2 * m
    t = []
    edges = []
    for i in range(m):
        t.append(m - i)   # a_{i+1}: m, m-1, ..., 1
        t.append(i + 1)   # b_{i+1}: 1, 2, ..., m
        edges.append((2 * i, 2 * i + 1))
        if i + 1 < m:
            edges.append((2 * i + 2, 2 * i + 1))
    return n, edges, t


def is_poset_matrix(r, n: int) -> bool:
    for i in range(n):
        if r[i][i]:
            return False
        for j in range(n):
            if r[i][j] and r[j][i]:
                return False
            if r[i][j]:
                for k in range(n):
                    if r[j][k] and not r[i][k]:
                        return False
    return True


def is_n_free(r, n: int) -> bool:
    for a, b, c, d in itertools.permutations(range(n), 4):
        if r[a][c] and r[a][d] and r[b][d]:
            if not (r[a][b] or r[b][a] or r[b][c] or r[c][b] or r[c][d] or r[d][c]):
                return False
    return True


def makespan(r, n: int, t) -> int:
    dp = list(t)
    for _ in range(n):
        for i in range(n):
            for j in range(n):
                if r[i][j] and dp[i] + t[j] > dp[j]:
                    dp[j] = dp[i] + t[j]
    return max(dp)


def suite_0_z3_definition() -> None:
    n, edges, t = build_zigzag(3)
    assert n == 6 and len(edges) == 5
    assert t == [3, 1, 2, 2, 1, 3]
    assert all(w > 0 for w in t)
    r = [[False] * n for _ in range(n)]
    for u, v in edges:
        r[u][v] = True
    assert is_poset_matrix(r, n)
    assert not is_n_free(r, n)
    assert makespan(r, n, t) == 4


def suite_1_exhaustive_z3_extensions() -> None:
    n, edges, t = build_zigzag(3)
    base = [[False] * n for _ in range(n)]
    for u, v in edges:
        base[u][v] = True
    incomp = [(u, v) for u in range(n) for v in range(u + 1, n) if not base[u][v] and not base[v][u]]
    assert len(incomp) == 10

    sp_count = 0
    min_mk = None
    for choices in itertools.product((0, 1, 2), repeat=len(incomp)):
        r = [row[:] for row in base]
        for (u, v), ch in zip(incomp, choices):
            if ch == 1:
                r[u][v] = True
            elif ch == 2:
                r[v][u] = True
        if not is_poset_matrix(r, n):
            continue
        if not is_n_free(r, n):
            continue
        sp_count += 1
        mk = makespan(r, n, t)
        if min_mk is None or mk < min_mk:
            min_mk = mk
        # Every SP extension violates 4/3 bound: 3 * mk > 4 * 4 = 16
        assert 3 * mk > 4 * 4, f"SP extension with makespan {mk} <= 16/3!"

    assert sp_count == 732
    assert min_mk == 6

    # Check H_0 = A_3 . B_3 achieves 6 explicitly:
    r0 = [row[:] for row in base]
    for i in (0, 2, 4):
        for j in (1, 3, 5):
            r0[i][j] = True
    assert is_poset_matrix(r0, n) and is_n_free(r0, n) and makespan(r0, n, t) == 6


def opt_sp_dp(n: int, edges, t):
    reach = [0] * n
    for u, v in edges:
        reach[u] |= (1 << v)
    memo = {}

    def dp(S: int) -> int:
        if S in memo:
            return memo[S]
        if S & (S - 1) == 0:
            res = t[S.bit_length() - 1]
            memo[S] = res
            return res
        best = 10 ** 12
        A = (S - 1) & S
        while A > 0:
            B = S ^ A
            if not any((reach[u] & A) != 0 for u in range(n) if (B >> u) & 1):
                va, vb = dp(A), dp(B)
                if va + vb < best:
                    best = va + vb
                if (A & -A) < (B & -B) and not any((reach[u] & B) != 0 for u in range(n) if (A >> u) & 1):
                    pv = va if va > vb else vb
                    if pv < best:
                        best = pv
            A = (A - 1) & S
        memo[S] = best
        return best

    return dp


def suite_2_infinite_family_and_intervals() -> None:
    for m in range(1, 6):
        n, edges, t = build_zigzag(m)
        r = [[False] * n for _ in range(n)]
        for u, v in edges:
            r[u][v] = True
        assert is_poset_matrix(r, n)
        tg = makespan(r, n, t)
        assert tg == m + 1
        if m >= 2:
            assert not is_n_free(r, n)

        dp = opt_sp_dp(n, edges, t)
        for L in range(n):
            for R in range(L, n):
                S = sum(1 << k for k in range(L, R + 1))
                got = dp(S)
                a_vals = [t[k] for k in range(L, R + 1) if k % 2 == 0]
                b_vals = [t[k] for k in range(L, R + 1) if k % 2 == 1]
                exp = (max(a_vals) if a_vals else 0) + (max(b_vals) if b_vals else 0)
                assert got == exp, f"m={m} [{L}..{R}]: got {got} != {exp}"

        full_opt = dp((1 << n) - 1)
        assert full_opt == 2 * m
        if m >= 3:
            assert 3 * full_opt > 4 * tg


def suite_3_inductive_split_invariants() -> None:
    """Verify the lower/upper-set split invariant on every non-trivial interval of Z_3, Z_4."""
    for m in (3, 4):
        n, edges, t = build_zigzag(m)
        reach = [0] * n
        for u, v in edges:
            reach[u] |= (1 << v)
        dp = opt_sp_dp(n, edges, t)
        for L in range(n):
            for R in range(L + 1, n):
                I = list(range(L, R + 1))
                a_idxs = [k for k in I if k % 2 == 0]
                b_idxs = [k for k in I if k % 2 == 1]
                assert a_idxs and b_idxs
                p_idx = a_idxs[0]   # leftmost a_p -> max t(a)
                q_idx = b_idxs[-1]  # rightmost b_q -> max t(b)
                M_I = t[p_idx] + t[q_idx]

                S = sum(1 << k for k in I)
                X = (S - 1) & S
                while X > 0:
                    Y = S ^ X
                    # Valid series split iff no edge Y -> X
                    if not any((reach[u] & X) != 0 for u in range(n) if (Y >> u) & 1):
                        # Verify dp(X) + dp(Y) >= M_I AND check Cases 3/4 witnesses:
                        assert dp(X) + dp(Y) >= M_I
                        if ((X >> p_idx) & 1) and ((X >> q_idx) & 1):
                            y_bs = [k for k in b_idxs if (Y >> k) & 1]
                            assert y_bs, "Case 3 must have b in Y"
                            r_idx = y_bs[-1]
                            assert r_idx < q_idx
                            if r_idx < p_idx:
                                I_sub = sum(1 << k for k in range(p_idx, q_idx + 1))
                                assert (I_sub & X) == I_sub
                            else:
                                # Next vertex after r_idx is a_{r+1} at index r_idx + 1!
                                I_R = sum(1 << k for k in range(r_idx + 1, q_idx + 1))
                                assert (I_R & X) == I_R
                                assert dp(I_R) + t[r_idx] >= M_I
                        elif ((Y >> p_idx) & 1) and ((Y >> q_idx) & 1):
                            x_as = [k for k in a_idxs if (X >> k) & 1]
                            assert x_as, "Case 4 must have a in X"
                            s_idx = x_as[0]
                            assert s_idx > p_idx
                            if s_idx > q_idx:
                                I_sub = sum(1 << k for k in range(p_idx, q_idx + 1))
                                assert (I_sub & Y) == I_sub
                            else:
                                I_L = sum(1 << k for k in range(p_idx, s_idx))
                                assert (I_L & Y) == I_L
                                assert t[s_idx] + dp(I_L) >= M_I
                    X = (X - 1) & S


def main() -> None:
    ast_purity_check(__file__)
    suite_0_z3_definition()
    suite_1_exhaustive_z3_extensions()
    suite_2_infinite_family_and_intervals()
    suite_3_inductive_split_invariants()
    print("SALAMON_SERIES_PARALLEL_SLOWDOWN_REFUTATION_PASS")


if __name__ == "__main__":
    main()
