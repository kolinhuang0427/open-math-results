"""Exact-arithmetic non-circular verification for PROOF.md
(targets/chukhin-2611.06231-ov-const-depth).

Zero floating-point literals, zero float() calls, zero '/' division operators.
Prints PASS on complete verification, else FAIL (non-zero exit).
"""

import itertools
import sys


def ceil_log2(m):
    """Exact ceil(log2(m)) for integer m >= 1."""
    assert isinstance(m, int) and m >= 1
    return (m - 1).bit_length()


def floor_log2(m):
    """Exact floor(log2(m)) for integer m >= 1."""
    assert isinstance(m, int) and m >= 1
    return m.bit_length() - 1


def eval_k_ov(lists, d):
    """Brute-force definition of k-OV_{n, d} from Chukhin preliminaries.tex."""
    k = len(lists)
    n = len(lists[0])
    for lst in lists:
        assert len(lst) == n
        for vec in lst:
            assert len(vec) == d
    for tup in itertools.product(range(n), repeat=k):
        ok = True
        for q in range(d):
            prod = 1
            for i in range(k):
                prod *= lists[i][tup[i]][q]
            if prod != 0:
                ok = False
                break
        if ok:
            return 1
    return 0


def eval_H(table, a, b, t):
    """Brute-force evaluation of H_{a, b, t}(x) = AND_u OR_j AND_r x_{u,j,r}."""
    for u in range(a):
        row_ok = False
        for j in range(b):
            all_one = True
            for r in range(t):
                if table[(u, j, r)] == 0:
                    all_one = False
                    break
            if all_one:
                row_ok = True
                break
        if not row_ok:
            return 0
    return 1


def project_sigma3(table, k, n, t, d):
    """Lemma 3 projection: H_{k, n, t} <=_proj k-OV_{n, d} for d >= k*t."""
    assert d >= k * t
    lists = []
    for i in range(k):
        lst = []
        for j in range(n):
            vec = []
            for p in range(k):
                for r in range(t):
                    if p == i:
                        vec.append(1 - table[(i, j, r)])
                    else:
                        vec.append(1)
            for _ in range(d - k * t):
                vec.append(0)
            lst.append(vec)
        lists.append(lst)
    return lists


def project_pi3(table, a, k, t, n, d):
    """Lemma 4 projection: NOT H_{a, k, t} <=_proj k-OV_{n, d} for n >= a*t,
    d >= k*(1 + ceil(log2(a)))."""
    m = ceil_log2(a)
    d0 = k * (1 + m)
    assert n >= a * t and d >= d0

    def make_vec(i, u, r):
        vec = []
        # Agreement block: (p, q) for p in 0..k-1, q in 0..m-1
        for p in range(k):
            p_next = (p + 1) % k
            for q in range(m):
                bit_q = (u >> q) & 1
                if i == p:
                    vec.append(bit_q)
                elif i == p_next:
                    vec.append(1 - bit_q)
                else:
                    vec.append(1)
        # Zero-check block: p in 0..k-1
        for p in range(k):
            if i == p:
                vec.append(table[(u, i, r)])
            else:
                vec.append(1)
        # Padding coordinates
        for _ in range(d - d0):
            vec.append(0)
        return vec

    lists = []
    for i in range(k):
        lst = []
        for u in range(a):
            for r in range(t):
                lst.append(make_vec(i, u, r))
        while len(lst) < n:
            lst.append(make_vec(i, 0, 0))
        lists.append(lst)
    return lists


def test_lemma3_exhaustive():
    configs = [
        (2, 2, 2, 4),
        (2, 2, 2, 6),  # padded d > k*t
        (2, 3, 2, 4),
        (2, 2, 3, 6),
        (3, 2, 2, 6),
        (3, 2, 2, 8),
    ]
    for k, n, t, d in configs:
        num_vars = k * n * t
        coords = [(i, j, r) for i in range(k) for j in range(n) for r in range(t)]
        for mask in range(1 << num_vars):
            table = {}
            for idx, key in enumerate(coords):
                table[key] = (mask >> idx) & 1
            lhs = eval_H(table, k, n, t)
            lists = project_sigma3(table, k, n, t, d)
            rhs = eval_k_ov(lists, d)
            if lhs != rhs:
                return False, f"Lemma 3 mismatch at {(k, n, t, d)} mask={mask}"
    return True, f"Lemma 3 exhaustive PASS ({len(configs)} configs)"


