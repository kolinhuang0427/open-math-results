"""Independent from-scratch zero-float exact verifier for eppstein-cs0110011-maxmin-expectation.

Does NOT import anything from verify.py. Uses strictly int and fractions.Fraction
(zero floats, zero true divisions '/').

Verifies:
1. Part 1 (CLIQUE <=_m^p Max-Min Subset Selection):
   - Regular (s=0), irregular, disconnected w/ isolated vertices, trivial (k=0,1,n,n+1,m=0)
   - Strictly increasing 0 = l_0 < ... < l_{d-1}, strictly decreasing q_j, positive atoms summing to 1
   - Exact literal product-space sum_{w in {0..d-1}^k} P(w) * min_t l_{w_t} on small cases (incl. k=3!)
   - Exact closed-form C - k*Delta/3 + |E(G[S])|/9, threshold T > 0, T <= l_{d-1}
   - Exact integer NP-verifier (incl. negative l_0 = -5 and d = 1!)
   - Corollary 2 Min-Max transform (l'_0=0, positive atoms, E[max Y'] = l_{d-1} - E[min Y])
2. Part 2 (MAX-CUT <=_m^p Max-Min Binary Selection):
   - Single edge, P_3, C_3, C_4, C_5, K_4, K_4-e, K_{2,3}, disconnected, K_5, trivial K<=0 / K>m
   - Literal product-space sum on n=2,m=1 (3^2) and n=3,m=3 (7^3)!
   - Exact closed-form (12m + |CUT|)/9, OPT in [(25/18)m, (13/9)m], NP-verifier, Min-Max
3. Exact bit-length bounds on K_20 (subset, k=10 & k=20) and K_12 (binary).

Run: .venv/bin/python -B -W error -u targets/eppstein-cs0110011-maxmin-expectation/notes/check-2-verify.py
"""
import ast
import itertools
from fractions import Fraction


def audit_no_float_or_div(path):
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            issues.append(f"float/complex at line {node.lineno}")
        if isinstance(node, ast.Div):
            issues.append(f"true div at line {node.lineno}")
    assert not issues, issues


def reduce_clique(n, edges, k):
    m = len(edges)
    if k <= 0 or k > n or m < (k * (k - 1)) // 2:
        return [0], [[]], 1, Fraction(1), 0, 0
    if k == 1:
        return [0], [[]], 1, Fraction(0), 0, 0
    deg = [0] * n
    for u, v in edges:
        assert 0 <= u < v < n
        deg[u] += 1
        deg[v] += 1
    Delta = max(deg)
    assert Delta >= 1
    under = [v for v in range(n) if deg[v] < Delta]
    assert len(under) <= n - 1
    A = [frozenset(e) for e in edges] + [frozenset((v,)) for v in under]
    cs = [1] * m + [Delta - deg[v] for v in under]
    ls = [0]
    for j, c_j in enumerate(cs, start=1):
        ls.append(ls[-1] + c_j * (3 ** (k * j)))
    qs = []
    for i in range(n):
        row = []
        for j, Aj in enumerate(A, start=1):
            row.append(Fraction(2, 3 ** (j + 1)) if i in Aj else Fraction(1, 3 ** j))
        qs.append(row)
    C = sum(cs)
    assert C == n * Delta - m
    T = Fraction(18 * (n * Delta - m) - 6 * k * Delta + k * (k - 1), 18)
    assert T > 0 and T <= ls[-1]
    return ls, qs, k, T, C, Delta


def reduce_maxcut(n, edges, K):
    m = len(edges)
    if K <= 0:
        return [0], [[[], []]], Fraction(0)
    if K > m:
        return [0], [[[], []]], Fraction(1)
    ls = [0]
    for j in range(1, 2 * m + 1):
        ls.append(ls[-1] + (3 ** (n * j)))
    qs = [[[], []] for _ in range(n)]
    for r, (u, v) in enumerate(edges, start=1):
        assert 0 <= u < v < n
        j1, j2 = 2 * r - 1, 2 * r
        for i in range(n):
            for s in (0, 1):
                in1 = (i == u and s == 0) or (i == v and s == 1)
                in2 = (i == u and s == 1) or (i == v and s == 0)
                qs[i][s].append(Fraction(2, 3 ** (j1 + 1)) if in1 else Fraction(1, 3 ** j1))
                qs[i][s].append(Fraction(2, 3 ** (j2 + 1)) if in2 else Fraction(1, 3 ** j2))
    T = Fraction(12 * m + K, 9)
    assert T > 0 and T <= ls[-1]
    return ls, qs, T


