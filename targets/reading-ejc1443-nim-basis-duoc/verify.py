"""Pure-integer exact verifier for Reading (E-JC 1999, #R11) / Ehrenborg-Steingrimsson (E-JC 1996, #R9).

Verifies using exact integer arithmetic only (zero floats, zero divisions, zero ** ops):
1. Explicit 6-vertex minimal counterexample Delta_2 (d = 2):
   - Simplicial-complex downward closure, singleton containment, face count (40),
     exact circuit list (11 circuits), exact DUOC list (13 DUOCs), unique Nim-basis B_2 (12 elements),
     and DUOC(Delta_2) - B_2 == {V}.
   - Exhaustive verification of Definition 2.2 (A), (B), and (C) over ALL 40 * 64 = 2560
     pairs (F, S) (both disjoint and non-disjoint).
   - Explicit Question 4.2 witness F = {1, 4} with minimal circuit cover {X, Y} and D - F in DUOC.
2. Direct literal Simplicial Nim game-tree DP on ALL 4^6 = 4096 heap vectors in {0, 1, 2, 3}^6
   for Delta_2: proves exact equality between true P-positions and W(B_2) = {sum 2^i e(A_i) : A_i in B_2}
   (144 P-positions), and confirms (1,1,1,1,1,1) is an N-position moving along {1,4} to (0,1,1,0,1,1).
3. Full bitmask verification of Delta_3 (d = 3, 8 vertices: 161 faces, 50 circuits, 51 elements in B_3,
   52 DUOCs) across ALL disjoint (F, S) pairs, PLUS verification of the constructive type-level proof
   of Theorem 1 for every dimension d in 2..15.
4. Exhaustive verification of Theorem 2 (exact minimality n = 6): checks ALL 1,654 downward-closed
   simplicial complexes with shriekless 1-skeleton on 1 <= n <= 5 vertices (all dimensions), confirming
   0 counterexamples on n <= 5, plus direct verification that the shriek and 4-vertex minor M_1 are not
   Nim-regular.
5. Hardened AST self-audit forbidding float, complex, Decimal, Fraction, Div, FloorDiv, Pow,
   eval, exec, compile, __import__, Attribute access to banned names, and unapproved imports.
"""

import ast
from itertools import combinations, product
from pathlib import Path


def popcount(mask):
    """Exact bit-count for nonnegative integers without divisions."""
    cnt = 0
    m = mask
    while m:
        m &= m - 1
        cnt += 1
    return cnt


def compute_circuits(n, faces):
    circuits = []
    for mask in range(1, 1 << n):
        if mask not in faces:
            is_min = True
            for i in range(n):
                if (mask >> i) & 1:
                    if (mask ^ (1 << i)) not in faces:
                        is_min = False
                        break
            if is_min:
                circuits.append(mask)
    return circuits


def compute_duocs(circuits):
    duocs = {0}
    for c in circuits:
        add = set()
        for d in duocs:
            if (d & c) == 0:
                add.add(d | c)
        duocs |= add
    return duocs


def compute_unique_candidate_basis(n, faces):
    """By Reading Lemma 2.8, any Nim-basis must equal the greedy-by-size antichain
    of subsets not exceeding any smaller basis element by a nonempty face."""
    basis = [0]
    basis_set = {0}
    by_sz = [[] for _ in range(n + 1)]
    for mask in range(1, 1 << n):
        by_sz[popcount(mask)].append(mask)
    for sz in range(1, n + 1):
        for mask in by_sz[sz]:
            exceeds = False
            for b in basis:
                if (b & mask) == b and (mask ^ b) in faces:
                    exceeds = True
                    break
            if not exceeds:
                basis.append(mask)
                basis_set.add(mask)
    return basis_set


def check_condition_C_disjoint(n, faces, basis_set):
    all_mask = (1 << n) - 1
    for F in sorted(faces, key=lambda x: -popcount(x)):
        comp = all_mask ^ F
        S = comp
        while True:
            ok = False
            H = S
            while True:
                G = F | H
                if G in faces:
                    rem = S ^ H
                    K = F
                    while True:
                        if (rem | K) in basis_set:
                            ok = True
                            break
                        if K == 0:
                            break
                        K = (K - 1) & F
                    if ok:
                        break
                if H == 0:
                    break
                H = (H - 1) & S
            if not ok:
                return False
            if S == 0:
                break
            S = (S - 1) & comp
    return True


