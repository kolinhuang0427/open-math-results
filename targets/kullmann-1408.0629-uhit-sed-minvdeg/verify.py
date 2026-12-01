"""Pure-integer exhaustive verifier for targets/kullmann-1408.0629-uhit-sed-minvdeg.

Zero floats, zero true-divisions (/), zero randomness.
Verifies Lemma 1 (Hall triangular dyadic decomposition) and Theorem 2 (F_k in UHIT cap SED
with surp(F_k) = delta(F_k) = k and minvdeg(F_k) = k + 1 for all k >= 1) directly against the
exact definitions in arXiv:1408.0629v5.
"""

import ast


def decompose_hall(r, N):
    """Exact recursive construction from Lemma 1 returning sorted d_0 <= ... <= d_{r-1} with d_j <= j."""
    assert r >= 2
    assert r <= N <= (1 << r) - 2

    def rec(cur_r, cur_n):
        if cur_r == 2:
            assert cur_n == 2
            return [0, 0]
        if cur_r == 3:
            if cur_n == 3:
                return [0, 0, 0]
            if cur_n == 4:
                return [0, 0, 1]
            if cur_n == 5:
                return [0, 1, 1]
            if cur_n == 6:
                return [0, 0, 2]
            raise AssertionError(f"Unexpected base cur_n={cur_n}")
        prev_r = cur_r - 1
        half = 1 << prev_r
        if cur_n <= half - 1:
            return [0] + rec(prev_r, cur_n - 1)
        if cur_n >= half + prev_r:
            return rec(prev_r, cur_n - half) + [prev_r]
        # Case 3: 2^{r-1} <= cur_n <= 2^{r-1} + r - 2
        return rec(prev_r, cur_n - (1 << (prev_r - 1))) + [prev_r - 1]

    seq = rec(r, N)
    assert len(seq) == r
    assert sum(1 << a for a in seq) == N
    for j, a in enumerate(seq):
        assert 0 <= a <= j
    seq.sort()
    for j, d in enumerate(seq):
        assert 0 <= d <= j
    return seq