def test_lemma4_exhaustive():
    configs = [
        (1, 2, 2, 2, 2),   # a=1 (m=0)
        (1, 3, 2, 3, 3),   # a=1, k=3, padded n > a*t
        (2, 2, 2, 4, 4),   # a=2 (m=1)
        (2, 2, 2, 5, 6),   # padded n and d
        (3, 2, 2, 6, 6),   # non-power-of-two a=3 (m=2), 12 vars
        (3, 2, 2, 8, 9),   # a=3 with padded n and d
        (2, 3, 2, 4, 6),   # k=3, a=2, 12 vars
        (2, 2, 3, 6, 4),   # t=3, a=2, k=2, 12 vars
    ]
    for a, k, t, n, d in configs:
        num_vars = a * k * t
        coords = [(u, i, r) for u in range(a) for i in range(k) for r in range(t)]
        for mask in range(1 << num_vars):
            table = {}
            for idx, key in enumerate(coords):
                table[key] = (mask >> idx) & 1
            lhs = 1 - eval_H(table, a, k, t)
            lists = project_pi3(table, a, k, t, n, d)
            rhs = eval_k_ov(lists, d)
            if lhs != rhs:
                return False, f"Lemma 4 mismatch at {(a, k, t, n, d)} mask={mask}"
    return True, f"Lemma 4 exhaustive PASS ({len(configs)} configs)"


