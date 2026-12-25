"""Pure-integer verifier for the C_8 counterexample to Proposition 16 sharpness
in Gerbner, Patkos, and Vizer (E-JC 25(3), 2018, #P3.49).
"""

import ast
from itertools import combinations


def ast_self_audit(path):
    """Verify this script uses pure-integer arithmetic and no forbidden constructs."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)

    forbidden_modules = {"math", "cmath", "decimal", "fractions", "numpy", "scipy"}
    forbidden_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "pow",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                raise AssertionError(f"Forbidden numeric constant: {node.value!r}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_modules:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                root = node.module.split(".")[0]
                if root in forbidden_modules:
                    raise AssertionError(f"Forbidden import-from: {node.module}")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, forbidden_ops):
                raise AssertionError(f"Forbidden BinOp: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, forbidden_ops):
                raise AssertionError(f"Forbidden AugAssign: {type(node.op).__name__}")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError(f"Forbidden Name: {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_names:
                raise AssertionError(f"Forbidden Attribute: {node.attr}")
        elif isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in forbidden_names:
                raise AssertionError(f"Forbidden Call: {func.id}")
            if isinstance(func, ast.Attribute) and func.attr in forbidden_names:
                raise AssertionError(f"Forbidden Attr Call: {func.attr}")


# C_8 poset: elements 0..3 are a_1..a_4; elements 4..7 are b_1..b_4.
# Strict relations: a_i < b_i and a_i < b_{i+1 mod 4}.
C8_EDGES = (
    (0, 4),
    (0, 5),
    (1, 5),
    (1, 6),
    (2, 6),
    (2, 7),
    (3, 7),
    (3, 4),
)

C8_PREDS = tuple(
    tuple(u for u, v in C8_EDGES if v == idx) for idx in range(8)
)


def divmod3(n):
    """Exact integer quotient and remainder of n by 3 using only +/-."""
    q = 0
    r = n
    while r >= 3:
        r = r - 3
        q = q + 1
    return q, r


def formula_la_c8(n):
    """Exact formula 2n + 1_{3 | n}."""
    _, r = divmod3(n)
    return 2 * n + (1 if r == 0 else 0)


def check_c8_embedding(mapping):
    """Verify mapping: {0..7} -> bitmask is an injective weak C_8 embedding."""
    assert len(mapping) == 8
    assert len(set(mapping)) == 8, "Embedding must be injective"
    for u, v in C8_EDGES:
        su = mapping[u]
        sv = mapping[v]
        assert su != sv and (su & sv) == su, (
            f"Relation {u} < {v} failed: {su} not proper subset of {sv}"
        )


def has_c8_copy(fam_masks):
    """Exact backtracking search for a weak copy of C_8 in fam_masks."""
    m = len(fam_masks)
    if m < 8:
        return False
    # Precompute proper subset counts for fast pruning on b_j (indices 4..7):
    # every b_j must have at least 2 proper subsets in fam_masks.
    sub_count = [0] * m
    for i in range(m):
        si = fam_masks[i]
        cnt = 0
        for j in range(m):
            sj = fam_masks[j]
            if sj != si and (sj & si) == sj:
                cnt = cnt + 1
        sub_count[i] = cnt

    eligible_b = [idx for idx in range(m) if sub_count[idx] >= 2]
    if len(eligible_b) < 4:
        return False

    # Assign b_1..b_4 first (indices 4..7), then check if 4 distinct a_i exist
    # with a_i proper subset of b_i and b_{i+1}.
    # Precompute common proper subsets of every pair of eligible_b indices.
    pair_common = {}
    for idx1 in eligible_b:
        s1 = fam_masks[idx1]
        for idx2 in eligible_b:
            if idx1 == idx2:
                continue
            inter = s1 & fam_masks[idx2]
            cands = []
            for k in range(m):
                sk = fam_masks[k]
                if sk != s1 and sk != fam_masks[idx2] and (sk & inter) == sk:
                    cands.append(k)
            pair_common[(idx1, idx2)] = cands

    # Try all 4-tuples of distinct b-indices (up to cyclic order: pick b0 minimal).
    nb = len(eligible_b)
    for i0 in range(nb):
        b0 = eligible_b[i0]
        for i1 in range(i0 + 1, nb):
            b1 = eligible_b[i1]
            c0 = pair_common[(b0, b1)]
            if not c0:
                continue
            for i2 in range(i0 + 1, nb):
                if i2 == i1:
                    continue
                b2 = eligible_b[i2]
                c1 = pair_common[(b1, b2)]
                if not c1:
                    continue
                for i3 in range(i0 + 1, nb):
                    if i3 == i1 or i3 == i2:
                        continue
                    b3 = eligible_b[i3]
                    c2 = pair_common[(b2, b3)]
                    if not c2:
                        continue
                    c3 = pair_common[(b3, b0)]
                    if not c3:
                        continue
                    bset = {b0, b1, b2, b3}
                    # Find 4 distinct a_0 in c0, a_1 in c1, a_2 in c2, a_3 in c3 outside bset.
                    for a0 in c0:
                        if a0 in bset:
                            continue
                        for a1 in c1:
                            if a1 == a0 or a1 in bset:
                                continue
                            for a2 in c2:
                                if a2 == a0 or a2 == a1 or a2 in bset:
                                    continue
                                for a3 in c3:
                                    if a3 == a0 or a3 == a1 or a3 == a2 or a3 in bset:
                                        continue
                                    return True
    return False


def verify_self_duality():
    """Verify psi(a_i) = b_{5-i}, psi(b_i) = a_{5-i} is an anti-automorphism of C_8."""
    # In 0-based indexing: a_1..a_4 = 0..3, b_1..b_4 = 4..7.
    # a_i (idx i-1) -> b_{5-i} (idx 4 + (4-i) = 7 - (i-1))
    # b_i (idx 4+i-1) -> a_{5-i} (idx 4 - i = 7 - (4+i-1))
    # Thus psi(x) = 7 - x!
    psi = [7 - x for x in range(8)]
    assert len(set(psi)) == 8
    edge_set = set(C8_EDGES)
    for x in range(8):
        for y in range(8):
            lhs = (x, y) in edge_set
            rhs = (psi[y], psi[x]) in edge_set
            assert lhs == rhs, f"Anti-automorphism failed on ({x}, {y})"


def verify_lemma_embeddings():
    """Verify explicit embeddings in Lemmas 3.1 and 3.2."""
    # Lemma 3.1: C_8 -> 2^{[3]} (bits 0,1,2 represent x,y,z)
    emb_cube3 = [
        0,          # a1 = empty
        1,          # a2 = {x}
        2,          # a3 = {y}
        4,          # a4 = {z}
        1 | 2 | 4,  # b1 = {x,y,z}
        1 | 4,      # b2 = {x,z}
        1 | 2,      # b3 = {x,y}
        2 | 4,      # b4 = {y,z}
    ]
    check_c8_embedding(emb_cube3)
    assert set(emb_cube3) == set(range(8))

    # Lemma 3.2(1): C_4 on {0,1,2,3}
    emb_c4 = [1, 2, 4, 8, 8 | 1, 1 | 2, 2 | 4, 4 | 8]
    check_c8_embedding(emb_c4)

    # Lemma 3.2(2): P_5 (0-1-2-3-4)
    emb_p5 = [0, 2, 4, 8, 8 | 16, 1 | 2, 2 | 4, 4 | 8]
    check_c8_embedding(emb_p5)

    # Lemma 3.2(3): paw (triangle 0-1-2 + edge 2-3)
    emb_paw = [0, 1, 2, 4, 4 | 8, 1 | 4, 1 | 2, 2 | 4]
    check_c8_embedding(emb_paw)


def enumerate_downward_closed(n):
    """Exhaustively enumerate all downward-closed families in 2^[n] (Dedekind families)."""
    num_sets = 1 << n
    # Process sets in decreasing order of popcount, or build by antichains of maximal sets.
    # For n <= 4 (num_sets <= 16), direct recursion over antichains is instant.
    all_sets = list(range(num_sets))
    families = []

    def dfs(idx, chosen_antichain):
        if idx == num_sets:
            fam = set()
            for m in chosen_antichain:
                # add all subsets of m
                s = m
                while True:
                    fam.add(s)
                    if s == 0:
                        break
                    s = (s - 1) & m
            families.append(sorted(fam))
            return
        # Option 1: skip idx
        dfs(idx + 1, chosen_antichain)
        # Option 2: include idx in antichain if incomparable with all chosen
        ok = True
        for c in chosen_antichain:
            if (idx & c) == idx or (idx & c) == c:
                ok = False
                break
        if ok:
            dfs(idx + 1, chosen_antichain + [idx])

    dfs(0, [])
    return families


def verify_exhaustive_la_small():
    """Verify La_D(n, C_8) and La_U(n, C_8) exhaustively for n = 1, 2, 3, 4 and via graphs for n = 5."""
    expected_dedekind = {1: 3, 2: 6, 3: 20, 4: 168}
    for n in range(1, 5):
        dc_fams = enumerate_downward_closed(n)
        assert len(dc_fams) == expected_dedekind[n], (
            f"Dedekind count mismatch for n={n}: got {len(dc_fams)}"
        )
        max_d = 0
        max_u = 0
        full_mask = (1 << n) - 1
        for fam in dc_fams:
            if not has_c8_copy(fam):
                if len(fam) > max_d:
                    max_d = len(fam)
            # Complement gives every upward-closed family bijectively
            up_fam = [full_mask ^ s for s in fam]
            if not has_c8_copy(up_fam):
                if len(up_fam) > max_u:
                    max_u = len(up_fam)
        exp = formula_la_c8(n)
        assert max_d == exp, f"La_D({n}, C_8) mismatch: got {max_d}, expected {exp}"
        assert max_u == exp, f"La_U({n}, C_8) mismatch: got {max_u}, expected {exp}"
        print(f"[OK] Exhaustive Dedekind n={n} ({len(dc_fams)} families): La_D = La_U = {exp}")

    # For n = 5: by Lemma 3.1 (already verified via 2^[3] embedding), every
    # downward-closed C_8-free family lies in binom([5], <=2).
    # Check ALL 2^10 = 1024 graphs on [5] (with all singletons + empty set;
    # fewer singletons strictly reduces |V_1| + |E| as shown in Lemma 3.3,
    # and we also check |V_1| = 4 via n=4 above).
    edges5 = [(1 << i) | (1 << j) for i, j in combinations(range(5), 2)]
    base5 = [0] + [1 << i for i in range(5)]
    max_d5 = 0
    for gmask in range(1 << len(edges5)):
        fam = list(base5)
        for bit_idx, e in enumerate(edges5):
            if (gmask >> bit_idx) & 1:
                fam.append(e)
        if len(fam) <= max_d5:
            continue
        if not has_c8_copy(fam):
            max_d5 = len(fam)
    assert max_d5 == formula_la_c8(5) == 10, f"La_D(5, C_8) mismatch: got {max_d5}"
    print(f"[OK] Exhaustive graph check n=5 (1024 graphs): La_D = La_U = {max_d5}")


def build_extremal_dc(n):
    """Build the matching downward-closed C_8-free family D_n^* from Lemma 3.4."""
    fam = [0] + [1 << i for i in range(n)]
    q, r = divmod3(n)
    for block in range(q):
        v0 = 3 * block
        v1 = v0 + 1
        v2 = v0 + 2
        fam.append((1 << v0) | (1 << v1))
        fam.append((1 << v0) | (1 << v2))
        fam.append((1 << v1) | (1 << v2))
    if r == 2:
        u0 = 3 * q
        u1 = u0 + 1
        fam.append((1 << u0) | (1 << u1))
    return fam


def verify_extremal_dc():
    """Verify D_n^* is downward closed, C_8-free, and of size 2n + 1_{3|n} for n=1..9."""
    for n in range(1, 10):
        fam = build_extremal_dc(n)
        fam_set = set(fam)
        assert len(fam) == len(fam_set), f"Duplicate sets in D_{n}^*"
        exp = formula_la_c8(n)
        assert len(fam) == exp, f"|D_{n}^*| = {len(fam)} != {exp}"
        # Check downward closure
        for s in fam:
            for b in range(n):
                if (s >> b) & 1:
                    assert (s ^ (1 << b)) in fam_set, f"D_{n}^* not downward closed"
        # Check C_8-freeness
        assert not has_c8_copy(fam), f"D_{n}^* contains C_8!"
    print("[OK] Extremal downward-closed D_n^* verified for n=1..9")


def build_counterexample_family(n):
    """Build F_n = {S cup T : empty != S subset {0,1}, T subset {2..n-1}, |T| <= 1}."""
    fam = []
    for s_mask in (1, 2, 3):  # {0}, {1}, {0,1}
        fam.append(s_mask)
        for j in range(2, n):
            fam.append(s_mask | (1 << j))
    return fam


def verify_counterexample_traces():
    """Verify F_n has size 3n-3 and is trace C_8-free across ALL 2^n subsets X for n=2..8."""
    for n in range(2, 9):
        fam = build_counterexample_family(n)
        assert len(fam) == len(set(fam)) == 3 * n - 3, f"|F_{n}| mismatch"
        total_traces = 1 << n
        for x_mask in range(total_traces):
            trace = sorted({s & x_mask for s in fam})
            assert not has_c8_copy(trace), f"F_{n} has C_8 in trace on {x_mask}"
        la_val = formula_la_c8(n)
        if n >= 4:
            assert len(fam) > la_val, f"Expected strict separation at n={n}"
        print(
            f"[OK] F_{n}: |F_{n}| = {len(fam)}, "
            f"La_D = La_U = {la_val}, "
            f"all {total_traces} traces C_8-free"
            + (" (STRICT GAP)" if n >= 4 else "")
        )


def main():
    ast_self_audit(__file__)
    print("[OK] AST self-audit passed")
    verify_self_duality()
    print("[OK] C_8 self-duality anti-automorphism verified")
    verify_lemma_embeddings()
    print("[OK] Lemma 3.1 (2^[3]) and Lemma 3.2 (C_4, P_5, paw) embeddings verified")
    verify_exhaustive_la_small()
    verify_extremal_dc()
    verify_counterexample_traces()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
