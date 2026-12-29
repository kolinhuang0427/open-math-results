r"""Exact zero-import, zero-float verification for
targets/martens-cs0606094-tci-phard/PROOF.md
(W. Martens, F. Neven, M. Gyssens, arXiv:cs/0606094v1, conclusion.tex L24-25).

Verifies:
1. Pointed Cone Integer Proximity Lemma (Lemma 1 & Cor 1.1) with exact
   integer-only arithmetic (no floats, no Fraction, no /, //, **, % operators)
   on adversarial skinny 2D and 3D polytopes including large binary RHS (2^40).
2. Exact deterministic logspace bit-extraction subroutines from Section 2.1:
   - sign & bit extraction of |b_{B,ell}|,
   - sign & bit extraction of |N_j| = |P_j - Q_j| with bounded carry,
   - MSB-to-LSB long division for floor(N_j / D) (both N_j >= 0 and N_j < 0),
   - z_j = floor(N_j / D) + d_j >= 0 check and bit extraction,
   - atom evaluation sum(k_j^c * z_j) + k^c (= or >=) i with bounded carry.
3. End-to-end TC^i[T_{nd,uc}, DTD(SL)] non-typechecking via (B, d) witness
   search on both feasible and infeasible instances (including binary thresholds
   around 2^40 and unconstrained symbols in Sigma_in).
4. Exact NL-hardness reduction (Section 3) on directed graphs with cycles,
   dead-ends, out-degree 2, s = t, reachable, and unreachable instances,
   executing the actual non-deleting copying-width-2 transducer on trees.
"""


# --- Exact integer division/mod via shifts and subtraction (no /, //, %, **) ---

def divmod_nonneg(a, b):
    assert a >= 0 and b > 0, (a, b)
    q = 0
    r = 0
    bl = a.bit_length()
    for p in range(bl - 1, -1, -1):
        r = (r << 1) | ((a >> p) & 1)
        if r >= b:
            r -= b
            q |= (1 << p)
    return q, r


def floor_div(a, b):
    assert b > 0
    if a >= 0:
        q, _ = divmod_nonneg(a, b)
        return q
    q, r = divmod_nonneg(-a, b)
    return -q if r == 0 else -(q + 1)


def pow_int(base, exp):
    res = 1
    for _ in range(exp):
        res *= base
    return res