def check_condition_C_all_pairs(n, faces, basis_set):
    """Literal Definition 2.2(C) over ALL (F, S) in Delta x 2^V (including non-disjoint)."""
    faces_list = list(faces)
    for F in faces_list:
        for S in range(1 << n):
            ok = False
            for G in faces_list:
                if (F & G) == F and ((G ^ F) & ~S) == 0:
                    rem = S & ~G
                    K = F
                    while True:
                        if (rem & K) == 0 and (rem | K) in basis_set:
                            ok = True
                            break
                        if K == 0:
                            break
                        K = (K - 1) & F
                    if ok:
                        break
            if not ok:
                return False
    return True


def build_delta_d(d):
    n = 2 * (d + 1)
    x_mask = (1 << (d + 1)) - 1
    y_mask = x_mask << (d + 1)
    faces = {
        m for m in range(1 << n)
        if popcount(m) <= d + 1 and m != x_mask and m != y_mask
    }
    return n, x_mask, y_mask, faces


def suite1_delta2_exhaustive():
    n, x_mask, y_mask, faces = build_delta_d(2)
    assert n == 6 and len(faces) == 40

    # Verify simplicial-complex downward closure and all singletons
    assert 0 in faces
    for i in range(n):
        assert (1 << i) in faces
    for m in faces:
        for i in range(n):
            if (m >> i) & 1:
                assert (m ^ (1 << i)) in faces

    circuits = compute_circuits(n, faces)
    duocs = compute_duocs(circuits)
    basis_cand = compute_unique_candidate_basis(n, faces)
    expected_basis = {0} | set(circuits)

    assert len(circuits) == 11
    assert len(duocs) == 13
    assert basis_cand == expected_basis
    assert len(basis_cand) == 12
    assert duocs - basis_cand == {(1 << n) - 1}

    # Verify Definition 2.2 (A), (B), (C) on ALL 40 * 64 = 2560 pairs (F, S)
    assert 0 in basis_cand
    for a in basis_cand:
        for b in basis_cand:
            if a != b and (b & a) == b:
                assert (a ^ b) not in faces
    assert check_condition_C_all_pairs(n, faces, basis_cand)

    # Verify Question 4.2 witness: F = {0, 3} (1-indexed {1, 4}), D1 = X, D2 = Y
    f_edge = (1 << 0) | (1 << 3)
    assert f_edge in faces
    assert (x_mask & y_mask) == 0
    assert (f_edge & (x_mask | y_mask)) == f_edge
    assert (f_edge & x_mask) != 0 and (f_edge & y_mask) != 0
    rem = (x_mask | y_mask) ^ f_edge
    assert rem in circuits and rem in duocs
    print("SUITE1_OK delta2_faces=40 circuits=11 basis=12 duocs=13 all_2560_pairs_verified=True")
    return faces, basis_cand


def suite2_literal_simplicial_nim_dp(faces, basis_set):
    n = 6
    # Theoretical P-positions in {0, 1, 2, 3}^6 from W(B_2) = {sum 2^i e(A_i) : A_i in B_2}
    w_formula = set()
    for vec in product(range(4), repeat=n):
        plane0 = 0
        plane1 = 0
        for u in range(n):
            if vec[u] & 1:
                plane0 |= (1 << u)
            if (vec[u] >> 1) & 1:
                plane1 |= (1 << u)
        if plane0 in basis_set and plane1 in basis_set:
            w_formula.add(vec)

    # Bottom-up exact DP from the literal rules of Simplicial Nim
    nonempty_faces = [
        tuple(u for u in range(n) if (f >> u) & 1)
        for f in faces if f != 0
    ]
    by_sum = [[] for _ in range(3 * n + 1)]
    for vec in product(range(4), repeat=n):
        by_sum[sum(vec)].append(vec)

    p_true = set()
    for total in range(3 * n + 1):
        for vec in by_sum[total]:
            winning_move = False
            for f_verts in nonempty_faces:
                # Generate all proper reductions on f_verts
                ranges = [range(vec[u] + 1) for u in f_verts]
                for vals in product(*ranges):
                    changed = False
                    for idx, u in enumerate(f_verts):
                        if vals[idx] != vec[u]:
                            changed = True
                            break
                    if not changed:
                        continue
                    nxt = list(vec)
                    for idx, u in enumerate(f_verts):
                        nxt[u] = vals[idx]
                    if tuple(nxt) in p_true:
                        winning_move = True
                        break
                if winning_move:
                    break
            if not winning_move:
                p_true.add(vec)

    assert p_true == w_formula
    assert len(p_true) == 144
    # Confirm V = (1,1,1,1,1,1) is NOT a P-position and moves legally along {1,4} to (0,1,1,0,1,1)
    assert (1, 1, 1, 1, 1, 1) not in p_true
    assert (0, 1, 1, 0, 1, 1) in p_true
    print("SUITE2_OK literal_simplicial_nim_4096_positions_exact_match=True P_count=144")