def atoms_from_survival(ls, q_row):
    d = len(ls)
    assert len(q_row) == d - 1
    assert ls[0] == 0
    for j in range(d - 1):
        assert ls[j] < ls[j + 1]
    prev = Fraction(1)
    atoms = []
    for q in q_row:
        assert Fraction(0) < q < prev
        atoms.append(prev - q)
        prev = q
    assert prev > 0
    atoms.append(prev)
    assert sum(atoms, Fraction(0)) == 1
    assert all(a > 0 for a in atoms)
    return atoms


def exp_min_parts(ls, q_sel):
    acc = Fraction(ls[0])
    for j in range(1, len(ls)):
        p = Fraction(1)
        for q in q_sel:
            p *= q[j - 1]
        acc += (ls[j] - ls[j - 1]) * p
    return acc


def exp_min_literal_product(ls, atom_sel):
    d = len(ls)
    tot = Fraction(0)
    for idxs in itertools.product(range(d), repeat=len(atom_sel)):
        prob = Fraction(1)
        for pos, val_i in enumerate(idxs):
            prob *= atom_sel[pos][val_i]
        tot += prob * ls[min(idxs)]
    return tot


def exp_max_literal_product(ls, atom_sel):
    d = len(ls)
    tot = Fraction(0)
    for idxs in itertools.product(range(d), repeat=len(atom_sel)):
        prob = Fraction(1)
        for pos, val_i in enumerate(idxs):
            prob *= atom_sel[pos][val_i]
        tot += prob * ls[max(idxs)]
    return tot


def exp_max_parts(ls, q_sel):
    acc = Fraction(ls[-1])
    for j in range(1, len(ls)):
        p = Fraction(1)
        for q in q_sel:
            p *= Fraction(1) - q[j - 1]
        acc -= (ls[j] - ls[j - 1]) * p
    return acc


def np_int_check_ge(ls, q_sel, T):
    d = len(ls)
    a_T, b_T = T.numerator, T.denominator
    assert b_T >= 1
    As = []
    Bs = []
    B_all = 1
    for j in range(d - 1):
        aj = 1
        bj = 1
        for q in q_sel:
            aj *= q[j].numerator
            bj *= q[j].denominator
        As.append(aj)
        Bs.append(bj)
        B_all *= bj
    lhs = ls[0] * B_all
    for j in range(d - 1):
        prod_other = 1
        for r in range(d - 1):
            if r != j:
                prod_other *= Bs[r]
        lhs += (ls[j + 1] - ls[j]) * As[j] * prod_other
    return b_T * lhs >= a_T * B_all


def minmax_dual(ls, q_row, T):
    d = len(ls)
    L = ls[-1]
    ls_p = [L - ls[d - 1 - j] for j in range(d)]
    q_p = [Fraction(1) - q_row[d - 1 - j] for j in range(1, d)]
    return ls_p, q_p, L - T


