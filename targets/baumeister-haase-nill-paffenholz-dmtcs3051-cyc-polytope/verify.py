"""Independent pure-integer verifier for Baumeister-Haase-Nill-Paffenholz (DMTCS 2012).

Scope: targets/baumeister-haase-nill-paffenholz-dmtcs3051-cyc-polytope/PROOF.md
Verifies (pure integer arithmetic, fraction-free rank, zero float/div/pow):
  1. SUITE1_VERTICES: left-action permutation matrices M(g^k)_{b,a} = 1[g^k(a)=b]
     (and right-action transpose equivalence), distinctness, and Frobenius
     extremality <M(g^r), M(g^k)>_F <= n - 1 < n for r != k.
  2. SUITE2_PHI_S_EXACT: exact hypothesis check d_I = d for |I| >= ceil(t/(l+1)),
     1-cycle inclusion/exclusion check, pigeonhole bound, matrix-vs-residue
     cross-check of phi_S, and exact zero-set {k : phi_S(M(g^k)) == 0} == S
     (exhaustive on 9 cycle types incl. [6,10,15] and [10,18,45]; deterministic
     LCG-sampled on 5 larger cycle types up to d = 2310, l = 3).
  3. SUITE3_LIN_INDEP: phi_{S minus {s0}}(s0) >= 1 separation and exact
     fraction-free integer Gaussian elimination confirming rank(V_S) == |S|.
  4. SUITE4_NEG_AND_REMARKS: 7 negative hypothesis cases, odd/even t comparison
     with Prop. 2.5 (l = 1), and [6, 10, 15] non-sharpness at l + 2 = 3
     (phi_{S_big}(0) == 0 while explicit integer functional separates S_big).
"""

import ast
import signal