def suite3_delta3_and_general_d():
    # 1. Full bitmask verification of Delta_3 (d = 3, 8 vertices)
    n3, x3, y3, faces3 = build_delta_d(3)
    assert n3 == 8 and len(faces3) == 161
    circuits3 = compute_circuits(n3, faces3)
    duocs3 = compute_duocs(circuits3)
    basis3 = compute_unique_candidate_basis(n3, faces3)
    assert len(circuits3) == 50
    assert basis3 == ({0} | set(circuits3)) and len(basis3) == 51
    assert len(duocs3) == 52 and (duocs3 - basis3) == {(1 << n3) - 1}
    assert check_condition_C_disjoint(n3, faces3, basis3)

    # 2. Constructive type-level verification of Theorem 1 proof for d = 2..15
    total_type_pairs = 0
    for d in range(2, 16):
        def is_face(a, b):
            return (
                0 <= a <= d + 1
                and 0 <= b <= d + 1
                and a + b <= d + 1
                and (a, b) != (d + 1, 0)
                and (a, b) != (0, d + 1)
            )

        def is_basis(a, b):
            if (a, b) in ((0, 0), (d + 1, 0), (0, d + 1)):
                return True
            return a + b == d + 2 and 2 <= a <= d and 2 <= b <= d

        for f1 in range(d + 2):
            for f2 in range(d + 2):
                if not is_face(f1, f2):
                    continue
                for s1 in range(d + 2 - f1):
                    for s2 in range(d + 2 - f2):
                        total_type_pairs += 1
                        fsz = f1 + f2
                        ssz = s1 + s2
                        if fsz + ssz <= d + 1 and (f1 + s1, f2 + s2) not in ((d + 1, 0), (0, d + 1)):
                            h1, h2, k1, k2 = s1, s2, 0, 0
                        elif (f1 + s1, f2 + s2) in ((d + 1, 0), (0, d + 1)):
                            h1, h2, k1, k2 = 0, 0, f1, f2
                        elif ssz >= d + 3:
                            r1 = max(2, d + 2 - s2)
                            r2 = d + 2 - r1
                            h1, h2, k1, k2 = s1 - r1, s2 - r2, 0, 0
                        else:
                            if s1 + f1 == d + 1 and s2 == 0:
                                h1, h2, k1, k2 = 0, 0, f1, 0
                            elif s2 + f2 == d + 1 and s1 == 0:
                                h1, h2, k1, k2 = 0, 0, 0, f2
                            elif s1 + f1 == 1:
                                h1, h2, k1, k2 = 1, 0, 0, f2
                            elif s2 + f2 == 1:
                                h1, h2, k1, k2 = 0, 1, f1, 0
                            elif s1 == d + 1:
                                if s2 == 0:
                                    h1, h2, k1, k2 = 0, 0, 0, 0
                                elif f2 <= d - 1:
                                    h1, h2, k1, k2 = 0, 1, 0, 0
                                else:
                                    h1, h2, k1, k2 = 1, 0, 0, 1
                            elif s2 == d + 1:
                                if s1 == 0:
                                    h1, h2, k1, k2 = 0, 0, 0, 0
                                elif f1 <= d - 1:
                                    h1, h2, k1, k2 = 1, 0, 0, 0
                                else:
                                    h1, h2, k1, k2 = 0, 1, 1, 0
                            else:
                                r1 = max(2, s1, d + 2 - s2 - f2)
                                r2 = d + 2 - r1
                                h1, h2, k1, k2 = 0, 0, r1 - s1, r2 - s2
                        assert 0 <= h1 <= s1 and 0 <= h2 <= s2
                        assert 0 <= k1 <= f1 and 0 <= k2 <= f2
                        assert is_face(f1 + h1, f2 + h2)
                        assert is_basis(s1 - h1 + k1, s2 - h2 + k2)

    print(
        f"SUITE3_OK delta3_bitmask_verified=True "
        f"constructive_proof_d2_to_15_pairs={total_type_pairs}"
    )