def test_part1_clique():
    # General NP-verifier sanity tests: negative l_0 = -5 and d = 1
    assert np_int_check_ge([-5, 0, 7], [[Fraction(1, 2), Fraction(1, 4)]], Fraction(-1, 2)) is False
    assert np_int_check_ge([-5, 0, 7], [[Fraction(1, 2), Fraction(1, 4)]], Fraction(-3, 4)) is True
    assert np_int_check_ge([0], [[]], Fraction(0)) is True
    assert np_int_check_ge([0], [[]], Fraction(1)) is False

    cases = [
        ("K1_k1", 1, [], 1, True),
        ("K2_k2", 2, [(0, 1)], 2, True),
        ("K3_k3", 3, [(0, 1), (1, 2), (0, 2)], 3, True),
        ("K3_k2", 3, [(0, 1), (1, 2), (0, 2)], 2, True),
        ("P3_k3", 3, [(0, 1), (1, 2)], 3, False),
        ("C4_k3", 4, [(0, 1), (1, 2), (2, 3), (0, 3)], 3, False),  # regular s=0
        ("K4_k4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 4, True),  # regular s=0
        ("K4e_k3", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], 3, True),
        ("K4e_k4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], 4, False),
        ("disc_iso_k3", 6, [(0, 1), (1, 2), (0, 2), (3, 4)], 3, True),  # disconnected + isolated vertex 5
        ("disc_iso_k4", 6, [(0, 1), (1, 2), (0, 2), (3, 4)], 4, False),
        ("K23_k3", 5, [(u, v) for u in range(2) for v in range(2, 5)], 3, False),
        ("C5_k2", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], 2, True),  # regular s=0
        ("C5_k3", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], 3, False),  # regular s=0
        ("K33_k3", 6, [(u, v) for u in range(3) for v in range(3, 6)], 3, False),
        ("triv_k0", 3, [(0, 1)], 0, False),
        ("triv_k_gt_n", 3, [(0, 1), (1, 2), (0, 2)], 4, False),
        ("triv_empty_k2", 4, [], 2, False),
        ("triv_too_few", 5, [(0, 1), (1, 2), (2, 3), (3, 4)], 4, False),
    ]
    sub_checked = 0
    prod_checked = 0
    for nm, n, edges, k, want in cases:
        ls, qs, k_out, T, C, Delta = reduce_clique(n, edges, k)
        atms = [atoms_from_survival(ls, q) for q in qs]
        if k >= 2 and k <= n and len(edges) >= (k * (k - 1)) // 2:
            eset = set(edges)
            has_cliq = False
            any_ge = False
            for S in itertools.combinations(range(n), k):
                q_sel = [qs[i] for i in S]
                a_sel = [atms[i] for i in S]
                e_p = exp_min_parts(ls, q_sel)
                e_in = sum(1 for u, v in itertools.combinations(S, 2) if (u, v) in eset)
                e_f = Fraction(C) - Fraction(k * Delta, 3) + Fraction(e_in, 9)
                assert e_p == e_f, (nm, S, e_p, e_f)
                assert np_int_check_ge(ls, q_sel, T) == (e_p >= T)
                if e_in == (k * (k - 1)) // 2:
                    has_cliq = True
                if e_p >= T:
                    any_ge = True
                # Corollary 2 Min-Max
                ls_p, qp0, T_p = minmax_dual(ls, qs[0], T)
                qp_sel = [minmax_dual(ls, q, T)[1] for q in q_sel]
                atoms_from_survival(ls_p, qp0)
                e_mx = exp_max_parts(ls_p, qp_sel)
                assert e_mx == ls[-1] - e_p
                assert (e_mx <= T_p) == (e_p >= T)
                # Literal product-space sum whenever d^k <= 400!
                if len(ls) ** k <= 400:
                    assert exp_min_literal_product(ls, a_sel) == e_p
                    ap_sel = [atoms_from_survival(ls_p, qp) for qp in qp_sel]
                    assert exp_max_literal_product(ls_p, ap_sel) == e_mx
                    prod_checked += 1
                sub_checked += 1
            assert has_cliq == want and any_ge == want, nm
        else:
            best = max(exp_min_parts(ls, [qs[i] for i in S]) for S in itertools.combinations(range(len(qs)), k_out))
            assert (best >= T) == want, nm
    print(f"PASS: test_part1_clique ({len(cases)}/{len(cases)} graphs, {sub_checked} subsets, {prod_checked} literal d^k product sums, neg l_0 & d=1)")


