"""Independent standalone pure-integer verifier for:
targets/csanyi-hajnal-nagy-ejc5697-gyarfas-staircases/COUNTEREXAMPLE.md

Strictly stdlib ast, signal, sys only (zero floats, zero '/').
Verifies:
  1. Exact 10 x 13 binary matrix M dimensions, entries in {0, 1}, ones/zeros,
     row/column sums, parameter hypothesis 10 < 13 < (5*10)//2 - 1 = 24,
     conjectured bound ceil((2*10 + 13 - 2)/3) = 11, R^{(10,13)} comparison
     (st=(11,11), Hamming distance 34), and Theorem 5 (E-JC 23(2) #P2.17, p. 4).
  2. Exact verbatim E-JC 23(2) #P2.17 (Section 1, p. 2) non-adjacent arbitrary-turn SE
     staircase lengths by TWO independent methods (bottom-up DP and memoized
     DAG longest-path), confirming st_0(M) = 10, st_1(M) = 10, st(10,13) <= 10 < 11.
  3. Exact cell-by-cell match of all 260 entries in printed DP_0 and DP_1 tables
     and strict validity of both printed length-10 witnesses.
  4. Symmetries (rot180/NW, M^T, 1-M, rot180(1-M)) all give (10, 10), adjacent
     gives (9, 9), turn-bounded (0..4 turns) confirms 1-turn gives (10, 10).
  5. Negative controls (all-zeros, checkerboard, and all 130 single-cell flips).
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "float",
        "complex",
        "round",
        "pow",
        "random",
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "argv",
        "eval",
        "exec",
        "compile",
        "input",
        "__import__",
    }
    found_imports = set()
    node_count = 0
    open_calls = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
                assert alias.name in allowed_imports, alias.name
                assert alias.asname is None, alias.asname
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden floating-point division '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden exponentiation '**'")
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, (ast.Div, ast.Pow)):
                raise AssertionError("forbidden AugAssign op")
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("forbidden CLI access via argv")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls += 1
                assert (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ), "open() must read __file__"
    assert open_calls == 1, open_calls
    assert found_imports == allowed_imports, sorted(found_imports)
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


RAW_M = (
    "1100000000011",
    "1000000000111",
    "0000000111110",
    "0000001111101",
    "0001001101011",
    "0010110010111",
    "0100000111111",
    "1000001111111",
    "0001111111110",
    "0011111111100",
)

RAW_D0 = (
    " .  .  1  2  3  4  5  6  7  8  9  .  .",
    " .  1  2  3  4  5  6  7  8  9  .  .  .",
    " 1  2  3  4  5  6  7  .  .  .  .  .  8",
    " 2  3  4  5  6  7  .  .  .  .  .  8  .",
    " 3  4  5  .  7  8  .  .  9  . 10  .  .",
    " 4  5  .  6  .  .  8  9  . 10  .  .  .",
    " 5  .  6  7  8  9 10  .  .  .  .  .  .",
    " .  6  7  8  9 10  .  .  .  .  .  .  .",
    " 6  7  8  .  .  .  .  .  .  .  .  .  9",
    " 7  8  .  .  .  .  .  .  .  .  .  9 10",
)

RAW_D1 = (
    " 1  2  .  .  .  .  .  .  .  .  .  3  4",
    " 2  .  .  .  .  .  .  .  .  .  3  4  5",
    " .  .  .  .  .  .  .  1  2  3  4  5  .",
    " .  .  .  .  .  .  1  2  3  4  5  .  6",
    " .  .  .  1  .  .  2  3  .  5  .  6  7",
    " .  .  1  .  2  3  .  .  4  .  6  7  8",
    " .  3  .  .  .  .  .  4  5  6  7  8  9",
    " 3  .  .  .  .  .  4  5  6  7  8  9 10",
    " .  .  .  2  3  4  5  6  7  8  9 10  .",
    " .  .  2  3  4  5  6  7  8  9 10  .  .",
)


def parse_matrix(rows):
    return [[int(ch) for ch in r] for r in rows]


def parse_dp_table(rows):
    out = []
    for r in rows:
        vals = [0 if tok == "." else int(tok) for tok in r.split()]
        out.append(vals)
    return out


def dp_staircase(mat, color):
    R = len(mat)
    C = len(mat[0])
    dp = [[0] * C for _ in range(R)]
    best = 0
    for r in range(R):
        for k in range(C):
            if mat[r][k] != color:
                continue
            prev = 0
            for k2 in range(k):
                if dp[r][k2] > prev:
                    prev = dp[r][k2]
            for r2 in range(r):
                if dp[r2][k] > prev:
                    prev = dp[r2][k]
            val = 1 + prev
            dp[r][k] = val
            if val > best:
                best = val
    return best, dp


def dfs_dag_staircase(mat, color):
    # Independent second exact method: memoized longest path from each (r, k)
    # over all valid strictly right or strictly down transitions.
    R = len(mat)
    C = len(mat[0])
    memo = {}

    def go(r, k):
        key = (r, k)
        if key in memo:
            return memo[key]
        nxt = 0
        for k2 in range(k + 1, C):
            if mat[r][k2] == color:
                v = go(r, k2)
                if v > nxt:
                    nxt = v
        for r2 in range(r + 1, R):
            if mat[r2][k] == color:
                v = go(r2, k)
                if v > nxt:
                    nxt = v
        ans = 1 + nxt
        memo[key] = ans
        return ans

    best = 0
    for r in range(R):
        for k in range(C):
            if mat[r][k] == color:
                v = go(r, k)
                if v > best:
                    best = v
    return best


def adj_staircase(mat, color):
    R = len(mat)
    C = len(mat[0])
    dp = [[0] * C for _ in range(R)]
    best = 0
    for r in range(R):
        for k in range(C):
            if mat[r][k] != color:
                continue
            prev = 0
            if k > 0 and dp[r][k - 1] > prev:
                prev = dp[r][k - 1]
            if r > 0 and dp[r - 1][k] > prev:
                prev = dp[r - 1][k]
            val = 1 + prev
            dp[r][k] = val
            if val > best:
                best = val
    return best


def turn_bounded_staircase(mat, color, max_turns):
    # Maximum length of a non-adjacent SE color-staircase with <= max_turns turns
    # (turns = number of direction changes between right-step and down-step).
    R = len(mat)
    C = len(mat[0])
    # dp_h[r][k][t] = max length ending at (r, k) arriving via RIGHT step with t turns
    # dp_v[r][k][t] = max length ending at (r, k) arriving via DOWN step with t turns
    T = max_turns + 1
    dp_h = [[[0] * T for _ in range(C)] for _ in range(R)]
    dp_v = [[[0] * T for _ in range(C)] for _ in range(R)]
    best = 0
    for r in range(R):
        for k in range(C):
            if mat[r][k] != color:
                continue
            dp_h[r][k][0] = 1
            dp_v[r][k][0] = 1
            if 1 > best:
                best = 1
            for k2 in range(k):
                if mat[r][k2] != color:
                    continue
                for t in range(T):
                    if dp_h[r][k2][t] > 0:
                        cand = dp_h[r][k2][t] + 1
                        if cand > dp_h[r][k][t]:
                            dp_h[r][k][t] = cand
                            if cand > best:
                                best = cand
                    if t >= 1 and dp_v[r][k2][t - 1] > 0:
                        cand = dp_v[r][k2][t - 1] + 1
                        if cand > dp_h[r][k][t]:
                            dp_h[r][k][t] = cand
                            if cand > best:
                                best = cand
            for r2 in range(r):
                if mat[r2][k] != color:
                    continue
                for t in range(T):
                    if dp_v[r2][k][t] > 0:
                        cand = dp_v[r2][k][t] + 1
                        if cand > dp_v[r][k][t]:
                            dp_v[r][k][t] = cand
                            if cand > best:
                                best = cand
                    if t >= 1 and dp_h[r2][k][t - 1] > 0:
                        cand = dp_h[r2][k][t - 1] + 1
                        if cand > dp_v[r][k][t]:
                            dp_v[r][k][t] = cand
                            if cand > best:
                                best = cand
    return best


def verify_witness(mat, color, coords_1idx):
    assert len(coords_1idx) == 10
    for idx, (r1, c1) in enumerate(coords_1idx):
        r, c = r1 - 1, c1 - 1
        assert 0 <= r < len(mat) and 0 <= c < len(mat[0])
        assert mat[r][c] == color, (color, r1, c1, mat[r][c])
        if idx > 0:
            pr, pc = coords_1idx[idx - 1][0] - 1, coords_1idx[idx - 1][1] - 1
            assert (r == pr and c > pc) or (c == pc and r > pr), (
                coords_1idx[idx - 1],
                coords_1idx[idx],
            )


def rot180(mat):
    return [list(reversed(row)) for row in reversed(mat)]


def transpose(mat):
    R = len(mat)
    C = len(mat[0])
    return [[mat[r][c] for r in range(R)] for c in range(C)]


def complement(mat):
    return [[1 - v for v in row] for row in mat]


def main():
    ast_self_audit()
    M = parse_matrix(RAW_M)
    R = len(M)
    C = len(M[0])
    assert R == 10 and C == 13
    for row in M:
        assert len(row) == 13
        for v in row:
            assert v in (0, 1)
    assert R < C < ((5 * R) // 2) - 1
    assert ((5 * R) // 2) - 1 == 24
    conj_bound = (2 * R + C - 2 + 2) // 3
    assert conj_bound == 11

    row_sums = [sum(row) for row in M]
    col_sums = [sum(M[r][c] for r in range(R)) for c in range(C)]
    assert row_sums == [4, 4, 5, 6, 6, 7, 7, 8, 9, 9]
    assert col_sums == [3, 2, 2, 3, 3, 3, 5, 7, 7, 7, 8, 8, 7]
    ones = sum(row_sums)
    assert ones == 65 and R * C - ones == 65

    # Verify R^{(10,13)} from E-JC 23(2) #P2.17 Construction 9 (p. 6; 1-indexed i, j)
    ceil_half = (R + 1) // 2
    a_r = (C - R + 2) // 3
    b_r = (C - R - 1 + 2) // 3
    assert a_r == 1 and b_r == 1 and a_r + conj_bound + b_r == C
    R_mat = []
    for i in range(1, R + 1):
        row = []
        for j in range(1, C + 1):
            c1 = (i <= ceil_half) and (i + j <= a_r + 1)
            c2 = (i <= ceil_half) and (a_r + conj_bound + 1 < i + j)
            c3 = (i > ceil_half) and (R + a_r < i + j <= R + C - b_r)
            row.append(1 if (c1 or c2 or c3) else 0)
        R_mat.append(row)
    assert dp_staircase(R_mat, 0)[0] == 11 and dp_staircase(R_mat, 1)[0] == 11
    ham_dist = sum(M[r][c] != R_mat[r][c] for r in range(R) for c in range(C))
    assert ham_dist == 34

    # Two independent exact evaluators
    st0_dp, d0 = dp_staircase(M, 0)
    st1_dp, d1 = dp_staircase(M, 1)
    st0_dfs = dfs_dag_staircase(M, 0)
    st1_dfs = dfs_dag_staircase(M, 1)
    assert st0_dp == st0_dfs == 10
    assert st1_dp == st1_dfs == 10
    assert st0_dp + st1_dp == 20 >= ((R + 1) // 2) + C - 1

    # Exact cell-by-cell verification of printed DP tables (260 cells)
    exp_d0 = parse_dp_table(RAW_D0)
    exp_d1 = parse_dp_table(RAW_D1)
    assert d0 == exp_d0, "d0 mismatch"
    assert d1 == exp_d1, "d1 mismatch"

    # Strict witness verification (1-indexed from COUNTEREXAMPLE.md)
    w0 = [(1, 3), (1, 4), (1, 5), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (7, 6), (7, 7)]
    w1 = [(1, 1), (1, 2), (1, 12), (1, 13), (2, 13), (4, 13), (5, 13), (6, 13), (7, 13), (8, 13)]
    verify_witness(M, 0, w0)
    verify_witness(M, 1, w1)

    # Symmetries: rot180 (NW), M^T, 1-M, rot180(1-M) all give (10, 10)
    sym_mats = [
        ("rot180", rot180(M)),
        ("transpose", transpose(M)),
        ("comp", complement(M)),
        ("rot180_comp", rot180(complement(M))),
    ]
    for sname, sm in sym_mats:
        s0, _ = dp_staircase(sm, 0)
        s1, _ = dp_staircase(sm, 1)
        assert (s0, s1) == (10, 10), (sname, s0, s1)

    # Adjacent-only staircases give (9, 9)
    a0 = adj_staircase(M, 0)
    a1 = adj_staircase(M, 1)
    assert (a0, a1) == (9, 9), (a0, a1)

    # Turn-bounded staircases for turns <= 0..4
    turn_res = []
    for mt in range(5):
        t0 = turn_bounded_staircase(M, 0, mt)
        t1 = turn_bounded_staircase(M, 1, mt)
        assert t0 <= 10 and t1 <= 10
        if mt == 1:
            assert max(t0, t1) == 10
        turn_res.append((mt, t0, t1))

    # Negative controls: all-zeros gives (22, 0); checkerboard gives (11, 11);
    # single-cell flips of M
    zeros = [[0] * C for _ in range(R)]
    assert dp_staircase(zeros, 0)[0] == R + C - 1 == 22
    assert dp_staircase(zeros, 1)[0] == 0
    checker = [[(r + c) % 2 for c in range(C)] for r in range(R)]
    assert dp_staircase(checker, 0)[0] == 11
    assert dp_staircase(checker, 1)[0] == 11

    flips_to_11 = 0
    for r in range(R):
        for c in range(C):
            M[r][c] ^= 1
            f0, _ = dp_staircase(M, 0)
            f1, _ = dp_staircase(M, 1)
            assert max(f0, f1) >= 10
            if max(f0, f1) >= 11:
                flips_to_11 += 1
            M[r][c] ^= 1
    assert flips_to_11 > 0

    print(
        "SUITE_CSANYI_COUNTEREX=PASS st=(10,10)<11 cells=260 witnesses=2 syms=4 adj=(9,9)"
        + " turns="
        + str(turn_res)
        + " flips_to_11="
        + str(flips_to_11)
        + "/130"
    )
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