def ast_audit(path):
    """Self-audit enforcing pure-integer, stdlib-minimal, no-CLI contract."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden true division operator '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"forbidden float/complex literal: {node.value!r}")
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "sys" and node.attr == "argv":
                raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_calls, f"forbidden call: {node.func.id}"
                if node.func.id == "open":
                    assert len(node.args) >= 1
                    arg0 = node.args[0]
                    assert isinstance(arg0, ast.Name) and arg0.id in ("__file__", "path")
    return nodes


class LCG:
    """Deterministic 32-bit LCG (pure integer)."""

    def __init__(self, seed):
        self.state = seed & 0xFFFFFFFF

    def next_u32(self):
        self.state = (1664525 * self.state + 1013904223) & 0xFFFFFFFF
        return self.state

    def next_range(self, hi):
        return self.next_u32() % hi

    def sample_subset(self, d, size):
        chosen = set()
        while len(chosen) < size:
            chosen.add(self.next_range(d))
        return tuple(sorted(chosen))


def gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y:
        x, y = y, x % y
    return x


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (a // gcd(a, b)) * b


def lcm_list(vals):
    res = 1
    for v in vals:
        res = lcm(res, v)
    return res


def ceil_div(num, den):
    assert num >= 0 and den > 0
    return (num + den - 1) // den


def check_hypothesis(cycle_lens, l_val):
    """Return (ok, d, need, witness_I) for d_I = d on all |I| >= ceil(t / (l + 1))."""
    t = len(cycle_lens)
    d = lcm_list(cycle_lens)
    need = ceil_div(t, l_val + 1)
    # Enumerate subsets I of size >= need (bitmask for t <= 16)
    assert t <= 16
    for mask in range(1 << t):
        cnt = 0
        sub = []
        for idx in range(t):
            if (mask >> idx) & 1:
                cnt += 1
                sub.append(cycle_lens[idx])
        if cnt >= need:
            if lcm_list(sub) != d:
                return False, d, need, tuple(i for i in range(t) if (mask >> i) & 1)
    return True, d, need, None


def build_cycle_perm(cycle_lens):
    """Build g on [0..n-1], orbit lists O_i, and representatives a_i."""
    orbits = []
    reps = []
    perm = []
    cur = 0
    for length in cycle_lens:
        orb = list(range(cur, cur + length))
        orbits.append(orb)
        reps.append(cur)
        for pos in range(length):
            perm.append(cur + ((pos + 1) % length))
        cur += length
    return cur, perm, orbits, reps


def perm_power(perm, k):
    n = len(perm)
    out = list(range(n))
    for _ in range(k):
        out = [perm[x] for x in out]
    return out


def mat_left(h):
    """Left-action matrix M(h)_{b, a} = 1[h(a) = b]."""
    n = len(h)
    mat = [[0] * n for _ in range(n)]
    for a in range(n):
        mat[h[a]][a] = 1
    return mat


def mat_transpose(mat):
    n = len(mat)
    return [[mat[b][a] for b in range(n)] for a in range(n)]


def frob_inner(m1, m2):
    n = len(m1)
    total = 0
    for b in range(n):
        r1 = m1[b]
        r2 = m2[b]
        for a in range(n):
            total += r1[a] * r2[a]
    return total


def phi_s_residue(cycle_lens, s_tuple, k):
    """phi_S(M(g^k)) via cycle residues."""
    total = 0
    for length in cycle_lens:
        allowed = {s % length for s in s_tuple}
        if (k % length) not in allowed:
            total += 1
    return total


def phi_s_matrix_left(mat_k, orbits, reps, powers, s_tuple):
    """Literal matrix formula from PROOF.md Step 3 (left action)."""
    total = 0
    for i, orb in enumerate(orbits):
        ai = reps[i]
        allowed = {powers[s][ai] for s in s_tuple}
        for b in orb:
            if b not in allowed:
                total += mat_k[b][ai]
    return total


def phi_s_matrix_right(mat_k_t, orbits, reps, powers, s_tuple):
    """Equivalent right-action transpose formula replacing X_{b, a_i} by X_{a_i, b}."""
    total = 0
    for i, orb in enumerate(orbits):
        ai = reps[i]
        allowed = {powers[s][ai] for s in s_tuple}
        for b in orb:
            if b not in allowed:
                total += mat_k_t[ai][b]
    return total


def rank_fraction_free(rows):
    """Exact rank over Q using fraction-free integer Gaussian elimination."""
    if not rows:
        return 0
    mat = [list(r) for r in rows]
    num_rows = len(mat)
    num_cols = len(mat[0])
    rank = 0
    col = 0
    while rank < num_rows and col < num_cols:
        pivot = -1
        for r in range(rank, num_rows):
            if mat[r][col] != 0:
                pivot = r
                break
        if pivot == -1:
            col += 1
            continue
        if pivot != rank:
            mat[rank], mat[pivot] = mat[pivot], mat[rank]
        pv = mat[rank][col]
        for r in range(rank + 1, num_rows):
            rv = mat[r][col]
            if rv != 0:
                row_r = mat[r]
                row_p = mat[rank]
                for c in range(col, num_cols):
                    row_r[c] = row_r[c] * pv - row_p[c] * rv
                # Reduce row by gcd to prevent integer growth
                g = 0
                for c in range(col + 1, num_cols):
                    if row_r[c] != 0:
                        g = gcd(g, row_r[c])
                if g > 1:
                    for c in range(col + 1, num_cols):
                        row_r[c] //= g
        rank += 1
        col += 1
    return rank


def reduced_indicator_row(cycle_lens, s):
    """Rows of M(g^s) at representative columns a_1..a_t (exact integer vector)."""
    vec = []
    for length in cycle_lens:
        rem = s % length
        for b in range(length):
            vec.append(1 if b == rem else 0)
    return vec


def flat_matrix(mat):
    out = []
    for row in mat:
        out.extend(row)
    return out


def enum_subsets_up_to(d, max_k):
    """All subsets S of {0..d-1} with 0 <= |S| <= max_k."""
    out = [()]

    def rec(start, target_len, chosen):
        if len(chosen) == target_len:
            out.append(tuple(chosen))
            return
        for v in range(start, d):
            if d - v < target_len - len(chosen):
                break
            rec(v + 1, target_len, chosen + [v])

    lim = max_k if max_k < d else d
    for sz in range(1, lim + 1):
        rec(0, sz, [])
    return out


def positive_cases():
    return [
        # (cycle_lens, l_val, exhaustive_flag)
        ((1,), 1, True),
        ((1,), 2, True),
        ((1, 1, 1), 1, True),
        ((3,), 1, True),
        ((3,), 2, True),
        ((3, 3), 1, True),
        ((4, 4, 4), 1, True),
        ((4, 4, 4), 2, True),
        ((6, 10, 15), 1, True),
        ((6, 10, 15, 6, 10), 1, True),
        ((10, 18, 45), 1, True),
        ((20, 36, 45), 1, False),
        ((30, 42, 70, 105), 2, False),
        ((105, 140, 84, 60), 2, False),
        ((210, 330, 462, 770, 1155), 3, False),
    ]


def suite1_vertices():
    """Verify Step 1: distinctness, left/right transpose, and Frobenius extremality."""
    full_checks = 0
    res_checks = 0
    rng = LCG(30512012)
    for lens, _, _ in positive_cases():
        d = lcm_list(lens)
        n = sum(lens)
        if n <= 40 and d <= 90:
            _, perm, _, _ = build_cycle_perm(lens)
            powers = []
            cur = list(range(n))
            for _ in range(d):
                powers.append(cur)
                cur = [perm[x] for x in cur]
            assert cur == list(range(n))  # ord(g) divides d
            mats = [mat_left(p) for p in powers]
            # Right-action transpose equivalence M(g^k)^T == M(g^{-k mod d})
            for k in range(d):
                inv_k = (d - k) % d
                assert mat_transpose(mats[k]) == mats[inv_k]
            # Distinctness and Frobenius extremality <M(g^r), M(g^k)>_F <= n - 1 < n
            for r in range(d):
                assert frob_inner(mats[r], mats[r]) == n
                for k in range(r + 1, d):
                    ip = frob_inner(mats[r], mats[k])
                    assert ip <= n - 1
                    assert mats[r] != mats[k]
                    full_checks += 1
        else:
            # Residue count formula equals Frobenius inner product exactly
            sample_ks = range(d) if d <= 210 else [rng.next_range(d) for _ in range(80)]
            for r in sample_ks:
                for k in sample_ks:
                    if r != k:
                        ip = sum(length for length in lens if (r - k) % length == 0)
                        assert ip <= n - 1
                        res_checks += 1
    return f"SUITE1_VERTICES=PASS full_pairs={full_checks} res_pairs={res_checks}"


def suite2_phi_s_exact():
    """Verify hypothesis, 1-cycle behavior, matrix-vs-residue phi_S, and exact zero set."""
    rng = LCG(11090191)
    exh_subsets = 0
    samp_subsets = 0
    mat_xchecks = 0

    for lens, l_val, is_exh in positive_cases():
        ok, d, need, wit = check_hypothesis(lens, l_val)
        assert ok, f"positive case {lens} l={l_val} failed at {wit}"
        t = len(lens)
        assert need >= 1
        max_sz = (l_val + 1) if (l_val + 1) < d else d
        for sz in range(1, max_sz + 1):
            assert ceil_div(t, sz) >= need

        if is_exh:
            subsets = enum_subsets_up_to(d, max_sz)
        else:
            subsets = [()]
            for sz in range(1, max_sz + 1):
                for _ in range(25):
                    subsets.append(rng.sample_subset(d, sz))
            if d <= 210:
                for k in range(0, d, 15):
                    subsets.append((k,))

        # Prepare matrix cross-check on small/medium cases
        do_mat = (sum(lens) <= 40 and d <= 30)
        if do_mat:
            _, perm, orbits, reps = build_cycle_perm(lens)
            powers = [perm_power(perm, k) for k in range(d)]
            mats = [mat_left(p) for p in powers]
            mats_t = [mat_transpose(m) for m in mats]

        for s_tup in subsets:
            s_set = set(s_tup)
            for k in range(d):
                val = phi_s_residue(lens, s_tup, k)
                assert val >= 0
                assert (val == 0) == (k in s_set), (
                    f"phi_S mismatch lens={lens} l={l_val} S={s_tup} k={k} val={val}"
                )
                if do_mat and len(s_tup) <= max_sz:
                    ml = phi_s_matrix_left(mats[k], orbits, reps, powers, s_tup)
                    mr = phi_s_matrix_right(mats_t[k], orbits, reps, powers, s_tup)
                    assert ml == val and mr == val
                    mat_xchecks += 1
            if is_exh:
                exh_subsets += 1
            else:
                samp_subsets += 1

    # Explicit 1-cycle inclusion/exclusion check:
    # [1, 6, 10, 15] (l=1) fails hypothesis when 1-cycle is counted in [t] (I={0,1} -> lcm=6),
    # while [6, 10, 15] (1-cycle excluded) satisfies it; yet adding a 1-cycle contributes 0 to phi_S!
    for with_1, without_1, l_val in (
        ((1, 6, 10, 15), (6, 10, 15), 1),
        ((1, 30, 42, 70, 105), (30, 42, 70, 105), 2),
    ):
        ok_w, d_w, _, wit_w = check_hypothesis(with_1, l_val)
        ok_wo, d_wo, _, _ = check_hypothesis(without_1, l_val)
        assert (not ok_w) and ok_wo and d_w == d_wo
        assert wit_w == (0, 1)  # 1-cycle paired with first nontrivial cycle gives < d!
        # Still, phi_S values are identical because 1-cycle has residue 0 for all k, s (when S nonempty)
        for s_tup in ((0, 6), (3, 17)):
            for k in range(d_wo):
                assert phi_s_residue(with_1, s_tup, k) == phi_s_residue(without_1, s_tup, k)

    return (
        f"SUITE2_PHI_S_EXACT=PASS exh_subsets={exh_subsets} "
        f"samp_subsets={samp_subsets} mat_xchecks={mat_xchecks} one_cycle=OK"
    )


def suite3_lin_indep():
    """Verify Step 5: phi_{S minus {s0}}(s0) >= 1 and exact fraction-free rank == |S|."""
    rng = LCG(42143200)
    sep_checks = 0
    rank_checks = 0
    full_mat_rank_checks = 0

    for lens, l_val, is_exh in positive_cases():
        d = lcm_list(lens)
        max_sz = (l_val + 1) if (l_val + 1) < d else d
        if is_exh and d <= 30:
            subsets = [s for s in enum_subsets_up_to(d, max_sz) if len(s) >= 1]
        else:
            subsets = []
            for sz in range(1, max_sz + 1):
                for _ in range(20):
                    subsets.append(rng.sample_subset(d, sz))

        do_full_mat = (sum(lens) <= 35 and d <= 30)
        if do_full_mat:
            _, perm, _, _ = build_cycle_perm(lens)
            powers = [perm_power(perm, k) for k in range(d)]
            mats_flat = [flat_matrix(mat_left(p)) for p in powers]

        for s_idx, s_tup in enumerate(subsets):
            # Separation by phi_{S \ {s0}} when |S| >= 2
            if len(s_tup) >= 2:
                for pos in range(len(s_tup)):
                    s0 = s_tup[pos]
                    s_minus = s_tup[:pos] + s_tup[pos + 1:]
                    assert phi_s_residue(lens, s_minus, s0) >= 1
                    for s_other in s_minus:
                        assert phi_s_residue(lens, s_minus, s_other) == 0
                    sep_checks += 1
            # Exact fraction-free integer Gaussian elimination on reduced orbit-indicator rows
            rows = [reduced_indicator_row(lens, s) for s in s_tup]
            assert rank_fraction_free(rows) == len(s_tup)
            rank_checks += 1
            # Cross-check full flattened n x n matrix rank on a subset
            if do_full_mat and s_idx < 25:
                frows = [mats_flat[s] for s in s_tup]
                assert rank_fraction_free(frows) == len(s_tup)
                full_mat_rank_checks += 1

    return (
        f"SUITE3_LIN_INDEP=PASS sep={sep_checks} rank={rank_checks} "
        f"full_mat_rank={full_mat_rank_checks}"
    )


def suite4_neg_and_remarks():
    """Negative hypothesis cases, odd/even t comparison, and l + 2 non-sharpness."""
    neg_cases = [
        ((2, 3), 1),
        ((4, 6, 9), 1),
        ((6, 6, 10, 15), 1),
        ((2, 6, 10, 15), 1),
        ((4, 6, 10, 15), 1),
        ((30, 42, 70, 105), 3),
        ((12, 18, 20), 1),
    ]
    for lens, l_val in neg_cases:
        ok, d, need, wit = check_hypothesis(lens, l_val)
        assert not ok and wit is not None and len(wit) >= need
        assert lcm_list([lens[i] for i in wit]) < d

    # Comparison with Prop. 2.5 / Cor. 2.8 (l = 1):
    # For all t >= 1, Conj 2.6 (l = 1) implies Prop. 2.5 (d_I = d or d_{I^c} = d),
    # and is strictly stronger for every t >= 2 (both even t and odd t >= 3).
    def satisfies_prop25(lens_t):
        tt = len(lens_t)
        dd = lcm_list(lens_t)
        for mask in range(1 << tt):
            s1 = [lens_t[i] for i in range(tt) if (mask >> i) & 1]
            s2 = [lens_t[i] for i in range(tt) if not ((mask >> i) & 1)]
            if lcm_list(s1) != dd and lcm_list(s2) != dd:
                return False
        return True

    for lens in ((6, 10, 15), (2, 3, 5), (6, 10, 15, 6, 10), (4, 6, 9)):
        c26, _, _, _ = check_hypothesis(lens, 1)
        p25 = satisfies_prop25(lens)
        assert (not c26) or p25
        assert c26 == p25

    # Strict odd-t separations: Prop. 2.5 holds while Conj. 2.6 (l = 1) fails.
    for odd_lens, exp_wit in (((2, 2, 4), (0, 1)), ((6, 10, 15, 2, 2), (0, 3, 4))):
        c26_o, d_o, need_o, wit_o = check_hypothesis(odd_lens, 1)
        assert (not c26_o) and wit_o == exp_wit and len(wit_o) >= need_o
        assert lcm_list([odd_lens[i] for i in wit_o]) < d_o
        assert satisfies_prop25(odd_lens) is True

    # d <= l + 1 with t > l + 1: (2, 4, 4, 4, 4) has d = 4, l = 3, t = 5, ceil(5/4) = 2,
    # satisfies Conj. 2.6 hypothesis, yet has l_1 = 2 < 4.
    c26_d, d_d, need_d, wit_d = check_hypothesis((2, 4, 4, 4, 4), 3)
    assert c26_d and d_d == 4 and need_d == 2 and wit_d is None and 2 < d_d

    # Even t = 4: [6, 10, 15, 6] satisfies Prop. 2.5 yet fails Conj. 2.6 at |I| = 2 ({6, 6}).
    even_lens = (6, 10, 15, 6)
    d_ev = lcm_list(even_lens)
    assert d_ev == 30
    c26_ev, _, _, wit_ev = check_hypothesis(even_lens, 1)
    assert (not c26_ev) and wit_ev == (0, 3)
    assert satisfies_prop25(even_lens) is True

    # Non-sharpness at l + 2 = 3 for [6, 10, 15] (d = 30, l = 1):
    # S_big = {6, 10, 15} gives phi_{S_big}(0) == 0, YET explicit integer functional
    # psi(X) = 3 * phi_{S_big}(X) + sum_i X_{a_i, a_i} - 1 is >= 0 on all P(G) with
    # exact zero set {6, 10, 15}!
    p235 = (6, 10, 15)
    s_big = (6, 10, 15)
    assert phi_s_residue(p235, s_big, 0) == 0
    zero_set_psi = []
    for k in range(30):
        hits_zero = sum(1 for length in p235 if (k % length) == 0)
        psi_val = 3 * phi_s_residue(p235, s_big, k) + hits_zero - 1
        assert psi_val >= 0
        if psi_val == 0:
            zero_set_psi.append(k)
    assert tuple(zero_set_psi) == s_big

    return f"SUITE4_NEG_AND_REMARKS=PASS neg_cases={len(neg_cases)} odd_even_cmp=OK p235_psi_face=OK"


def main():
    signal.alarm(30)
    nodes = ast_audit(__file__)
    print(f"AST_AUDIT=PASS nodes={nodes}")
    print(suite1_vertices())
    print(suite2_phi_s_exact())
    print(suite3_lin_indep())
    print(suite4_neg_and_remarks())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