def test_part2_maxcut():
    cases = [
        ("triv_Kneg", 2, [(0, 1)], -1, True),
        ("triv_K0", 2, [(0, 1)], 0, True),
        ("triv_K_gt_m", 2, [(0, 1)], 2, False),
        ("edge_K1", 2, [(0, 1)], 1, True),
        ("P3_K2", 3, [(0, 1), (1, 2)], 2, True),
        ("C3_K2", 3, [(0, 1), (1, 2), (0, 2)], 2, True),
        ("C3_K3", 3, [(0, 1), (1, 2), (0, 2)], 3, False),
        ("C4_K4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)], 4, True),
        ("K4_K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 4, True),
        ("K4_K5", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 5, False),
        ("K4e_K5", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], 5, False),
        ("K4e_K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], 4, True),
        ("disc_iso_K2", 5, [(0, 1), (2, 3)], 2, True),
        ("C5_K4", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], 4, True),
        ("C5_K5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], 5, False),
        ("K23_K6", 5, [(u, v) for u in range(2) for v in range(2, 5)], 6, True),
        ("K5_K6", 5, list(itertools.combinations(range(5), 2)), 6, True),
        ("K5_K7", 5, list(itertools.combinations(range(5), 2)), 7, False),
    ]
    asg_checked = 0
    prod_checked = 0
    for nm, n, edges, K, want in cases:
        ls, qs, T = reduce_maxcut(n, edges, K)
        if 1 <= K <= len(edges):
            atms = [[atoms_from_survival(ls, qs[i][0]), atoms_from_survival(ls, qs[i][1])] for i in range(n)]
            m = len(edges)
            best = Fraction(0)
            has_cut = False
            for bits in itertools.product((0, 1), repeat=n):
                q_sel = [qs[i][bits[i]] for i in range(n)]
                a_sel = [atms[i][bits[i]] for i in range(n)]
                e_p = exp_min_parts(ls, q_sel)
                cut = sum(1 for u, v in edges if bits[u] != bits[v])
                e_f = Fraction(12 * m + cut, 9)
                assert e_p == e_f, (nm, bits, e_p, e_f)
                assert np_int_check_ge(ls, q_sel, T) == (e_p >= T)
                if cut >= K:
                    has_cut = True
                if e_p > best:
                    best = e_p
                ls_p, qp0, T_p = minmax_dual(ls, qs[0][0], T)
                qp_sel = [minmax_dual(ls, q, T)[1] for q in q_sel]
                e_mx = exp_max_parts(ls_p, qp_sel)
                assert e_mx == ls[-1] - e_p and (e_mx <= T_p) == (e_p >= T)
                if len(ls) ** n <= 400:
                    assert exp_min_literal_product(ls, a_sel) == e_p
                    prod_checked += 1
                asg_checked += 1
            assert has_cut == want and (best >= T) == want, nm
            assert Fraction(25 * m, 18) <= best <= Fraction(13 * m, 9), (nm, best, m)
        else:
            assert (exp_min_parts(ls, [qs[0][0]]) >= T) == want, nm
    print(f"PASS: test_part2_maxcut ({len(cases)}/{len(cases)} graphs, {asg_checked} assignments, {prod_checked} literal d^n product sums, OPT bound ok)")


def test_bit_lengths():
    for n, k in ((20, 10), (20, 20)):
        edges = list(itertools.combinations(range(n), 2))
        ls, qs, _, T, C, Delta = reduce_clique(n, edges, k)
        d = len(ls)
        assert d == 1 + len(edges)
        assert ls[-1] <= d * n * (3 ** (k * d))
        max_q_den = max(q.denominator for row in qs for q in row)
        assert max_q_den <= 3 ** d
        assert T > 0 and T <= ls[-1]
    edges12 = list(itertools.combinations(range(12), 2))
    ls_b, qs_b, T_b = reduce_maxcut(12, edges12, 30)
    assert len(ls_b) == 1 + 2 * len(edges12)
    assert ls_b[-1] < 2 * (3 ** (12 * 2 * len(edges12)))
    assert max(q.denominator for pair in qs_b for row in pair for q in row) <= 3 ** (2 * len(edges12) + 1)
    assert T_b > 0 and T_b <= ls_b[-1]
    print(
        f"PASS: test_bit_lengths (K_20 subset d={1 + 190}, max_l_bits={ls[-1].bit_length()}, "
        f"K_12 binary d={len(ls_b)}, max_l_bits={ls_b[-1].bit_length()})"
    )


if __name__ == "__main__":
    audit_no_float_or_div(__file__)
    test_part1_clique()
    test_part2_maxcut()
    test_bit_lengths()
    print("ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.")
