"""Exact integer/stdlib verifier for Bhattacharyya-Grigorescu-Nordstrom-Xie
(arXiv:1008.4401v2 / ECCC TR10-136, 2010) Section 6 disproof.

Zero floats, zero third-party imports, zero banned operators
(/, //, %, **, <<, >>, &, |, ^, ~), AST-self-audited.
"""

import ast
import itertools
import pathlib


BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
)
BANNED_UNARYOPS = (ast.Invert,)
BANNED_AUGOPS = BANNED_BINOPS


def self_audit_ast() -> int:
    source = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float literal forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, BANNED_UNARYOPS):
            raise AssertionError("Banned UnaryOp: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_AUGOPS):
            raise AssertionError("Banned AugAssign: " + type(node.op).__name__)
    return count


def add_mod2(a: int, b: int) -> int:
    return 0 if a == b else 1


def vec_add(u: tuple, v: tuple) -> tuple:
    return tuple(add_mod2(a, b) for a, b in zip(u, v))


def vec_zero(d: int) -> tuple:
    return tuple(0 for _ in range(d))


def basis_vec(d: int, idx: int) -> tuple:
    return tuple(1 if i == idx else 0 for i in range(d))


def vec_weight(v: tuple) -> int:
    total = 0
    for b in v:
        total += b
    return total


def is_odd(n: int) -> bool:
    rem = n
    while rem >= 2:
        rem -= 2
    return rem == 1


def parity_fn_val(v: tuple) -> int:
    return 0 if is_odd(vec_weight(v)) else 1


def cycle_matroid(k: int) -> tuple:
    """Standard binary representation of (M(C_k), 0^{k-1}1) in F_2^{k-1}."""
    assert k >= 3
    d = k - 1
    vecs = [basis_vec(d, i) for i in range(d)]
    vecs.append(tuple(1 for _ in range(d)))
    labels = tuple([0 for _ in range(d)] + [1])
    return (d, tuple(vecs), labels)


def apply_linear(basis_imgs: tuple, v: tuple, out_dim: int) -> tuple:
    acc = vec_zero(out_dim)
    for bit, img in zip(v, basis_imgs):
        if bit == 1:
            acc = vec_add(acc, img)
    return acc


def count_labeled_homs(src: tuple, dst: tuple) -> int:
    d_src, v_src, l_src = src
    d_dst, v_dst, l_dst = dst
    dst_label = {w: lab for w, lab in zip(v_dst, l_dst)}
    # Every basis vector e_i in src has label l_src[i].
    choices = []
    for i in range(d_src):
        lab_i = l_src[i]
        choices.append([w for w, lw in zip(v_dst, l_dst) if lw == lab_i])
    total = 0
    for imgs in itertools.product(*choices):
        ok = True
        for v, lv in zip(v_src, l_src):
            mapped = apply_linear(imgs, v, d_dst)
            if mapped not in dst_label or dst_label[mapped] != lv:
                ok = False
                break
        if ok:
            total += 1
    return total


def all_vectors(n: int) -> tuple:
    return tuple(itertools.product((0, 1), repeat=n))


def is_linearly_independent(vecs: tuple, n: int) -> bool:
    """Gaussian elimination over F_2 with zero banned ops."""
    rows = [list(v) for v in vecs]
    piv_row = 0
    for col in range(n):
        found = -1
        for r in range(piv_row, len(rows)):
            if rows[r][col] == 1:
                found = r
                break
        if found == -1:
            continue
        rows[piv_row], rows[found] = rows[found], rows[piv_row]
        for r in range(len(rows)):
            if r != piv_row and rows[r][col] == 1:
                rows[r] = [add_mod2(rows[r][c], rows[piv_row][c]) for c in range(n)]
        piv_row += 1
    return piv_row == len(vecs)


def contains_pattern(f_map: dict, n: int, mat: tuple, injective: bool) -> bool:
    d, vecs, labels = mat
    dom = tuple(f_map.keys())
    if injective and d > n:
        return False
    zero_vecs = [v for v, lab in zip(vecs, labels) if lab == 0]
    for imgs in itertools.product(dom, repeat=d):
        # Quick reject on basis vectors (which are the first d vectors with label 0).
        if len(zero_vecs) >= d:
            bad = False
            for i in range(d):
                if f_map[imgs[i]] != labels[i]:
                    bad = True
                    break
            if bad:
                continue
        if injective and not is_linearly_independent(imgs, n):
            continue
        ok = True
        for v, lv in zip(vecs, labels):
            if f_map[apply_linear(imgs, v, n)] != lv:
                ok = False
                break
        if ok:
            return True
    return False


def zero_set_is_subspace(zset: frozenset, n: int) -> bool:
    if len(zset) == 0:
        return False
    if vec_zero(n) not in zset:
        return False
    for u in zset:
        for v in zset:
            if vec_add(u, v) not in zset:
                return False
    return True


def zero_set_is_affine(zset: frozenset, n: int) -> bool:
    if len(zset) == 0:
        return False
    anchor = next(iter(zset))
    shifted = frozenset(vec_add(u, anchor) for u in zset)
    return zero_set_is_subspace(shifted, n)


def hamming_dist(f_bits: tuple, g_bits: tuple) -> int:
    d = 0
    for a, b in zip(f_bits, g_bits):
        if a != b:
            d += 1
    return d


def generate_all_subspaces(n: int) -> set:
    dom = all_vectors(n)
    subs = set()
    subs.add(frozenset([vec_zero(n)]))
    frontier = [frozenset([vec_zero(n)])]
    while frontier:
        cur = frontier.pop()
        for v in dom:
            if v in cur:
                continue
            nxt = set(cur)
            for u in cur:
                nxt.add(vec_add(u, v))
            f_nxt = frozenset(nxt)
            if f_nxt not in subs:
                subs.add(f_nxt)
                frontier.append(f_nxt)
    return subs


def check_eulerian_multiset(k_src: int, k_dst: int) -> int:
    """Count 3-edge/4-edge multisets in C_{k_dst} with all even vertex degrees."""
    valid = 0
    edge_indices = tuple(range(k_dst))
    for choice in itertools.product(edge_indices, repeat=k_src):
        deg = [0 for _ in range(k_dst)]
        for e in choice:
            nxt = e + 1 if e + 1 < k_dst else 0
            deg[e] += 1
            deg[nxt] += 1
        if all(not is_odd(dv) for dv in deg):
            valid += 1
    return valid


def main() -> None:
    ast_nodes = self_audit_ast()

    c3 = cycle_matroid(3)
    c4 = cycle_matroid(4)
    c5 = cycle_matroid(5)
    c6 = cycle_matroid(6)
    c7 = cycle_matroid(7)

    # 1. Verify non-existence of labeled matroid homomorphisms.
    assert count_labeled_homs(c3, c4) == 0
    assert count_labeled_homs(c4, c3) == 0
    assert count_labeled_homs(c3, c5) == 0
    assert count_labeled_homs(c3, c6) == 0
    assert count_labeled_homs(c3, c7) == 0
    assert count_labeled_homs(c4, c6) == 0
    # Verify existence of (M(C_5), 0^4 1) -> (M(C_3), 0^2 1).
    hom_c5_c3 = count_labeled_homs(c5, c3)
    assert hom_c5_c3 > 0
    e1, e2 = basis_vec(2, 0), basis_vec(2, 1)
    witness_phi = (e1, e1, e1, e2)
    assert apply_linear(witness_phi, (1, 1, 1, 1), 2) == vec_add(e1, e2)

    # 2. Graph-theoretic Eulerian multiset check (no 3 edges of C_4 or C_5 sum to 0).
    assert check_eulerian_multiset(3, 4) == 0
    assert check_eulerian_multiset(3, 5) == 0
    # Also C_4 with 3 edges labeled 0 in C_3 (only 2 edges of label 0): checked above via homs.
    c4_to_c3_even_zero = 0
    for choice in itertools.product((0, 1), repeat=3):
        # Assign last edge to edge 2 = e1 + e2; check mod-2 sum equals edge 2.
        acc = vec_zero(2)
        for e in choice:
            acc = vec_add(acc, basis_vec(2, e))
        if acc == (1, 1):
            c4_to_c3_even_zero += 1
    assert c4_to_c3_even_zero == 0

    # 3. Exhaustive check over ALL 2^8 = 256 Boolean functions on F_2^3.
    n3 = 3
    dom3 = all_vectors(n3)
    subs3 = generate_all_subspaces(n3)
    assert len(subs3) == 16
    affs3 = set()
    for s in subs3:
        for a in dom3:
            affs3.add(frozenset(vec_add(u, a) for u in s))
    assert len(affs3) == 51

    c3_free = set()
    c4_free = set()
    c5_free = set()
    inj_c3_free = set()
    inj_c4_free = set()
    all_funcs3 = tuple(itertools.product((0, 1), repeat=len(dom3)))
    assert len(all_funcs3) == 256

    for f_bits in all_funcs3:
        f_map = {v: b for v, b in zip(dom3, f_bits)}
        zset = frozenset(v for v, b in zip(dom3, f_bits) if b == 0)
        is_c3 = not contains_pattern(f_map, n3, c3, False)
        is_c4 = not contains_pattern(f_map, n3, c4, False)
        is_c5 = not contains_pattern(f_map, n3, c5, False)
        # Check exact algebraic characterizations.
        assert is_c3 == (len(zset) == 0 or zero_set_is_subspace(zset, n3))
        assert is_c5 == (len(zset) == 0 or zero_set_is_subspace(zset, n3))
        assert is_c4 == (len(zset) == 0 or zero_set_is_affine(zset, n3))
        if is_c3:
            c3_free.add(f_bits)
        if is_c4:
            c4_free.add(f_bits)
        if is_c5:
            c5_free.add(f_bits)
        if not contains_pattern(f_map, n3, c3, True):
            inj_c3_free.add(f_bits)
        if not contains_pattern(f_map, n3, c4, True):
            inj_c4_free.add(f_bits)

    assert len(c3_free) == 17
    assert len(c5_free) == 17
    assert len(c4_free) == 52
    assert c3_free == c5_free
    assert c3_free.issubset(c4_free)
    assert c3_free != c4_free
    assert inj_c3_free.issubset(inj_c4_free)
    assert inj_c3_free != inj_c4_free

    # Parity separator on F_2^3.
    par3 = tuple(parity_fn_val(v) for v in dom3)
    assert par3 in c4_free
    assert par3 not in c3_free
    assert par3 in inj_c4_free
    assert par3 not in inj_c3_free
    min_d3 = min(hamming_dist(par3, g) for g in c3_free)
    min_d3_inj = min(hamming_dist(par3, g) for g in inj_c3_free)
    assert min_d3 == 4
    assert min_d3_inj == 3

    # 4. Exact check on F_2^4 for parity separator and all subspaces/affine subspaces.
    n4 = 4
    dom4 = all_vectors(n4)
    subs4 = generate_all_subspaces(n4)
    assert len(subs4) == 67
    par4_map = {v: parity_fn_val(v) for v in dom4}
    par4_bits = tuple(par4_map[v] for v in dom4)
    assert not contains_pattern(par4_map, n4, c4, False)
    assert contains_pattern(par4_map, n4, c3, True)
    # Distance from par4 to empty + all 67 subspaces of F_2^4.
    min_d4 = len(dom4)
    for z in [frozenset()] + list(subs4):
        g_bits = tuple(0 if v in z else 1 for v in dom4)
        dist = hamming_dist(par4_bits, g_bits)
        if dist < min_d4:
            min_d4 = dist
    assert min_d4 == 8
    # Verify injective-L distance on n=4: S' = S u {0} is a subspace, so flipping 0 drops at most 1.
    min_d4_inj = len(dom4)
    for z in [frozenset()] + list(subs4):
        g_bits = tuple(0 if (v in z and v != vec_zero(n4)) else 1 for v in dom4)
        dist = hamming_dist(par4_bits, g_bits)
        if dist < min_d4_inj:
            min_d4_inj = dist
    assert min_d4_inj == 7

    print(
        f"ALL_CHECKS_PASSED AST_NODES={ast_nodes} "
        f"HOM_C5_C3={hom_c5_c3} "
        f"N3_C3={len(c3_free)} N3_C4={len(c4_free)} N3_C5={len(c5_free)} "
        f"N3_INJ_C3={len(inj_c3_free)} N3_INJ_C4={len(inj_c4_free)} "
        f"PAR3_MIN_D={min_d3} PAR3_INJ_MIN_D={min_d3_inj} "
        f"N4_SUBS={len(subs4)} PAR4_MIN_D={min_d4} PAR4_INJ_MIN_D={min_d4_inj}"
    )


if __name__ == "__main__":
    main()