def build_and_verify_upper_bounds():
    """Build explicit DAGs for C_{Pi_3} and C_4 from Theorem 2, verify depth,
    exact gate counts, and exhaustive truth-table agreement with k-OV_{n,d}."""
    configs = [
        (2, 2, 1),
        (2, 2, 2),
        (2, 3, 2),
        (2, 2, 3),
        (3, 2, 2),
    ]
    for k, n, d in configs:
        # Build explicit DAGs represented as nodes:
        # ("LIT", i, j, l, neg) | ("CONST", val) | ("AND", [child_ids]) | ("OR", [child_ids])
        # Verify gate count and depth on the DAG structure.
        def build_circuit_sigma4():
            nodes = {}
            next_id = [0]

            def add_node(kind, payload):
                nid = next_id[0]
                next_id[0] += 1
                nodes[nid] = (kind, payload)
                return nid

            # Shared bottom AND layer B_{i, j, S}
            B = {}
            for i in range(k):
                for j in range(n):
                    for smask in range(1 << d):
                        bits = [l for l in range(d) if (smask >> l) & 1]
                        if len(bits) == 0:
                            B[(i, j, smask)] = add_node("CONST", 1)
                        elif len(bits) == 1:
                            B[(i, j, smask)] = add_node("LIT", (i, j, bits[0], 1))
                        else:
                            lits = [add_node("LIT", (i, j, l, 1)) for l in bits]
                            B[(i, j, smask)] = add_node("AND", lits)

            # Layer 2 OR gates E_{i, S}
            E = {}
            for i in range(k):
                E[(i, 0)] = add_node("CONST", 1)
                for smask in range(1, 1 << d):
                    children = [B[(i, j, smask)] for j in range(n)]
                    E[(i, smask)] = add_node("OR", children)

            # Layer 3 AND gates A_f
            A_list = []
            for f in itertools.product(range(k), repeat=d):
                masks = [0] * k
                for l, owner in enumerate(f):
                    masks[owner] |= (1 << l)
                nonempty = [E[(i, masks[i])] for i in range(k) if masks[i] != 0]
                A_list.append(add_node("AND", nonempty))

            out = add_node("OR", A_list)
            return nodes, out

        def build_circuit_pi3():
            nodes = {}
            next_id = [0]

            def add_node(kind, payload):
                nid = next_id[0]
                next_id[0] += 1
                nodes[nid] = (kind, payload)
                return nid

            B = {}
            for i in range(k):
                for j in range(n):
                    for smask in range(1, 1 << d):
                        bits = [l for l in range(d) if (smask >> l) & 1]
                        if len(bits) == 1:
                            B[(i, j, smask)] = add_node("LIT", (i, j, bits[0], 1))
                        else:
                            lits = [add_node("LIT", (i, j, l, 1)) for l in bits]
                            B[(i, j, smask)] = add_node("AND", lits)

            all_f = list(itertools.product(range(k), repeat=d))
            # Precompute nonempty owners per f
            f_masks = []
            f_nonempty_owners = []
            for f in all_f:
                masks = [0] * k
                for l, owner in enumerate(f):
                    masks[owner] |= (1 << l)
                f_masks.append(masks)
                f_nonempty_owners.append([i for i in range(k) if masks[i] != 0])

            D_list = []
            for g in itertools.product(*f_nonempty_owners):
                children = []
                for idx_f, owner in enumerate(g):
                    smask = f_masks[idx_f][owner]
                    assert smask != 0
                    for j in range(n):
                        children.append(B[(owner, j, smask)])
                D_list.append(add_node("OR", children))

            out = add_node("AND", D_list)
            return nodes, out

        def circuit_stats(nodes, out):
            # Count reachable non-input gates and compute exact depth
            depth = {}

            def get_depth(nid):
                if nid in depth:
                    return depth[nid]
                kind, payload = nodes[nid]
                if kind in ("LIT", "CONST"):
                    depth[nid] = 0
                else:
                    md = 0
                    for c in payload:
                        cd = get_depth(c)
                        if cd > md:
                            md = cd
                    depth[nid] = md + 1
                return depth[nid]

            d_out = get_depth(out)
            gate_count = sum(1 for nid in depth if nodes[nid][0] in ("AND", "OR"))
            return d_out, gate_count

        def eval_dag(nodes, out, lists):
            memo = {}

            def ev(nid):
                if nid in memo:
                    return memo[nid]
                kind, payload = nodes[nid]
                if kind == "CONST":
                    val = payload
                elif kind == "LIT":
                    i, j, l, neg = payload
                    bit = lists[i][j][l]
                    val = (1 - bit) if neg else bit
                elif kind == "AND":
                    val = 1
                    for c in payload:
                        if ev(c) == 0:
                            val = 0
                            break
                elif kind == "OR":
                    val = 0
                    for c in payload:
                        if ev(c) == 1:
                            val = 1
                            break
                else:
                    raise RuntimeError("unknown gate")
                memo[nid] = val
                return val

            return ev(out)

        nodes4, out4 = build_circuit_sigma4()
        depth4, gates4 = circuit_stats(nodes4, out4)
        bound4 = 1 + (k ** d) + k * ((1 << d) - 1) + k * n * ((1 << d) - d - 1)
        if depth4 > 4 or gates4 > bound4:
            return False, f"C_4 bound/depth fail at {(k,n,d)}: depth={depth4} gates={gates4} bound={bound4}"

        # Build C_{Pi_3} when k**(k**d) is small enough to instantiate explicitly
        check_pi3 = (k ** (k ** d)) <= 20000
        if check_pi3:
            nodes3, out3 = build_circuit_pi3()
            depth3, gates3 = circuit_stats(nodes3, out3)
            bound3 = 1 + (k ** (k ** d)) + k * n * ((1 << d) - d - 1)
            if depth3 > 3 or gates3 > bound3:
                return False, f"C_Pi3 bound/depth fail at {(k,n,d)}: depth={depth3} gates={gates3} bound={bound3}"

        # Exhaustive truth-table verification
        num_bits = k * n * d
        for mask in range(1 << num_bits):
            lists = []
            pos = 0
            for _ in range(k):
                lst = []
                for _ in range(n):
                    vec = []
                    for _ in range(d):
                        vec.append((mask >> pos) & 1)
                        pos += 1
                    lst.append(vec)
                lists.append(lst)
            truth = eval_k_ov(lists, d)
            if eval_dag(nodes4, out4, lists) != truth:
                return False, f"C_4 truth mismatch at {(k,n,d)} mask={mask}"
            if check_pi3 and eval_dag(nodes3, out3, lists) != truth:
                return False, f"C_Pi3 truth mismatch at {(k,n,d)} mask={mask}"

    return True, f"Theorem 2 explicit DAG + truth-table PASS ({len(configs)} configs)"