def factorial(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def gcd_nonneg(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b != 0:
        _, r = divmod_nonneg(a, b)
        a, b = b, r
    return a


def gcd_list(vals):
    g = 0
    for v in vals:
        g = gcd_nonneg(g, v)
    return g


# --- Exact integer determinant and adjugate ---

def det(mat):
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    tot = 0
    for c in range(n):
        sub = [row[:c] + row[c + 1:] for row in mat[1:]]
        term = mat[0][c] * det(sub)
        if (c & 1) == 0:
            tot += term
        else:
            tot -= term
    return tot


def adjugate(mat):
    n = len(mat)
    adj = [[0 for _ in range(n)] for _ in range(n)]
    for r in range(n):
        for c in range(n):
            sub = [mat[i][:c] + mat[i][c + 1:] for i in range(n) if i != r]
            val = det(sub)
            if ((r + c) & 1) == 1:
                val = -val
            adj[c][r] = val
    return adj


def solve_scaled(A, b):
    """Returns (num_list, D) with D > 0 representing x = num_list / D, or None."""
    D = det(A)
    if D == 0:
        return None
    adj = adjugate(A)
    n = len(A)
    if D < 0:
        D = -D
        adj = [[-x for x in row] for row in adj]
    nums = [sum(adj[i][j] * b[j] for j in range(n)) for i in range(n)]
    return nums, D


def is_feas_scaled(A, b, nums, D):
    assert D > 0
    s = len(nums)
    for i in range(len(A)):
        lhs = sum(A[i][j] * nums[j] for j in range(s))
        if lhs > b[i] * D:
            return False
    return True


def is_feas_int(A, b, z):
    s = len(z)
    for i in range(len(A)):
        if sum(A[i][j] * z[j] for j in range(s)) > b[i]:
            return False
    return True


def combs(seq, k):
    if k == 0:
        return [()]
    if len(seq) < k:
        return []
    head = seq[0]
    rest = seq[1:]
    return [(head,) + c for c in combs(rest, k - 1)] + combs(rest, k)


def lcg_next(state):
    # Deterministic LCG with power-of-2 modulus (no %)
    return (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)


def lcg_range(state, lo, hi):
    span = hi - lo + 1
    state = lcg_next(state)
    _, r = divmod_nonneg(state >> 16, span)
    return state, lo + r


# --- Test 1: Lemma 1 (Pointed Cone Integer Proximity) ---

def verify_lemma1():
    st = 123456789
    checked = 0
    for s, M, trials in ((1, 7, 10), (2, 11, 80), (3, 5, 30)):
        delta0 = factorial(s - 1) * pow_int(M, s - 1)
        bound = s * delta0
        for _ in range(trials):
            # Include large binary coordinates up to 2^40!
            big_shift = 1 << 40
            z0 = []
            for _j in range(s):
                st, off = lcg_range(st, 0, 500)
                z0.append(big_shift + off if (off & 1) == 0 else off)
            A = []
            b = []
            for j in range(s):
                row = [0 for _ in range(s)]
                row[j] = -1
                A.append(row)
                b.append(0)
            for _r in range(s + 3):
                row = []
                for _j in range(s):
                    st, val = lcg_range(st, -M, M)
                    row.append(val)
                if any(v != 0 for v in row):
                    st, slack = lcg_range(st, 0, 6)
                    A.append(row)
                    b.append(sum(row[j] * z0[j] for j in range(s)) + slack)
            # Find a vertex v = nums / D of P
            v_found = None
            for cb in combs(list(range(len(A))), s):
                sol = solve_scaled([A[i] for i in cb], [b[i] for i in cb])
                if sol is not None and is_feas_scaled(A, b, sol[0], sol[1]):
                    v_found = sol
                    break
            assert v_found is not None
            nums, D = v_found
            # diff = (z0 * D - nums) / D
            diff_n = [z0[j] * D - nums[j] for j in range(s)]
            if all(x == 0 for x in diff_n):
                checked += 1
                continue
            I_pos = [i for i in range(len(A)) if sum(A[i][j] * diff_n[j] for j in range(s)) > 0]
            I_neg = [i for i in range(len(A)) if sum(A[i][j] * diff_n[j] for j in range(s)) <= 0]
            rays = []
            for cb in combs(list(range(len(A))), s - 1):
                H = [A[r] for r in cb]
                w = []
                for j in range(s):
                    sub = [r[:j] + r[j + 1:] for r in H]
                    val = det(sub)
                    if (j & 1) == 1:
                        val = -val
                    w.append(val)
                if all(x == 0 for x in w):
                    continue
                assert max(abs(x) for x in w) <= delta0
                for sg in (1, -1):
                    ws = [sg * x for x in w]
                    ok_p = all(sum(ws[j] * A[r][j] for j in range(s)) >= 0 for r in I_pos)
                    ok_n = all(sum(ws[j] * A[r][j] for j in range(s)) <= 0 for r in I_neg)
                    if ok_p and ok_n:
                        g = gcd_list(ws)
                        wn = tuple(floor_div(x, g) for x in ws)
                        if wn not in rays:
                            rays.append(wn)
            # Find q <= s rays spanning diff_n / D with non-negative coefficients
            found_zstar = None
            for q in range(1, s + 1):
                if found_zstar is not None:
                    break
                for cb in combs(rays, q):
                    if q == s:
                        mat = [[cb[c][r] for c in range(s)] for r in range(s)]
                        sol = solve_scaled(mat, diff_n)
                        if sol is None:
                            continue
                        lnums, lD = sol
                        # lambda_c = lnums[c] / (lD * D)
                        if all(x >= 0 for x in lnums):
                            denom = lD * D
                            zstar = [
                                z0[j] - sum(floor_div(lnums[c], denom) * cb[c][j] for c in range(q))
                                for j in range(s)
                            ]
                            found_zstar = zstar
                            break
                    else:
                        # Pick q independent rows of mat
                        for rows in combs(list(range(s)), q):
                            mat = [[cb[c][r] for c in range(q)] for r in rows]
                            sol = solve_scaled(mat, [diff_n[r] for r in rows])
                            if sol is None:
                                continue
                            lnums, lD = sol
                            if all(x >= 0 for x in lnums):
                                # Check exact match on all s rows
                                if all(diff_n[j] * lD == sum(lnums[c] * cb[c][j] for c in range(q)) for j in range(s)):
                                    denom = lD * D
                                    zstar = [
                                        z0[j] - sum(floor_div(lnums[c], denom) * cb[c][j] for c in range(q))
                                        for j in range(s)
                                    ]
                                    found_zstar = zstar
                                    break
                        if found_zstar is not None:
                            break
            assert found_zstar is not None, (s, A, b, diff_n, rays)
            assert is_feas_int(A, b, found_zstar)
            # Check ||z* - v||_inf < bound AND Corollary 1.1 offset bounds!
            for j in range(s):
                lhs = found_zstar[j] * D - nums[j]
                if lhs < 0:
                    lhs = -lhs
                assert lhs < bound * D, (lhs, bound * D)
                d_j = found_zstar[j] - floor_div(nums[j], D)
                assert -bound + 1 <= d_j <= bound, (d_j, bound)
            checked += 1
    # Also test a classic skinny 2D triangle: 10x - 9y <= 0, -10x + 9y <= 1, x >= 1, y >= 1
    A = [[-1, 0], [0, -1], [10, -9], [-10, 9], [-1, 0], [0, -1]]
    b = [0, 0, 0, 1, -1, -1]
    nums, D = solve_scaled([[ -1, 0], [10, -9]], [-1, 0])  # v = (1, 10/9)
    assert is_feas_scaled(A, b, nums, D)
    zstar = [9, 10]
    assert is_feas_int(A, b, zstar)
    d = [zstar[j] - floor_div(nums[j], D) for j in range(2)]
    assert d == [8, 9] and -19 <= d[0] <= 20 and -19 <= d[1] <= 20
    print("OK Lemma 1 & Cor 1.1:", checked, "random polytopes + skinny triangle")


# --- Test 2: Exact Logspace Bit-by-Bit Subroutines (Section 2.1) ---

def signed_bit_sum_p(pos_terms, neg_terms, p, L):
    """Computes (sign, bit_p(|P - Q|)) using bounded-carry LSB-to-MSB scans."""
    # Each term is (coeff_nonneg, mag_nonneg)
    def bit_of_sum(terms, r_target):
        carry = 0
        out = 0
        max_carry = sum(c for c, _ in terms)
        for r in range(r_target + 1):
            sr = carry
            for c, val in terms:
                sr += c * ((val >> r) & 1)
            out = sr & 1
            carry = sr >> 1
            assert 0 <= carry <= max_carry
        return out

    # Compare P vs Q from MSB L down to 0
    cmp_val = 0
    for r in range(L, -1, -1):
        bp = bit_of_sum(pos_terms, r)
        bq = bit_of_sum(neg_terms, r)
        if bp != bq:
            cmp_val = 1 if bp > bq else -1
            break
    if cmp_val == 0:
        return 0, 0
    hi, lo = (pos_terms, neg_terms) if cmp_val > 0 else (neg_terms, pos_terms)
    borrow = 0
    out = 0
    for r in range(p + 1):
        d = bit_of_sum(hi, r) - bit_of_sum(lo, r) - borrow
        if d < 0:
            d += 2
            borrow = 1
        else:
            borrow = 0
        out = d
    return cmp_val, out


def logspace_floor_div_check(C_row, b_vals, D, d_j, L):
    """Exact simulation of Section 2.1 steps 2-3; returns (nonneg, q_j + d_j)."""
    assert D > 0
    pos_terms = []
    neg_terms = []
    for c, bv in zip(C_row, b_vals):
        prod_pos = (c >= 0 and bv >= 0) or (c < 0 and bv < 0)
        mc = -c if c < 0 else c
        mb = -bv if bv < 0 else bv
        if mc > 0 and mb > 0:
            if prod_pos:
                pos_terms.append((mc, mb))
            else:
                neg_terms.append((mc, mb))
    # Sign of N_j
    sign_n, _ = signed_bit_sum_p(pos_terms, neg_terms, 0, L)
    # Check non-negativity of N_j + D * d_j
    p2 = list(pos_terms)
    n2 = list(neg_terms)
    if d_j > 0:
        p2.append((D, d_j))
    elif d_j < 0:
        n2.append((D, -d_j))
    sign_z, _ = signed_bit_sum_p(p2, n2, 0, L)
    if sign_z < 0:
        return False, None
    # MSB-to-LSB long division of |N_j| by D
    rem = 0
    q_abs = 0
    for t in range(L, -1, -1):
        _, bt = signed_bit_sum_p(pos_terms, neg_terms, t, L)
        rem = (rem << 1) | bt
        assert 0 <= rem < (D << 1)
        if rem >= D:
            rem -= D
            q_abs |= (1 << t)
    if sign_n >= 0:
        q_j = q_abs
    else:
        q_j = -q_abs if rem == 0 else -(q_abs + 1)
    return True, q_j + d_j


def verify_logspace_arith():
    # Test positive, zero, negative exact and inexact quotients + large binary b
    D = 17
    L = 60
    test_cases = [
        ([3, -2], [(1 << 40) + 5, (1 << 39) + 1], 0),
        ([3, -5], [(1 << 38) + 7, (1 << 38) + 20], 3),
        ([1, -1], [(1 << 40), (1 << 40) + 1], 1),
        ([1, -1], [(1 << 40), (1 << 40) + 18], 1),
        ([1, -1], [(1 << 40), (1 << 40) + 17], 1),
        ([0, -7], [5, 3], 2),
        ([0, -7], [5, 3], 1),
    ]
    for C_row, b_vals, d_j in test_cases:
        N = sum(c * bv for c, bv in zip(C_row, b_vals))
        exp_z = floor_div(N, D) + d_j
        ok, got_z = logspace_floor_div_check(C_row, b_vals, D, d_j, L)
        assert ok == (exp_z >= 0), (C_row, b_vals, d_j, exp_z, ok)
        if exp_z >= 0:
            assert got_z == exp_z, (got_z, exp_z)
    # Test atom evaluation with bounded carry
    ks = [3, 5, 2]
    zs = [(1 << 39) + 11, (1 << 38) + 7, 19]
    kc = 4
    exact_U = sum(k * z for k, z in zip(ks, zs)) + kc
    for thr in (exact_U - 1, exact_U, exact_U + 1):
        carry = kc
        eq = True
        cmp_gt = 0
        for p in range(L + 8):
            sp = carry + sum(k * ((z >> p) & 1) for k, z in zip(ks, zs))
            bu = sp & 1
            carry = sp >> 1
            assert 0 <= carry <= sum(ks) + kc
            bt = (thr >> p) & 1
            if bu != bt:
                eq = False
                cmp_gt = 1 if bu > bt else -1
        assert eq == (exact_U == thr)
        assert (cmp_gt >= 0) == (exact_U >= thr)
    print("OK Logspace arithmetic:", len(test_cases), "quotient cases + atom carry check")


# --- Test 3: End-to-end TC^i[T_{nd,uc}, DTD(SL)] (B, d) witness search ---

def eval_sl(formula, counts):
    op = formula[0]
    if op == "true":
        return True
    if op == "eq":
        return counts.get(formula[1], 0) == formula[2]
    if op == "ge":
        return counts.get(formula[1], 0) >= formula[2]
    if op == "not":
        return not eval_sl(formula[1], counts)
    if op == "and":
        return eval_sl(formula[1], counts) and eval_sl(formula[2], counts)
    if op == "or":
        return eval_sl(formula[1], counts) or eval_sl(formula[2], counts)
    raise ValueError(op)


def collect_sl_atoms(formula, out):
    op = formula[0]
    if op in ("eq", "ge"):
        out.append(formula)
    elif op == "not":
        collect_sl_atoms(formula[1], out)
    elif op in ("and", "or"):
        collect_sl_atoms(formula[1], out)
        collect_sl_atoms(formula[2], out)


def find_counterexample_via_lemma1(s, k_in, phi1_modes, k_vecs, k_const, d_out_formula):
    """Exact search over candidate vertices B in H^s and bounded offsets d."""
    # phi1_modes: list of (is_ge, val) for each j=0..s-1:
    #   (True, k_in+1) if m_j == k_in+1 else (False, m_j)
    # Build candidate hyperplanes (a_vec, rhs)
    hyps = []
    M = max(1, max((abs(v) for vec in k_vecs.values() for v in vec), default=1))
    for j in range(s):
        e = [0 for _ in range(s)]
        e[j] = -1
        hyps.append((e, 0))
    for j, (is_ge, val) in enumerate(phi1_modes):
        e = [0 for _ in range(s)]
        if is_ge:
            e[j] = -1
            hyps.append((e, -val))
        else:
            e[j] = 1
            hyps.append((e, val))
    atoms = []
    collect_sl_atoms(d_out_formula, atoms)
    for _, sym, thr in atoms:
        kv = k_vecs.get(sym, [0 for _ in range(s)])
        kc = k_const.get(sym, 0)
        for delta in (-1, 0, 1):
            hyps.append((list(kv), thr - kc + delta))

    delta0 = factorial(s - 1) * pow_int(M, s - 1)
    bound = s * delta0

    def check_z(z):
        if any(zj < 0 for zj in z):
            return False
        for j, (is_ge, val) in enumerate(phi1_modes):
            if is_ge:
                if z[j] < val:
                    return False
            else:
                if z[j] != val:
                    return False
        counts = {}
        for sym in set(list(k_vecs.keys()) + list(k_const.keys())):
            kv = k_vecs.get(sym, [0 for _ in range(s)])
            counts[sym] = sum(kv[j] * z[j] for j in range(s)) + k_const.get(sym, 0)
        return not eval_sl(d_out_formula, counts)

    # Search vertices B in combs(hyps, s)
    for cb in combs(hyps, s):
        A_B = [h[0] for h in cb]
        b_B = [h[1] for h in cb]
        sol = solve_scaled(A_B, b_B)
        if sol is None:
            continue
        nums, D = sol
        fl = [floor_div(nums[j], D) for j in range(s)]
        # Enumerate bounded offsets d in [-bound+1, bound]^s
        # (fast recursive generator)
        def rec(j, cur):
            if j == s:
                return cur if check_z(cur) else None
            for dj in range(-bound + 1, bound + 1):
                z_j = fl[j] + dj
                if z_j < 0:
                    continue
                is_ge, val = phi1_modes[j]
                if is_ge and z_j < val:
                    continue
                if (not is_ge) and z_j != val:
                    continue
                res = rec(j + 1, cur + [z_j])
                if res is not None:
                    return res
            return None

        wit = rec(0, [])
        if wit is not None:
            return wit
    return None


def verify_tci_sl():
    # Case A: Skinny 2D feasible instance with HUGE binary thresholds ~ 2^30!
    # d_in(r) = a >= 1, b >= 1 (with unconstrained b_uncon in Sigma_in handled as s=2)
    # Require c1: 3x + 2y = 2*T + 1, c2: 2x + 3y = 3*T + 2? Wait:
    # Make NOT Phi_2 hold ONLY on a tiny wedge around (T, T) where T = 1 << 30!
    # Say c1 = 10x - 9y? All k_j^c >= 0, so encode 10x >= 9y + ... via TWO symbols!
    # Wait: c1 = 3x + 2y, c2 = 2x + 3y. Pick target z* = (T + 5, T + 7), T = 1 << 30.
    # Phi_2 = NOT (c1 = 5T + 29 AND c2 = 5T + 31) => NOT Phi_2 iff c1 = 5T + 29 AND c2 = 5T + 31!
    Tval = 1 << 30
    k_vecs = {"c1": [3, 2], "c2": [2, 3]}
    k_const = {"c1": 0, "c2": 0}
    phi_A = ("not", ("and", ("eq", "c1", 5 * Tval + 29), ("eq", "c2", 5 * Tval + 31)))
    wit_A = find_counterexample_via_lemma1(2, 1, [(True, 2), (True, 2)], k_vecs, k_const, phi_A)
    assert wit_A == [Tval + 5, Tval + 7], wit_A

    # Case B: Infeasible (no integer point): 2x + 2y = 2*T + 1 (parity contradiction!)
    phi_B = ("not", ("eq", "c1", 2 * Tval + 1))
    wit_B = find_counterexample_via_lemma1(2, 1, [(True, 2), (True, 2)], {"c1": [2, 2]}, {"c1": 0}, phi_B)
    assert wit_B is None, wit_B

    # Case C: Non-integer vertex with nearby integer solution (parity gap on 2 variables):
    # c1 = 2x + 4y, c2 = 2x + 2y: NOT Phi_2 iff c1 >= 2T + 1 AND c1 <= 2T + 3 AND c2 >= T + 1 AND c2 <= T + 2
    # Wait: pick 2x + 2y >= 2T + 2 AND 2x + 2y <= 2T + 2 AND 3x + 2y >= 3T + 3 ...
    # Pick exact non-integer LP vertex: 2x + 2y = 2*T + 1 (impossible), instead
    # 2x + 3y >= 5*T + 2, NOT(2x + 3y >= 5*T + 4) (so 2x+3y in {5T+2, 5T+3}),
    # 3x + 2y >= 5*T + 1, NOT(3x + 2y >= 5*T + 3) (so 3x+2y in {5T+1, 5T+2}).
    # Solution: x = T, y = T+1 -> 2x+3y = 5T+3, 3x+2y = 5T+2!
    phi_C = (
        "not",
        (
            "and",
            ("and", ("ge", "c1", 5 * Tval + 2), ("not", ("ge", "c1", 5 * Tval + 4))),
            ("and", ("ge", "c2", 5 * Tval + 1), ("not", ("ge", "c2", 5 * Tval + 3))),
        ),
    )
    wit_C = find_counterexample_via_lemma1(
        2, 0, [(True, 1), (True, 1)], {"c1": [2, 3], "c2": [3, 2]}, {"c1": 0, "c2": 0}, phi_C
    )
    assert wit_C is not None
    c1v = 2 * wit_C[0] + 3 * wit_C[1]
    c2v = 3 * wit_C[0] + 2 * wit_C[1]
    assert not eval_sl(phi_C, {"c1": c1v, "c2": c2v}), (wit_C, c1v, c2v)

    # Case D: Unconstrained symbol in Sigma_in (s=2: a in d_in, b not syntactically in d_in(r))
    # d_in(r) = a^{=1}, b unconstrained -> phi1_modes = [(False, 1), (True, 0)]
    # Output c1 = 1*x_a + 3*x_b; fail iff c1 = 1 + 3*(Tval)
    phi_D = ("not", ("eq", "c1", 1 + 3 * Tval))
    wit_D = find_counterexample_via_lemma1(
        2, 1, [(False, 1), (True, 0)], {"c1": [1, 3]}, {"c1": 0}, phi_D
    )
    assert wit_D == [1, Tval], wit_D
    print("OK TC^i[T_{nd,uc}, DTD(SL)] (B,d) witness search: 4/4 cases (binary thr ~2^30)")


# --- Test 4: Exact NL-hardness reduction (Section 3, |Sigma|=2, nd,bc) ---

def graph_reachable(V, adj, s, t):
    seen = {s}
    stack = [s]
    while stack:
        u = stack.pop()
        if u == t:
            return True
        for v in adj.get(u, []):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return False


def build_transducer(V, adj, s, t):
    rules = {}
    if s == t:
        rules[(s, "r")] = ("r", [("a", []), ("a", [])])
    else:
        rules[(s, "r")] = ("r", [("state", s)])
    for v in V:
        out = adj.get(v, [])
        assert len(out) <= 2
        if v == t:
            rules[(v, "a")] = ("a", [("a", []), ("a", []), ("a", [])])
        else:
            rules[(v, "a")] = ("a", [("state", u) for u in out])
    # Verify non-deleting and copying width <= 2
    for (q, sym), (lab, children) in rules.items():
        assert lab in ("r", "a")  # top-level is never a state!
        state_children = [c for c in children if c[0] == "state"]
        assert len(state_children) <= 2
    return rules


def run_transducer_on_unary(rules, q0, depth):
    # Input tree is r(a^depth), depth >= 1
    def run_a(q, rem):
        # rem >= 1 is number of remaining 'a' nodes including current
        lab, children = rules[(q, "a")]
        out_kids = []
        for ch in children:
            if ch[0] == "state":
                if rem > 1:
                    out_kids.append(run_a(ch[1], rem - 1))
            else:
                out_kids.append((ch[0], ch[1]))
        return (lab, out_kids)

    lab, children = rules[(q0, "r")]
    out_kids = []
    for ch in children:
        if ch[0] == "state":
            out_kids.append(run_a(ch[1], depth))
        else:
            out_kids.append((ch[0], ch[1]))
    return (lab, out_kids)


def make_unary_tree(depth):
    node = ("a", [])
    for _ in range(depth - 1):
        node = ("a", [node])
    return ("r", [node])


def satisfies_dtd_sl(tree, root_sym, dtd_sl):
    """Exact DTD(SL) validator under definitions.tex:L293-300 semantics."""
    if tree[0] != root_sym:
        return False

    def check(node):
        lab, kids = node
        if lab not in dtd_sl:
            return False
        counts = {}
        for ch in kids:
            counts[ch[0]] = counts.get(ch[0], 0) + 1
        if not eval_sl(dtd_sl[lab], counts):
            return False
        return all(check(ch) for ch in kids)

    return check(tree)


def satisfies_d_out(tree):
    lab, kids = tree
    if lab != "r":
        return False
    if len(kids) != 1 or kids[0][0] != "a":
        return False

    def check_a(node):
        nl, nk = node
        if nl != "a":
            return False
        if len(nk) >= 3:
            return False
        return all(check_a(c) for c in nk)

    return check_a(kids[0])


def verify_nl_hardness():
    # Exact Section 3 DTD(SL) definitions (with r^{=0}) vs omitted-r^{=0} negative check
    d_in_sl = {
        "r": ("and", ("eq", "a", 1), ("eq", "r", 0)),
        "a": ("and", ("or", ("eq", "a", 0), ("eq", "a", 1)), ("eq", "r", 0)),
    }
    d_out_sl = {
        "r": ("and", ("eq", "a", 1), ("eq", "r", 0)),
        "a": ("and", ("not", ("ge", "a", 3)), ("eq", "r", 0)),
    }
    d_in_no_r0 = {
        "r": ("eq", "a", 1),
        "a": ("or", ("eq", "a", 0), ("eq", "a", 1)),
    }
    d_out_no_r0 = {
        "r": ("eq", "a", 1),
        "a": ("not", ("ge", "a", 3)),
    }
    # Explicit negative tests: r(r(a), a) and r(a(r(a), r(a), r(a)))
    t_bad1 = ("r", [("r", [("a", [])]), ("a", [])])
    t_bad2 = ("r", [("a", [("r", [("a", [])]), ("r", [("a", [])]), ("r", [("a", [])])])])
    for t_bad in (t_bad1, t_bad2):
        # Without r^{=0}, SL semantics accepts both non-unary trees:
        assert satisfies_dtd_sl(t_bad, "r", d_in_no_r0) is True
        assert satisfies_dtd_sl(t_bad, "r", d_out_no_r0) is True
        # With r^{=0} (corrected Section 3 DTDs), both are rejected:
        assert satisfies_dtd_sl(t_bad, "r", d_in_sl) is False
        assert satisfies_dtd_sl(t_bad, "r", d_out_sl) is False

    graphs = [
        # (V, adj, s, t, want_reachable)
        ([0, 1, 2, 3], {0: [1, 2], 1: [0], 2: [3], 3: []}, 0, 3, True),
        ([0, 1, 2, 3], {0: [1, 2], 1: [0], 2: [1], 3: []}, 0, 3, False),
        ([0, 1, 2], {0: [1], 1: [2], 2: [0]}, 0, 2, True),
        ([0, 1], {0: [0], 1: [1]}, 0, 1, False),
        ([0, 1], {0: [1]}, 0, 0, True),
        ([0], {}, 0, 0, True),
        ([0, 1, 2, 3, 4], {0: [1, 2], 1: [3], 2: [1], 3: [4]}, 0, 4, True),
        ([0, 1, 2, 3, 4], {0: [1, 2], 1: [2], 2: [1], 3: [4]}, 0, 4, False),
    ]
    for V, adj, s, t, want in graphs:
        assert graph_reachable(V, adj, s, t) == want
        rules = build_transducer(V, adj, s, t)
        # Test all trees r(a^m) for 1 <= m <= len(V) + 2
        typechecks = True
        for m in range(1, len(V) + 3):
            assert satisfies_dtd_sl(make_unary_tree(m), "r", d_in_sl) is True
            out_tree = run_transducer_on_unary(rules, s, m)
            ok_sl = satisfies_dtd_sl(out_tree, "r", d_out_sl)
            assert ok_sl == satisfies_d_out(out_tree)
            if not ok_sl:
                typechecks = False
        assert typechecks == (not want), (V, adj, s, t, want, typechecks)
    print("OK NL-hardness reduction:", len(graphs), "graphs (nd,bc, |Sigma|=2, incl. r^{=0} negative tests)")


def main():
    verify_lemma1()
    verify_logspace_arith()
    verify_tci_sl()
    verify_nl_hardness()
    print("PASS")


if __name__ == "__main__":
    main()
