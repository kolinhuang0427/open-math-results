"""Exact zero-float pure-stdlib verifier for BCS13 Problem 5.2 disproof.

Target: targets/bcs-1310.2017-halfspace-bilipschitz-transitive
Claim:  For all integers k >= 1, m >= 1 (n = k + m),
            H_{k,m} = { (u, y) in {-1,1}^k x {-1,1}^m :
                        -2k(m-1) + 1 + 2*sum(u) + 2k*sum(y) >= 0 }
        equals U disjoint-union V (size 2^k + m), is tie-free, non-degenerate
        (every coordinate pivotal), and geodesically convex in {-1,1}^n
        (graph distance == Hamming distance), with
            |B_{H_{k,m}}(q, 1)| = k + m + 1   and   |B_{H_{k,m}}(p, k)| = 2^k
        for q = (+1^k, +1^m), p = (-1^k, +1^m).
        Whenever k + m + 1 > 2^k, every bijection f: H_{k,m} -> H_{k,m} with
        f(q) = p satisfies max_{z != w} dist(f(z), f(w)) / dist(z, w) >= k + 1.

Strict constraints: pure stdlib only, zero floats, zero complex, zero ast.Div,
zero ast.Pow / pow(), with an AST self-audit executed before verification.
"""

import ast
import collections
import itertools


