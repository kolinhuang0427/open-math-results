"""Pure-integer exact verifier for Joyner (DMTCS 10:1, 2008) Conjectures 3 and 4.

Verifies for all 15 odd primes 3 <= p <= 53:
- Cyclotomic ring identities in F_2[x]/(x^p - 1): r_N + r_Q = 1 + 1_p,
  1_p^2 = 1_p, involution action r_N*, r_Q*, and kernel/dimension of phi.
- Conjecture 3 (p. 133):
    * p == 3 (mod 4): C_{NQ} = C_{NQ}^perp (self-dual, dim p).
    * p == 1 (mod 4): C_{NQ} + C_{NQ}^perp = F_2^{2p} direct sum (LCD, dim p-1),
      plus explicit dual decomposition C_{NQ}^perp = sigma(C_{NQ}) + span{(1_p,0),(0,1_p)}.
- Conjecture 4 (p. 139, p == 1 (mod 4)):
    * (1_p, 1_p) not in C_{NQ}, dim C' = p, (C')^perp = sigma(C') (isodual,
      hence formally self-dual).
- Full weight distributions matching Example 1 (p = 5, 7, 11, 13) and
  Example 4 (p = 13, C'), plus C' weight distribution A + A* at p = 5 and p = 13.

Strict whitelist: imports ['ast', 'sys'], exact integer Add/Sub/Mult only,
no augmented assignments, no floats/divisions/mods/powers/shifts/bitwise ops.
"""
import ast
import sys


def ast_self_audit(path):
    with open(path, "r") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"]
    assert sorted(binops) == ["Add", "Mult", "Sub"]
    assert sorted(augops) == []
    assert sorted(unops) == ["USub"]
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


def mod_p(x, p):
    while x >= p:
        x = x - p
    while x < 0:
        x = x + p
    return x


def is_even(x):
    if x < 0:
        x = -x
    while x >= 2:
        x = x - 2
    return x == 0


def bit(x):
    if is_even(x):
        return 0
    return 1


def mul_p(a, b, p):
    acc = 0
    for _ in range(b):
        acc = mod_p(acc + a, p)
    return acc


def quad_sets(p):
    q = []
    for a in range(1, p):
        s = mul_p(a, a, p)
        if s not in q:
            q.append(s)
    q.sort()
    n = []
    for a in range(1, p):
        if a not in q:
            n.append(a)
    return n, q


def vec_from_set(s, p):
    v = [0] * p
    for a in s:
        v[a] = 1
    return v


def ring_mul_f2(a, b, p):
    res = [0] * p
    for i in range(p):
        if a[i] == 1:
            for j in range(p):
                if b[j] == 1:
                    idx = mod_p(i + j, p)
                    res[idx] = bit(res[idx] + 1)
    return res


def ring_add_f2(a, b, p):
    return [bit(a[i] + b[i]) for i in range(p)]


def ring_star(a, p):
    res = [0] * p
    for i in range(p):
        res[mod_p(p - i, p)] = a[i]
    return res


def shift_vec(v, a, p):
    res = [0] * p
    for i in range(p):
        res[mod_p(i + a, p)] = v[i]
    return res


def gf2_rref(rows, ncols):
    mat = [list(r) for r in rows]
    pivots = []
    r = 0
    nrows = len(mat)
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if mat[i][c] == 1:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            mat[r], mat[piv] = mat[piv], mat[r]
        for i in range(nrows):
            if i != r and mat[i][c] == 1:
                row_i = mat[i]
                row_r = mat[r]
                for j in range(c, ncols):
                    row_i[j] = bit(row_i[j] + row_r[j])
        pivots.append(c)
        r = r + 1
    return mat[:r], pivots


def gf2_rank(rows, ncols):
    _, pivots = gf2_rref(rows, ncols)
    return len(pivots)


def gf2_nullspace(rows, ncols):
    rref, pivots = gf2_rref(rows, ncols)
    free_cols = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free_cols:
        v = [0] * ncols
        v[fc] = 1
        for row_idx in range(len(pivots)):
            pc = pivots[row_idx]
            if rref[row_idx][fc] == 1:
                v[pc] = 1
        basis.append(v)
    return basis