def suite4_minimality_and_excluded_minors():
    # 1. Verify shriek (n=3) and minor M_1 (n=4) are NOT Nim-regular
    shriek_faces = {0, 1, 2, 4, 3}  # vertices {0,1,2}, single edge {0,1}
    shriek_cand = compute_unique_candidate_basis(3, shriek_faces)
    assert not check_condition_C_disjoint(3, shriek_faces, shriek_cand)

    # M_1 on {0,1,2,3} = {b,c,d,e}: facets {0,2,3}, {1,2}, {1,3}
    m1_faces = {
        0,
        1 << 0, 1 << 1, 1 << 2, 1 << 3,
        (1 << 0) | (1 << 2), (1 << 0) | (1 << 3), (1 << 2) | (1 << 3),
        (1 << 1) | (1 << 2), (1 << 1) | (1 << 3),
        (1 << 0) | (1 << 2) | (1 << 3),
    }
    m1_cand = compute_unique_candidate_basis(4, m1_faces)
    assert not check_condition_C_disjoint(4, m1_faces, m1_cand)

    # 2. Exhaustively check ALL downward-closed complexes with shriekless 1-skeleton on 1 <= n <= 5
    def partitions(total, max_part):
        if total == 0:
            yield ()
            return
        for first in range(min(total, max_part), 0, -1):
            for rest in partitions(total - first, first):
                yield (first,) + rest

    checked = 0
    nr_count = 0
    for n in range(1, 6):
        for part in partitions(n, n):
            groups = []
            cur = 0
            for sz in part:
                groups.append(list(range(cur, cur + sz)))
                cur += sz
            edges = set()
            for i in range(len(groups)):
                for j in range(i + 1, len(groups)):
                    for u in groups[i]:
                        for v in groups[j]:
                            edges.add((1 << u) | (1 << v))
            base = {0} | {1 << i for i in range(n)} | edges
            cands = []
            for sz in range(3, n + 1):
                for comb in combinations(range(n), sz):
                    all_edges = True
                    for u, v in combinations(comb, 2):
                        if ((1 << u) | (1 << v)) not in edges:
                            all_edges = False
                            break
                    if all_edges:
                        m = 0
                        for u in comb:
                            m |= (1 << u)
                        cands.append(m)

            def dfs(idx, cur_faces):
                nonlocal checked, nr_count
                if idx == len(cands):
                    checked += 1
                    b_cand = compute_unique_candidate_basis(n, cur_faces)
                    circs = compute_circuits(n, cur_faces)
                    duocs = compute_duocs(circs)
                    if check_condition_C_disjoint(n, cur_faces, b_cand):
                        nr_count += 1
                        assert b_cand == duocs, f"Unexpected CE on n={n}: {part}"
                    return
                dfs(idx + 1, cur_faces)
                m = cands[idx]
                all_sub = True
                for i in range(n):
                    if (m >> i) & 1:
                        if (m ^ (1 << i)) not in cur_faces:
                            all_sub = False
                            break
                if all_sub:
                    cur_faces.add(m)
                    dfs(idx + 1, cur_faces)
                    cur_faces.remove(m)

            dfs(0, set(base))

    assert checked == 1654
    print(f"SUITE4_OK shriek_and_M1_non_NR=True n_le_5_checked={checked} NR_all_DUOC={nr_count}")


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "itertools", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__",
        "math", "cmath", "decimal", "fractions",
    }
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            bad.append(("attr", node.lineno, node.attr))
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
    faces2, basis2 = suite1_delta2_exhaustive()
    suite2_literal_simplicial_nim_dp(faces2, basis2)
    suite3_delta3_and_general_d()
    suite4_minimality_and_excluded_minors()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
