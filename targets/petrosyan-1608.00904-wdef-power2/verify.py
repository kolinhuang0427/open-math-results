"""Exact zero-float verifier for counterexample to arXiv:1608.00904 Conjecture 2.

Verifies that K_9 = K_{2^{2+1}+1} (q = 2) admits a surjective proper 13-edge-coloring
with total deficiency 4 = def(K_9), proving W_def(K_9) >= 13 > 12 = 3 * 2^2.
"""

N = 9
T = 13
Q = 2
CONJECTURED_WDEF = 3 * (2 ** Q)
EXPECTED_DEF = 4  # def(K_{2n+1}) = n for n = 4 (Giaro-Kubale-Malafiejski 2001)

# Upper-triangular edge coloring of K_9 on vertices 0..8
MATRIX = [
    [0,  1,  2,  3,  4,  5,  6,  7,  8],
    [1,  0,  5,  4,  2,  9,  3,  8,  7],
    [2,  5,  0,  7,  3, 10,  4,  9,  6],
    [3,  4,  7,  0,  8,  6,  9,  5, 10],
    [4,  2,  3,  8,  0,  7,  5,  6,  9],
    [5,  9, 10,  6,  7,  0,  8, 11, 13],
    [6,  3,  4,  9,  5,  8,  0, 10, 11],
    [7,  8,  9,  5,  6, 11, 10,  0, 12],
    [8,  7,  6, 10,  9, 13, 11, 12,  0],
]


def check_coloring(mat, n, t, expected_def):
    if len(mat) != n or any(len(row) != n for row in mat):
        return False, "wrong dimensions"
    color_counts = {c: 0 for c in range(1, t + 1)}
    for i in range(n):
        if mat[i][i] != 0:
            return False, f"nonzero diagonal at {i}"
        for j in range(i + 1, n):
            c = mat[i][j]
            if not isinstance(c, int) or isinstance(c, bool):
                return False, f"non-integer color at ({i},{j})"
            if c != mat[j][i]:
                return False, f"asymmetry at ({i},{j})"
            if c < 1 or c > t:
                return False, f"color out of range [1,{t}] at ({i},{j}): {c}"
            color_counts[c] += 1

    # Surjectivity onto {1, ..., t}
    missing_colors = [c for c in range(1, t + 1) if color_counts[c] == 0]
    if missing_colors:
        return False, f"unused colors: {missing_colors}"

    total_edges = n * (n - 1) // 2
    if sum(color_counts.values()) != total_edges:
        return False, "edge count mismatch"

    # Properness and deficiency per vertex
    total_def = 0
    per_vertex = []
    for i in range(n):
        spec = [mat[i][j] for j in range(n) if j != i]
        if len(set(spec)) != n - 1:
            return False, f"improper coloring at vertex {i}: {spec}"
        lo = min(spec)
        hi = max(spec)
        dv = (hi - lo + 1) - len(spec)
        gaps = [c for c in range(lo, hi + 1) if c not in spec]
        assert len(gaps) == dv
        total_def += dv
        per_vertex.append((i, lo, hi, gaps, dv))

    if total_def != expected_def:
        return False, f"deficiency {total_def} != {expected_def}"

    # Verify pendant-edge interval-coloring reformulation
    for i, lo, hi, gaps, dv in per_vertex:
        extended = sorted([mat[i][j] for j in range(n) if j != i] + gaps)
        if extended != list(range(lo, hi + 1)):
            return False, f"pendant extension fails interval check at {i}"

    return True, (color_counts, per_vertex, total_def)


def main():
    assert 2 ** (Q + 1) + 1 == N
    # Theorem 3.1 lower bound (Borowiecka-Olszewska, Drgas-Burchardt, Haluszczak 2016)
    e_count = N * (N - 1) // 2
    delta = N - 1
    assert (2 * e_count - (N - 1) * delta) == 2 * EXPECTED_DEF

    ok, info = check_coloring(MATRIX, N, T, EXPECTED_DEF)
    assert ok, f"Main witness failed: {info}"
    color_counts, per_vertex, total_def = info
    assert T > CONJECTURED_WDEF
    assert sum(color_counts.values()) == 36
    assert color_counts == {
        1: 1, 2: 2, 3: 3, 4: 3, 5: 4, 6: 4, 7: 4,
        8: 4, 9: 4, 10: 3, 11: 2, 12: 1, 13: 1,
    }
    print(f"Suite 1 PASS: K_{N} proper {T}-edge-coloring, def={total_def}, all {T} colors used")
    print(f"  color counts: {color_counts}")
    for i, lo, hi, gaps, dv in per_vertex:
        print(f"  v{i}: [{lo},{hi}] gaps={gaps} def={dv}")

    # Suite 2: verify properness of every color class as a matching
    for c in range(1, T + 1):
        seen = set()
        for i in range(N):
            for j in range(i + 1, N):
                if MATRIX[i][j] == c:
                    assert i not in seen and j not in seen
                    seen.add(i)
                    seen.add(j)
    print("Suite 2 PASS: all 13 color classes are valid matchings")

    # Suite 3: negative controls
    # 3a. Break properness
    m_imp = [row[:] for row in MATRIX]
    m_imp[0][1] = m_imp[1][0] = 2
    assert not check_coloring(m_imp, N, T, EXPECTED_DEF)[0]
    # 3b. Break surjectivity (recolor edge (7,8) from 12 to unused color, or claim t=14)
    assert not check_coloring(MATRIX, N, T + 1, EXPECTED_DEF)[0]
    # 3c. Break deficiency target
    assert not check_coloring(MATRIX, N, T, EXPECTED_DEF - 1)[0]
    # 3d. Break symmetry
    m_asym = [row[:] for row in MATRIX]
    m_asym[0][1] = 13
    assert not check_coloring(m_asym, N, T, EXPECTED_DEF)[0]
    # 3e. Non-zero diagonal
    m_diag = [row[:] for row in MATRIX]
    m_diag[0][0] = 1
    assert not check_coloring(m_diag, N, T, EXPECTED_DEF)[0]
    print("Suite 3 PASS: all 5 negative controls rejected")

    print(f"ALL SUITES PASS: W_def(K_{N}) >= {T} > {CONJECTURED_WDEF} = 3*2^{Q}")


if __name__ == "__main__":
    main()