def build_f_k(k):
    """Exact Theorem 2 construction of F_k for any integer k >= 1."""
    if k == 1:
        return 1, [(1,), (-1,)]
    m = (k // 2) + 1
    n = 3
    while (1 << (n - 1)) - m < n - 1:
        n += 1
    r = n - 1
    N = (1 << r) - m
    d_asc = decompose_hall(r, N)
    d_desc = list(reversed(d_asc))
    cur = 1 << r
    f0 = []
    for d in d_desc:
        cur -= 1 << d
        assert cur % (1 << d) == 0
        cl = []
        for bit in range(d, r):
            v = bit + 2
            cl.append(-v if ((cur >> bit) & 1) else v)
        f0.append(tuple(cl))
    assert cur == m

    def full_pt(pt):
        return tuple(-(bit + 2) if ((pt >> bit) & 1) else (bit + 2) for bit in range(r))

    fm1 = [(-1,) + full_pt(pt) for pt in range(m)]
    if k % 2 == 1:
        f1 = [(1,) + full_pt(pt) for pt in range(m)]
    else:
        pair_cl = (1,) + tuple(-(bit + 2) if ((0 >> bit) & 1) else (bit + 2) for bit in range(1, r))
        f1 = [pair_cl] + [(1,) + full_pt(pt) for pt in range(2, m)]
    return n, f0 + f1 + fm1


def verify_uhit_sed_exact(k, n, clauses, check_exhaustive_surp=True):
    """Verify distinct clash-free clauses, UHIT (pairwise clash + Kraft sum = 2^n), minvdeg = k+1, and SED."""
    seen = set()
    used_vars = set()
    vdeg = {v: 0 for v in range(1, n + 1)}
    cl_sets = []
    for cl in clauses:
        s = frozenset(cl)
        assert len(s) == len(cl)
        for lit in cl:
            assert lit != 0 and -lit not in s
            assert 1 <= abs(lit) <= n
            used_vars.add(abs(lit))
            vdeg[abs(lit)] += 1
        key = tuple(sorted(s))
        assert key not in seen
        seen.add(key)
        cl_sets.append(s)
    assert used_vars == set(range(1, n + 1))
    assert len(clauses) - n == k
    assert min(vdeg.values()) == k + 1
    assert vdeg[1] == k + 1

    # Pairwise hitting
    for i in range(len(cl_sets)):
        for j in range(i + 1, len(cl_sets)):
            assert any(-lit in cl_sets[j] for lit in cl_sets[i]), f"Non-hitting pair ({i},{j}) at k={k}"

    # Exact Kraft sum sum 2^(n - |C|) == 2^n
    kraft_scaled = sum(1 << (n - len(c)) for c in cl_sets)
    assert kraft_scaled == (1 << n), f"Kraft sum mismatch at k={k}: {kraft_scaled} != {1 << n}"

    if check_exhaustive_surp:
        clause_vmasks = []
        for c in cl_sets:
            vm = 0
            for lit in c:
                vm |= 1 << (abs(lit) - 1)
            clause_vmasks.append(vm)
        best = None
        for u_mask in range(1, 1 << n):
            u_sz = u_mask.bit_count()
            touched = sum(1 for cvm in clause_vmasks if (cvm & u_mask))
            d = touched - u_sz
            if best is None or d < best:
                best = d
        assert best == k, f"surp={best} != delta={k} at k={k}"


def suite_0_ast_audit():
    src = open(__file__, "r", encoding="utf-8").read()
    tree = ast.parse(src)
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    truedivs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)]
    float_calls = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    rands = [
        n.lineno
        for n in ast.walk(tree)
        if (isinstance(n, ast.Import) and any(a.name == "random" for a in n.names))
        or (isinstance(n, ast.ImportFrom) and n.module == "random")
    ]
    assert not floats and not truedivs and not float_calls and not rands
    print(f"Suite 0 PASS: AST pure-integer check (floats={floats}, truedivs={truedivs}, float_calls={float_calls}, rands={rands})")


def suite_1_lemma1_exhaustive():
    checked = 0
    for r in range(2, 13):
        for N in range(r, (1 << r) - 1):
            decompose_hall(r, N)
            checked += 1
    print(f"Suite 1 PASS: Lemma 1 Hall triangular dyadic decomposition verified exhaustively across all r=2..12 ({checked} pairs)")


def suite_2_exhaustive_small_k():
    for k in range(1, 81):
        n, clauses = build_f_k(k)
        assert n <= 7  # 2^7 = 128 subsets -> super fast exhaustive 2^n-1 surplus check
        verify_uhit_sed_exact(k, n, clauses, check_exhaustive_surp=True)
    print("Suite 2 PASS: Full exhaustive UHIT + SED (all 2^n-1 subsets) + minvdeg == k+1 verified for all k=1..80")


def suite_3_larger_k_structural():
    for k in range(81, 301):
        n, clauses = build_f_k(k)
        verify_uhit_sed_exact(k, n, clauses, check_exhaustive_surp=False)
        # Also verify Hall matching in F_0 (clause j contains variable j+2)
        f0 = clauses[: n - 1]
        # f0 was generated in descending d_j order -> reverse back to match ascending index
        f0_asc = list(reversed(f0))
        for j, cl in enumerate(f0_asc):
            v = j + 2
            assert any(abs(lit) == v for lit in cl)
        assert any(abs(lit) == 2 for lit in f0_asc[0])
    print("Suite 3 PASS: UHIT + Hall matching + minvdeg == k+1 verified for k=81..300")


def main():
    suite_0_ast_audit()
    suite_1_lemma1_exhaustive()
    suite_2_exhaustive_small_k()
    suite_3_larger_k_structural()
    print("PASS")


if __name__ == "__main__":
    main()