def dot_f2(u, v):
    s = 0
    for i in range(len(u)):
        if u[i] == 1 and v[i] == 1:
            s = s + 1
    return bit(s)


def all_weights_from_basis(basis, n):
    counts = [0] * (n + 1)
    cur = [0] * n
    k = len(basis)

    def rec(idx, w):
        if idx == k:
            counts[w] = counts[w] + 1
            return
        rec(idx + 1, w)
        b = basis[idx]
        nw = w
        for j in range(n):
            if b[j] == 1:
                if cur[j] == 0:
                    cur[j] = 1
                    nw = nw + 1
                else:
                    cur[j] = 0
                    nw = nw - 1
        rec(idx + 1, nw)
        for j in range(n):
            if b[j] == 1:
                if cur[j] == 0:
                    cur[j] = 1
                else:
                    cur[j] = 0

    rec(0, 0)
    return counts


def check_prime(p):
    n_set, q_set = quad_sets(p)
    assert len(n_set) == len(q_set)
    assert 2 * len(n_set) == p - 1
    r_n = vec_from_set(n_set, p)
    r_q = vec_from_set(q_set, p)
    zero_p = [0] * p
    one_p = [1] + [0] * (p - 1)
    ones_p = [1] * p
    one_plus_ones = ring_add_f2(one_p, ones_p, p)

    # Ring identities (1)-(5)
    assert ring_mul_f2(ones_p, ones_p, p) == ones_p
    assert ring_add_f2(r_n, r_q, p) == one_plus_ones
    assert ring_mul_f2(one_plus_ones, one_plus_ones, p) == one_plus_ones
    assert ring_mul_f2(one_plus_ones, ones_p, p) == zero_p

    r_ns = ring_star(r_n, p)
    r_qs = ring_star(r_q, p)
    g = ring_add_f2(ring_mul_f2(r_n, r_ns, p), ring_mul_f2(r_q, r_qs, p), p)

    gens = [shift_vec(r_n, a, p) + shift_vec(r_q, a, p) for a in range(p)]
    dim_c = gf2_rank(gens, 2 * p)
    dual_basis = gf2_nullspace(gens, 2 * p)
    assert len(dual_basis) == 2 * p - dim_c

    # Verify dual characterization (*) on both C_NQ^perp basis and C_NQ generators
    for u in dual_basis:
        lhs = ring_add_f2(ring_mul_f2(u[:p], r_ns, p), ring_mul_f2(u[p:], r_qs, p), p)
        assert lhs == zero_p
    for u in dual_basis:
        for v in gens:
            assert dot_f2(u, v) == 0

    is_1_mod_4 = is_even(len(n_set))
    if is_1_mod_4:
        # Case p == 1 (mod 4)
        assert ring_mul_f2(r_n, ones_p, p) == zero_p
        assert ring_mul_f2(r_q, ones_p, p) == zero_p
        assert r_ns == r_n and r_qs == r_q
        assert g == one_plus_ones
        assert dim_c == p - 1
        # Conjecture 3: C_NQ + C_NQ^perp = F_2^{2p} direct sum
        assert gf2_rank(gens + dual_basis, 2 * p) == 2 * p
        # Explicit dual decomposition: C_NQ^perp = sigma(C_NQ) + span{(1_p, 0), (0, 1_p)}
        sigma_gens = [v[p:] + v[:p] for v in gens]
        e1 = ones_p + zero_p
        e2 = zero_p + ones_p
        decomp = sigma_gens + [e1, e2]
        assert gf2_rank(decomp, 2 * p) == p + 1
        for u in decomp:
            for v in gens:
                assert dot_f2(u, v) == 0
        assert gf2_rank(decomp + dual_basis, 2 * p) == p + 1

        # Conjecture 4: C' = span(C_NQ, (1_p, 1_p)) has dim p and (C')^perp = sigma(C')
        all_ones = ones_p + ones_p
        c_prime_gens = gens + [all_ones]
        assert gf2_rank(c_prime_gens, 2 * p) == p
        sigma_cp = [v[p:] + v[:p] for v in c_prime_gens]
        assert gf2_rank(sigma_cp, 2 * p) == p
        for u in sigma_cp:
            for v in c_prime_gens:
                assert dot_f2(u, v) == 0
        cp_dual = gf2_nullspace(c_prime_gens, 2 * p)
        assert len(cp_dual) == p
        assert gf2_rank(sigma_cp + cp_dual, 2 * p) == p
        return 1
    else:
        # Case p == 3 (mod 4)
        assert ring_mul_f2(r_n, ones_p, p) == ones_p
        assert ring_mul_f2(r_q, ones_p, p) == ones_p
        assert r_ns == r_q and r_qs == r_n
        assert g == zero_p
        assert dim_c == p
        # Conjecture 3: C_NQ = C_NQ^perp
        for u in gens:
            for v in gens:
                assert dot_f2(u, v) == 0
        return 3