def ast_self_audit() -> None:
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    forbidden_imports = {"math", "numpy", "scipy", "sympy", "fractions", "decimal", "cmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_imports:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in forbidden_imports:
                raise AssertionError(f"Forbidden import-from: {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Forbidden numeric constant: {node.value!r}")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden true division operator '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden power operator '**'")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex", "pow"}:
                raise AssertionError(f"Forbidden call: {node.func.id}")


def eval_L(k: int, m: int, x: tuple[int, ...]) -> int:
    assert len(x) == k + m
    for val in x:
        assert val == -1 or val == 1
    su = sum(x[:k])
    sy = sum(x[k:])
    return -2 * k * (m - 1) + 1 + 2 * su + 2 * k * sy


def hamming(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    return sum(1 for u, v in zip(a, b) if u != v)


def flip(x: tuple[int, ...], idx: int) -> tuple[int, ...]:
    lst = list(x)
    lst[idx] = -lst[idx]
    return tuple(lst)


def suite_1_exhaustive_small() -> None:
    cases = [
        (1, 1), (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 1), (2, 2), (2, 3), (2, 4), (2, 5),
        (3, 1), (3, 4), (3, 5), (3, 8),
        (4, 1), (4, 5), (4, 7),
    ]
    for k, m in cases:
        n = k + m
        assert n <= 11
        H = []
        U_expected = set()
        V_expected = set()
        for u in itertools.product((-1, 1), repeat=k):
            U_expected.add(u + (1,) * m)
        for j in range(m):
            y = [1] * m
            y[j] = -1
            V_expected.add((1,) * k + tuple(y))
        assert U_expected.isdisjoint(V_expected)
        expected = U_expected | V_expected

        for mask in range(1 << n):
            x = tuple(1 if (mask >> i) & 1 else -1 for i in range(n))
            val = eval_L(k, m, x)
            # Tie-free: L(x) is always odd, hence nonzero.
            assert (val & 1) == 1
            assert val != 0
            if val >= 0:
                H.append(x)

        H_set = set(H)
        assert H_set == expected
        assert len(H) == (1 << k) + m

        # Every coordinate is pivotal.
        for idx in range(n):
            found = False
            for x in H:
                xf = flip(x, idx)
                if xf not in H_set:
                    found = True
                    break
            assert found, f"Coordinate {idx} not pivotal for k={k}, m={m}"

        # Build induced subgraph adjacency and verify graph dist == Hamming dist for all pairs.
        adj: dict[tuple[int, ...], list[tuple[int, ...]]] = {x: [] for x in H}
        for x in H:
            for idx in range(n):
                xf = flip(x, idx)
                if xf in H_set:
                    adj[x].append(xf)

        for src in H:
            dist_map = {src: 0}
            dq = collections.deque([src])
            while dq:
                cur = dq.popleft()
                dc = dist_map[cur]
                for nxt in adj[cur]:
                    if nxt not in dist_map:
                        dist_map[nxt] = dc + 1
                        dq.append(nxt)
            assert len(dist_map) == len(H), f"Disconnected for k={k}, m={m}"
            for dst, gd in dist_map.items():
                assert gd == hamming(src, dst)

        q = (1,) * k + (1,) * m
        p = (-1,) * k + (1,) * m
        assert q in H_set and p in H_set

        bq1 = {z for z in H if hamming(q, z) <= 1}
        bpk = {z for z in H if hamming(p, z) <= k}
        assert len(bq1) == k + m + 1
        assert bpk == U_expected
        assert len(bpk) == (1 << k)

        if k + m + 1 > (1 << k):
            assert len(bq1) - 1 > len(bpk) - 1

    print(f"Suite 1 PASSED: exhaustive hypercube audit on {len(cases)} (k,m) pairs (n <= 11)")


def suite_2_exhaustive_bijections() -> None:
    # Exhaustively enumerate ALL bijections f: H_{k,m} -> H_{k,m} with f(q) = p
    # for (1,2) [6], (1,3) [24], and (2,4) [5040].
    # Check using pure integer inequality: exists z != w with dist(f(z),f(w)) >= (k+1)*dist(z,w).
    for k, m in [(1, 2), (1, 3), (2, 4)]:
        n = k + m
        H = []
        for mask in range(1 << n):
            x = tuple(1 if (mask >> i) & 1 else -1 for i in range(n))
            if eval_L(k, m, x) >= 0:
                H.append(x)
        q = (1,) * k + (1,) * m
        p = (-1,) * k + (1,) * m
        q_idx = H.index(q)
        p_idx = H.index(p)
        size = len(H)
        dmat = [[hamming(H[i], H[j]) for j in range(size)] for i in range(size)]
        other_src = [i for i in range(size) if i != q_idx]
        other_dst = [i for i in range(size) if i != p_idx]

        count = 0
        min_max_stretch_num = None
        # Since all pairs with d(z,w)=1 already force ratio >= k+1, we track exact
        # integer max stretch >= k+1 witness and also check if exact stretch k+1 is attained.
        attains_exact_k_plus_1 = False
        for perm in itertools.permutations(other_dst):
            count += 1
            f = [0] * size
            f[q_idx] = p_idx
            for s, t in zip(other_src, perm):
                f[s] = t

            forced = False
            exact_le = True
            for i in range(size):
                for j in range(i + 1, size):
                    num = dmat[f[i]][f[j]]
                    den = dmat[i][j]
                    if num >= (k + 1) * den:
                        forced = True
                    if num > (k + 1) * den:
                        exact_le = False
            assert forced, f"Counterexample bijection found for k={k}, m={m}: {f}"
            if exact_le:
                attains_exact_k_plus_1 = True
        assert attains_exact_k_plus_1, f"Bound k+1 not attained for k={k}, m={m}"
        print(f"Suite 2 ({k},{m}) PASSED: all {count} bijections with f(q)=p force stretch >= {k+1} (sharp)")


def suite_3_large_n_and_witnesses() -> None:
    # Check k = max(1, C), m = 2^k for C = 1..15 (up to n = 32783).
    for c_int in range(1, 16):
        k = c_int
        m = 1 << k
        n = k + m
        assert k + m + 1 > (1 << k)
        # Check exact affine sign on p, q, and all edge/boundary witnesses (compact for large n).
        # L(u, y) = -2k(m-1) + 1 + 2*sum(u) + 2k*sum(y).
        su_q = k
        su_p = -k
        sy_0 = m
        sy_1 = m - 2
        sy_2 = m - 4
        L_q = -2 * k * (m - 1) + 1 + 2 * su_q + 2 * k * sy_0
        L_p = -2 * k * (m - 1) + 1 + 2 * su_p + 2 * k * sy_0
        L_q_flip_u = -2 * k * (m - 1) + 1 + 2 * (su_q - 2) + 2 * k * sy_0
        L_q_flip_y = -2 * k * (m - 1) + 1 + 2 * su_q + 2 * k * sy_1
        L_v_flip_u = -2 * k * (m - 1) + 1 + 2 * (su_q - 2) + 2 * k * sy_1
        L_p_flip_y = -2 * k * (m - 1) + 1 + 2 * su_p + 2 * k * sy_1
        L_max_r2 = -2 * k * (m - 1) + 1 + 2 * su_q + 2 * k * sy_2

        assert L_q == 4 * k + 1 and L_q > 0
        assert L_p == 1 and L_p > 0
        assert L_q_flip_u == 4 * k - 3 and L_q_flip_u > 0
        assert L_q_flip_y == 1 and L_q_flip_y > 0
        assert L_v_flip_u == -3 and L_v_flip_u < 0
        assert L_p_flip_y == -4 * k + 1 and L_p_flip_y < 0
        assert L_max_r2 == -4 * k + 1 and L_max_r2 < 0

    # Check the explicit formula for every n in [3, 200]:
    # n == 3: k=1, m=2; n >= 4: k = floor(log2(n)) - 1 = n.bit_length() - 2, m = n - k.
    for n in range(3, 201):
        floor_log2 = n.bit_length() - 1
        if n == 3:
            k = 1
        else:
            k = floor_log2 - 1
        m = n - k
        assert k >= 1 and m >= 1
        assert (1 << k) < k + m + 1
        assert k + 1 >= floor_log2
        if n >= 4:
            assert k + 1 == floor_log2

    # Check exact Lemma 1 algebra directly for k=1..25, m=1..25, r=0..3:
    for k in range(1, 26):
        for m in range(1, 26):
            for r in range(0, min(m, 3) + 1):
                sy = m - 2 * r
                # min and max sum(u) are -k and +k (all parities step by 2).
                for su in range(-k, k + 1, 2):
                    val = -2 * k * (m - 1) + 1 + 2 * su + 2 * k * sy
                    assert (val & 1) == 1
                    expected_in = (r == 0) or (r == 1 and su == k)
                    assert (val >= 0) == expected_in

    print("Suite 3 PASSED: C=1..15 witnesses (n<=32783), all n=3..200 log2 bound, Lemma 1 algebra k,m<=25")


def main() -> None:
    ast_self_audit()
    suite_1_exhaustive_small()
    suite_2_exhaustive_bijections()
    suite_3_large_n_and_witnesses()
    print("ALL CHECKS PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    main()