def test_lemma1_minterm_bound():
    """Exhaustively check Lemma 1 on CNFs over N=7 variables with max positive
    width w in {1, 2, 3}."""
    N = 7
    # Build diverse test CNFs: pure monotone, mixed positive+negative, random-like deterministic
    test_cnfs = [
        # (w, list of clauses where each clause is (pos_mask, neg_mask))
        (1, [(1 << 0, 0), (1 << 1, 1 << 0), (1 << 2, 1 << 1)]),
        (2, [(0b0000011, 0), (0b0001100, 0), (0b0110000, 0)]),
        (2, [(0b0000011, 0), (0b0001100, 0b0000001), (0b0110000, 0b0000010), (0b1000001, 0b0000100)]),
        (3, [(0b0000111, 0), (0b0111000, 0), (0b1001001, 0b0000010), (0b1010100, 0b0000001)]),
        (2, [(0b0000101, 0), (0b0001010, 0b0000001), (0b0110000, 0b0000100), (0b1000010, 0b0010000)]),
    ]
    for w, clauses in test_cnfs:
        for pos_m, _ in clauses:
            assert bin(pos_m).count("1") <= w
        # Evaluate CNF on all 2^N inputs
        sat = [False] * (1 << N)
        for x in range(1 << N):
            ok = True
            for pos_m, neg_m in clauses:
                if (x & pos_m) == 0 and ((~x) & neg_m) == 0:
                    ok = False
                    break
            sat[x] = ok
        # Find all minterms
        minterms_by_size = {}
        for x in range(1 << N):
            if not sat[x]:
                continue
            is_min = True
            for bit in range(N):
                if (x >> bit) & 1:
                    if sat[x ^ (1 << bit)]:
                        is_min = False
                        break
            if is_min:
                sz = bin(x).count("1")
                minterms_by_size[sz] = minterms_by_size.get(sz, 0) + 1
        for s, cnt in minterms_by_size.items():
            if s >= 1 and cnt > (w ** s):
                return False, f"Lemma 1 violated: w={w} s={s} cnt={cnt}"
    return True, f"Lemma 1 minterm-count PASS ({len(test_cnfs)} CNFs)"


def test_exact_arithmetic_inequalities():
    """Verify Bernoulli's inequality (k/(k-1))^k > 2, exact (k/(k-1))^a > n^k > t^k,
    exact finite-n lower bounds of Theorem 1, and exact threshold of Theorem 2."""
    for k in (2, 3, 4, 5, 10, 25):
        # Bernoulli step: k^k > 2 * (k - 1)^k
        if not (k ** k > 2 * ((k - 1) ** k)):
            return False, f"Bernoulli failed at k={k}"

    # Verify Theorem 1(2) exact integer inequalities for concrete large n = 2^L
    for k in (2, 3, 4, 5):
        for L in (12, 16, 20, 30, 50):
            n = 1 << L
            # ceil(k * log2(n)) = k * L
            a = k * (k * L)
            if n < 2 * a:
                continue
            t = n // a
            if not (t >= 2 and a * t <= n and t < n):
                return False, f"t bounds failed at k={k}, L={L}"
            # Exact check: (k/(k-1))^a > n^k <=> k^a > (k-1)^a * n^k
            if not (k ** a > ((k - 1) ** a) * (n ** k)):
                return False, f"(k/(k-1))^a > n^k failed at k={k}, L={L}"
            # Exact check: n^k > t^k
            if not (n ** k > t ** k):
                return False, f"n^k > t^k failed at k={k}, L={L}"
            # Dimension d0 = k * (1 + ceil(log2(a)))
            d0 = k * (1 + ceil_log2(a))
            if not (d0 >= 3 * k and d0 > 2 * k):
                return False, f"d0 > 2k failed at k={k}, L={L}"
            # Check Sigma_3 w = floor(k * log2(n)) = k * L satisfies 2^(w+1) > n^k and w <= a
            w_sig = k * L
            if not ((1 << (w_sig + 1)) > (n ** k) and w_sig <= a):
                return False, f"Sigma_3 inequalities failed at k={k}, L={L}"

    # Check Theorem 1(3) beats n^(k - eps) for eps = 1/10 (exact integer power: t^(10k) > n^(10k - 1))
    # Need a^k < n^(1/10); at L = 800, 10k * log2(a) < 800 for k in {2, 3, 4}.
    for k in (2, 3, 4):
        L = 800
        n = 1 << L
        a = k * (k * L)
        t = n // a
        if not (t ** (10 * k) > n ** (10 * k - 1)):
            return False, f"n^(k - 1/10) check failed at k={k}, L={L}"

    # Check Theorem 2(1) threshold: when k^d <= log_k(n), k^(k^d) <= n
    for k in (2, 3, 4):
        for d in (1, 2, 3):
            exp = k ** d
            n = k ** exp
            if not (k ** (k ** d) <= n):
                return False, f"Thm 2 threshold check failed at k={k}, d={d}"

    return True, "Exact integer inequalities PASS"


def main():
    checks = [
        test_lemma3_exhaustive,
        test_lemma4_exhaustive,
        build_and_verify_upper_bounds,
        test_lemma1_minterm_bound,
        test_exact_arithmetic_inequalities,
    ]
    for fn in checks:
        ok, msg = fn()
        print(msg)
        if not ok:
            print("FAIL")
            sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