def weight_dist_for(p, include_all_ones):
    n_set, q_set = quad_sets(p)
    r_n = vec_from_set(n_set, p)
    r_q = vec_from_set(q_set, p)
    gens = [shift_vec(r_n, a, p) + shift_vec(r_q, a, p) for a in range(p)]
    if include_all_ones:
        gens = gens + [[1] * (2 * p)]
    basis, _ = gf2_rref(gens, 2 * p)
    return all_weights_from_basis(basis, 2 * p)


def main():
    imports, binops, augops, unops, fconsts, open_calls, nodes = ast_self_audit(sys.argv[0])

    # All 15 odd primes 3 <= p <= 53
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    c1 = 0
    c3 = 0
    for p in primes:
        cls = check_prime(p)
        if cls == 1:
            c1 = c1 + 1
        else:
            c3 = c3 + 1

    # Verify Example 1 weight distributions (p = 5, 7, 11, 13)
    ex1_p5 = [1, 0, 0, 0, 5, 0, 10, 0, 0, 0, 0]
    ex1_p7 = [1, 0, 0, 0, 14, 0, 49, 0, 49, 0, 14, 0, 0, 0, 1]
    ex1_p11 = [1, 0, 0, 0, 0, 0, 77, 0, 330, 0, 616, 0, 616, 0, 330, 0, 77, 0, 0, 0, 0, 0, 1]
    ex1_p13 = [
        1, 0, 0, 0, 0, 0, 0, 0, 273, 0, 598, 0, 1105, 0,
        1300, 0, 598, 0, 182, 0, 39, 0, 0, 0, 0, 0, 0,
    ]
    assert weight_dist_for(3, False) == [1, 0, 3, 0, 3, 0, 1]
    assert weight_dist_for(5, False) == ex1_p5
    assert weight_dist_for(7, False) == ex1_p7
    assert weight_dist_for(11, False) == ex1_p11
    assert weight_dist_for(13, False) == ex1_p13

    # Verify Conjecture 4 weight distribution A + A* at p = 5 and p = 13 (Example 4)
    ex4_p13 = [
        1, 0, 0, 0, 0, 0, 39, 0, 455, 0, 1196, 0, 2405, 0,
        2405, 0, 1196, 0, 455, 0, 39, 0, 0, 0, 0, 0, 1,
    ]
    for p, expected_cp in [
        (5, [1, 0, 0, 0, 15, 0, 15, 0, 0, 0, 1]),
        (13, ex4_p13),
    ]:
        w_c = weight_dist_for(p, False)
        w_cp = weight_dist_for(p, True)
        w_rev = list(reversed(w_c))
        assert w_cp == [w_c[i] + w_rev[i] for i in range(2 * p + 1)]
        assert w_cp == expected_cp

    print(
        "AST_SELF_AUDIT=PASS imports=" + str(imports)
        + " binops=" + str(binops)
        + " augops=" + str(augops)
        + " unops=" + str(unops)
        + " fconsts=" + str(fconsts)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )
    print(
        "CLEAN_JOYNER08_QQR_DUALITY_OK primes=" + str(len(primes))
        + " p1mod4=" + str(c1)
        + " p3mod4=" + str(c3)
        + " p3=match ex1=match ex4_p13=match conj4_p5=match"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
