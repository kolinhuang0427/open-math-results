"""Pure-integer exact verification probe for Aisbett (DMTCS 17:2, 2015, dmtcs.2141) Question 5.3.

Finite sanity check only — does not by itself prove the universal theorem (see COUNTEREXAMPLE.md).
Verifies:
1. AST self-audit: only `ast` and `sys` imported, no float/complex literals, no Div/FloorDiv/Mod/Pow,
   no augmented assignments, no forbidden names/attributes, single open() reading sys.argv[0].
2. Exact binary-tree bijection T(tau) (pre-order labeling n+1-i, in-order readout) and spine structure
   S(T(tau)) for every counterexample pair and every tau in S_k(132) for k=1..6.
3. Brute-force pattern popularity counts across ALL C_n 132-avoiding permutations:
   - k=6, n=7: A_7(543621) = A_7(456321) = 25 (S = <3,3> <_L <4,1,1>)
   - k=6, n=7: A_7(435261) = A_7(345621) = 22 (S = <2,2,2> <_L <3,1,1,1>)
   - k=6, n=8: A_8(543621) = 360 > 357 = A_8(456321)
   - k=6, n=8: A_8(435261) = 284 > 283 = A_8(345621)
   - k=8, n=9: A_9(76548321) = 37 > 36 = A_9(67584321) (S = <4,4> <_L <5,2,1>)
4. Closed form 2*A_{k+1}(tau) == sum(a_i^2) + 5k + 2:
   - Brute force for ALL tau in S_k(132) for k=1..6 (and check eq(tau,mu) => same A_{k+1}).
   - Exact DP recurrence for ALL partitions of k=1..10.
5. Infinite-family algebra for even k=2r and odd k=2r+1, r=4..12:
   sum_sq(<r,r>) - sum_sq(<r+1,2,1^{r-3}>) == r*r - 3*r - 2 >= 2.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unops = (ast.Not, ast.USub)
    banned_names = {
        "eval", "exec", "compile", "float", "complex", "pow", "divmod",
        "round", "abs", "__import__", "input", "globals", "locals", "vars",
    }
    banned_attrs = {"__subclasses__", "__globals__", "__builtins__", "__code__"}
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(str(node.module))
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            assert isinstance(node.op, allowed_binops), f"Disallowed binop: {type(node.op).__name__}"
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            assert isinstance(node.op, ast.Add), f"Disallowed augop: {type(node.op).__name__}"
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
            assert isinstance(node.op, allowed_unops), f"Disallowed unop: {type(node.op).__name__}"
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                fconsts += 1
            elif type(node.value).__name__ == "complex":
                cconsts += 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                bad_names += 1
            elif node.id == "open":
                open_calls += 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_attrs:
                bad_attrs += 1
    assert imports == allowed_imports, f"Unexpected imports: {sorted(imports)}"
    assert augops <= {"Add"}, f"Unexpected augops: {sorted(augops)}"
    assert fconsts == 0 and cconsts == 0
    assert open_calls == 1, f"Unexpected open_calls: {open_calls}"
    assert bad_names == 0 and bad_attrs == 0
    return (
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} binops={sorted(binops)} "
        f"augops={sorted(augops)} unops={sorted(unops)} fconsts={fconsts} "
        f"cconsts={cconsts} open_calls={open_calls} bad_names={bad_names} "
        f"bad_attrs={bad_attrs} nodes={nodes}"
    )


def gen_132(n):
    if n == 0:
        return [()]
    res = []
    for left_len in range(n):
        off = n - left_len - 1
        left_list = gen_132(left_len)
        right_list = gen_132(off)
        for left_p in left_list:
            shifted = tuple(x + off for x in left_p)
            for right_p in right_list:
                res.append(shifted + (n,) + right_p)
    return res


def avoids_132(perm):
    m = len(perm)
    for i in range(m):
        a = perm[i]
        for j in range(i + 1, m):
            c = perm[j]
            if a < c:
                for k in range(j + 1, m):
                    b = perm[k]
                    if a < b and b < c:
                        return False
    return True


def build_tree_and_check_bijection(perm):
    # Returns (root_id, left_child_dict, right_child_dict, spines_desc)
    # Follows Aisbett (2015) Section 4: label in pre-order by n+1-i, read in-order.
    n = len(perm)
    if n == 0:
        return ()
    nodes = {}

    def build(seq):
        if not seq:
            return None
        mx = seq[0]
        idx = 0
        for t in range(1, len(seq)):
            if seq[t] > mx:
                mx = seq[t]
                idx = t
        l_id = build(seq[:idx])
        r_id = build(seq[idx + 1:])
        nodes[mx] = (l_id, r_id)
        return mx

    root = build(perm)
    preorder = []
    inorder = []

    def pre(u):
        if u is None:
            return
        preorder.append(u)
        pre(nodes[u][0])
        pre(nodes[u][1])

    def ino(u):
        if u is None:
            return
        ino(nodes[u][0])
        inorder.append(u)
        ino(nodes[u][1])

    pre(root)
    ino(root)
    assert preorder == list(range(n, 0, -1)), f"Pre-order mismatch for {perm}: {preorder}"
    assert tuple(inorder) == perm, f"In-order mismatch for {perm}: {inorder}"

    # Delete all edges connecting left children to parents: each remaining component is a maximal right-chain.
    has_right_parent = set()
    for u, (_, r_id) in nodes.items():
        if r_id is not None:
            has_right_parent.add(r_id)
    spines = []
    for u in nodes:
        if u not in has_right_parent:
            length = 0
            cur = u
            while cur is not None:
                length += 1
                cur = nodes[cur][1]
            spines.append(length)
    spines.sort(reverse=True)
    return tuple(spines)


def lex_lt(p, q):
    # Strict lexicographic order on descending integer partitions of the same sum (Aisbett p. 300).
    assert sum(p) == sum(q)
    limit = len(p) if len(p) < len(q) else len(q)
    for idx in range(limit):
        if p[idx] != q[idx]:
            return p[idx] < q[idx]
    return False


def norm(seq):
    s = sorted(seq)
    mp = {}
    for idx, val in enumerate(s):
        mp[val] = idx + 1
    return tuple(mp[x] for x in seq)


def make_lj(parts):
    if not parts:
        return ()
    a = parts[0]
    k = sum(parts)
    rest = make_lj(parts[1:])
    return tuple(x + a - 1 for x in rest) + (k,) + tuple(range(a - 1, 0, -1))


def partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        return [()]
    out = []
    hi = n if n < max_part else max_part
    for first in range(hi, 0, -1):
        for rest in partitions(n - first, first):
            out.append((first,) + rest)
    return out


def count_patterns_len_n_minus_1(n, target_counts):
    perms = gen_132(n)
    for sig in perms:
        for drop in range(n):
            pat = norm(sig[:drop] + sig[drop + 1:])
            if pat in target_counts:
                target_counts[pat] += 1
    return len(perms)


def count_patterns_len_n_minus_2(n, target_counts):
    perms = gen_132(n)
    for sig in perms:
        for i in range(n):
            for j in range(i + 1, n):
                sub = sig[:i] + sig[i + 1:j] + sig[j + 1:]
                pat = norm(sub)
                if pat in target_counts:
                    target_counts[pat] += 1
    return len(perms)


def dp_A_table(max_n, max_k):
    cat = [0] * (max_n + 1)
    cat[0] = 1
    for n in range(1, max_n + 1):
        s = 0
        for i in range(n):
            s += cat[i] * cat[n - 1 - i]
        cat[n] = s

    split_cache = {}
    memo = {}

    def splits_of(tau):
        if tau in split_cache:
            return split_cache[tau]
        k = len(tau)
        res = []
        for p in range(k + 1):
            if p == 0 or p == k or min(tau[:p]) > max(tau[p:]):
                res.append((norm(tau[:p]), norm(tau[p:])))
        p_max = tau.index(k)
        if p_max == 0 or p_max == k - 1 or min(tau[:p_max]) > max(tau[p_max + 1:]):
            res.append((norm(tau[:p_max]), norm(tau[p_max + 1:])))
        t = tuple(res)
        split_cache[tau] = t
        return t

    def A(n, tau):
        if not tau:
            return cat[n]
        k = len(tau)
        if n < k:
            return 0
        if n == k:
            return 1
        key = (n, tau)
        if key in memo:
            return memo[key]
        tot = 0
        sps = splits_of(tau)
        for i in range(n):
            j = n - 1 - i
            for pref, suff in sps:
                if i < len(pref) or j < len(suff):
                    continue
                tot += A(i, pref) * A(j, suff)
        memo[key] = tot
        return tot

    return cat, A


def main():
    print(ast_self_audit(sys.argv[0]))

    # 1. Verify Catalan counts and 132-avoidance for small n <= 5.
    expected_cat = [1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862]
    for n in range(1, 6):
        ps = gen_132(n)
        assert len(ps) == expected_cat[n]
        for p in ps:
            assert avoids_132(p)

    # 2. Verify bijection and spine structures for ALL tau in S_k(132), k=1..6,
    #    and brute-force check closed form 2*A_{k+1}(tau) == sum(a_i^2) + 5k + 2.
    total_all_perms = 0
    for k in range(1, 7):
        all_k = gen_132(k)
        counts = {p: 0 for p in all_k}
        c_kp1 = count_patterns_len_n_minus_1(k + 1, counts)
        assert c_kp1 == expected_cat[k + 1]
        for p in all_k:
            sp = build_tree_and_check_bijection(p)
            sq = sum(a * a for a in sp)
            assert 2 * counts[p] == sq + 5 * k + 2, (k, p, sp, counts[p], sq)
            total_all_perms += 1

    # 3. Verify explicit counterexample pairs by direct brute force.
    t1, m1 = (5, 4, 3, 6, 2, 1), (4, 5, 6, 3, 2, 1)
    t2, m2 = (4, 3, 5, 2, 6, 1), (3, 4, 5, 6, 2, 1)
    t3, m3 = (7, 6, 5, 4, 8, 3, 2, 1), (6, 7, 5, 8, 4, 3, 2, 1)
    assert avoids_132(t1) and avoids_132(m1)
    assert avoids_132(t2) and avoids_132(m2)
    assert avoids_132(t3) and avoids_132(m3)

    sp_t1, sp_m1 = build_tree_and_check_bijection(t1), build_tree_and_check_bijection(m1)
    sp_t2, sp_m2 = build_tree_and_check_bijection(t2), build_tree_and_check_bijection(m2)
    sp_t3, sp_m3 = build_tree_and_check_bijection(t3), build_tree_and_check_bijection(m3)
    assert sp_t1 == (3, 3) and sp_m1 == (4, 1, 1) and lex_lt(sp_t1, sp_m1)
    assert sp_t2 == (2, 2, 2) and sp_m2 == (3, 1, 1, 1) and lex_lt(sp_t2, sp_m2)
    assert sp_t3 == (4, 4) and sp_m3 == (5, 2, 1) and lex_lt(sp_t3, sp_m3)

    c7 = {t1: 0, m1: 0, t2: 0, m2: 0}
    assert count_patterns_len_n_minus_1(7, c7) == 429
    assert c7[t1] == 25 and c7[m1] == 25
    assert c7[t2] == 22 and c7[m2] == 22

    c8 = {t1: 0, m1: 0, t2: 0, m2: 0}
    assert count_patterns_len_n_minus_2(8, c8) == 1430
    assert c8[t1] == 360 and c8[m1] == 357 and c8[t1] > c8[m1]
    assert c8[t2] == 284 and c8[m2] == 283 and c8[t2] > c8[m2]

    c9 = {t3: 0, m3: 0}
    assert count_patterns_len_n_minus_1(9, c9) == 4862
    assert c9[t3] == 37 and c9[m3] == 36 and c9[t3] > c9[m3]

    # 4. Cross-check DP against brute force for k=6 (n=7,8) and k=8 (n=9),
    #    and verify closed form for all partitions of k=1..10.
    cat, A = dp_A_table(11, 10)
    assert cat[:10] == expected_cat
    assert A(7, t1) == 25 and A(7, m1) == 25
    assert A(8, t1) == 360 and A(8, m1) == 357
    assert A(7, t2) == 22 and A(7, m2) == 22
    assert A(8, t2) == 284 and A(8, m2) == 283
    assert A(9, t3) == 37 and A(9, m3) == 36

    total_parts = 0
    for k in range(1, 11):
        ps = partitions(k)
        for sp in ps:
            lj = make_lj(sp)
            assert build_tree_and_check_bijection(lj) == sp
            val = A(k + 1, lj)
            sq = sum(a * a for a in sp)
            assert 2 * val == sq + 5 * k + 2, (k, sp, val, sq)
            total_parts += 1
        # Check k<=5 strict monotonicity of A_{k+1} in descending lex order
        if k <= 5:
            desc = sorted(ps, reverse=True)
            vals = [sum(a * a for a in sp) for sp in desc]
            for idx in range(len(vals) - 1):
                assert vals[idx] > vals[idx + 1]

    # 5. Check infinite family for even k=2r and odd k=2r+1 (r=4..12).
    for r in range(4, 13):
        p_even = (r, r)
        q_even = (r + 1, 2) + (1,) * (r - 3)
        assert sum(p_even) == 2 * r and sum(q_even) == 2 * r
        assert lex_lt(p_even, q_even)
        diff_even = sum(a * a for a in p_even) - sum(a * a for a in q_even)
        assert diff_even == r * r - 3 * r - 2 and diff_even >= 2

        p_odd = (r, r, 1)
        q_odd = (r + 1, 2) + (1,) * (r - 2)
        assert sum(p_odd) == 2 * r + 1 and sum(q_odd) == 2 * r + 1
        assert lex_lt(p_odd, q_odd)
        diff_odd = sum(a * a for a in p_odd) - sum(a * a for a in q_odd)
        assert diff_odd == r * r - 3 * r - 2 and diff_odd >= 2

    # Double-check Proposition 5.1 anchor values for k=4 (3241 vs 3421).
    c4_5 = {(3, 2, 4, 1): 0, (3, 4, 2, 1): 0}
    count_patterns_len_n_minus_1(5, c4_5)
    assert c4_5[(3, 2, 4, 1)] == 15 and c4_5[(3, 4, 2, 1)] == 16
    assert A(6, (3, 2, 4, 1)) == 141 and A(6, (3, 4, 2, 1)) == 158

    print(
        f"DMTCS2141_PUSH_OK all_perms_k1_6={total_all_perms} parts_k1_10={total_parts} "
        f"k6_n7_eq=(25,25),(22,22) k6_n8_rev=(360,357),(284,283) k8_n9_rev=(37,36) "
        f"inf_family_r=4..12 ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
